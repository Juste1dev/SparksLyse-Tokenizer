class SpakslyseTokenizer:
    
    def __init__(self, text):
        mots = sorted(list(set(text.lower().split())))
        self.mot_vers_id = {mot: i for i, mot in enumerate(mots)}
        self.id_vers_mot = {i: mot for i, mot in enumerate(mots)}

    
    def encode(self, text):
        return [self.mot_vers_id.get(mot, 0) for mot in text.lower().split()]

    def decode(self, ids):
        return " ".join(self.id_vers_mot[i] for i in ids)




