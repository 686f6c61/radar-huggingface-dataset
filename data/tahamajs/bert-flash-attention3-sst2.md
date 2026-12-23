# tahamajs/bert-flash-attention3-sst2

## Resumen

`tahamajs/bert-flash-attention3-sst2` es un checkpoint de clasificación de sentimiento binaria (SST-2) construido sobre `bert-base-uncased` (110 M de parámetros, 12 capas) en el que los bloques de atención softmax cuadrática se han sustituido por el mecanismo `flash_attention3` de la librería NeuralOps. Lo publica Taha Majlesi (Hoosha AI) dentro de un "attention zoo" que compara mecanismos de atención subcuadráticos sobre BERT.

El modelo se ha destilado con el protocolo *Cached Representation Distillation* de NeuralOps, que alinea representaciones del profesor `bert-base-uncased` en caché offline y después optimiza la KL de logits junto con la entropía cruzada de la tarea, todo ejecutado en una única RTX 3090 de 24 GB en 225 pasos (48,4 s). El resultado declarado es un 91,86 % de accuracy en la partición de validación de SST-2, frente al 91,63 % del profesor.

Su relevancia es metodológica más que de producto: demuestra que es posible sustituir la atención cuadrática de BERT por una variante de coste O(N) u O(N log N) y recuperar (o superar ligeramente) el rendimiento del baseline en una tarea GLUE, publicando solo los pesos de atención y la cabeza clasificadora (~55 MB en FP16) en lugar del checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas) con atención `flash_attention3` subcuadrática en lugar de MHA softmax |
| Parametros totales | ~110 M (base `bert-base-uncased` congelada) + adaptadores de atención y cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB); requiere `trust_remote_code=True` |
| Tarea / pipeline | `text-classification` (clasificación binaria de sentimiento, 2 clases) |
| Librería | `neuralops` (con shim para `transformers`) |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE / SST-2 (validación, 872 muestras) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas los bloques de multi-head attention estándar por la implementación `flash_attention3` de NeuralOps, con complejidad efectiva declarada de O(N) u O(N log N) frente a O(N²). Los pesos base de BERT permanecen congelados; el repositorio solo almacena los parámetros de atención destilados y la cabeza de clasificación en FP16, y el código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo completo inicializando la base desde el Hub y aplicando encima los pesos destilados.

El entrenamiento sigue el *NeuralOps Cached Representation Distillation Protocol* en dos etapas: primero una alineación en subespacio de estados ocultos con las representaciones del profesor precalculadas offline (sin asignar VRAM al profesor), y después una fase de destilación de logits con KL más entropía cruzada de la tarea. Telemetría declarada: 225 pasos de optimización, 48,4 s de entrenamiento, 38.049,7 tokens/s efectivos y 13.512 MB de VRAM pico en una RTX 3090 24 GB. Los tags del repositorio incluyen `knowledge-distillation` y `glue-benchmark`, y no se menciona RLHF ni DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto corto tipo reseña.
- Inferencia estándar vía `AutoModelForSequenceClassification` con `trust_remote_code=True`, y también mediante la API `neuralops.hub.load_surgeried_model`.
- Carga modular: descarga solo los pesos de atención y la cabeza, inicializando la base BERT desde el Hub.
- Atención con coste subcuadrático, pensada para secuencias largas dentro del límite de 512 tokens de BERT-Base.
- No es un modelo generativo: no hay generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento.
- No hay capacidades de agentes ni de razonamiento multi-paso.
- Soporte multilingüe: no (solo inglés, heredado de `bert-base-uncased`).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: clasificación directa de frases cortas en positivo/negativo con la cabeza de dos clases; adecuado porque SST-2 es exactamente ese dominio y el modelo alcanza 91,86 % de accuracy en validación.
- Moderación de comentarios y detección de tono negativo: filtrado previo de colas de soporte o foros usando la etiqueta negativa como señal de escalado a revisión humana.
- Enrutado de tickets de atención al cliente: clasificar el sentimiento del primer mensaje para priorizar quejas antes de asignar a un agente.
- Señal auxiliar en pipelines de monitorización de marca: puntuar menciones en inglés y agregar el porcentaje de sentimiento negativo por ventana temporal.
- Evaluación comparativa de mecanismos de atención: usar el checkpoint como referencia reproducible para medir si una atención subcuadrática degrada la calidad frente a MHA softmax en una tarea GLUE concreta.
- Investigación en destilación con profesor en caché: el protocolo y el código sirven de plantilla para destilar otros encoders sin cargar el profesor en GPU.
- Componente de features en un clasificador de mayor nivel: extraer logits o representaciones de la capa final como entrada de un modelo de stacking para tareas de sentimiento más finas.

