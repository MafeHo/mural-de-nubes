# **Proyecto final Sistemas Inteligentes II** 

_Jorge Alberto Jaramillo Garz´on Universidad de Caldas_ 

Cada grupo, conformado por m´aximo tres personas, deber´a formular, implementar y analizar un experimento que emplee t´ecnicas de aprendizaje por transferencia o sintonizaci´on fina sobre un modelo previamente entrenado. El proyecto deber´a desarrollarse en uno de los siguientes dos dominios: 

1. **Visi´on por computador:** uso de modelos preentrenados para clasificaci´on, detecci´on o an´alisis de im´agenes. Se podr´an emplear arquitecturas convolucionales como VGG, MobileNet, ResNet, EfficientNet, entre otras, o modelos visuales m´as recientes cuando el grupo justifique su pertinencia y viabilidad computacional. 

2. **Procesamiento de lenguaje natural:** uso de modelos de lenguaje previamente entrenados, tales como TinyLlama, Mistral, Gemma, LLaMA, DistilBERT u otros modelos abiertos adecuados para los recursos disponibles. En este dominio se recomienda emplear t´ecnicas de sintonizaci´on fina eficiente en par´ametros, como LoRA, QLoRA o adaptadores, en lugar de realizar sintonizaci´on fina completa del modelo, salvo que el grupo justifique contar con los recursos computacionales necesarios. 

El objetivo del proyecto es dise˜nar un experimento t´ecnicamente justificable, ejecutarlo de forma reproducible, analizar sus resultados y formular recomendaciones de ingenier´ıa basadas en evidencia. 

Cada grupo deber´a comparar al menos dos configuraciones experimentales. Por ejemplo, un modelo base frente a un modelo con sintonizaci´on fina, un modelo con capas congeladas frente a uno con descongelamiento parcial, una configuraci´on sin aumento de datos frente a una con aumento de datos, o un modelo sin adaptaci´on frente a uno adaptado mediante LoRA o una t´ecnica equivalente. 

El trabajo ser´a evaluado a partir de la evidencia que aporten frente a los siguientes cinco criterios: 

## **1 Dise˜no del experimento** 

Plantear una pregunta o hip´otesis clara sobre el comportamiento del modelo. Por ejemplo: 


- ¿Mejora la precisi´on al aplicar una estrategia espec´ıfica de aumento de datos? 

- ¿Qu´e efecto tiene descongelar parcialmente las capas del modelo preentrenado? 

- ¿Una adaptaci´on mediante LoRA mejora el desempe˜no del modelo en una tarea espec´ıfica de lenguaje? 

- ¿Qu´e configuraci´on ofrece una mejor relaci´on entre desempe˜no y costo computacional? 

Seleccionar y justificar el conjunto de datos, las particiones de entrenamiento, validaci´on y prueba, las m´etricas de evaluaci´on y las configuraciones que ser´an comparadas. 

Cuando sea pertinente, se deber´a incluir un modelo base o una configuraci´on de referencia que permita interpretar si la t´ecnica aplicada realmente produce una mejora. 

## **2 Desarrollo del experimento** 

Implementar de forma correcta y reproducible el pipeline de entrenamiento y validaci´on. Este pipeline deber´a incluir, seg´un el dominio elegido, etapas como preprocesamiento, tokenizaci´on o transformaci´on de im´agenes, definici´on de arquitectura, selecci´on de funci´on de p´erdida, optimizador, hiperpar´ametros principales y estrategia de entrenamiento. 

Ejecutar los entrenamientos definidos en el dise˜no experimental, controlando las configuraciones comparadas y registrando los resultados de forma ordenada. El grupo deber´a reportar, como m´ınimo: 

- modelo utilizado; 

- descripci´on del dataset; 

- particiones de entrenamiento, validaci´on y prueba; 

- tama˜no de entrada o longitud m´axima de secuencia, seg´un corresponda; 

- n´umero de ´epocas o pasos de entrenamiento; 

- optimizador y tasa de aprendizaje; 

- tama˜no de lote; 

