# RandomArx/antielite-natural_mbert-cased

## Resumen

RandomArx/antielite-natural_mbert-cased es un clasificador de texto multilingue especializado en detectar discurso anti-elite (antielitismo), una de las dimensiones del populismo. Lo desarrolla el usuario independiente RandomArx y parte del modelo base google-bert/bert-base-multilingual-cased (mBERT), sobre el que se ha hecho fine-tuning para una tarea de clasificacion binaria: la etiqueta 1 indica presencia de contenido anti-elite.

El modelo se enmarca en un experimento metodologico de "presupuesto igualado" (matched-budget): todos los conjuntos de entrenamiento tienen el mismo numero total de publicaciones, fijado por el idioma con menos publicaciones, y cada idioma conserva su proporcion natural de ejemplos positivos. Esto permite comparar de forma controlada el rendimiento entre idiomas y entre entrenamientos monolingues y multilingues sin que el desequilibrio de datos entre lenguas contamine la comparacion.

El repositorio contiene multiples subcarpetas, cada una correspondiente a un modelo fine-tuneado distinto, con el patron `<conjunto_de_entrenamiento>_s<semilla>`, donde el conjunto puede ser `all` (las 25 lenguas) o un idioma concreto, y la semilla va de 42 a 46. Es un artefacto de investigacion mas que un modelo listo para produccion: no declara licencia, no publica benchmarks y tiene cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingue, mBERT) |
| Parametros totales | no disponible (mBERT base: aproximadamente 178 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mBERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; el conjunto de entrenamiento cubre 25 lenguas segun la descripcion |
| Licencia | no disponible |
| Formato de pesos | safetensors / PyTorch (formato estandar de transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base multilingue (mBERT): un transformer encoder con atencion bidireccional, preentrenado por Google sobre texto multilingue y reutilizado aqui como base para clasificacion de secuencias. Sobre esa base se anade una cabeza de clasificacion (`AutoModelForSequenceClassification`) con dos etiquetas, donde la etiqueta 1 corresponde a `antielite`.

El entrenamiento sigue el protocolo descrito en el cuaderno `08_matched_budget_natural_anti-elite.ipynb`. Cada conjunto de entrenamiento se construye con el mismo numero total de publicaciones, determinado por el idioma con menos datos disponibles, y cada lengua mantiene su proporcion natural de ejemplos positivos, simulando un muestreo aleatorio de ese tamano en cada idioma. El entrenamiento y la parada temprana usan solo las muestras igualadas, mientras que la evaluacion se hace sobre el conjunto de test completo. Se generan cinco semillas (42 a 46) por cada configuracion de entrenamiento, y cada subcarpeta incluye su propio README con la tasa de aprendizaje y los detalles del run. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de clasificacion).

## Capacidades

- Clasificacion binaria de texto para detectar discurso anti-elite (etiqueta 1 = antielite).
- Procesamiento multilingue heredado de mBERT, con entrenamiento que cubre hasta 25 lenguas en la configuracion `all`.
- Evaluacion controlada por idioma: existen modelos fine-tuneados por lengua concreta ademas del modelo multilingue agregado.
- Reproducibilidad mediante multiples semillas (42-46) por configuracion.
- Integracion directa con la libreria transformers mediante `AutoTokenizer` y `AutoModelForSequenceClassification` con el parametro `subfolder`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Investigacion sobre populismo y discurso politico: el modelo permite etiquetar grandes volumenes de publicaciones y medir la presencia de retorica anti-elite de forma sistematica en corpus multilingues, aprovechando la cobertura de 25 lenguas.
- Analisis comparado entre idiomas: al existir runs por lengua y un run agregado `all`, se puede estudiar si el fenomeno se detecta igual de bien en cada idioma y ajustar la estrategia de anotacion.
- Moderacion de comunidades en linea: como filtro de primera pasada para marcar contenido potencialmente anti-elite en foros o redes, con revision humana posterior dado el caracter sensible de la tarea.
- Monitorizacion de discurso publico: seguimiento de la evolucion de la retorica anti-elite en medios y redes a lo largo del tiempo, con la ventaja de que el modelo es ligero y desplegable en CPU.
- Baseline para experimentos de clasificacion: sirve como referencia metodologica (presupuesto igualado, semillas multiples) para comparar con otros clasificadores de populismo.
- Etiquetado asistido en proyectos de anotacion: preetiquetar corpus para acelerar el trabajo de anotadores humanos, revisando despues las predicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en FP32 para un modelo base tipo mBERT; menos de 0,5 GB en FP16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo es tan pequeno que la GPU no es imprescindible.
- Cabe holgadamente en GPU de consumo e incluso en CPU para lotes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), vLLM no aplica de forma nativa a clasificacion, TGI puede servir modelos de clasificacion, y ONNX Runtime o TorchScript para optimizar latencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-natural_mbert-cased | ~178 M (mBERT base) | no disponible (512 en base) | Clasificacion anti-elite | no disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-cased | ~178 M | 512 | Modelo base multilingue | Apache 2.0 (segun el modelo original) | Hugging Face, ampliamente usado |
| XLM-RoBERTa base | ~278 M | 512 | Modelo base multilingue | MIT (segun el modelo original) | Hugging Face, ampliamente usado |

No se dispone de otros clasificadores de anti-elite comparables en la informacion proporcionada para establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- No hay benchmarks publicados ni metricas de evaluacion en la model card, lo que impide valorar su calidad real.
- El modelo tiene cero descargas y cero likes: no ha sido validado por la comunidad.
- Es un artefacto de investigacion con multiples subcarpetas y semillas; hay que elegir explicitamente el `subfolder` adecuado.
- La tarea es sensible: el antielitismo es un constructo politico con definiciones discutidas, y el modelo puede reflejar sesgos del corpus de anotacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en idiomas con pocos datos.
- La cobertura de 25 lenguas no garantiza rendimiento homogeneo: el protocolo de presupuesto igualado implica que algunos idiomas tienen menos ejemplos de entrenamiento.
- No se documentan limitaciones de contexto especificas mas alla del maximo de mBERT (512 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/antielite-natural_mbert-cased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
