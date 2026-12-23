# zhy-1114/distilbert-emotion-hw2

## Resumen

`zhy-1114/distilbert-emotion-hw2` es un clasificador de emociones en ingles afinado sobre `distilbert-base-uncased`. Divide el texto en seis clases mutuamente excluyentes: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`. El autor lo publica como trabajo de la asignatura HW2, con una model card muy breve y sin publicacion asociada.

El modelo resuelve una tarea de clasificacion de texto corto: asignar una etiqueta emocional a una frase en ingles. Se entrena sobre el dataset `emotion` (CARER), con 16.000 ejemplos de entrenamiento y 2.000 de validacion, durante una sola epoca con learning rate 2e-5. Con 66,9 millones de parametros y un repositorio de 0,3 GB en formato safetensors, es lo bastante pequeno para ejecutarse en CPU o en cualquier GPU consumer.

Su relevancia es practica mas que de investigacion: sirve como linea base ligera para analisis de sentimiento emocional en redes sociales, moderacion de contenido o enrutamiento de conversaciones, siempre que el dominio de entrada se parezca al de Twitter en ingles. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch y ONNX) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base. Sobre esa base se anade una cabeza de clasificacion con 6 salidas, una por emocion. No hay innovaciones tecnicas propias: es un fine-tuning estandar de clasificacion de secuencias.

Los hiperparametros declarados en la model card son: learning rate 2e-5, 1 epoca, batch size 8, weight decay 0,01, optimizador AdamW y semilla 42. El dataset es `emotion` (CARER), con 16.000 ejemplos de entrenamiento y 2.000 de validacion, compuesto por textos cortos de Twitter en ingles con ruido de anotacion, abreviaturas y errores ortograficos. No se menciona RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de texto en ingles en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.
- Salida de etiqueta unica con puntuacion de confianza mediante el pipeline `text-classification` de Transformers.
- Procesamiento de frases cortas, tipicas de redes sociales, con un maximo de 512 tokens.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Moderacion de comentarios en redes sociales: clasificar respuestas de usuarios en tiempo real para detectar `anger` o `fear` y priorizar revision humana. El modelo es lo bastante pequeno para procesar miles de textos por segundo en CPU.
- Analisis de sentimiento emocional en encuestas abiertas: agregar respuestas cortas en ingles en las seis categorias para obtener distribuciones de emociones por pregunta.
- Enrutamiento de tickets de soporte: usar la emocion detectada como senal auxiliar para asignar colas de atencion prioritaria cuando el texto muestra `anger` o `sadness`.
- Filtrado de contenido en foros: marcar mensajes potencialmente hostiles antes de publicacion, combinando la clase `anger` con reglas adicionales de vocabulario.
- Investigacion academica en analisis de emociones: linea base rapida para comparar con modelos mas grandes en el dataset CARER o en conjuntos derivados.
- Etiquetado asistido de corpus: preanotar grandes volumenes de tweets en ingles para revision posterior, reduciendo el coste de anotacion manual.
- Clasificacion por lotes en pipelines de datos: integrar el modelo en un job de Spark o similar para enriquecer registros con una etiqueta emocional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validacion (2.000 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9295 |
| Weighted F1 | 0,9301 |
| Macro F1 | 0,9035 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. No hay comparativa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos mas activaciones; en fp16 alrededor de 135 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia de milisegundos por frase. En GPU, cualquier modelo desde una GTX 1050 en adelante es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` pipeline, TorchScript, ONNX Runtime, cuantizacion dinamica de PyTorch, y exportacion a GGUF mediante herramientas de la comunidad (no verificada para este checkpoint concreto).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, es esperable un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zhy-1114/distilbert-emotion-hw2` | 66,9 M | 512 | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66 M | 512 | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| `bhadresh-savani/distilbert-base-uncased-emotion` | ~66 M | 512 | Clasificacion de emociones (6 clases, en) | Apache 2.0 | Hugging Face |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 | Clasificacion de emociones (7 clases, en) | MIT | Hugging Face |

Los modelos comparables son alternativas de la misma categoria (clasificadores de emociones en ingles basados en encoders pequenos). No hay datos de benchmarks comparativos publicados en la informacion disponible para este checkpoint.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con tweets en ingles, por lo que hereda sesgos de dominio, demograficos y de estilo linguistico de esa fuente.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar etiquetas con alta confianza a entradas fuera de dominio; conviene calibrar umbrales.
- Limitaciones de contexto e idioma: solo ingles y frases cortas; textos largos se truncan a 512 tokens. No maneja otros idiomas.
- Dificultades declaradas por el autor: ironia, negacion y expresiones implicitas sin palabras emocionales explicitas.
- Ruido de anotacion: el dataset CARER contiene etiquetas ruidosas, abreviaturas y errores ortograficos, lo que limita la precision real en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo se entreno durante una sola epoca y con un split fijo; no hay evaluacion en dominios distintos de Twitter, ni pruebas de robustez frente a adversariales. El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhy-1114/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `emotion` (CARER): https://huggingface.co/datasets/emotion
- Documentacion de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
