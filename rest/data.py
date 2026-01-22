from typing import Dict

from .models import Term

data: Dict[str, Term] = {
  'smart_contract': Term(
    title='smart_contract',
    definition='Самоисполняемый код, развёрнутый на блокчейне, который автоматически выполняет условия договора при выполнении определённых условий.',
    source_link='https://ethereum.org/ru/developers/docs/smart-contracts/'
  ),
  'dapp': Term(
    title='dapp',
    definition='Децентрализованное приложение, работающее на блокчейне с использованием смарт-контрактов и обеспечивающее взаимодействие пользователей через распределённую сеть.',
    source_link='https://ethereum.org/ru/dapps/'
  ),
  'gas': Term(
    title='gas',
    definition='Единица измерения вычислительных ресурсов, необходимых для выполнения операций в блокчейне. Пользователь платит комиссию в газе за каждую транзакцию.',
    source_link='https://ethereum.org/ru/developers/docs/gas/'
  ),
  'wallet': Term(
    title='wallet',
    definition='Цифровой кошелёк, хранящий приватные ключи для управления криптоактивами и взаимодействия с децентрализованными приложениями.',
    source_link='https://ethereum.org/ru/wallets/'
  ),
  'liquidity_pool': Term(
    title='liquidity_pool',
    definition='Пул средств, в который пользователи (провайдеры ликвидности) вносят парные криптоактивы для обеспечения торговли в децентрализованных биржах.',
    source_link='https://habr.com/ru/articles/574062/'
  ),
  'amm': Term(
    title='amm',
    definition='Автоматический маркет-мейкер — механизм ценообразования в децентрализованных биржах, использующий математические формулы вместо традиционного ордербука.',
    source_link='https://habr.com/ru/articles/527500/'
  ),
  'yield_farming': Term(
    title='yield_farming',
    definition='Стратегия получения дополнительного дохода путём предоставления ликвидности в пулы или блокирования криптоактивов в смарт-контрактах DeFi.',
    source_link='https://habr.com/ru/articles/510536/'
  ),
  'erc20': Term(
    title='erc20',
    definition='Стандарт создания взаимозаменяемых токенов в сети Ethereum, определяющий функции и правила взаимодействия между смарт-контрактами.',
    source_link='https://ethereum.org/ru/developers/docs/standards/tokens/erc-20/'
  ),
  'consensus': Term(
    title='consensus',
    definition='Механизм достижения соглашения между узлами сети о валидности блоков и состояния блокчейна (например, Proof of Work или Proof of Stake).',
    source_link='https://ethereum.org/ru/developers/docs/consensus-mechanisms/'
  ),
  'tvl': Term(
    title='tvl',
    definition='Общая стоимость активов, заблокированных в смарт-контрактах децентрализованного приложения, показатель размера и популярности DeFi протокола.',
    source_link='https://defipulse.com/'
  ),
}