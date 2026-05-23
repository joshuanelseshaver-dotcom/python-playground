
class Markov:
    corpus: str
    order_depth: int
    models: list[dict[str, list[str]]]


    def _build_models(self):
        for order in range(self.order_depth + 1):
            print(f'building model for order {order}')
            model = self._build_model(order)
            self.models.append(model)


    def _build_model(self, order):

        words = (self.corpus
                 .replace('-', '')
                 .replace('!', '')
                 .replace('?', '')
                 .replace('.', '')
                 .replace(':', '')
                 .replace(',', '')
                 .replace('\'', '')
                 .lower()
                 .split(' '))

        # when no tokens are passed in - provide all corpus words in prediction (random selection can occur)
        if order == 0:
            return {
                '': words,
            }

        phrase_set = set()

        for i in range(len(words)):
            if i + order + 1 < len(words):
                phrase_candidate = words[i:i + order + 1]
                phrase_set.add("-".join(phrase_candidate))

        model = dict()
        for phrase in phrase_set:
            parts = phrase.split('-')
            phrase_prefix = "-".join(parts[0:-1])
            phrase_suffix = parts[-1]

            suffix_list = model.get(phrase_prefix)
            if suffix_list:
                suffix_list.append(phrase_suffix)
            else:
                suffix_list = [phrase_suffix]
            model.update({phrase_prefix: suffix_list})

        return model

    def __init__(self, corpus: str, order_depth=2):
        print('building model')
        self.corpus = corpus
        self.order_depth = order_depth
        self.models = []
        self._build_models()


    def predict(self, prefix: list[str]):
        if len(prefix) > self.order_depth:
            raise Exception(f'prefix too long to predict on order {self.order_depth} model')

        normalized_prefix = '-'.join(prefix)
        return self.models[len(prefix)].get(normalized_prefix)




