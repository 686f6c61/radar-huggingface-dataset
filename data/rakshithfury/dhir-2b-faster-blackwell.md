# RakshithFury/dhir-2b-faster-blackwell

## Resumen

Dhir-2B Faster Blackwell es una variante optimizada del modelo zenteiq-ai/Dhir-2B, un modelo de lenguaje de 2.030 millones de parámetros orientado a generación de texto y conversación multilingüe en lenguas índicas. Lo desarrolla el usuario independiente RakshithFury, que parte de los pesos completos en BF16 del modelo original (licencia Apache 2.0) y añade un motor de inferencia con kernels personalizados CUDA C++ y Triton específicamente escritos para la arquitectura Blackwell (sm_120) de NVIDIA.

La propuesta no es un modelo nuevo ni un ajuste fino: es una reimplementación del camino de inferencia que mantiene la precisión nativa BF16 sin cuantización y sustituye las operaciones de PyTorch por kernels fusionados. Según las mediciones del autor en una RTX 5070 Ti, esto reduce las lanzamientos de kernel por token de más de 1.700 a unos 250, eleva la utilización de GPU por encima del 95 % y consigue aceleraciones de hasta 6,10× en decodificación a 16K de contexto y de 1,74× en tiempo hasta el primer token con prompts de 16K.

El modelo cubre once idiomas (inglés, hindi, guyaratí, bengalí, canarés, malabar, maratí, oriya, panyabí, tamil y telugu) y se distribuye como repositorio de transformers con código personalizado. Es relevante para quienes despliegan modelos índicos de tamaño pequeño en GPUs Blackwell y necesitan maximizar throughput y latencia sin recurrir a cuantización, aunque su alcance está limitado a esa generación de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Dhir-2B de zenteiq-ai), con motor de inferencia personalizado (kernels CUDA C++ sm_120 y Triton) |
| Parametros totales | 2.030.167.040 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 16.384 tokens en las pruebas publicadas (16K); contexto máximo nativo no especificado |
| Tipos de cuantizacion | ninguno incluido; el modelo se distribuye en BF16 de precisión completa (no hay GGUF ni variantes cuantizadas en el repo) |
| Idiomas soportados | en, hi, gu, bn, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `custom_code` en transformers |

## Arquitectura y entrenamiento

El modelo base zenteiq-ai/Dhir-2B es un transformer decoder-only denso de aproximadamente 2.000 millones de parámetros. La model card de esta variante no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí. Los rasgos arquitectónicos que sí se deducen de los kernels implementados incluyen RMSNorm en la entrada y tras la atención, QK-RMSNorm por cabeza, RoPE con tabla precalculada en FP32, SwiGLU en el bloque feed-forward y atención con ratio GQA 2:1 (dos cabezas de query por cada cabeza de clave/valor), distribuida en 28 capas y con dimensión oculta de 2048.

La innovación de esta variante es puramente de inferencia. Se fusionan RMSNorm con la suma residual en un solo paso con cargas vectorizadas de 128 bits y reducción warp; se fusionan QK-norm, RoPE, transposición y escritura en la caché KV para eliminar copias `torch.cat`; se implementa un kernel de decodificación Flash-Decoding con Split-KV de 32 divisiones y atención compartida de pares de cabezas GQA para reducir el ancho de banda de la caché KV a la mitad; y se añade un kernel de prefill causal en Triton con softmax en línea y tiling autotuneado para sm_120. No hay modificación de pesos ni reentrenamiento: los pesos son los originales sin tocar.

## Capacidades

- Generación de texto conversacional multi-turno en once idiomas, con especial cobertura de lenguas índicas.
- Razonamiento y respuesta a instrucciones en el ámbito propio del modelo base Dhir-2B (no se documentan modos de pensamiento explícitos en esta variante).
- Generación de código y matemáticas en la medida en que lo soporte el modelo base; esta variante no añade capacidades nuevas, solo acelera la inferencia.
- Soporte multilingüe nativo para inglés, hindi, guyaratí, bengalí, canarés, malabar, maratí, oriya, panyabí, tamil y telugu.
- Inferencia de precisión completa BF16 sin pérdida por cuantización.
- Aceleración específica para GPUs Blackwell (sm_120) mediante kernels CUDA C++ y Triton propios.
- Compatibilidad con la librería transformers mediante `custom_code`, lo que permite cargar el modelo con `trust_remote_code=True`.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Despliegue de asistentes conversacionales en lenguas índicas: el modelo cubre once idiomas del subcontinente y puede gestionar diálogos multi-turno con contexto de hasta 16K tokens, lo que resulta adecuado para atención al usuario en hindi, tamil o bengalí con historiales largos.
- Servicio de generación de texto de baja latencia en GPUs Blackwell: con 119,5 tokens/s en decodificación a 16K de contexto y 169,7 tokens/s a 128 tokens, encaja en aplicaciones interactivas donde la latencia por token es crítica.
- Procesamiento por lotes de documentos largos: el prefill acelera a 21.408 tokens/s con prompts de 512 tokens y mantiene 15.575 tokens/s a 16K, útil para resumir o extraer información de textos extensos en varios idiomas.
- Investigación en optimización de inferencia: el repositorio incluye trazas de PyTorch Profiler y kernels por capa, lo que lo convierte en material de referencia para estudiar cuellos de botella en GPUs sm_120.
- Prototipado de aplicaciones multilingües en estaciones de trabajo con RTX 5070 Ti u otras GPUs Blackwell: el modelo completo en BF16 ocupa unos 4,1 GB, por lo que cabe con holgura en 16 GB de VRAM y deja espacio para caché KV y contexto.
- Evaluación comparativa de estrategias de despliegue: sirve para medir la diferencia entre eager de Hugging Face, `torch.compile` y kernels personalizados en un mismo modelo y hardware, con datos de referencia publicados.
- Educación y demostraciones de modelos índicos de tamaño pequeño: al ser Apache 2.0 y de 2B parámetros, se puede ejecutar en hardware de consumo y servir como ejemplo de ajuste de rendimiento sin cuantización.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan estrictamente eager de Hugging Face contra su motor eager en una RTX 5070 Ti, con B=1.

