# onurcangnydn/studentvoice-berturk-final

## Resumen

StudentVoice AI es un modelo de clasificación de sentimiento en turco obtenido mediante ajuste fino de `dbmdz/bert-base-turkish-cased` sobre un conjunto de 300 comentarios sinteticos de estudiantes universitarios. Lo desarrolla el usuario onurcangnydn como proyecto academico (repositorio CIF425) y clasifica cada texto en tres clases: negativo (0), neutro (1) y positivo (2).

Arquitectura BERT base en su variante turca con cased, con 110,6 millones de parametros y cabecera de clasificacion de secuencias. El entrenamiento se realizo durante 4 epocas en Google Colab con una GPU NVIDIA T4, sobre 240 muestras de entrenamiento, 30 de validacion y 30 de test, todas generadas sinteticamente.

Su relevancia es limitada: el propio autor advierte que los datos no proceden de envios reales de estudiantes y que las metricas internas (96,67 % de accuracy en test sintetico) no garantizan rendimiento en produccion. En una evaluacion externa con 20 resenas etiquetadas manualmente el accuracy cae al 50 % y el F1 macro al 38,83 %. Es util como demostracion educativa de ajuste fino de BERTurk, no como componente de un sistema real de analisis de opinion estudiantil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERTurk cased) con cabecera de clasificacion de secuencias |
| Parametros totales | 110.619.651 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERTurk admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | Turco (etiqueta `language: tr` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Tamano del repositorio | 0,4 GB |
| Etiquetas de salida | 0 = negativo, 1 = neutro, 2 = positivo |

## Arquitectura y entrenamiento

El modelo parte de `dbmdz/bert-base-turkish-cased`, un encoder BERT de 12 capas y 110,6 millones de parametros preentrenado en turco con distincion de mayusculas y minusculas. Sobre esa base se anadio una cabecera de clasificacion de secuencias para tres clases y se ajusto de forma supervisada durante 4 epocas en una NVIDIA T4 via Google Colab.

El conjunto de entrenamiento consta de 300 comentarios sinteticos de feedback educativo en turco, balanceados con 100 ejemplos por clase (negativo, neutro y positivo), divididos en 240 para entrenamiento, 30 para validacion y 30 para test. No se documenta el uso de tecnicas de refuerzo (RLHF, DPO), aumento de datos ni validacion cruzada. Tampoco se especifican hiperparametros como tasa de aprendizaje, tamano de lote o longitud maxima de secuencia. El propio autor indica que ChatGPT se empleo como asistencia para programacion, depuracion y documentacion.

## Capacidades

- Clasificacion de sentimiento en turco en tres categorias: negativo, neutro y positivo.
- Procesamiento de texto corto y medio en turco con distincion de mayusculas y minusculas heredada del modelo base cased.
- Inferencia mediante el pipeline `text-classification` de Hugging Face Transformers.
- No soporta generacion de texto, razonamiento conversacional, codigo ni matematicas: es un clasificador, no un modelo generativo.
- No dispone de soporte documentado de tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidades multimodales (vision, audio) no disponibles.
- Capacidad multilingue no documentada; la model card declara unicamente turco.

## Casos de uso

- Demostracion educativa de ajuste fino: sirve para ilustrar en un curso o tutorial el flujo completo de fine-tuning de BERTurk sobre una tarea de clasificacion de tres clases, con division train/val/test y evaluacion con accuracy y F1 macro.
- Prototipo de panel de opinion estudiantil: en un entorno de pruebas se podria conectar a un formulario interno para etiquetar comentarios abiertos y visualizar la distribucion de sentimiento por asignatura o semestre, siempre con revision humana.
- Investigacion sobre clasificacion de sentimiento en turco: como linea base para comparar con modelos ajustados sobre datos reales o con modelos multilingues tipo XLM-R.
- Filtrado preliminar de comentarios en un cuaderno de investigacion: uso para separar rapidamente textos con polaridad clara antes de un etiquetado manual mas costoso, aceptando la tasa de error observada en datos reales.
- Integracion en una aplicacion Streamlit de demostracion: el autor publica una app Streamlit junto al codigo de entrenamiento, de modo que el modelo puede desplegarse como demo interactiva para mostrar la prediccion sobre texto introducido por el usuario.
- Analisis de encuestas internas en fase piloto: para agrupar respuestas abiertas de un cuestionario de evaluacion docente en un entorno controlado y con umbral de confianza, dado que el modelo es pequeno (0,4 GB) y puede ejecutarse en CPU.
- Generacion de conjuntos etiquetados de arranque: usar sus predicciones como semilla para construir un corpus turco etiquetado manualmente que luego permita reentrenar un modelo mas fiable.

## Benchmarks y rendimiento

| Evaluacion | Muestras | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Test sintetico interno | 30 | 96,67 % | 96,66 % |
| Reto sintetico adicional | 15 | 100 % | 100 % |
| Resenas editadas y etiquetadas manualmente | 20 | 50 % | 38,83 % |

La evaluacion de 20 resenas empleo comentarios acortados atribuidos a Ekşi Sözlük y a estudiantes, sin verificacion independiente de la fuente ni de la autenticidad. Las seis resenas neutras o mixtas de esa evaluacion se etiquetaron manualmente. El autor senala explicitamente que estos resultados no establecen un rendimiento fiable en el mundo real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110,6 millones de parametros en fp32 el modelo ocupa aproximadamente 0,44 GB de pesos, por lo que en fp16 o int8 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 de Google Colab; para inferencia es suficiente una GPU consumer basica o incluso CPU.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: Hugging Face Transformers con el pipeline `text-classification`; tambien es desplegable con TGI o mediante exportacion a ONNX. No se documentan versiones GGUF ni soporte en llama.cpp u Ollama al tratarse de un encoder BERT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onurcangnydn/studentvoice-berturk-final | 110,6 M | No disponible (base BERTurk: 512 tokens) | 96,67 % accuracy en test sintetico; 50 % accuracy en resenas reales etiquetadas manualmente | Apache 2.0 | Hugging Face (41 descargas, 0 likes) |
| dbmdz/bert-base-turkish-cased | 110,6 M | 512 tokens | Modelo base preentrenado; sin cabecera de clasificacion | Apache 2.0 | Hugging Face, ampliamente usado |
| savasy/bert-base-turkish-sentiment-cased | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| xlm-roberta-base (ajustado a sentimiento) | 278 M | 512 tokens | No disponible en la informacion | MIT (modelo base) | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria; no se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para los modelos alternativos.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (300 muestras) y completamente sintetico, con poca diversidad de patrones de frase.
- Rendimiento debil en comentarios neutros y de sentimiento mixto, segun el propio autor.
- Generalizacion limitada a feedback autentico: el accuracy cae del 96,67 % en test sintetico al 50 % en 20 resenas reales etiquetadas manualmente.
- No existe un benchmark externo verificado a gran escala.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza aparente sobre textos fuera de distribucion.
- La evaluacion externa de 20 resenas procede de fuentes no verificadas (Ekşi Sözlük y estudiantes) y seis etiquetas neutras o mixtas se asignaron manualmente.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja explicitamente tomar decisiones consecuentes sobre estudiantes o profesorado sin supervision humana y validacion adicional.
- Idioma restringido al turco; no hay evidencia de funcionamiento en otros idiomas.
- Modelo de 0 likes y 41 descargas: no cuenta con validacion de la comunidad ni mantenimiento documentado.
- El desarrollo conto con asistencia de ChatGPT para codigo, depuracion y documentacion, lo que conviene tener en cuenta al auditar el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onurcangnydn/studentvoice-berturk-final
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio con aplicacion Streamlit y codigo de entrenamiento: https://github.com/Onurcangnydn1/CIF425-210129054
