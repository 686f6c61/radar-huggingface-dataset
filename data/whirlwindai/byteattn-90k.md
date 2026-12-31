# WhirlwindAI/ByteAttn-90K

## Resumen

ByteAttn-90K es un modelo de lenguaje causal a nivel de byte desarrollado por WhirlwindAI, con 86.848 parámetros entrenables (~87K). Se trata de un modelo experimental de escala extremadamente reducida que opera directamente sobre bytes UTF-8 en lugar de tokens generados por un tokenizador, con una arquitectura de atención personalizada de 2 capas y una ventana de contexto de 256 bytes.

Su propósito es servir como línea base de investigación para estudiar representaciones lingüísticas compactas y la eficiencia del modelado de lenguaje basado en atención. No es un asistente conversacional ni un modelo de propósito general: es un modelo base (base LM) entrenado sobre un corpus en inglés que combina FineWeb-Edu, Wikipedia en inglés, TinyStories y Cosmopedia.

Es relevante ahora por su carácter de referencia extrema en el estudio de modelos sub-100K parámetros y porque todos sus resultados de evaluación, incluidos los benchmarks externos, están documentados de forma transparente, incluyendo la advertencia de que sus puntuaciones en benchmarks externos se sitúan cerca del azar. El repositorio ocupa 0.0 GB y el modelo se distribuye en formato safetensors junto con un archivo `modeling.py` de arquitectura personalizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal personalizado basado en atención (custom attention-based) |
| Parámetros totales | 86.848 (~87K) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantización | no disponible (entrenado en FP16; pesos en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors) + modeling.py |

Detalles adicionales de arquitectura: 2 capas, 1 cabeza de atención, dimensión oculta de 64, feed-forward GLU de dimensión 96, embeddings atados (tied), tokenización sobre bytes UTF-8 en crudo, precisión de entrenamiento FP16, optimizador AdamW, entrenado en NVIDIA Tesla T4 con PyTorch.

## Arquitectura y entrenamiento

ByteAttn-90K emplea una arquitectura de atención causal personalizada de 2 capas con 1 cabeza de atención, dimensión oculta de 64 y un bloque feed-forward con activación GLU de dimensión 96. Los embeddings están atados y la entrada consiste en bytes UTF-8 en crudo, sin tokenizador intermedio. La ventana de contexto es de 256 bytes. El modelo se implementa en PyTorch con una clase `ByteAttnLM` definida en `modeling.py`, y no es cargable directamente mediante `AutoModelForCausalLM`.

El entrenamiento se realizó sobre 1.000 millones de bytes del corpus, con 2 equivalentes de época, 122.071 pasos, tamaño de batch 64, AdamW con learning rate máximo de 2e-3, precisión FP16 y una NVIDIA Tesla T4. La composición del corpus fue: FineWeb-Edu 50 %, Wikipedia en inglés 25 %, TinyStories 15 % y Cosmopedia 10 %. El corpus se construyó mediante ingestión secuencial en streaming y las ventanas de entrenamiento se muestrearon del corpus de bytes resultante. Los datos de validación y test se obtuvieron de secciones contiguas separadas del split de entrenamiento de cada fuente, no de las particiones oficiales de test. Los resultados publicados provienen de una única semilla de entrenamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte en inglés, mediante continuación de secuencias de bytes UTF-8.
- Modelado de lenguaje causal sobre secuencias de hasta 256 bytes de contexto.
- Captura de información secuencial a nivel de byte: el loss en held-out (1,5864 nats/byte) mejora al baseline de bigramas (2,5429), lo que indica que las representaciones aprendidas capturan estructura secuencial más allá de la coocurrencia inmediata.
- Capacidad de evaluación bajo `lm-evaluation-harness` mediante un wrapper personalizado de modelo a nivel de byte.
- No es un asistente conversacional ni un modelo instructivo; no hay soporte documentado de tool calling, function calling, modo de razonamiento (thinking) ni agentes.
- Capacidades multilingües: no disponibles; el modelo está entrenado únicamente en inglés.
- Sin capacidades de visión, audio u otras modalidades.

## Casos de uso

- Línea base de investigación en modelado de lenguaje sub-100K: sirve para comparar arquitecturas de atención extremadamente pequeñas frente a baselines como bigramas, midiendo loss en nats/byte sobre datos held-out.
- Estudio de tokenización a nivel de byte: al operar sobre bytes UTF-8 en crudo sin tokenizador, permite investigar el comportamiento de modelos de lenguaje sin vocabulario discreto y comparar con modelos basados en tokenizador.
- Docencia y divulgación de arquitecturas transformer: con solo 2 capas, 1 cabeza y 64 dimensiones ocultas, el modelo permite inspeccionar pesos y activaciones completos en un notebook o en una GPU consumer, ilustrando el funcionamiento de atención causal, GLU y embeddings atados.
- Pruebas de infraestructura de evaluación: el wrapper de byte-level para `lm-evaluation-harness` documentado en la model card sirve para validar pipelines de evaluación personalizados sobre modelos no estándar.
- Experimentos de eficiencia en hardware muy limitado: al requerir una Tesla T4 durante el entrenamiento y ser ínfimo en parámetros, es un candidato para pruebas de inferencia en CPU o GPU de gama baja.
- Referencia de reproducibilidad y transparencia metodológica: la model card documenta composición de datos, hiperparámetros, separación de datos y advertencias sobre comparabilidad, lo que lo convierte en un ejemplo de reporte riguroso para modelos pequeños.

