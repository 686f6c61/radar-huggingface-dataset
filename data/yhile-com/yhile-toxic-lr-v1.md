# yhile-com/yhile-toxic-lr-v1

## Resumen

yhile-toxic-lr-v1 es un clasificador de texto multiclase desarrollado por yhile-com que predice si un fragmento de texto constituye discurso de odio, lenguaje ofensivo o ninguna de las dos cosas. A diferencia de los enfoques basados en transformers, este modelo emplea una regresion logistica de scikit-learn sobre caracteristicas TF-IDF combinadas con caracteristicas estructurales disenadas manualmente, orientadas a detectar lenguaje de exclusion basado en identidad. El repositorio tiene un tamano de 0.0 GB y acumula 8 descargas y 1 like en Hugging Face.

El modelo aborda un problema practico de moderacion de contenido: la deteccion de patrones estructurales de odio que los clasificadores puramente lexicos o basados en palabras malsonantes pasan por alto. Su principal innovacion es la ingenieria de caracteristicas: ademas de los n-gramas de palabras y caracteres, incorpora senales de deteccion de terminos de identidad, lenguaje exclusionista y lenguaje deshumanizante, con una senal combinada identidad+exclusion.

Es relevante por su transparencia: el autor documenta explicitamente las limitaciones medidas, incluye el pipeline de entrenamiento completo (train.py) y publica las metricas por clase. No obstante, sus cifras de precision para la clase de odio (0.22) limitan seriamente su uso en produccion sin supervision humana. El modelo es unicamente en ingles y se distribuye bajo licencia CC-BY-SA 3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multiclase (scikit-learn) sobre caracteristicas TF-IDF y caracteristicas estructurales |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende de las caracteristicas de entrada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador a nivel de fragmento; sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (modelo lineal de scikit-learn) |
| Idiomas soportados | ingles unicamente |
| Licencia | CC-BY-SA 3.0 |
| Formato de pesos | skops (serializacion segura de scikit-learn, no pickle) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de regresion logistica multiclase implementado con scikit-learn. Las caracteristicas de entrada combinan TF-IDF de n-gramas de palabras (1-2 gramos, 10.000 caracteristicas) y de n-gramas de caracteres (3-5 gramos, 5.000 caracteristicas), a las que se anaden caracteristicas estructurales disenadas manualmente: deteccion de terminos de identidad o grupos protegidos, deteccion de lenguaje exclusionista ("get out", "go back to", "don't belong here"), deteccion de lenguaje deshumanizante y una senal combinada identidad+exclusion. Esta ultima busca capturar patrones estructurales de odio que la deteccion pura de palabras malsonantes no detecta.

El entrenamiento utiliza aproximadamente 194.000 filas procedentes de tres conjuntos publicos: Davidson et al. Hate Speech and Offensive Language (24.783 filas, sin licencia formal), Stormfront hate speech dataset de de Gibert et al. (10.534 filas, CC-BY-SA 3.0) y Wikipedia Talk Labels: Toxicity de Wulczyn, Thain y Dixon (158.839 filas, CC0), mas unas 35 muestras escritas a mano para ensenar patrones de exclusion identitaria y evitar que el modelo trate las menciones de identidad como senal de odio por si mismas. El balance de clases es aproximadamente 79% "neither", 19% "offensive" y 1.4% "hate". No se documenta el uso de RLHF, DPO ni tecnicas de ajuste fino adicionales; el pipeline completo se incluye como train.py en el repositorio.

## Capacidades

- Clasificacion de texto en tres clases: hate speech, offensive y neither.
- Deteccion de lenguaje de exclusion basado en identidad mediante caracteristicas estructurales combinadas con TF-IDF.
- Deteccion de lenguaje deshumanizante y de terminos de grupos protegidos.
- Carga segura de pesos mediante skops, evitando los riesgos de deserializacion de pickle.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: no, solo ingles.
- Modelo de clasificacion por fragmento, sin generacion de texto.

## Casos de uso

