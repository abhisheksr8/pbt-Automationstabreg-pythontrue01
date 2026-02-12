from setuptools import setup, find_packages
setup(
    name = 'AutomationstabregPBT-pythontrue01',
    version = '1.0',
    packages = (
      find_packages(include = ('automationstabregpbtpythontrue01*', ))
      + ['prophecy_config_instances.automationstabregpbtpythontrue01']
    ),
    package_dir = {'prophecy_config_instances.automationstabregpbtpythontrue01' : 'configs/resources/automationstabregpbtpythontrue01'},
    package_data = {'prophecy_config_instances.automationstabregpbtpythontrue01' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.10'],
    entry_points = {
'console_scripts' : [
'main = automationstabregpbtpythontrue01.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