## Benchmarks y rendimiento

Resultados de modelado de lenguaje (evaluación en secuencias de bytes held-out; métrica principal: negative log-likelihood en nats por byte, menor es mejor):

| Métrica | Resultado |
|---|---:|
| Test loss | 1,5864 |
| Test bits per byte | 2,2888 |
| Baseline de bigramas | 2,5429 |

Evaluación por fuente (test loss en nats/byte):

| Dataset | Test loss (nats/byte) |
|---|---:|
| TinyStories | 1,328 |
| Cosmopedia | 1,497 |
| FineWeb-Edu | 1,616 |
| English Wikipedia | 1,718 |
| Combinado | 1,586 |

Resultados zero-shot en benchmarks externos (evaluados con `lm-evaluation-harness` y un wrapper personalizado de modelo a nivel de byte):

| Benchmark | Accuracy | Baseline aleatorio |
|---|---:|---:|
| HellaSwag | 25,63 % | 25 % |
| ARC-Easy | 26,85 % | 25 % |
| ARC-Challenge | 24,66 % | 25 % |
| PIQA | 50,38 % | 50 % |
| WinoGrande | 49,57 % | 50 % |
| BoolQ | 37,83 % | 50 % |
| OpenBookQA | 26,00 % | 25 % |
| CommonsenseQA | 19,60 % | 20 % |
| BLiMP | 51,50 % | 50 % |

Notas del autor: las evaluaciones de opción múltiple usan una implementación de scoring a nivel de byte; el contexto es de 256 bytes; los resultados no son directamente comparables con modelos basados en tokenizador sin ajustar por contexto, scoring y configuración; puntuaciones cercanas al azar indican rendimiento limitado demostrado en estas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en FP16 (86.848 parámetros, ~170 KB de pesos) más el overhead de runtime; el repositorio ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU, incluida una NVIDIA Tesla T4 (hardware usado en entrenamiento); no requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, y también en CPU.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La carga es mediante PyTorch y `safetensors.torch.load_file` con la clase `ByteAttnLM` de `modeling.py`, usando `strict=False` en `load_state_dict`. El modelo no es cargable con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. La model card únicamente compara frente a un baseline de bigramas (test loss 2,5429 nats/byte frente a 1,5864 del modelo) y frente a baselines aleatorios en los benchmarks externos. No se documentan comparaciones con otros modelos de parámetros similares.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ByteAttn-90K | 86.848 | 256 bytes | other | Hugging Face (WhirlwindAI/ByteAttn-90K) |
| Baseline de bigramas (referencia del autor) | no disponible | no disponible | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El presupuesto de parámetros (86.848) limita sustancialmente la capacidad de representar patrones lingüísticos complejos.
- No demuestra conocimiento factual fiable ni razonamiento de propósito general.
- La ventana de contexto de 256 bytes restringe severamente la cantidad de texto precedente disponible en inferencia.
- Los resultados en benchmarks externos están generalmente cerca del azar (BoolQ 37,83 % frente a un baseline de 50 %; CommonsenseQA 19,60 % frente a 20 %).
- La evaluación se basa en una única semilla de entrenamiento y no debe tratarse como una comparación estadística entre arquitecturas.
- Los resultados de validación y test provienen de secciones contiguas de los splits de entrenamiento de cada fuente, no de las particiones oficiales de test.
- Los resultados no son directamente comparables con modelos basados en tokenizador sin ajustar por contexto, scoring y configuración de evaluación.
- Licencia "other": no se detallan los términos concretos de uso comercial en la información disponible; es necesario consultar los términos de la licencia en el repositorio antes de cualquier uso en producción.
- Es un modelo base, no un asistente conversacional; no tiene alineación documentada (sin RLHF ni DPO).
- Solo soporta inglés y opera sobre bytes en crudo, lo que complica su integración en pipelines estándar que esperan token IDs.
- Es un modelo experimental de investigación; no está pensado para generación de texto de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/WhirlwindAI/ByteAttn-90K
- Archivo de arquitectura: https://huggingface.co/WhirlwindAI/ByteAttn-90K/resolve/main/modeling.py
- Pesos: https://huggingface.co/WhirlwindAI/ByteAttn-90K/resolve/main/model.safetensors
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
