# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35 mil millones de parámetros totales y unos 3 mil millones activos por token, desarrollado originalmente por el equipo Qwen. Este artefacto concreto, publicado por WaveCut, es una conversión al formato propietario NInfer v3 de la cuantización GSQ-RCO IQ2_S realizada por ISTA-DASLab, empaquetada en un único fichero de 13,44 GiB (2,75 bits por peso) que incluye la torre de visión, el bloque MTP y el cabezal de propuesta.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal de arquitectura híbrida poco habitual (30 capas Gated DeltaNet y 10 de atención dispersa QSA, con 256 expertos enrutados por capa), y por otro ilustra una técnica de cuantización extrema (IQ1_S a IQ3_S por tensor) que permite ejecutar un modelo de 35B en una sola GPU de consumo como la RTX 3090. El motor NInfer-all multiplica los bloques ggml en su sitio sin descomprimir, y el bloque MTP permite decodificación especulativa con dos borradores por ronda.

Conviene subrayar que este repositorio no contiene pesos en safetensors ni GGUF estándar: es un artefacto `.ninfer` que solo funciona con la rama `master` de NInfer-all (a partir del commit `bd95713857`, release 2026-12-06.2). Las builds estándar de NInfer rechazan el fichero. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, bloque MTP, torre de visión, embedding n-gram con hash |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B (8 de 256 expertos enrutados más el experto compartido) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de ejemplo (`--max-context 32768`) |
| Tipos de cuantizacion | GSQ-RCO mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 según tensor; media de 2,75 bits por peso |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer v3); fuente GGUF GSQ-RCO IQ2_S de ISTA-DASLab; tabla n-gram en repositorio aparte (Q8_0 o IQ4_NL) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en 40 capas: 30 capas Gated DeltaNet (un modelo de estado recurrente con compuertas, con proyecciones query-key-value-gate cuantizadas a IQ4_XS/Q4_K/Q5_K y proyecciones `a` y `b` en BF16) y 10 capas de atención dispersa QSA (query en IQ4_XS/Q4_K/Q5_K, key y value en BF16, indexador BF16). El componente MoE tiene 256 expertos enrutados por capa, de los cuales 8 más un experto compartido se activan por token; los routers se almacenan en BF16 (los valores F32 originales son exactamente representables en BF16). Los expertos compartidos van en Q8_0 y los expertos enrutados en tipos que van de IQ1_S a IQ3_S según capa y proyección, en disposición expert-major para que cada experto sea un rango contiguo de bytes.

