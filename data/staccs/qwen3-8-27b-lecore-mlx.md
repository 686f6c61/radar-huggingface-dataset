# staccs/Qwen3.8-27B-lecore-mlx

## Resumen

`staccs/Qwen3.8-27B-lecore-mlx` es una conversión cuantizada en formato MLX del modelo base `Qwen/Qwen3.8-27B`, publicada por el usuario `staccs` bajo el marco que el autor denomina "open bake". Se trata de un export destinado a ejecutarse con `mlx-lm` en Apple Silicon, con pesos en safetensors cuantizados y un tamaño total de repositorio de 18,5 GB (14,39 GiB de pesos en tres ficheros).

El interés técnico de esta ficha radica en que el autor documenta un proceso de asignación de bits por tensor basado en la medición de la divergencia KL sobre un conjunto de calibración, aunque el resultado final —según reconoce la propia model card— acabó siendo una cuantización uniforme de 4 bits con grupo de 64, con embeddings en 4 bits y `lm_head` en 6 bits. La model card incluye además mediciones de perplejidad y resultados parciales de MMLU y GSM8K sobre los pesos publicados.

Es relevante ahora porque ejemplifica una práctica creciente: exports cuantizados de modelos grandes para hardware de memoria unificada (Mac de 24-36 GB, Strix Halo de 128 GB), con trazabilidad de las mediciones y advertencias explícitas sobre la fiabilidad de las afirmaciones del autor. No obstante, la propia model card marca el estado del "gate" como fallido o pendiente en varias filas, lo que exige cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3.8; el config declara `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 27B (según el nombre del modelo base; no verificado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, grupo 64; en la práctica uniforme 4-bit (embeddings 4-bit, lm_head 6-bit); el tag del repo indica "3-bit" pero la model card lo contradice |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 ficheros; 14,39 GiB de pesos, 18,5 GB de repo |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.8-27B`, un transformer decoder-only de la familia Qwen3.5/Qwen3.8. La model card de este export no describe la arquitectura interna ni los datos de entrenamiento del modelo base; se limita a referenciar el repositorio original. El config del export declara la clase `Qwen3_5ForConditionalGeneration`, mientras que la receta de conversión nombra `Qwen3_5ForCausalLM`, discrepancia que el propio autor señala como causa de fallo en la fila `stock-loader` del gate.

El proceso de cuantización sí está documentado con detalle: cada tensor lineal del decoder se cuantizó de forma aislada (MLX affine, grupo 64) a 2, 3 y 4 bits, midiendo el daño como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibración de 3066 tokens de WikiText-2 (train), 1022 tokens de código Python y una sonda estructurada propia (prosa, código, SQL, markdown). La asignación de bits fue voraz, partiendo de 4 bits en todo y aplicando la degradación con menor daño por byte ahorrado hasta ajustar el presupuesto. El histograma resultante de tensores lineales fue `{'2': 0, '3': 0, '4': 496, '8': 0, '16': 0}`, es decir, ningún tensor bajó de 4 bits: el export es en la práctica una cuantización uniforme de 4 bits (grupo 64), no una mezcla de precisión. La conversión se realizó con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K (subconjunto de 100 problemas), lo que indica capacidad de resolución de problemas aritméticos de varios pasos.
- Conocimiento general: resultados reportados en MMLU (subconjunto de 10 preguntas por asignatura en 57 asignaturas).
- Generación de código: la calibración incluye código Python y la evaluación de perplejidad incluye una porción de código Python.
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite uso conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- **Inferencia local en Apple Silicon**: el export está pensado para `mlx-lm` en Mac con memoria unificada. Con ~15,45 GB de pesos, cabe en un Mac de 36 GB (el autor recomienda elevar `iogpu.wired_limit_mb` a 30000) y en un Mac de 24 GB con margen ajustado. Es adecuado para prototipado y uso personal sin GPU dedicada.
- **Asistentes conversacionales en inglés**: la inclusión de `chat_template.jinja` y la etiqueta `conversational` permiten desplegar un chatbot de texto en inglés con `mlx_lm.generate` o `mlx_lm.chat`, usando `--max-kv-size 8192` como límite de caché KV.
- **Generación y revisión de código Python**: el modelo base muestra buena perplejidad en código Python (2,70 frente a 2,57 en bf16) y la calibración incluyó código, por lo que es razonable para autocompletado y generación de fragmentos Python en entornos locales.
- **Evaluación de técnicas de cuantización**: el repositorio documenta el método de asignación de bits por tensor y las mediciones de KL, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan estrategias de cuantización (uniforme 4-bit frente a mixta) en modelos de 27B.
- **Prototipado de aplicaciones de razonamiento matemático**: con un 91,0% strict en GSM8K (subconjunto de 100 problemas) sobre los pesos publicados, es utilizable para demos de resolución de problemas aritméticos en local, siempre que se acepte el ruido de muestreo de ±2-4 puntos.
- **Despliegue en hardware de memoria unificada grande (Strix Halo 128 GB)**: la model card indica compatibilidad con 128 GB Strix Halo, aunque el soporte vía TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según el autor, "no se ha generado ningún token desde ningún checkpoint" con esos loaders.

