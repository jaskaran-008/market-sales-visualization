import justpy as jp

def app():

   wp = jp.QuasarPage()
   h1 = jp.QDiv(a = wp, text = "Analysis of Market Sales", classes = "text-h2 text-center ")
   p1 = jp.QDiv(a = wp, text = "These Graphs represent Market Sales")

   return wp

jp.justpy(app)