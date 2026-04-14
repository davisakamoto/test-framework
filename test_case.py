class TestResult:

    RUN_MSG = 'run'
    FAILURE_MSG = 'failed'
    ERROR_MSG = 'error'

    def __init__(self, suite_name=None):
        self.run_count = 0
        self.failures = []
        self.errors = []

    def test_started(self):
        self.run_count += 1

    def add_failure(self, test):
        self.failures.append(test)

    def add_error(self, test):
        self.errors.append(test)

    def summary(self):
        return f'{self.run_count} {self.RUN_MSG}, ' \
               f'{str(len(self.failures))} {self.FAILURE_MSG}, ' \
               f'{str(len(self.errors))} {self.ERROR_MSG}'


class TestCase:

    def __init__(self, test_method_name):
        self.test_method_name = test_method_name

    def run(self, result):
        result.test_started()
        self.set_up()
        try:
            test_method = getattr(self, self.test_method_name)
            test_method()
        except AssertionError:
            result.add_failure(self.test_method_name)
        except Exception:
            result.add_error(self.test_method_name)
        self.tear_down()

    def set_up(self):
        pass

    def tear_down(self):
        pass

    # --- Seção 8: Comandos Assert ---

    def assert_equal(self, first, second):
        if first != second:
            raise AssertionError(f'{first} != {second}')

    def assert_true(self, expr):
        if not expr:
            raise AssertionError(f'{expr} is not true')

    def assert_false(self, expr):
        if expr:
            raise AssertionError(f'{expr} is not false')

    def assert_in(self, member, container):
        if member not in container:
            raise AssertionError(f'{member} not found in {container}')


class TestSuite:

    def __init__(self):
        self.tests = []

    def add_test(self, test):
        self.tests.append(test)

    def run(self, result):
        for test in self.tests:
            test.run(result)


class TestLoader:

    TEST_METHOD_PREFIX = 'test'

    def get_test_case_names(self, test_case_class):
        methods = dir(test_case_class)
        test_method_names = list(filter(lambda method:
            method.startswith(self.TEST_METHOD_PREFIX), methods))
        return test_method_names

    def make_suite(self, test_case_class):
        suite = TestSuite()
        for test_method_name in self.get_test_case_names(test_case_class):
            suite.add_test(test_case_class(test_method_name))
        return suite


class TestRunner:

    def __init__(self):
        self.result = TestResult()

    def run(self, test):
        test.run(self.result)
        print(self.result.summary())
        return self.result


# --- Classes auxiliares de teste ---

class TestStub(TestCase):

    def test_success(self):
        assert True

    def test_failure(self):
        assert False

    def test_error(self):
        raise Exception


class TestSpy(TestCase):

    def __init__(self, name):
        TestCase.__init__(self, name)
        self.was_run = False
        self.was_set_up = False
        self.was_tear_down = False
        self.log = ""

    def set_up(self):
        self.was_set_up = True
        self.log += "set_up "

    def test_method(self):
        self.was_run = True
        self.log += "test_method "

    def tear_down(self):
        self.was_tear_down = True
        self.log += "tear_down"


# --- Testes de TestCase (seções 4 e 8) ---

class TestCaseTest(TestCase):

    def set_up(self):
        self.result = TestResult()

    def test_result_success_run(self):
        stub = TestStub('test_success')
        stub.run(self.result)
        self.assert_equal(self.result.summary(), '1 run, 0 failed, 0 error')

    def test_result_failure_run(self):
        stub = TestStub('test_failure')
        stub.run(self.result)
        self.assert_equal(self.result.summary(), '1 run, 1 failed, 0 error')

    def test_result_error_run(self):
        stub = TestStub('test_error')
        stub.run(self.result)
        self.assert_equal(self.result.summary(), '1 run, 0 failed, 1 error')

    def test_result_multiple_run(self):
        for s in ['test_success', 'test_failure', 'test_error']:
            TestStub(s).run(self.result)
        self.assert_equal(self.result.summary(), '3 run, 1 failed, 1 error')

    def test_was_set_up(self):
        spy = TestSpy('test_method')
        spy.run(self.result)
        self.assert_true(spy.was_set_up)

    def test_was_run(self):
        spy = TestSpy('test_method')
        spy.run(self.result)
        self.assert_true(spy.was_run)

    def test_was_tear_down(self):
        spy = TestSpy('test_method')
        spy.run(self.result)
        self.assert_true(spy.was_tear_down)

    def test_template_method(self):
        spy = TestSpy('test_method')
        spy.run(self.result)
        self.assert_equal(spy.log, "set_up test_method tear_down")

    def test_assert_true(self):
        self.assert_true(True)

    def test_assert_false(self):
        self.assert_false(False)

    def test_assert_equal(self):
        self.assert_equal("", "")
        self.assert_equal("foo", "foo")
        self.assert_equal([], [])
        self.assert_equal(['foo'], ['foo'])
        self.assert_equal((), ())
        self.assert_equal(('foo',), ('foo',))
        self.assert_equal({}, {})
        self.assert_equal({'foo'}, {'foo'})

    def test_assert_in(self):
        animals = {'monkey': 'banana', 'cow': 'grass', 'seal': 'fish'}
        self.assert_in('a', 'abc')
        self.assert_in('foo', ['foo'])
        self.assert_in(1, [1, 2, 3])
        self.assert_in('monkey', animals)


# --- Testes de TestSuite (seção 5) ---

class TestSuiteTest(TestCase):

    def test_suite_size(self):
        suite = TestSuite()
        for s in ['test_success', 'test_failure', 'test_error']:
            suite.add_test(TestStub(s))
        self.assert_equal(len(suite.tests), 3)

    def test_suite_success_run(self):
        result = TestResult()
        suite = TestSuite()
        suite.add_test(TestStub('test_success'))
        suite.run(result)
        self.assert_equal(result.summary(), '1 run, 0 failed, 0 error')

    def test_suite_multiple_run(self):
        result = TestResult()
        suite = TestSuite()
        for s in ['test_success', 'test_failure', 'test_error']:
            suite.add_test(TestStub(s))
        suite.run(result)
        self.assert_equal(result.summary(), '3 run, 1 failed, 1 error')


# --- Testes de TestLoader (seção 6) ---

class TestLoaderTest(TestCase):

    def test_create_suite(self):
        suite = TestLoader().make_suite(TestStub)
        self.assert_equal(len(suite.tests), 3)

    def test_create_suite_of_suites(self):
        loader = TestLoader()
        suite = TestSuite()
        suite.add_test(loader.make_suite(TestStub))
        suite.add_test(loader.make_suite(TestSpy))
        self.assert_equal(len(suite.tests), 2)

    def test_get_multiple_test_case_names(self):
        names = TestLoader().get_test_case_names(TestStub)
        self.assert_equal(names, ['test_error', 'test_failure', 'test_success'])

    def test_get_no_test_case_names(self):
        class Test(TestCase):
            def foobar(self):
                pass
        names = TestLoader().get_test_case_names(Test)
        self.assert_equal(names, [])


if __name__ == '__main__':
    loader = TestLoader()

    suite = TestSuite()
    suite.add_test(loader.make_suite(TestCaseTest))
    suite.add_test(loader.make_suite(TestSuiteTest))
    suite.add_test(loader.make_suite(TestLoaderTest))

    runner = TestRunner()
    runner.run(suite)