# slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24

## Resumen

`slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24` es una cuantización EXL3 en 4,4 bits por peso (bpw) del modelo `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `slybase`. El objetivo no es entrenar un modelo nuevo, sino empaquetar los pesos del modelo base para que funcionen en una única GPU AMD Radeon AI PRO R9700 (32 GiB, arquitectura RDNA4, `gfx1201`) con un presupuesto térmico de 210 W. La cuantización mezcla precisión: las capas de atención del bloque de texto se guardan en 6 bits (`mul24`, 260 tensores), las capas MLP en 4 bits (`mul24`, 156 tensores), y `lm_head` en 6 bits (`mul1`), con `embed_tokens` en BF16.

La arquitectura subyacente es `MuseGlimmerForConditionalGeneration` (`model_type: muse_glimmer`), un transformer multimodal de texto y visión con 52 capas de texto, `hidden_size` 6656, ventana deslizante de 2048 tokens con atención completa cada 4 capas y un vocabulario de 202.048 tokens. La configuración de servicio documentada es texto únicamente y emplea decodificación especulativa con un drafter DFlash2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`).

La ficha es relevante para quien necesite ejecutar un modelo de 30B en hardware AMD consumer o de estación de trabajo bajo Linux con ROCm 10.2, sin Python ni `exllamav3` en tiempo de servicio. El formato y el motor son específicos: los pesos requieren la rama `feat/muse-glimmer-hip` de `SlyBase/TensorFold` y no son cargables por llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de texto y visión (`MuseGlimmerForConditionalGeneration`, `model_type: muse_glimmer`); 52 capas de texto, `hidden_size` 6656, 32 cabezas de query y 2 de KV, ventana deslizante 2048 con atención completa cada 4 capas |
| Parametros totales | 9.576.896.896 según metadatos del Hub; el modelo base se denomina comercialmente 30B y el tamaño del repo es de 19,2 GB (17,84 GiB de pesos en GPU) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 204.800 tokens en el perfil de servicio medido (`--context 204800`) |
| Tipos de cuantizacion | EXL3 4,4 bpw con codebooks `mul24`: atención del bloque de texto en 6 bits, MLP en 4 bits, `lm_head` en 6 bits `mul1`, torre de visión en 6 bits, `embed_tokens` en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en 3 shards, cuantización EXL3, diseñada para el motor TensorFold |

## Arquitectura y entrenamiento

