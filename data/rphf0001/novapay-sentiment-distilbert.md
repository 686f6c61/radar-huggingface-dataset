# rphf0001/novapay-sentiment-distilbert

## Resumen

`rphf0001/novapay-sentiment-distilbert` es un modelo de clasificación de texto obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased`, publicado por el usuario `rphf0001` en Hugging Face. El identificador sugiere que el modelo está orientado al análisis de sentimiento en un contexto de pagos o servicios financieros ("novapay"), aunque la model card no documenta explícitamente el dominio ni las etiquetas de salida.

Se trata de un modelo encoder-only de tipo DistilBERT, con 66.955.010 parámetros en sus pesos y un repositorio de 1,6 GB (lo que indica que se almacenan pesos en precisión completa y probablemente también el estado del optimizador). El entrenamiento se realizó con el `Trainer` de Transformers durante 2 épocas sobre un conjunto de datos no especificado, alcanzando una precisión de 0,885 y un F1 de 0,8856 en el conjunto de evaluación.

Su relevancia es limitada pero práctica: sirve como ejemplo de un clasificador ligero y desplegable con licencia Apache 2.0, compatible con `text-embeddings-inference` y endpoints, y adecuado para tareas de clasificación binaria o multiclase de baja latencia. Sin embargo, la ausencia de documentación sobre el dataset, las etiquetas y los idiomas limita seriamente su uso en producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una versión destilada de BERT que reduce el número de capas a 6 y los parámetros a aproximadamente 66 millones, manteniendo el 97 % del rendimiento de BERT base según el paper original. La arquitectura es un transformer encoder-only con atención bidireccional, adecuado para tareas de clasificación de secuencias.

El ajuste fino se realizó con los siguientes hiperparámetros: learning rate 2e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. El conjunto de datos de entrenamiento y evaluación no está documentado ("unknown dataset" en la model card). No se menciona el uso de RLHF, DPO ni técnicas de destilación adicionales durante el ajuste. Los resultados por época muestran una mejora de la pérdida de validación de 0,4744 a 0,2975 y de la precisión de 0,804 a 0,885.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a análisis de sentimiento según el nombre del modelo.
- Generación de texto: no soportada (modelo encoder-only).
- Razonamiento y matemáticas: no aplica como capacidad generativa; el modelo solo produce etiquetas de clasificación.
- Código: no soportado.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas; el modelo base (`distilbert-base-uncased`) está entrenado principalmente en inglés.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de usuarios: el modelo puede clasificar comentarios de clientes sobre un servicio de pagos en categorías positiva/negativa (o las etiquetas definidas en el dataset de entrenamiento), gracias a su tamaño reducido y baja latencia.
- Monitorización de feedback en soporte al cliente: integrado en un pipeline que procese tickets o mensajes y asigne una etiqueta de sentimiento para priorizar casos críticos.
- Clasificación de encuestas NPS: procesar respuestas abiertas de encuestas y agregar el sentimiento por segmento de cliente.
- Filtrado de contenido en tiempo real: al ser un modelo de ~67 M de parámetros, puede ejecutarse en CPU y servir como primer filtro para detectar mensajes negativos o abusivos antes de pasar a un modelo mayor.
- Enrutamiento de conversaciones: usar la etiqueta de sentimiento para dirigir conversaciones a agentes humanos o a flujos automatizados según la polaridad detectada.
- Análisis de redes sociales o foros: clasificar menciones de una marca o producto financiero para detectar crisis reputacionales incipientes.
- Prototipado rápido en entornos con recursos limitados: su tamaño permite desplegarlo en contenedores pequeños o en dispositivos edge para validar una idea antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2975 |
| Accuracy | 0,885 |
| F1 | 0,8856 |

El `model-index` del autor está vacío (`results: []`), por lo que no hay comparaciones con otros modelos ni desglose por clase. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (67 M de parámetros × 4 bytes), ~0,15 GB en fp16 y menos de 0,1 GB en cuantización int8. El repositorio ocupa 1,6 GB porque incluye pesos en precisión completa y posiblemente estados de entrenamiento.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere GPU dedicada. Funciona en CPU con latencia de milisegundos por secuencia corta.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3060, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (etiqueta declarada), endpoints compatibles, y exportación a ONNX o cuantización con `optimum` si se necesita mayor velocidad.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 67 M de parámetros se espera latencia inferior a 50 ms por secuencia en CPU moderna y throughput de cientos de secuencias por segundo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rphf0001/novapay-sentiment-distilbert | 66,9 M | no disponible (base: 512) | Accuracy 0,885 / F1 0,8856 (eval. propia) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | ~0,91 accuracy en SST-2 | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuned para sentimiento) | 125 M | 512 | variable según dataset | MIT / Apache 2.0 según checkpoint | Hugging Face |

La comparativa es aproximada: el modelo evaluado no publica resultados en benchmarks estándar, por lo que la comparación directa con alternativas populares de análisis de sentimiento no es rigurosa. Frente a `distilbert-base-uncased-finetuned-sst-2-english`, el modelo de `rphf0001` tiene el mismo tamaño y arquitectura, pero su dataset de evaluación es desconocido, lo que impide verificar si su rendimiento es competitivo.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", por lo que no se puede evaluar la representatividad, el sesgo ni la calidad de las etiquetas.
- Etiquetas no documentadas: no se especifica el número ni el significado de las clases de salida, lo que impide usar el modelo sin inspeccionar su configuración.
- Idiomas no documentados: el modelo base es `distilbert-base-uncased` (inglés); el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios fuera del dataset de entrenamiento.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los sesgos de DistilBERT y del dataset desconocido.
- Licencia Apache 2.0: permite uso comercial con atribución, pero la falta de documentación sobre el dataset puede plantear dudas sobre la procedencia de los datos de entrenamiento.
- Caveat para producción: el modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa. Se recomienda evaluarlo en un conjunto propio antes de desplegarlo.
- Longitud de contexto: aunque DistilBERT soporta hasta 512 tokens, la model card no lo confirma; secuencias más largas requerirán truncado.
- Versiones de framework: entrenado con Transformers 5.24.1 y PyTorch 2.14.1+cu130, versiones que pueden no estar disponibles o ser incompatibles con entornos más antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rphf0001/novapay-sentiment-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