- t´ecnica de transferencia o sintonizaci´on fina empleada; 

- hardware utilizado; 

- tiempo aproximado de entrenamiento; 

- semilla aleatoria, cuando sea posible. 

## **3 An´alisis e interpretaci´on de los datos y resultados** 

Analizar los resultados num´ericos y gr´aficos obtenidos durante el experimento. En proyectos de visi´on por computador, se espera incluir m´etricas como accuracy, precision, recall, F1-score, matriz de confusi´on, curvas de aprendizaje y ejemplos de im´agenes bien y mal clasificadas, cuando la tarea lo permita. 

En proyectos de procesamiento de lenguaje natural, las m´etricas deber´an ser coherentes con la tarea. Por ejemplo, accuracy, precision, recall o F1-score para clasificaci´on de textos; exact match o F1 para tareas de pregunta-respuesta; o m´etricas y an´alisis cualitativos cuando se trate de generaci´on de texto. En tareas generativas, el grupo deber´a incluir ejemplos comparativos de salidas del modelo antes y despu´es de la adaptaci´on, as´ı como un an´alisis de errores, limitaciones o comportamientos no deseados. 

Comparar las configuraciones experimentales y extraer explicaciones coherentes sobre los resultados. No ser´a suficiente reportar una tabla de m´etricas; se espera que el grupo interprete por qu´e una configuraci´on tuvo mejor o peor desempe˜no, si hubo sobreajuste, si el modelo aprovech´o adecuadamente el aprendizaje por transferencia, y qu´e limitaciones aparecen en los resultados. 

## **4 Uso de juicio de ingenier´ıa para hacer recomendaciones** 

Discutir las implicaciones pr´acticas de los resultados obtenidos. Esta discusi´on debe considerar aspectos como desempe˜no, costo computacional, tiempo de entrenamiento, uso de memoria, complejidad de implementaci´on, tama˜no del modelo, facilidad de despliegue y reproducibilidad. 

Formular recomendaciones justificadas a partir de la evidencia experimental. El grupo deber´a indicar qu´e configuraci´on recomendar´ıa adoptar, en qu´e condiciones ser´ıa razonable usar el modelo, qu´e limitaciones deben tenerse en cuenta y qu´e mejoras futuras podr´ıan explorarse. 

Las recomendaciones deben estar conectadas con los resultados. No se evaluar´a positivamente una recomendaci´on gen´erica que no se derive del experimento realizado. 

## **5 Comunicaci´on de los resultados** 

Presentar un informe escrito claro, estructurado y t´ecnicamente correcto. El informe deber´a incluir, como m´ınimo: 

- introducci´on y pregunta experimental; 

- descripci´on del dataset; 

- metodolog´ıa; 

- configuraciones comparadas; 

- resultados; 

- an´alisis e interpretaci´on; 

- recomendaciones; 

- conclusiones; 

- referencias utilizadas. 

Las figuras, tablas y fragmentos de resultados deber´an ser legibles y estar debidamente referenciados en el texto. 

Adem´as del informe escrito, cada grupo deber´a entregar el notebook funcional utilizado para el desarrollo del proyecto. El notebook debe permitir revisar el flujo completo del experimento, incluyendo la carga y preparaci´on de los datos, la configuraci´on del modelo, el entrenamiento o adaptaci´on realizada, la evaluaci´on y la generaci´on de resultados. El c´odigo debe estar organizado y comentado cuando sea necesario, de manera que sea posible comprender y reproducir las principales etapas del trabajo. 

## **6 Observaciones finales** 

El proyecto debe ser viable con los recursos computacionales disponibles para el grupo. Se valorar´a positivamente una formulaci´on experimental realista, bien controlada y bien analizada, por encima de intentos excesivamente ambiciosos que no logren producir evidencia clara. 

El uso de c´odigo generado o asistido por herramientas de inteligencia artificial est´a permitido, siempre que el grupo comprenda, adapte y documente adecuadamente el funcionamiento del pipeline implementado. El grupo ser´a responsable de explicar las decisiones t´ecnicas tomadas y de justificar los resultados obtenidos. 

