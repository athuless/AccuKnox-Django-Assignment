import time
import threading

from django.test import TestCase, TransactionTestCase
from django.contrib.auth.models import User
from django.db import transaction
from .models import Profile


class SignalTest(TestCase):

    # Question 1
    def test_synchronous(self):

        print("Before creating user")

        start = time.perf_counter()

        User.objects.create(username="Athul")

        end = time.perf_counter()

        print("After creating user")
        print("Execution time:", end - start)

        self.assertGreaterEqual(end - start, 3)

    # Question 2
    def test_same_thread(self):

        caller_thread_id = threading.get_ident()

        print("Caller thread ID:", caller_thread_id)

        user = User.objects.create(username="Rahul")

        self.assertEqual(caller_thread_id, user.signal_thread_id)

class TransactionSignalTest(TransactionTestCase):

    # Question 3
    def test_same_transaction(self):

        try:
            with transaction.atomic():

                User.objects.create(username="Arjun")

                print("Before rollback")

                print("Users:", User.objects.count())
                print("Profiles:", Profile.objects.count())

                self.assertEqual(User.objects.count(), 1)
                self.assertEqual(Profile.objects.count(), 1)

                raise ValueError("Intentional error")

        except ValueError:
            print("Transaction rolled back")

        print("After rollback")

        print("Users:", User.objects.count())
        print("Profiles:", Profile.objects.count())

        self.assertEqual(User.objects.count(), 0)
        self.assertEqual(Profile.objects.count(), 0)

    # Default autocommit behaviour
    def test_autocommit(self):

        try:
            User.objects.create(username="Rahul")

            raise ValueError("Intentional error")

        except ValueError:
            print("Error occurred")

        print("Users:", User.objects.count())
        print("Profiles:", Profile.objects.count())

        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(Profile.objects.count(), 1)