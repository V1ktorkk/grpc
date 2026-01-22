from concurrent import futures
import logging
import grpc

import glossary_pb2
import glossary_pb2_grpc

class TermsService(glossary_pb2_grpc.TermsServiceServicer):
  def __init__(self):
    self.data = {
      'smart_contract': glossary_pb2.Term(
        title='smart_contract',
        definition='Самоисполняемый код, развёрнутый на блокчейне, который автоматически выполняет условия договора при выполнении определённых условий.',
        source_link='https://ethereum.org/ru/developers/docs/smart-contracts/'
      ),
      'dapp': glossary_pb2.Term(
        title='dapp',
        definition='Децентрализованное приложение, работающее на блокчейне с использованием смарт-контрактов и обеспечивающее взаимодействие пользователей через распределённую сеть.',
        source_link='https://ethereum.org/ru/dapps/'
      ),
      'gas': glossary_pb2.Term(
        title='gas',
        definition='Единица измерения вычислительных ресурсов, необходимых для выполнения операций в блокчейне. Пользователь платит комиссию в газе за каждую транзакцию.',
        source_link='https://ethereum.org/ru/developers/docs/gas/'
      ),
      'wallet': glossary_pb2.Term(
        title='wallet',
        definition='Цифровой кошелёк, хранящий приватные ключи для управления криптоактивами и взаимодействия с децентрализованными приложениями.',
        source_link='https://ethereum.org/ru/wallets/'
      ),
      'liquidity_pool': glossary_pb2.Term(
        title='liquidity_pool',
        definition='Пул средств, в который пользователи (провайдеры ликвидности) вносят парные криптоактивы для обеспечения торговли в децентрализованных биржах.',
        source_link='https://habr.com/ru/articles/574062/'
      ),
      'amm': glossary_pb2.Term(
        title='amm',
        definition='Автоматический маркет-мейкер — механизм ценообразования в децентрализованных биржах, использующий математические формулы вместо традиционного ордербука.',
        source_link='https://habr.com/ru/articles/527500/'
      ),
      'yield_farming': glossary_pb2.Term(
        title='yield_farming',
        definition='Стратегия получения дополнительного дохода путём предоставления ликвидности в пулы или блокирования криптоактивов в смарт-контрактах DeFi.',
        source_link='https://habr.com/ru/articles/510536/'
      ),
      'erc20': glossary_pb2.Term(
        title='erc20',
        definition='Стандарт создания взаимозаменяемых токенов в сети Ethereum, определяющий функции и правила взаимодействия между смарт-контрактами.',
        source_link='https://ethereum.org/ru/developers/docs/standards/tokens/erc-20/'
      ),
      'consensus': glossary_pb2.Term(
        title='consensus',
        definition='Механизм достижения соглашения между узлами сети о валидности блоков и состояния блокчейна (например, Proof of Work или Proof of Stake).',
        source_link='https://ethereum.org/ru/developers/docs/consensus-mechanisms/'
      ),
      'tvl': glossary_pb2.Term(
        title='tvl',
        definition='Общая стоимость активов, заблокированных в смарт-контрактах децентрализованного приложения, показатель размера и популярности DeFi протокола.',
        source_link='https://defipulse.com/'
      ),
    }

  def GetAllTerms(self, request, context):
    return glossary_pb2.TermList(terms=self.data)

  def CreateTerm(self, request, context):
    keyword = request.keyword
    term = request.term
    
    if keyword in self.data:
      context.set_code(grpc.StatusCode.ALREADY_EXISTS)
      context.set_details(f"error")
      return glossary_pb2.Term()
    
    self.data[keyword] = term
    return term

  def UpdateTerm(self, request, context):
    keyword = request.keyword
    term_update = request.term_update
    
    if keyword not in self.data:
      context.set_code(grpc.StatusCode.NOT_FOUND)
      context.set_details(f"error")
      return glossary_pb2.Term()
    
    if term_update.definition:
      self.data[keyword].definition = term_update.definition
    if term_update.source_link:
      self.data[keyword].source_link = term_update.source_link
    
    return self.data[keyword]

def serve():
  server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
  glossary_pb2_grpc.add_TermsServiceServicer_to_server(TermsService(), server)
  server.add_insecure_port('[::]:50051')
  server.start()
  print("Terms Server started on port 50051")
  server.wait_for_termination()

if __name__ == '__main__':
  logging.basicConfig()
  serve()