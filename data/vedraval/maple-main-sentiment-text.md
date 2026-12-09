# vedraval/maple-main-sentiment-text

## Resumen

`vedraval/maple-main-sentiment-text` es un modelo de clasificacion de sentimiento derivado de `distilbert-base-uncased`, ajustado por el usuario vedraval sobre un conjunto de 200 resenas ficticias de una panaderia llamada Maple and Main. El modelo resuelve una tarea binaria de analisis de sentimiento: dado un texto, devuelve `LABEL_1` (positivo) o `LABEL_0` (negativo). Se trata de un artefacto de demostracion o prueba de concepto, no de un modelo de proposito general.

La relevancia tecnica es limitada: el corpus de entrenamiento consta de solo 200 ejemplos (160 de entrenamiento y 40 de test), y la unica metrica reportada es la perdida de evaluacion (0,2557), sin exactitud, F1 ni matriz de confusion. No se especifican licencia, idiomas ni pipeline en los metadatos de Hugging Face. La fecha de creacion indicada es 2026-12-09, lo que sugiere que el repositorio puede ser un marcador de prueba.

Por tanto, esta ficha documenta un modelo de clasificacion de texto de muy pequeno alcance, adecuado unicamente para experimentacion local y no para despliegues en produccion ni para uso comercial sin una validacion adicional exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) |
| Parametros totales | ~66 millones (arquitectura base distilbert-base-uncased; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de distilbert-base-uncased; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la base es uncased en ingles; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se asume safetensors/PyTorch por el ecosistema Transformers; no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de tipo BERT destilado, con 6 capas y aproximadamente 66 millones de parametros, disenado originalmente para comprension del lenguaje en ingles. Sobre esa base se anade una cabeza de clasificacion binaria (dos etiquetas: `LABEL_0` negativa y `LABEL_1` positiva) y se ajusta con el dataset `reviews_v2.csv`.

El conjunto de datos contiene 200 resenas sinteticas de la panaderia Maple and Main: 100 positivas y 100 negativas, todas con texto unico, divididas en 160 para entrenamiento y 40 para test. La model card indica explicitamente que los textos de test no aparecen en el entrenamiento, lo que evita fuga de datos directa. No se documentan hiperparametros, numero de epocas, tasa de aprendizaje, composicion del dataset mas alla del recuento ni si hubo tecnicas de regularizacion o aumento de datos. Tampoco se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto corto en el dominio de resenas de panaderia.
- Inferencia sobre textos de resenas con la tokenizacion estandar de `distilbert-base-uncased`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; la base es uncased en ingles.
- No dispone de modo thinking, vision ni audio.
- No se documenta generacion de texto: es un modelo discriminativo, no generativo.

## Casos de uso

- Clasificacion de resenas de panaderia en un prototipo local: el modelo puede etiquetar resenas cortas como positivas o negativas, aunque su utilidad queda limitada al dominio sintetico de entrenamiento.
- Prueba de concepto de pipeline de analisis de sentimiento: sirve para validar la integracion de un modelo Transformers en un flujo de preprocesado, tokenizacion e inferencia antes de sustituirlo por un modelo mas robusto.
- Docencia y experimentacion: util para demostrar el ajuste fino de DistilBERT con un dataset minimo y observar el comportamiento de la perdida de evaluacion.
- Evaluacion de tecnicas de validacion: dado que el test no comparte textos con el entrenamiento, puede usarse para ilustrar la importancia de separar conjuntos en tareas de clasificacion.
- Generacion de etiquetas auxiliares en un corpus pequeno y controlado de resenas de panaderia, siempre con revision humana.
- Comparacion de estrategias de destilacion: permite contrastar el rendimiento de una base destilada frente a BERT completo en una tarea binaria muy acotada.

## Benchmarks y rendimiento

La unica metrica reportada en la model card es la perdida de evaluacion:

| Metrica | Valor |
|---|---|
| Evaluation loss | 0,25570303201675415 |

No se han publicado resultados de exactitud, F1, precision, recall ni comparaciones con otros modelos en la informacion disponible. No se deben inferir cifras de rendimiento a partir de la perdida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un modelo de ~66 millones de parametros; en FP16 aproximadamente 0,15 GB de pesos mas overhead.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables.
- Cabe en GPU consumer sin problema, incluidas GTX 1650 o inferiores con cuantizacion.
- Opciones de despliegue: `transformers` con PyTorch, `ONNX Runtime`, `TensorFlow` (si se exporta), `vLLM` no aplica de forma tipica para clasificacion, `llama.cpp` no aplica (no es un modelo generativo GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vedraval/maple-main-sentiment-text | ~66 M (base DistilBERT) | 512 tokens (estandar) | Clasificacion binaria de sentimiento | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | Clasificacion binaria de sentimiento | Apache 2.0 (segun el modelo original) | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Clasificacion de sentimiento en tres clases | no disponible en la informacion | Hugging Face |
| ProsusAI/finbert | ~110 M | 512 tokens | Clasificacion de sentimiento financiero | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo del modelo evaluado frente a estas alternativas; la comparacion se limita a parametros, contexto y licencia cuando se conocen.

## Limitaciones y advertencias

- Entrenado con solo 200 resenas sinteticas de una panaderia ficticia; la generalizacion a otros dominios es practicamente nula.
- La metrica reportada es unicamente la perdida de evaluacion; no hay exactitud ni F1, por lo que no se puede afirmar que el modelo clasifique correctamente.
- Riesgo elevado de sobreajuste y de alucinacion de etiquetas en textos fuera del dominio de entrenamiento.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- No se documentan sesgos conocidos; al ser un dataset sintetico y equilibrado (100/100), no se puede evaluar el sesgo real.
- Idiomas no documentados; la base es uncased en ingles, por lo que el rendimiento en castellano no esta garantizado.
- No apto para produccion sin una validacion exhaustiva con datos reales y una revision de la licencia.
- El repositorio no declara pipeline ni formato de pesos, lo que complica la integracion directa en herramientas automatizadas.

## Enlaces

- Hugging Face: https://huggingface.co/vedraval/maple-main-sentiment-text
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de BERT: https://arxiv.org/abs/1810.04805
