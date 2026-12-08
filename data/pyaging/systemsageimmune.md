# pyaging/systemsageimmune

## Resumen

systemsageimmune es el componente inmunitario de Systems Age, un reloj biologico de envejecimiento construido sobre datos de metilacion de ADN en sangre completa. Lo desarrolla el grupo de Sehgal, Markov, Qin y colaboradores, y se distribuye empaquetado para la libreria pyaging. El modelo estima una "edad biologica del sistema inmunitario" a partir de un perfil de metilacion, devuelta en una escala asimilable a anos, y forma parte de un conjunto de once puntuaciones que cubren distintos sistemas fisiologicos.

A diferencia de un LLM, no es un modelo generativo: es un estimador estadistico compuesto por un analisis de componentes principales (PCA) seguido de una regresion elastic net, entrenado contra biomarcadores inmunitarios y mortalidad. Su relevancia radica en que permite cuantificar la heterogeneidad del envejecimiento por sistema en lugar de ofrecer una unica edad cronologica o epigenetica global, lo que resulta util en investigacion traslacional y estudios epidemiologicos.

El repositorio ocupa 8,1 GB y esta etiquetado con licencia MIT, aunque la propia model card advierte de que los pesos conservan los terminos de los autores originales y quedan restringidos a uso en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresion elastic net |
| Parametros totales | no disponible (no es una red neuronal; el numero de coeficientes depende de las componentes PCA retenidas, no publicado en la informacion disponible) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (no aplica a un modelo lineal) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT para el software; pesos restringidos a uso en investigacion segun los terminos de los autores |
| Formato de pesos | artefacto pyaging (pesos serializados para la libreria pyaging); no disponible el detalle exacto del contenedor |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal profunda. El pipeline consiste en una reduccion de dimensionalidad mediante PCA sobre las betas de metilacion de ADN, seguida de una regresion elastic net que combina regularizacion L1 y L2 para seleccionar y ponderar las componentes predictoras. La salida se calibra contra biomarcadores del sistema inmunitario y senales de mortalidad, y se transforma a una escala tipo edad.

El entrenamiento se realizo sobre sangre completa de Homo sapiens (whole blood DNAm), segun la model card. No se detalla en la informacion disponible el numero de muestras, la composicion exacta del dataset, ni si hubo etapas de validacion externa mas alla de las descritas en la publicacion de Nature Aging (2025). La innovacion principal es conceptual: descomponer la edad biologica en once sistemas fisiologicos evaluables con un unico test de metilacion sanguinea.

## Capacidades

- Prediccion de edad biologica del sistema inmunitario a partir de matrices de metilacion de ADN en sangre completa.
- Integracion nativa con pyaging mediante `pya.pred.predict_age(adata, ["systemsageimmune"])`.
- Opera sobre objetos AnnData, lo que facilita su inclusion en pipelines de analisis single-cell y bulk ya existentes en Python.
- Salida en escala tipo edad, comparable entre los distintos relojes del catalogo Systems Age.
- No realiza generacion de texto, razonamiento, codigo, vision ni tool calling.
- No soporta agentes, multi-step reasoning ni capacidades multilingues.
- No dispone de modo thinking ni de ninguna capacidad generativa.

## Casos de uso

- Estudios epidemiologicos de envejecimiento: aplicar el reloj a cohortes con datos de metilacion sanguinea para estratificar individuos segun su edad inmunitaria y correlacionarla con desenlaces clinicos.
- Investigacion en inmunosenescencia: comparar la edad inmunitaria estimada con marcadores citometricos (subpoblaciones de linfocitos T, ratio CD4/CD8) para validar hipotesis sobre deterioro del sistema inmune.
- Analisis de intervenciones: evaluar si una intervencion (dieta, ejercicio, farmacos) modifica la edad inmunitaria estimada antes y despues del tratamiento en un ensayo piloto.
- Reposicionamiento de datos publicos: reprocesar matrices de metilacion de repositorios como GEO con pyaging para generar una variable adicional de edad inmunitaria sin coste experimental.
- Estudios multi-sistema: combinar esta puntuacion con los otros diez relojes de Systems Age para construir un perfil de heterogeneidad del envejecimiento por individuo.
- Control de calidad en biobancos: usar la desviacion entre edad cronologica y edad inmunitaria como senal de alerta en muestras con fenotipo inmunitario atipico.
- Docencia y formacion en bioinformatica: ejemplo reproducible de pipeline PCA mas elastic net aplicado a datos omicos con la infraestructura de pyaging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de correlacion con edad cronologica, error absoluto medio ni comparaciones cuantitativas con otros relojes inmunitarios. La publicacion de referencia (Nature Aging, 2025) es la fuente donde deberian consultarse estas cifras.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es CPU-bound y no requiere GPU.
- GPU recomendadas: ninguna. El calculo es una proyeccion PCA y una combinacion lineal de coeficientes.
- Cabe en cualquier equipo consumer: el cuello de botella es la memoria RAM necesaria para cargar la matriz de metilacion (tipicamente decenas de miles de CpGs por muestra), no el modelo.
- Despliegue: mediante la libreria pyaging en Python; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma oficial; en la practica, la prediccion sobre una matriz AnnData de tamanio moderado se resuelve en segundos en CPU, dominada por el preprocesado de las betas.

## Comparativa con modelos similares

| Modelo | Tipo | Predice | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsageimmune | PCA + elastic net | Edad biologica del sistema inmunitario | Sangre completa | MIT (pesos restringidos a investigacion) | Hugging Face, via pyaging |
| Relojes epigeneticos clasicos (Horvath, Hannum) | Elastic net sobre CpGs | Edad epigenetica global | Multiples tejidos / sangre | Variable segun implementacion | Ampliamente disponibles |
| Otros componentes de Systems Age | PCA + elastic net | Edad de otros sistemas fisiologicos | Sangre completa | Misma politica | Hugging Face, via pyaging |

No se dispone en la informacion proporcionada de una comparacion cuantitativa de rendimiento frente a estos relojes.

## Limitaciones y advertencias

- Restriccion de uso: aunque el repositorio declara licencia MIT, la model card especifica que los pesos conservan los terminos de los autores y quedan limitados a investigacion. No debe asumirse uso comercial libre.
- Sesgo poblacional: no se detalla la composicion demografica del conjunto de entrenamiento; es previsible que el rendimiento se degrade en poblaciones subrepresentadas.
- Especificidad de tejido: el modelo esta entrenado exclusivamente en sangre completa; su aplicacion a otros tejidos no esta validada.
- Dependencia de plataforma: los resultados dependen de la normalizacion y el preprocesado de las betas de metilacion; cambios en el pipeline pueden alterar las predicciones.
- Interpretacion: la salida es una estimacion estadistica en escala tipo edad, no una medida clinica validada; no debe usarse para diagnostico ni decision terapeutica.
- Sin benchmarks publicos en la informacion disponible: no es posible evaluar su error esperado sin acudir a la publicacion original.
- Mantenimiento: el repositorio tiene pocas descargas y ningun "me gusta", lo que sugiere una comunidad reducida y menor probabilidad de soporte o actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/systemsageimmune
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicacion: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880-1896. https://doi.org/10.1038/s43587-025-00958-3