| Longitud de secuencia | HF eager (ms / t/s) | Motor Blackwell (ms / t/s) | Aceleración | Utilización GPU (base → propia) |
|---|---:|---:|---:|---:|
| 128 | 23,57 ms / 42,4 | 5,89 ms / 169,7 | 4,00× | 57,1 % → 95,6 % |
| 512 | 23,44 ms / 42,7 | 5,92 ms / 168,9 | 3,96× | 57,8 % → 96,1 % |
| 2.048 | 23,27 ms / 43,0 | 6,29 ms / 159,0 | 3,70× | 73,7 % → 96,4 % |
| 8.192 | 32,32 ms / 30,9 | 7,28 ms / 137,4 | 4,44× | 87,9 % → 96,6 % |
| 16.300 | 51,02 ms / 19,6 | 8,37 ms / 119,5 | 6,10× | 89,6 % → 97,3 % |

| Longitud de prompt | TTFT HF (ms) | TTFT propio (ms) | Aceleración | Throughput propio |
|---|---:|---:|---:|---:|
| 512 | 34,12 | 23,92 | 1,43× | 21.408 tok/s |
| 2.048 | 127,99 | 95,56 | 1,34× | 21.431 tok/s |
| 8.192 | 699,95 | 441,52 | 1,59× | 18.554 tok/s |
| 16.384 | 1.832,07 | 1.051,96 | 1,74× | 15.575 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden rendimiento de inferencia, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: unos 4,1 GB para los pesos en BF16, más caché KV y activaciones; con contexto de 16K se recomienda al menos 8-12 GB de VRAM en total.
- GPU objetivo: arquitectura Blackwell (sm_120), como la RTX 5070 Ti empleada en las mediciones. Los kernels personalizados están compilados para sm_120 y no se garantiza su funcionamiento en generaciones anteriores.
- Cabe en GPUs de consumo Blackwell con 16 GB de VRAM; en tarjetas con menos memoria habría que reducir el contexto o no usar el motor personalizado.
- Opciones de despliegue: la ruta documentada es transformers con `trust_remote_code=True` y el motor eager personalizado incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput medidos en RTX 5070 Ti: 5,89 ms por token (169,7 t/s) a 128 tokens de contexto y 8,37 ms por token (119,5 t/s) a 16K; TTFT de 23,92 ms con prompt de 512 y 1.051,96 ms con prompt de 16K.
- El autor indica que la decodificación de un solo token es 1,58× más rápida que `torch.compile` y que la generación completa de 128 tokens pasa de 3,00 s a 0,76 s (3,97×).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Dhir-2B Faster Blackwell | 2,03B | hasta 16K probado | Apache 2.0 | Optimización de inferencia para sm_120 | Hugging Face |
| zenteiq-ai/Dhir-2B | 2,03B | no disponible | Apache 2.0 | Modelo base original | Hugging Face |
| Alternativas índicas de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks de calidad ni modelos comparables de la misma categoría con los que contrastar rendimiento. La comparación directa más relevante es contra el propio modelo base, del que esta variante es una reimplementación de inferencia con los mismos pesos.

## Limitaciones y advertencias

- La aceleración está ligada a la arquitectura Blackwell (sm_120); en GPUs Ampere, Ada u Hopper los kernels personalizados pueden no compilar o no ofrecer las mismas ventajas.
- No se han publicado evaluaciones de calidad, sesgos ni tasas de alucinación para esta variante; al conservar los pesos del modelo base, hereda sus sesgos y limitaciones, que no se documentan en la información disponible.
- El repositorio depende de `custom_code` y de compilación de kernels CUDA/Triton, lo que añade complejidad de despliegue y requiere toolchain compatible con sm_120.
- No se incluyen pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware con poca VRAM o en CPU no está cubierto por esta distribución.
- El contexto máximo nativo del modelo base no se especifica; las pruebas llegan a 16.384 tokens, pero no se confirma que ese sea el límite del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el motor personalizado ni sobre el comportamiento en producción.
- El modelo tiene 79 descargas y 1 like en el momento de la ficha, lo que indica una validación comunitaria muy limitada.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido, por lo que no debería asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RakshithFury/dhir-2b-faster-blackwell
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
