# tupleleapai/leapone

## Resumen

`leapone` es un modelo de lenguaje compacto de ~288 millones de parámetros desarrollado por TupleLeap, destilado por conocimiento (knowledge distillation basada en logits) a partir del teacher `Qwen/Qwen2.5-3B`. Mantiene la arquitectura Qwen2 (decoder Transformer) pero con profundidad y anchura muy reducidas: 12 capas, hidden size 1024 y 16 cabezas de atención con 4 KV heads (GQA). El objetivo es una inferencia rápida y de baja latencia, lo que el autor denomina "System 1".

El modelo se entrenó desde inicialización aleatoria sobre `Skylion007/openwebtext` con una longitud de secuencia de 1024 tokens y una función de pérdida combinada (0,5 KD + 0,5 CE) a temperatura 4,0. No está ajustado por instrucciones (no instruction-tuned), por lo que su uso natural es la modelización de lenguaje y la generación de texto en inglés.

Su relevancia práctica radica en su reducido tamaño de repo (2,3 GB en safetensors bf16) y en la posibilidad de ejecutarse en hardware muy modesto, incluidas GPUs de consumo, manteniendo parte del conocimiento de un teacher de 3B. Está publicado con licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (decoder Transformer) con GQA |
| Parametros totales | ~287.722.496 (~288M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max sequence length) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bfloat16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers) |

Otras especificaciones técnicas declaradas por el autor:

| Parametro | Valor |
|---|---|
| Hidden size | 1.024 |
| Capas | 12 |
| Cabezas de atencion | 16 (KV heads: 4) |
| Intermediate size | 2.730 |
| Tamano de vocabulario | 151.936 |
| Precision | bfloat16 |
| Modelo base | Qwen/Qwen2.5-3B |

## Arquitectura y entrenamiento

`leapone` es un Transformer decoder de la familia Qwen2 con atención por grupos de consultas (16 cabezas de atención y 4 KV heads), 12 capas y hidden size 1.024. El modelo se inicializó desde cero y se destiló del teacher `Qwen/Qwen2.5-3B`. La destilación se realizó con logit-based KD (Hinton et al.) a temperatura 4,0 y una pérdida combinada: 0,5 × KD Loss + 0,5 × CE Loss. La secuencia de entrenamiento fue de 1.024 tokens sobre el dataset `Skylion007/openwebtext`.

El entrenamiento se llevó a cabo con AdamW (lr=0,0003, weight_decay=0,01), esquema de learning rate coseno con 1.000 pasos de warmup, batch size de 1 por dispositivo con 16 pasos de acumulación de gradiente y precisión mixta bf16. La infraestructura utilizó HuggingFace Accelerate y el teacher se cargó con cuantización 4-bit NF4 mediante bitsandbytes para ajustarlo a memoria de GPU. No se reporta RLHF ni DPO; el modelo no es de instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de contexto de 1.024 tokens.
- Modelización de lenguaje de uso general (perplexity y completado de texto).
- Conocimiento destilado del teacher `Qwen/Qwen2.5-3B` transferido mediante logits.
- Inferencia de baja latencia orientada a "System 1", adecuada para tareas rápidas y de poca profundidad.
- Compatibilidad con `transformers` (AutoModelForCausalLM, pipeline) y con `text-generation-inference` (tag de modelo).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento de múltiples pasos ni modo thinking.
- No dispone de capacidades multimodales (visión, audio) ni de multilingüismo más allá del inglés.

## Casos de uso

- Completado de texto y autocomplete de baja latencia: el modelo puede completar frases y párrafos breves en inglés con una latencia reducida gracias a sus ~288M de parámetros duplicados en bf16.
- Clasificación y puntuación de texto mediante log-verosimilitud: al ser un LM puro, se puede usar para scoring de candidatos, filtrado de contenidos o selección de respuestas en tareas de ranking.
- Generación de datos sintéticos breves: puede producir muestras de texto para validar pipelines o para generación de datos auxiliares en inglés, con la advertencia de calidad inferior a su teacher.
- Prototipado rápido en local: permite experimentar con generación de texto en portátiles o GPUs de gama baja (por ejemplo, RTX 3060 6 GB) sin necesidad de GPU de centro de datos.
- Fine-tuning de continuación de dominio: al ser un modelo de base y Apache 2.0, sirve para ajustar rápidamente a dominios acotados en inglés con datasets pequeños y recursos limitados.
- Evaluación educativa de técnicas de destilación: contexto didáctico para estudiar logit-based KD frente al teacher Qwen2.5-3B con un student pequeño y reproducible.
- Experimentos de cuantización e investigación de eficiencia: al tener 288M y license permisiva, es un banco de pruebas para pipelines de cuantización (INT8/INT4) y mediciones de throughput.