La cuantización se generó con `exllamav3` v1.7.4 aplicando patrones `mul24` sobre el modelo base en BF16 (`meta-models/Muse-Glimmer-1.5-30B` @ `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). El corpus de calibración son filas de tokens nativas del tokenizador de Muse-Glimmer (`cal_muse_v1_4k.safetensors`, 192 filas de 4096 `int64`), de las que se usaron 64 para calibrar; las filas 128 a 191 quedaron como holdout disjunto. La torre de visión se mantiene en 6 bits en el punto de control, aunque el perfil documentado es texto únicamente. `config.json` declara `mul1` como codebook global por defecto, mientras que los tensores de texto llevan marcadores `mul24` por tensor que la rama de TensorFold detecta automáticamente.

El bloque de texto usa 32 cabezas de query y 2 de KV, sin atar los pesos de embeddings (`tie_word_embeddings: false`), y alterna ventana deslizante de 2048 con una capa de atención completa cada cuatro. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 añadidos) y el repositorio incluye `tokenizer.json` y `chat_template.jinja` procedentes del modelo base. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset del modelo base ni si se aplicaron etapas de RLHF o DPO.

La innovación práctica es de despliegue: kernels HIP específicos para RDNA4 (`gfx1201`) integrados en `SlyBase/TensorFold`, carga de EXL3 `mul24` sin Python, y decodificación especulativa DFlash2 con un drafter de 4 bits a 15 borradores por paso (`--mtp-drafts 15`). La decodificación especulativa requiere que el drafter esté descargado como compañero independiente.

## Capacidades

- Generación de texto en inglés con perfil conversacional y plantilla de chat incluida (`chat_template.jinja`).
- Modo de razonamiento activado por defecto, desactivable con `--no-thinking`; la salida de razonamiento se emite como mensaje `to=self` y se expone en el campo `reasoning_content` de las respuestas compatibles con OpenAI.
- Tool calling con `tool_choice` en modalidades `auto`, herramienta nombrada y `required`, mediante gramáticas ATEM.
- Salida estructurada con `response_format` en `json_object` y `json_schema` mediante máscaras gramaticales.
- Capacidad multimodal de visión en los pesos (torre en 6 bits), aunque el perfil de servicio documentado es solo texto.
- Contexto largo: historial de 204.800 tokens con caché de prompt desactivada en el perfil medido (`--parallel 1`).
- Decodificación especulativa con drafter DFlash2 para reducir la latencia por token.
- No se documentan capacidades de audio ni de matemáticas o código con benchmarks propios.

## Casos de uso

- Atención al cliente automatizada en un solo servidor de estación de trabajo: el perfil de servicio admite 204.800 tokens de contexto con una sola secuencia en paralelo, suficiente para hilos de conversación muy largos con historial completo, sobre un chat template ya incluido en el checkpoint.
- Asistentes con razonamiento en entornos con datos locales: el modo de razonamiento está activo por defecto y se separa del texto final en `reasoning_content`, lo que permite filtrar la traza de razonamiento en interfaces de usuario antes de mostrarla al cliente.
- Extracción de datos estructurados en pipelines ETL: la salida con `json_schema` mediante máscaras gramaticales garantiza JSON conforme al esquema, y el modelo se invoca mediante la API compatible con OpenAI del servidor TensorFold en el puerto 8080.
- Agentes con llamada a herramientas: `tool_choice` en `auto` y `required` permite orquestar bucles de varias rondas rehechos por el cliente mientras el modelo decide qué herramienta invocar y con qué argumentos.
- Despliegue en hardware AMD sin CUDA: el caso de uso principal del checkpoint es servir un modelo de 30B en una Radeon AI PRO R9700 de 32 GiB bajo ROCm 10.2, evitando GPUs NVIDIA y el coste de reescritura del stack.
- Evaluación de cuantizaciones y benchmarking de motores: el checkpoint incluye métricas KL y perplejidad frente al BF16 y sirve de referencia reproducible para medir el impacto de EXL3 a 4,4 bpw en motores alternativos.
- Servicio interno de baja concurrencia sin Python: al no requerir Python ni `exllamav3` en tiempo de servicio, encaja en imágenes de contenedor mínimas con solo el binario nativo y ROCm como dependencia.
- Generación con latencia reducida en entornos interactivos: la combinación de drafter de 4 bits y 15 borradores por paso apunta a reducir el tiempo por token en tareas de autocompletado y edición.

## Benchmarks y rendimiento

Calidad medida con `exllamav3 qbench` sobre WikiText-2 (8 x 2048 tokens) frente al profesor BF16 `meta-models/Muse-Glimmer-1.5-30B`:

| Metrica | Resultado |
|---|---:|
| Divergencia KL media (vocabulario completo) | 0,01447 |
| Fidelidad (`100 * exp(-KL)`) | 98,56 % |
| Perplejidad BF16 → EXL3 | 5,8385 → 5,8981 |
| Suelo de ruido (BF16 frente a BF16, mismo binario) | KL 0,000135 |
| KL agrupada con profesor forzado (top-128, corpus retenido de 64 x 4095 posiciones) | 0,0696 |
| Concordancia top-1 en el mismo corpus | 95,01 % |

El autor advierte que el corpus retenido contiene muchas filas de plantilla y tokens especiales, por lo que la KL agrupada de 0,0696 no es directamente comparable con la media sobre WikiText-2.

El rendimiento (throughput) se midió con BetterBench 26.12.2.2 (`--passes 3`, `temp=0.7`, `unique_nonce=true`) y con el barrido de prefill de TensorFold, con 0 fallos de GPU. La tabla de throughput separa los perfiles de razonamiento activado y desactivado, pero los valores concretos no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM: 17,84 GiB (19,15 GB) de pesos en GPU repartidos en 3 shards, más memoria para el contexto y el drafter DFlash2 a 4 bits. El perfil medido usa `--context 204800` y `--parallel 1`, por lo que el consumo total debe caber en los 32 GiB de la tarjeta de referencia.
- GPU de referencia: una única AMD Radeon AI PRO R9700 (32 GiB, `gfx1201`, RDNA4) con límite de 210 W.
- Hardware compatible según la documentación: GPUs AMD RDNA4 con `gfx1201` bajo ROCm 10.2.0. No se documenta compatibilidad con GPUs NVIDIA, con RDNA3 ni con tarjetas consumer de menos de 32 GiB.
- Cabe en GPU consumer: no hay información disponible sobre otras tarjetas; la única configuración validada es la R9700 de 32 GiB.
- Herramientas: compilación con Zig `0.17.0` dirigida a `gfx1201` y `hipcc` de ROCm 10.2.0. El servicio usa `./zig-out/native-hip/bin/tensorfold-native serve` con `--policy exl3_int8=on,head_screen=on`.
- Opciones de despliegue: exclusivamente `SlyBase/TensorFold` en la rama `feat/muse-glimmer-hip` (commit `6a6dcc52f92b1f159b7a8e80a64a5346f1e1bc70`). No es cargable con vLLM, llama.cpp, Ollama ni TGI.
- API: compatible con OpenAI en `/v1/chat/completions` y comprobación de salud en `/health`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Restricción del motor: `--drafter-bits 0` es rechazado por el motor HIP, por lo que el drafter no puede desactivarse de esa forma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad en motores |
|---|---|---|---|---|---|
| `slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24` | 9.576.896.896 según metadatos (base denominado 30B) | 204.800 | EXL3 4,4 bpw (`mul24`) | Apache 2.0 | Solo TensorFold en `gfx1201` |
| `meta-models/Muse-Glimmer-1.5-30B` | Mismo modelo en BF16 | No disponible | BF16 | Apache 2.0 | Requiere ~60 GB de VRAM en BF16 |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` | No disponible | No disponible | Drafter a 4 bits en el perfil medido | Apache 2.0 | Compañero de TensorFold para decodificación especulativa |

La información disponible no incluye otros modelos de la misma categoría ni resultados comparativos de rendimiento frente a alternativas como Llama, Qwen o Mistral en sus versiones cuantizadas. Cualquier comparación de calidad con esos modelos queda fuera de los datos publicados por el autor.

## Limitaciones y advertencias

- Solo inglés: el campo `language` del Hub y de la model card declara únicamente `en`; el rendimiento en castellano no está evaluado.
- Multimodalidad no explotada: los pesos incluyen una torre de visión en 6 bits, pero el perfil de servicio documentado es solo texto, de modo que las capacidades visuales no están disponibles por esta vía.
- Dependencia fuerte del motor: los pesos EXL3 con codebooks `mul24` y los kernels HIP para `gfx1201` obligan a usar la rama `feat/muse-glimmer-hip` de TensorFold. No hay soporte documentado en llama.cpp, vLLM, exllamav2 ni Ollama.
- Hardware restringido: la única configuración validada es una Radeon AI PRO R9700 de 32 GiB bajo ROCm 10.2.0. No hay datos de funcionamiento en otras GPUs AMD ni en NVIDIA.
- Decodificación especulativa obligatoria en el perfil medido: el motor rechaza `--drafter-bits 0`, así que hace falta descargar el drafter como dependencia adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos; el autor solo reporta métricas de fidelidad de cuantización y de concordancia top-1.
- Calidad de la cuantización: la perplejidad en WikiText-2 sube de 5,8385 a 5,8981 y la KL media es 0,01447, valores muy por encima del suelo de ruido de 0,000135, lo que indica una degradación medible aunque pequeña frente al BF16.
- Advertencia sobre las métricas: el corpus de evaluación con profesor forzado contiene muchas filas de plantilla y tokens especiales; la concordancia top-1 del 95,01 % debe interpretarse con cautela.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta, creado y actualizado el 24 de diciembre de 2026: es un artefacto reciente sin validación comunitaria independiente.
- Licencia Apache 2.0 heredada del modelo base, permisible para uso comercial, aunque conviene verificar los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del binario TensorFold en su rama concreta.
- El perfil medido usa `--parallel 1` y caché de prompt desactivada, lo que limita el despliegue multiusuario en una sola tarjeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slybase/Muse-Glimmer-1.5-30B-EXL3-4.4bpw-m24
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor TensorFold: https://github.com/SlyBase/TensorFold
- Rama utilizada: `feat/muse-glimmer-hip` @ `6a6dcc52f92b1f159b7a8e80a64a5346f1e1bc70`
- Recetas de servicio para R9700: https://github.com/SlyBase/tensorfold-r9700-recipes/tree/main/muse-glimmer-1.5-30b
- Repositorio base de TensorFold: https://github.com/ashhart/TensorFold
- Revisiones citadas: base `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, drafter `f8417c127ef82fd30337acd210ea2a89c9f9f65c`