## Benchmarks y rendimiento

Evaluación declarada en la partición de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`flash_attention3`) | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,63 % | 91,86 % | +0,23 % |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,2736 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. No hay comparación con otros mecanismos de atención del zoo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB en FP16 para el modelo completo (110 M de parámetros + cabeza); ~0,3 GB si se cuantiza a int8. El repositorio descarga ~55 MB de pesos de atención.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó y evaluó en una NVIDIA GeForce RTX 3090 24 GB.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 2060, RTX 3060, RTX 4090, así como en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub`, y exportación a ONNX o TorchScript para servir en CPU. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama (no son aplicables a un encoder de clasificación).
- Latencia y throughput: no se publican cifras de inferencia; solo la telemetría de entrenamiento (38.049,7 tokens/s, 13.512 MB de VRAM pico en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-flash-attention3-sst2` | ~110 M | No disponible (base BERT: 512) | 91,86 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor, sin fine-tuning SST-2) | 110 M | 512 | 91,63 % (según la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparación con los dos checkpoints fine-tuned de SST-2 es cualitativa: no se dispone de sus métricas en la información proporcionada, por lo que no se pueden contrastar cifras. La ventaja declarada de este modelo es el coste subcuadrático de atención y el tamaño reducido del repositorio (55 MB de pesos efectivos).

## Limitaciones y advertencias

- Solo inglés: cualquier texto en otro idioma queda fuera del dominio de entrenamiento.
- Dominio estrecho: es un clasificador binario de sentimiento entrenado en SST-2 (reseñas de cine); el rendimiento fuera de ese registro (redes sociales, jerga, sarcasmo, dominios técnicos) no está medido.
- Riesgo de alucinación no aplica como tal, pero sí de clasificaciones erróneas y sobreconfianza: la entropía cruzada de validación empeora respecto al profesor (0,2736 frente a 0,2428), lo que sugiere logits menos calibrados pese a la mejora en accuracy.
- Requiere `trust_remote_code=True`: el repositorio incluye código remoto (`modeling_neuralops_bert.py`) que se ejecuta en la carga; hay que auditar ese código antes de usarlo en producción.
- Dependencia de la librería `neuralops` y de descargar la base `bert-base-uncased` en tiempo de carga: el repositorio no es autocontenido.
- La atención `flash_attention3` está implementada en código personalizado, no en el kernel oficial de FlashAttention-3; el rendimiento real del mecanismo subcuadrático en GPU no está verificado con benchmarks independientes.
- Licencia MIT en el repositorio, pero el modelo base `bert-base-uncased` es Apache 2.0: conviene revisar ambas condiciones para uso comercial.
- Métricas muy justas: la mejora de +0,23 % sobre el profesor en 872 muestras está dentro del ruido estadístico razonable; no debe interpretarse como superioridad robusta.
- Sin datos de longitud de contexto efectiva tras el cambio de atención: no se confirma que el modelo aproveche secuencias más allá de los 512 tokens de BERT-Base.
- Repositorio con 41 descargas y 0 likes: no hay validación comunitaria ni reportes independientes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-flash-attention3-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Referencia cruzada en la model card: https://huggingface.co/Hooshaai/bert-flash-attention3-sst2
