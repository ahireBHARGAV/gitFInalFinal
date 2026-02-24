from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse, resolve

from .models import Profile, Category, CarbonEntry, BillUpload


# ─── MODEL TESTS ──────────────────────────────────────────────────────────────

class ProfileModelTest(TestCase):
    """Test that Profile is auto-created via signal when a User is created."""

    def test_profile_auto_created(self):
        user = User.objects.create_user(username='testuser', password='testpass123')
        self.assertTrue(hasattr(user, 'profile'))
        self.assertIsInstance(user.profile, Profile)

    def test_profile_default_department(self):
        user = User.objects.create_user(username='testuser2', password='testpass123')
        self.assertEqual(user.profile.department, 'ENG')

    def test_profile_str(self):
        user = User.objects.create_user(username='testuser3', password='testpass123')
        self.assertEqual(str(user.profile), 'testuser3 | Engineering & Dev')


class CategoryModelTest(TestCase):
    """Test Category model."""

    def setUp(self):
        self.category = Category.objects.create(
            name='Office Energy', unit='kWh', co2_per_unit=0.5, icon_code='bolt'
        )

    def test_category_str(self):
        self.assertEqual(str(self.category), 'Office Energy (kWh)')

    def test_category_fields(self):
        self.assertEqual(self.category.unit, 'kWh')
        self.assertEqual(self.category.co2_per_unit, 0.5)
        self.assertEqual(self.category.icon_code, 'bolt')


class CarbonEntryModelTest(TestCase):
    """Test CarbonEntry auto-calculation via save()."""

    def setUp(self):
        self.user = User.objects.create_user(username='entryuser', password='testpass123')
        self.category = Category.objects.create(
            name='Commute', unit='km', co2_per_unit=0.21, icon_code='car'
        )

    def test_co2_auto_calculation(self):
        entry = CarbonEntry.objects.create(
            user=self.user, category=self.category, value=10.0
        )
        self.assertAlmostEqual(float(entry.co2_total), 2.1, places=1)

    def test_co2_zero_value(self):
        entry = CarbonEntry.objects.create(
            user=self.user, category=self.category, value=0
        )
        self.assertEqual(float(entry.co2_total), 0)

    def test_entry_str(self):
        entry = CarbonEntry.objects.create(
            user=self.user, category=self.category, value=5.0
        )
        self.assertIn('entryuser', str(entry))


# ─── VIEW TESTS ───────────────────────────────────────────────────────────────

class AuthViewTests(TestCase):
    """Test login, register, and logout views."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='authuser', password='testpass123')

    def test_login_page_renders(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome Back')

    def test_login_success_redirect(self):
        response = self.client.post(
            reverse('login'), {'username': 'authuser', 'password': 'testpass123'}
        )
        self.assertEqual(response.status_code, 302)

    def test_login_fail(self):
        response = self.client.post(
            reverse('login'), {'username': 'authuser', 'password': 'wrongpass'}
        )
        self.assertEqual(response.status_code, 200)  # Re-renders form

    def test_register_page_renders(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Join GreenStep')

    def test_staff_redirects_to_manager(self):
        self.user.is_staff = True
        self.user.save()
        response = self.client.post(
            reverse('login'), {'username': 'authuser', 'password': 'testpass123'}
        )
        self.assertRedirects(response, reverse('manager_dashboard'))

    def test_regular_user_redirects_to_dashboard(self):
        response = self.client.post(
            reverse('login'), {'username': 'authuser', 'password': 'testpass123'}
        )
        self.assertRedirects(response, reverse('dashboard'))


class DashboardViewTests(TestCase):
    """Test dashboard access control and rendering."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='dashuser', password='testpass123')

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('login', response.url)

    def test_dashboard_renders_for_authenticated(self):
        self.client.login(username='dashuser', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Personal Impact')

    def test_manager_dashboard_requires_staff(self):
        self.client.login(username='dashuser', password='testpass123')
        response = self.client.get(reverse('manager_dashboard'))
        self.assertNotEqual(response.status_code, 200)  # Should redirect non-staff


class LogActivityViewTests(TestCase):
    """Test log activity view."""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='loguser', password='testpass123')
        self.category = Category.objects.create(name='CAR', unit='km', co2_per_unit=0.21)
        self.client.login(username='loguser', password='testpass123')

    def test_log_page_renders(self):
        response = self.client.get(reverse('log_activity'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Daily Impact Log')


# ─── URL TESTS ────────────────────────────────────────────────────────────────

class URLResolveTests(TestCase):
    """Test URL patterns resolve correctly."""

    def test_login_url_resolves(self):
        url = reverse('login')
        self.assertEqual(url, '/login/')

    def test_register_url_resolves(self):
        url = reverse('register')
        self.assertEqual(url, '/register/')

    def test_dashboard_url_resolves(self):
        url = reverse('dashboard')
        self.assertEqual(url, '/')

    def test_trends_url_resolves(self):
        url = reverse('trends')
        self.assertEqual(url, '/trends/')

    def test_history_url_resolves(self):
        url = reverse('history')
        self.assertEqual(url, '/history/')
