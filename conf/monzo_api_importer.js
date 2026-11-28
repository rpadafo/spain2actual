const { importForAccount } = require('./importer_func');

importForAccount('Monzo', 'ACTUAL_ACCOUNT_NAME_MONZO').catch(error => {
  console.error(`Monzo import failed: ${error.message}`);
  process.exitCode = 1;
});
