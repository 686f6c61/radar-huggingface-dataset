# tahamajs/bert-regla-attention-sst2

## Resumen

`tahamajs/bert-regla-attention-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `regla_attention` de la librería NeuralOps. El objetivo declarado es demostrar una atención subcuadrática (complejidad operativa O(N) u O(N log N) frente a O(N²) de la MHA estándar) manteniendo el resto de la arquitectura BERT intacta. Lo publica el autor individual Taha Majlesi (Mohammad Taha Majlesi) bajo la organización Hoosha AI.

El modelo no es un modelo de propósito general: es un clasificador binario de sentimiento ajustado sobre la tarea SST-2 del benchmark GLUE, con 110M de parámetros heredados de BERT-Base y pesos serializados de forma modular (solo los pesos de atención y la cabeza de clasificación, en FP16, unos 55 MB). Su relevancia es experimental: sirve como referencia reproducible de que una atención subcuadrática puede entrenarse y evaluarse en una sola GPU de consumo (RTX 3090 de 24 GB) mediante destilación con caché de representaciones del profesor.

El resultado empírico es modesto: 66,51 % de accuracy en la partición de validación de SST-2 (872 muestras) frente al 91,63 % del profesor `bert-base-uncased`, es decir, una brecha de 25,12 puntos. La destilación se ejecutó en 1 paso de optimización con 77,1 s de entrenamiento, y el delta de accuracy tras la destilación es +0,00 %. Se trata, por tanto, de una prueba de concepto de la infraestructura NeuralOps más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención subcuadrática `regla_attention` en las 12 capas |
| Parametros totales | 110M (base BERT-Base); pesos entrenados serializados: ~55 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, típicamente 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | FP16 para los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), carga modular con `trust_remote_code=True` |
| Tarea | Clasificación de texto binaria (secuencia) |
| Librería | `neuralops` (con shim compatible con `transformers`) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset | GLUE SST-2 |
| Descargas / likes | 34 descargas, 0 likes (a 25-12-2026) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M de parámetros, embedding de 768 dimensiones) y reemplaza en cada capa el bloque de self-attention softmax O(N²) por `regla_attention`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadrático declarado de O(N) u O(N log N). El resto de la pila (embeddings, feed-forward, normalizaciones) se mantiene congelado y se inicializa dinámicamente desde el checkpoint original de BERT; el repositorio solo almacena los pesos de atención entrenados y la cabeza de clasificación.

El entrenamiento se realizó con el protocolo *Cached Representation Distillation* de NeuralOps: las representaciones del profesor se cachean offline para no reservar VRAM del profesor durante el ajuste, y la alineación se plantea en dos etapas (alineamiento de subespacio oculto y luego KL de logits más entropía cruzada de tarea). Según la telemetría del autor, se ejecutó en una RTX 3090 de 24 GB con un pico de 7227 MB de VRAM, 1 paso de optimización, 77,1 s de duración y un throughput efectivo de 106,2 tokens/s. No se documenta el volumen de tokens de entrenamiento, la composición del dataset más allá de SST-2, ni el uso de RLHF o DPO (no aplicables a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos cortos, orientada a la tarea SST-2 de GLUE.
- Inferencia estándar vía `AutoModelForSequenceClassification` con `trust_remote_code=True`, y carga modular mediante `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`.
- Atención subcuadrática: el interés técnico es la reducción de complejidad frente a la MHA cuadrática, no una capacidad funcional adicional.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo de clasificación, no un modelo generativo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo devuelve una etiqueta binaria por secuencia; es adecuado solo para prototipado o experimentación académica, dado el 66,51 % de accuracy.
- Reproducción de experimentos de atención subcuadrática: sirve como checkpoint de referencia para comparar `regla_attention` frente a MHA softmax en una tarea controlada (SST-2) con el mismo backbone.
- Banco de pruebas de destilación: permite validar el protocolo de destilación con caché offline de representaciones y medir el coste (VRAM, tiempo, pasos) en una GPU de consumo.
- Investigación sobre eficiencia de memoria en inferencia: útil para perfilar el ahorro de VRAM y el footprint de pesos (55 MB de atención frente a 450 MB de BERT completo en FP32).
- Integración en pipelines de la librería NeuralOps: sirve para verificar la API de carga modular (`load_surgeried_model`) y el shim de compatibilidad con `transformers`.
- Filtrado preliminar de opiniones en conjuntos de datos de investigación: como clasificador de bajo coste en un entorno controlado, siempre midiendo la precisión real antes de usarlo.
- Docencia y demostración de mecanismos de atención: ejemplo didáctico de sustitución de un bloque de atención en un transformer preentrenado.

## Benchmarks y rendimiento

Evaluación en la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`regla_attention`) | Estudiante post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 66,51 % | 66,51 % | +0,00 % |
| Cross-entropy de validación | 0,2428 | No calibrada | 0,5639 | Convergido |

Telemetría de entrenamiento (RTX 3090, 24 GB): 77,1 s de duración, 1 paso de optimización, throughput efectivo de 106,2 tokens/s, pico de VRAM de 7227 MB.

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de GLUE distintas de SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el repositorio ocupa 0,2 GB y los pesos entrenados pesan unos 55 MB en FP16. Con la base BERT-Base (110M) en FP32, la huella completa ronda los 450 MB, por lo que cabe holgadamente en menos de 2 GB de VRAM en inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; para entrenamiento o destilación se documentó una RTX 3090 de 24 GB con 7227 MB de pico. No se especifican requisitos para A100, H100 ni otros aceleradores.
- Cabe en GPU de consumo: sí; ejemplos razonables son GTX 1660, RTX 3060, RTX 4060, RTX 4090, entre otras, para inferencia con lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API modular de NeuralOps (`neuralops.hub`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de checkpoint de clasificación modular).
- Latencia y throughput: se documenta un throughput de entrenamiento de 106,2 tokens/s y 77,1 s de entrenamiento total; no se proporcionan latencias de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-regla-attention-sst2` | 110M (55 MB de pesos de atención) | No disponible (base BERT-Base) | 66,51 % | MIT | Hugging Face (34 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens (BertConfig estándar) | 91,63 % (según la model card) | Apache-2.0 | Hugging Face |
| Alternativas ajustadas a SST-2 con BERT-Base | 110M | 512 tokens (BertConfig estándar) | No disponible en la información | Variable | Hugging Face |

No se dispone de datos de otros modelos con atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy por debajo del profesor: 66,51 % frente a 91,63 % en SST-2, con una caída de 25,12 puntos de accuracy; el delta de destilación es +0,00 %, lo que indica que el paso de destilación no mejoró la precisión.
- Entrenamiento mínimo: 1 único paso de optimización en 77,1 s; los resultados son de prueba de concepto, no de modelo convergido.
- Alto riesgo de alucinación/clasificación errónea en entradas fuera de dominio: es un clasificador binario entrenado únicamente en SST-2 (frases cortas de reseñas), y no discrimina con fiabilidad fuera de ese registro.
- Solo inglés; no se han evaluado otros idiomas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene revisar `modeling_neuralops_bert.py` antes de usarlo en producción.
- Dependencia de la librería `neuralops`: la carga modular reconstruye los pesos congelados de BERT-Base en tiempo de ejecución, por lo que degrada si la librería o el checkpoint base cambian.
- Licencia MIT, permisiva para uso comercial, sin restricciones adicionales documentadas, aunque la procedencia experimental y el bajo rendimiento desaconsejan su uso en producción.
- No hay resultados de benchmarks fuera de SST-2 (GLUE completo, MMLU, HumanEval, GSM8K).
- El cross-entropy de validación (0,5639) es más del doble que el del profesor (0,2428), lo que confirma una calibración de probabilidades pobre.
- Proyecto de autor individual con 34 descargas y 0 likes; no hay evidencia de mantenimiento continuado ni de comunidad de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-regla-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Librería NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Citación alternativa referenciada en la model card: https://huggingface.co/Hooshaai/bert-regla-attention-sst2
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