## Benchmarks y rendimiento

Perplejidad sobre pesos publicados (secuencia 512, tensores MLX dequantizados a bf16 en GPU):

| Modelo | Tamaño (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 7,8880 | 2,5651 |
| Este repo (leCore Unicron mix) | 15,45 | 4,595 | 8,1249 | 2,7038 |
| MLX 3-bit stock, grupo 64 | 11,77 | 3,500 | 9,2464 | 3,5006 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos publicados dequantizados a bf16 (MMLU 5-shot con las primeras 10 preguntas de cada una de las 57 asignaturas; GSM8K 5-shot con los primeros 100 problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 84,9% | 91,0% | 89,0% |
| 3-bit affine stock, grupo 64 (simulado) | 81,4% | 60,0% | 62,0% |

El autor advierte que son subconjuntos y que cabe esperar ±2-4 puntos de ruido de muestreo. No hay resultados de benchmarks completos del modelo base sin cuantizar en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: ~14,39 GiB de pesos (15,45 GB en la tabla del autor; 14,89 GiB totales en su tabla de presupuesto). La model card indica que cabe en 24 GB, 36 GB y 128 GB Strix Halo.
- **GPU recomendadas**: Apple Silicon con memoria unificada (Mac de 24 GB o superior; 36 GB recomendado por el autor para mayor margen). No hay soporte documentado para GPU NVIDIA o AMD en este momento.
- **¿Cabe en consumer GPU?**: no en el sentido habitual (RTX 4090 de 24 GB no ejecuta MLX); en Mac con 24 GB sí, con margen ajustado.
- **Opciones de despliegue**: `mlx-lm` (soporte confirmado). TensorFold (ROCm, MLX, MPS) está en PRs abiertos y no verificado. vLLM, llama.cpp, Ollama y TGI no están soportados por el formato MLX.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Ajuste de memoria**: en Mac de 36 GB puede requerirse `sudo sysctl iogpu.wired_limit_mb=30000`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.8-27B-lecore-mlx (este) | 27B (base) | no disponible | MMLU 84,9%; GSM8K 91,0% (subconjuntos) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible en la información | Apache 2.0 (según el export) | Hugging Face |
| MLX 3-bit stock, grupo 64 (simulado) | 27B (base) | no disponible | MMLU 81,4%; GSM8K 60,0% | Apache 2.0 | No es un repo publicado; es la línea base del autor |
| Referencia bf16 del base | 27B (base) | no disponible | ppl WikiText-2 7,8880; Python 2,5651 | Apache 2.0 | Pesos bf16 del base |

No se dispone de datos de otros modelos comparables de 27B en la información proporcionada.

## Limitaciones y advertencias

- **Estado del gate**: la model card marca `stock-loader` como `fail` (el config declara `Qwen3_5ForConditionalGeneration` y la receta nombra `Qwen3_5ForCausalLM`) y `base-identity` como `pending`. El autor retira explícitamente las afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos.
- **Etiqueta engañosa**: el tag del repositorio indica "3-bit", pero el propio autor reconoce que el export es uniforme 4-bit (grupo 64) con embeddings 4-bit y `lm_head` 6-bit. La línea base justa es MLX 4-bit stock, no 3-bit.
- **Fichero sin manifiesto**: el repo incluye `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre; su propósito no está documentado.
- **Solo inglés**: la etiqueta de idioma es `en`; no hay evidencia de capacidades multilingües.
- **Contexto no especificado**: no se documenta la longitud de contexto del modelo base ni del export; el ejemplo de uso limita `--max-kv-size` a 8192.
- **Riesgo de alucinación**: no evaluado en la información disponible; los benchmarks son subconjuntos pequeños (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K) con ruido de ±2-4 puntos.
- **Compatibilidad limitada**: solo `mlx-lm` en Apple Silicon; TensorFold (ROCm, MLX, MPS) está en PRs sin verificar y, según el autor, no se ha generado ningún token con esos loaders.
- **Licencia**: Apache 2.0 permite uso comercial, pero el estado de "open bake" y las advertencias del autor sobre afirmaciones retiradas aconsejan validar los pesos antes de producción.
- **Perplejidad en contexto corto**: el autor advierte que la perplejidad de contexto corto no predice la calidad en todos los casos; conviene verificar las salidas en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
- Los resultados de búsqueda web sobre "STACCS" corresponden a un juego de cartas homónimo y no guardan relación con este modelo.