- Prefiltrado en pipelines de moderacion: el modelo puede actuar como primera capa de triaje sobre comentarios en ingles, derivando los casos marcados como hate u offensive a revision humana o a un clasificador de mayor precision, gracias a su bajo coste computacional como modelo lineal.
- Deteccion de lenguaje exclusionista en foros y comunidades: las caracteristicas de identidad+exclusion permiten senalar mensajes que expulsan a grupos sin usar palabras malsonantes explicitas, un patron que los filtros lexicos convencionales no capturan.
- Analisis de toxicidad en corpus de investigacion: util para etiquetar grandes volumenes de texto en ingles de forma rapida y reproducible, con la salvedad de que la clase hate requiere validacion manual por su baja precision.
- Monitorizacion de comentarios en plataformas de noticias: el modelo puede clasificar en tiempo real comentarios en ingles y activar alertas cuando la salida sea hate, aceptando una tasa alta de falsos positivos a cambio de mayor cobertura.
- Enriquecimiento de datasets para entrenamiento: las predicciones pueden usarse como etiquetas debiles o para muestrear candidatos que luego se anotan manualmente, especialmente en la clase offensive, donde la precision (0.81) y el recall (0.84) son razonables.
- Investigacion sobre sesgos en moderacion: al ser un modelo lineal con caracteristicas interpretables y pipeline abierto, resulta adecuado para estudiar como las senales de identidad afectan a las decisiones de clasificacion y para comparar con enfoques basados en transformers.
- Filtrado previo en herramientas de analisis de discurso: integrable en scripts de Python que procesen texto en ingles y necesiten una senal rapida de toxicidad antes de un analisis mas profundo.

## Benchmarks y rendimiento

Evaluacion sobre una particion de test estratificada del 20% retenida (~38.840 filas), segun la model card:

| Metrica | Valor |
|---|---|
| Accuracy global | 91.1% |
| Clase neither: precision | 0.97 |
| Clase neither: recall | 0.93 |
| Clase offensive: precision | 0.81 |
| Clase offensive: recall | 0.84 |
| Clase hate: precision | 0.22 |
| Clase hate: recall | 0.63 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo lineal de scikit-learn, la inferencia se ejecuta en CPU y el consumo de memoria es minimo (del orden de decenas o pocos cientos de MB, dependiendo de las estructuras TF-IDF cargadas).
- GPU recomendadas: no necesaria; el modelo funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) seria sobredimensionada para esta carga.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con skops en Python, integracion en servicios web o scripts de procesamiento por lotes; no aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo lineal, se espera un throughput alto en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la misma categoria (clasificacion de toxicidad en ingles):

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yhile-toxic-lr-v1 | Regresion logistica + TF-IDF | no disponible | no aplica | CC-BY-SA 3.0 | Hugging Face |
| Alternativas basadas en transformers (p. ej. variantes de BERT para toxicidad) | Transformer encoder | no disponible en esta ficha | no disponible | variable | Hugging Face |
| Clasificadores lexicos o de palabras malsonantes | Basados en listas | no aplica | no aplica | variable | multiple |

No se han publicado comparaciones directas con estos modelos en la informacion disponible; los datos de la tabla de alternativas no deben interpretarse como resultados medidos.

## Limitaciones y advertencias

- Precision muy baja en la clase hate (0.22): aproximadamente 3 de cada 4 textos marcados como hate son en realidad otra cosa, normalmente offensive. El modelo esta ajustado para priorizar recall (0.63) a costa de falsos positivos.
- El discurso de odio indirecto sin palabras clave de identidad explicitas suele pasar desapercibido, por ejemplo "that entire group of people is ruining this neighborhood" sin nombrar el grupo; las caracteristicas estructurales dependen de la presencia de terminos de identidad.
- El odio basado en menosprecio (por ejemplo, ciertas formas de misoginia como "women should stay quiet") no esta bien cubierto; es un patron linguistico distinto del patron identidad+exclusion para el que se reforzo el modelo.
- El sarcasmo no se detecta de forma fiable, limitacion conocida de los clasificadores de bolsa de palabras.
- Algunas etiquetas de verdad del conjunto de entrenamiento son discutidas: la frontera entre hate y offensive en el dataset de Davidson ha sido criticada publicamente por inconsistente, y el modelo hereda esa ambiguedad.
- Se producen falsos positivos espurios por correlaciones coincidentes de palabras, tipicas de los modelos de bolsa de palabras (por ejemplo, un mensaje que usa la palabra "breed" en un contexto no relacionado).
- Solo funciona en ingles.
- No fue evaluado sobre trafico real de moderacion, solo sobre muestras retenidas de su propia distribucion de entrenamiento.
- La licencia CC-BY-SA 3.0 es share-alike: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que impone restricciones para uso comercial propietario.
- El conjunto de datos de Stormfront contiene texto de un foro real de supremacismo blanco, usado aqui con fines de investigacion para construir herramientas contra el odio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhile-com/yhile-toxic-lr-v1
- Dataset Davidson et al.: https://github.com/t-davidson/hate-speech-and-offensive-language
- Dataset Stormfront (Vicomtech): https://github.com/Vicomtech/hate-speech-dataset
- Dataset Wikipedia Talk Labels: Toxicity: https://figshare.com/articles/dataset/Wikipedia_Talk_Labels_Toxicity/4563973
- Documentacion de skops: https://skops.readthedocs.io/