## Benchmarks y rendimiento

El autor declara un model-index con nombre `leapone` y lista de resultados vacía. No ha publicado ninguna métrica de MMLU, HumanEval, GSM8K ni similares.

| Benchmark | Resultado | Modelo | Fuente |
|---|---|---|---|
| MMLU | no disponible | leapone | model-index vacío |
| HumanEval | no disponible | leapone | model-index vacío |
| GSM8K | no disponible | leapone | model-index vacío |

No se han publicado resultados de benchmarks en la información disponible. El autor reconoce explícitamente que, por la reducción notable de capacidad frente al teacher Qwen2.5-3B, el rendimiento será inferior al de este.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 600 MB para los pesos de ~288M y 1-1,5 GB adicionales de overhead según batch y secuencia (contexto máximo 1.024 tokens). En conjunto, alrededor de 1,5-2 GB de VRAM.
- VRAM en cuantización de 8 bits: ~300-400 MB de pesos. En 4 bits: ~150-250 MB de pesos.
- GPUs recomendadas: RTX 3060 (6 GB), RTX 4060, RTX 4090, A100, H100, L4, L40S; no requiere GPUs de gama alta.
- Cabe en GPUs de consumo muy ampliamente, incluido hardware integrado con backend de CPU mediante llama.cpp.
- Opciones de despliegue: `transformers` (AutoModelForCausalLM, pipeline), HuggingFace `text-generation-inference` (tag `text-generation-inference` declarado), y de forma potencial GGUF/llama.cpp tras conversión propia, ya que no se publican cuantizaciones en el repo. También es compatible con `endpoints_compatible` del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica únicamente que está diseñado para inferencia rápida y de baja latencia ("System 1"), sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| leapone | ~288M | 1.024 | Apache 2.0 | Hugging Face (tupleleap/leapone) | Distilado de Qwen2.5-3B, solo inglés, no instruction-tuned |
| Qwen/Qwen2.5-3B (teacher) | 3B | 32.768 (según model card pública del teacher) | Apache 2.0 (según la model card del teacher citada en el repo; consultar versión vigente) | Hugging Face | Teacher original de este student; mayor capacidad y contexto |
| Qwen2.5-0.5B | 0.5B | 32.768 (según model card pública de la familia) | Apache 2.0 (según model card pública) | Hugging Face | Mayor que leapone; no es destilado de 3B sino de la familia Qwen2.5 |
| TinyLlama-1.1B | 1.1B | 2.048 (según model card pública) | Apache 2.0 (según model card pública) | Hugging Face | Modelo base de ~1,1B, más parámetros y contexto que leapone |

Los datos de Qwen2.5-0.5B y TinyLlama proceden de sus model cards públicas y se incluyen a título orientativo; el usuario debe verificar las versiones vigentes. Para leapone no hay datos de benchmarks publicados que permitan comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- El autor indica que los parámetros de contexto máximo (1.024 tokens) son muy reducidos, por lo que no sirve para conversaciones largas ni documentos extensos.
- El modelo está entrenado a partir de `Skylion007/openwebtext` (en inglés) y hereda los sesgos y las perspectivas de dichos datos. Riesgo de sesgos sociales, políticos y culturales no auditados.
- No está instruction-tuned ni alineado con instrucciones humanas: no dispone de RLHF/DPO. Devuelve texto completado, no respuestas "de asistente".
- Riesgo de alucinación en tareas factuales: al ser un LM de modelización de lenguaje y no estar alineado, puede generar contenido inventado.
- Rendimiento esperablemente muy inferior al teacher `Qwen/Qwen2.5-3B` por la reducción de capacidad (más de 10x menos parámetros). No apto para tareas críticas sin evaluación adicional y fine-tuning.
- El vocabulario es de 151.936 tokens, lo que ayuda a reutilizar el tokenizador de la familia Qwen2, pero no se garantiza el mismo comportamiento del teacher.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no tiene garantías y la responsabilidad por su uso en producción recae en quien lo despliega.
- El número de descargas y de likes del repositorio es 0 en el momento de la ficha, y el repositorio se creó el 1 de enero de 2027; hay poca validación externa de la comunidad.
- El repo está clasificado como `region:us` y con `endpoints_compatible`; conviene verificar disponibilidad de endpoints de la plataforma antes de usarlo en producción.
- No se han publicado cuantizaciones GGUF/INT8 verificadas en el repositorio; su uso en llama.cpp requeriría la conversión manual.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/tupleleapai/leapone
- Hugging Face (modelo base): https://huggingface.co/Qwen/Qwen2.5-3B
- Hugging Face (dataset de entrenamiento): https://huggingface.co/datasets/Skylion007/openwebtext
- Repositorio oficial de la librería transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