El modelo incorpora además un embedding n-gram con hash (PLE) en BF16, un bloque MTP (bloque 40 del GGUF original, con matrices Q4_K e indexador y router en BF16) y una torre de visión tomada de `unsloth/Qwen4-35B-A3B-GGUF` en BF16 (0,9 GB), ya que el repositorio de ISTA no la incluye. La tabla n-gram no está en este fichero: el componente `ngram` referencia una tabla publicada aparte (hash SHA-256 `3d2a20b5…` de las filas), y el motor acepta tanto la tabla Q8_0 como la IQ4_NL. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 32.768 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): la torre de visión en BF16 permite entrada multimodal, con configuraciones de preprocesador de imagen y vídeo incluidas en la release.
- Decodificación especulativa mediante el bloque MTP: el cabezal de propuesta proyecta borradores a través de 131.072 filas del cabezal de salida (los tokens más frecuentes del corpus de ranking), y el cabezal completo verifica cada borrador. En modo de un solo request el motor genera dos tokens por ronda.
- Embedding n-gram con hash (PLE) para mejorar la representación de tokens frecuentes y la eficiencia del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la ventana de 32k y el modo de decodificación especulativa lo hacen viable, pero no se documenta.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en una sola RTX 3090: con 13,44 GiB de pesos y la torre de visión incluida, el modelo cabe en 24 GB de VRAM y permite consultas sobre imágenes y texto sin infraestructura de datacenter, usando `ninfer-serve --vision --max-context 32768`.
- Procesamiento de documentos con imágenes: la combinación de contexto de 32k y torre de visión permite extraer y razonar sobre tablas, capturas y diagramas en flujos de digitalización, manteniendo el documento completo en contexto.
- Servicio de chat de baja concurrencia: el modo de decodificación especulativa con MTP (dos tokens por ronda) reduce la latencia en despliegues de un request a la vez, adecuado para prototipos y demos interactivas.
- Inferencia con expertos en memoria de host: la opción `--expert-residency host` coloca los expertos en memoria paginada del host y cachea en GPU los más usados, lo que permite ejecutar el modelo en GPUs con menos VRAM a costa de latencia.
- Experimentación con cuantización extrema: investigadores pueden evaluar el impacto de tipos IQ1_S a IQ3_S por tensor en la calidad, comparando con la fuente GSQ-RCO IQ2_S de ISTA-DASLab y con la tabla n-gram IQ4_NL frente a Q8_0.
- Investigación en arquitecturas híbridas: las 30 capas Gated DeltaNet y las 10 QSA hacen del modelo un banco de pruebas para estudiar atención lineal y dispersa en producción, con routers y proyecciones en BF16 que preservan la fidelidad numérica.
- Evaluación de decodificación especulativa: el bloque MTP y el cabezal de propuesta permiten medir la tasa de aceptación de borradores y el speedup real frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el fichero pesa 14.430.201.600 bytes (13,44 GiB); con overhead del motor y contexto de 32k, se estima por encima de 14 GiB. Con la tabla n-gram Q8_0 (10,73 GiB adicionales) o IQ4_NL, el consumo conjunto supera los 24 GB si ambos residen en GPU.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado en los tags; también cabe en RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB) y L40S (48 GB).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con 24 GB, siempre que la tabla n-gram se gestione con cuidado o se use la variante IQ4_NL. En GPUs de 16 GB o menos, usar `--expert-residency host`.
- Opciones de despliegue: exclusivamente `ninfer-serve` de NInfer-all (rama `master`, commit `bd95713857` o posterior, release 2026-12-06.2). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` y la familia `gguf_*` solo existen en esa rama.
- Latencia y throughput: no disponibles. La model card menciona que en modo de un solo request el motor genera dos tokens por ronda mediante MTP, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3 | 35B | ~3B | 32.768 | `.ninfer` (NInfer v3) | Apache 2.0 | Solo NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | No disponible | GGUF (2,75 bpw) | Apache 2.0 (heredada) | llama.cpp y derivados |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | No disponible | safetensors | Apache 2.0 | Hugging Face, ecosistema estándar |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | No disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, LM Studio |

La diferencia clave frente a las alternativas es el formato: este artefacto solo se ejecuta con NInfer-all, mientras que el GGUF de ISTA y el de Unsloth funcionan en el ecosistema llama.cpp. El modelo original en safetensors es la referencia de calidad, pero requiere hardware muy superior para inferencia en FP16/BF16.

## Limitaciones y advertencias

- Compatibilidad restringida: las builds estándar de NInfer rechazan este fichero; se requiere la rama `master` de NInfer-all desde el commit `bd95713857`. No funciona con llama.cpp, vLLM, Ollama ni TGI.
- Dependencia externa: la tabla n-gram no está incluida en el repositorio principal y debe descargarse por separado (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el componente `ngram` no puede operar.
- Cuantización agresiva: los expertos enrutados usan IQ1_S e IQ1_M en 6 capas y IQ2_XXS en 15, lo que puede degradar la calidad frente al modelo original y frente a cuantizaciones Q4/Q5. No se han publicado evaluaciones de degradación en la información disponible.
- Sesgos: no documentados en la información proporcionada; al ser una conversión del modelo Qwen, hereda los sesgos del original, que tampoco se detallan.
- Riesgo de alucinación: no cuantificado; los modelos MoE de este tamaño y las cuantizaciones de 2 bits suelen aumentar la tasa de error en tareas de razonamiento y matemáticas.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar cobertura multilingüe en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del GGUF de ISTA-DASLab, ya que la cadena de licencias debe respetarse.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y de informes de errores.
- Contexto máximo de 32.768 tokens en la configuración de ejemplo: no se confirma si el modelo soporta ventanas mayores en este formato.
- El bloque de hiperconexión se re-cuantiza a Q8_0 con redondeo de referencia de ggml, lo que introduce una diferencia numérica menor respecto al GGUF fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base (GGUF GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (torre de visión): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- Documentación del modelo en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
