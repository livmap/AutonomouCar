class PIDController:
    def __init__(self, currentX, goToX, prevX, auto):
        self.cX = currentX
        self.gtX = goToX
        self.pX = prevX
        self.error = self.gtX - self.cX
        self.deadError = 3
        self.turnAngle = 0
        self.tInter = (1/60)
        self.time = 0
        self.term = 0
        self.auto = auto

        self.P = 0.8
        
        self.Icons = 0.9955
        self.Dcons = 0.5

        self.Iarea = 0


    def calc(self):
        self.error = self.gtX - self.cX
        prop = self.P * self.error
        self.Iarea = self.Icons * (self.Iarea + (self.tInter * self.error))
        self.Dslope = self.Dcons * ((self.pX - self.cX) / self.tInter)

        self.term = prop + self.Iarea + self.Dslope

    def normalize(self):
        self.term = self.term / 1000
        

    def evaluate(self):
        self.calc()
        self.normalize()
        if abs(self.error) > abs(self.deadError):
            self.goAngle = 45 * self.term
            if self.goAngle > 45:
                self.goAngle = 45
        else:
            self.goAngle = 0
        
        return self.goAngle