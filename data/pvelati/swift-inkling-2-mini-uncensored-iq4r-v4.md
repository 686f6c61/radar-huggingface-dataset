# pvelati/Swift-Inkling-2-Mini-Uncensored-IQ4R-V4

## Resumen

Swift-Inkling-2-Mini-Uncensored-IQ4R-V4 es un contenedor de cuantizacion de 4 bits publicado por el usuario pvelati bajo el formato propietario Radiance 2.5.0, derivado del modelo ukisai/Swift-Inkling-2-Mini, que a su vez es un ajuste fino de thinkingmachines/Inkling-2-Mini. El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas, de las cuales las 12 centrales se ejecutan tres veces por token (48 visitas de capa por token), 128 expertos enrutados con top-8, dimension oculta de 2304, 24 cabezas de atencion con 8 cabezas KV y un vocabulario de 201024 tokens. La longitud maxima de contexto declarada es de 1048576 tokens, aunque la configuracion de servicio sugerida limita a 262144.

El ajuste fino de UkisAI se presenta como una version de "razonamiento eficiente": reduce un 58,6% los tokens de pensamiento con una perdida declarada inferior al 1%. Aunque el nombre del repositorio incluye "Uncensored", la model card aclara que el descriptor correcto es "low over-refusal": el objetivo es rechazar menos peticiones benignas y legales, no eliminar salvaguardas. Este contenedor concreto es solo texto: la torre de vision del modelo base no se incluye.

La relevancia practica del artefacto es que empaqueta el modelo en unos 14 GiB, lo que en teoria permite servirlo en una unica tarjeta de 32 GB con tensor-parallel de 1. Sin embargo, el propio autor advierte de que la cuantizacion se hizo sin calibracion (fallback a round-to-nearest) y que no se ejecuto una prueba real de servicio en la GPU objetivo, por lo que la cifra de VRAM es inferida, no medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas centrales repetidas (looped MoE), arquitectura `inkling2`, formato RAD2 little-endian |
| Parametros totales | no disponible |
| Parametros activos | 8 expertos enrutados de 128 por token (top-8); numero absoluto de parametros activos no disponible |
| Longitud de contexto | 1048576 tokens (maximo del modelo); 262144 en la configuracion de servicio recomendada |
| Tipos de cuantizacion | IQ4R-V4 (int4 rotado) en expertos enrutados y lineales del tronco; normas, router, embeddings y cabeza MTP conservan los encodings del recipe; tamano del contenedor ~14 GiB |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (derivado de Inkling 2 Mini, tambien Apache 2.0) |
| Formato de pesos | `.rad` (contenedor Radiance 2.5.0), no safetensors ni GGUF |
| Capas | 24 capas, las 12 centrales ejecutadas 3 veces por token (48 visitas de capa por token) |
| Dimension oculta | 2304 |
| Cabezas de atencion | 24 cabezas de atencion, 8 cabezas KV, head_dim 128 |
| Expertos | 128 enrutados, top-8, intermedio 1152 |
| Vocabulario | 201024 tokens |
| Cabeza MTP | 3 capas, block_size 8, markov_rank 256, markov head de tipo rnn_hidden |
| Drafter | no incluido en este checkpoint |
| Vision | no incluida (torre de 23 capas, hidden 1024, presente en el checkpoint fuente pero ausente del contenedor) |
| Tokens de validacion | 248077 |
| Plantilla de chat | 6867 bytes |

## Arquitectura y entrenamiento

El tronco de texto es un MoE con un esquema poco habitual de repeticion de capas: de las 24 capas totales, las 12 centrales se ejecutan tres veces por token, de modo que cada token acumula 48 visitas de capa. La atencion usa 24 cabezas con solo 8 cabezas KV (GQA con head_dim 128), lo que reduce el coste del cache KV. El enrutamiento selecciona 8 de 128 expertos por token, con dimension intermedia de 1152. El vocabulario es amplio (201024 tokens). Se incluye una cabeza MTP (multi-token prediction) de 3 capas con block_size 8 y un markov head de tipo rnn_hidden con markov_rank 256, orientada a decodificacion especulativa; no obstante, este checkpoint no fija ningun drafter.

Sobre el entrenamiento del modelo base no hay datos en la informacion disponible: no se especifica numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si documenta la model card es el ajuste fino de UkisAI, orientado a reducir el "thinking" (58,6% menos tokens de pensamiento con perdida declarada inferior al 1%) y a disminuir el exceso de rechazo en peticiones benignas. La conversion a Radiance 2.5.0 se ejecuto con `CALIB=/var/tmp/ink4/calib` vacio y flag `--cpu`, por lo que el cuantizador cayo a round-to-nearest (RTN) sin datos de calibracion; se usaron los kernels `libr4d:libavx:libref`, `--max-spec 3`, `--max-ctx 4096` y `--max-tok 128`. Tambien existe un contenedor bf16 local de 48,57 GiB que no se publica porque requiere dos tarjetas de 32 GB.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think) y un perfil de pensamiento reducido respecto al modelo base.
- Razonamiento matematico y cientifico de nivel alto, segun los benchmarks declarados (AIME 2024-2026, HMMT, GPQA-Diamond).
- Seguimiento de instrucciones (IFBench) y conocimiento general (MMLU-Pro, C-Eval).
- Soporte de contexto muy largo: hasta 1048576 tokens de maximo del modelo, 262144 en la configuracion de servicio sugerida.
- Cabeza MTP para decodificacion multi-token, aunque sin drafter fijado en este checkpoint.
- Capacidad de vision: no disponible en este contenedor (torre excluida), recuperable solo reconstruyendo con `rad-convert --add-vision` desde los tensores de vision del checkpoint fuente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo `language` del repositorio.

## Casos de uso

- Razonamiento matematico asistido: el modelo esta ajustado para resolver problemas tipo competicion (AIME, HMMT) con menos tokens de pensamiento, lo que abarata el coste por consulta en entornos de tutorizacion o generacion de soluciones paso a paso.
- Analisis de documentos largos en ingles: con 262144 tokens de contexto configurados, permite ingerir contratos, informes o bases de codigo extensas en una sola pasada, util para resumen y extraccion de claves.
- Evaluacion de QA cientifico: su rendimiento declarado en GPQA-Diamond (85,45% tras el ajuste) lo hace adecuado como componente de verificacion en pipelines de investigacion asistida.
- Despliegue en una sola GPU de 32 GB: el contenedor de ~14 GiB con `tp: 1` esta pensado para servidores con una unica tarjeta, lo que simplifica el aprovisionamiento frente a variantes bf16 que requieren dos GPUs.
- Sustitucion de modelos con exceso de rechazo en aplicaciones creativas o de analisis: el perfil "low over-refusal" reduce las negativas ante peticiones benignas, util en generacion de ficcion, redaccion tecnica o analisis de contenido sensible dentro de lo legal.
- Experimentacion con formatos de cuantizacion: sirve como referencia para evaluar el impacto de una cuantizacion int4 sin calibracion (RTN) frente al contenedor bf16 de 48,57 GiB, en tareas de evaluacion comparativa.
- Inferencia con contexto largo y cache KV comprimido: la configuracion de servicio recomienda `kv-cache-dtype: i8` y `max-num-seqs: 6`, adecuada para cargas de baja concurrencia y ventanas grandes.

## Benchmarks y rendimiento

Los datos disponibles comparan el ajuste fino Swift-Inkling-2-Mini con su base Inkling 2 Mini, no con modelos externos.

| Benchmark | Inkling 2 Mini (base) | Swift-Inkling-2-Mini |
|---|---|---|
| GPQA-Diamond | 86,67% | 85,45% |
| MMLU-Pro | 83,19% | 82,41% |
| C-Eval | 82,15% | 84,40% |
| IFBench | 76,07% | 73,73% |
| AIME 2024-2026 | 99,33% | 97,11% |
| HMMT Nov2025 | 66,67% | 64,67% |

El ajuste reduce los tokens de pensamiento un 58,6% con una perdida declarada inferior al 1%. No se han publicado resultados de benchmarks especificos para esta cuantizacion IQ4R-V4 en la informacion disponible; el autor advierte que el RTN sin calibracion puede degradar la calidad respecto a los pesos bf16.

## Requisitos de hardware

- VRAM estimada: ~14 GiB para los pesos en IQ4R-V4; a ello hay que sumar el cache KV en i8 para contexto largo. Con `max-model-len: 262144` y `max-num-seqs: 6` la huella total puede superar ampliamente los 14 GiB, aunque no se proporciona una cifra medida.
- GPU objetivo declarada: una tarjeta de 32 GB con `tp: 1` (el autor menciona la R9700 como referencia de build).
- Cabe en GPU de consumo: no confirmado; una tarjeta de 24 GB podria alojar los pesos, pero el contexto configurado y el cache KV hacen inviable esa configuracion sin reducir `max-model-len`.
- Opciones de despliegue: el contenedor es `.rad` y requiere el stack Radiance 2.5.0 (imagen `docker.io/stilldeadcode/radiance:2.5.0`). No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a otro formato, paso no documentado.
- Latencia y throughput: no disponible. El autor indica explicitamente que no se ejecuto el servicio en la R9700 durante este build, por lo que no hay medidas reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-Uncensored-IQ4R-V4 (este) | MoE, 128 expertos top-8, 24 capas (48 visitas/token) | 1048576 (262144 en servicio) | Apache 2.0 | `.rad` (Radiance 2.5.0) | Solo texto, cuantizacion RTN sin calibracion, ~14 GiB |
| ukisai/Swift-Inkling-2-Mini (fuente) | mismos parametros que el base | 1048576 | Apache 2.0 | safetensors (presumiblemente) | Pesos sin cuantizar; incluye torre de vision |
| thinkingmachines/Inkling-2-Mini (base) | MoE, 128 expertos top-8, 24 capas | 1048576 | Apache 2.0 | no disponible | Modelo original con torre de vision de 23 capas |

No se dispone de datos de benchmarks ni de especificaciones de modelos de otros fabricantes para una comparativa cruzada en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision del modelo base (23 capas, hidden 1024) no esta incluida en este contenedor; recuperarla requiere ejecutar `rad-convert --add-vision` desde los tensores fuente, paso no realizado.
- Cuantizacion sin calibracion: el directorio de calibracion estaba vacio y se aplico round-to-nearest, lo que puede degradar la calidad frente a los pesos bf16.
- Sin validacion de servicio: el autor no ejecuto el stack de inferencia en la R9700; la afirmacion de "una sola tarjeta de 32 GB" se basa en el tamano del contenedor y el perfil del recipe, no en una medicion de VRAM real.
- El nombre "Uncensored" es enganoso: la model card aclara que el descriptor correcto es "low over-refusal", orientado a reducir rechazos excesivos, no a eliminar salvaguardas. Aun asi, conviene auditar el comportamiento en dominios sensibles antes de produccion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks de razonamiento no lo miden directamente.
- Licencia Apache 2.0 permite uso comercial, pero obliga a conservar el aviso de cambios y la atribucion (ver `NOTICE`); el modelo es un derivado de Inkling 2 Mini.
- Formato propietario `.rad`: dependencia del stack Radiance 2.5.0, lo que limita la portabilidad a ecosistemas estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pvelati/Swift-Inkling-2-Mini-Uncensored-IQ4R-V4
- Modelo fuente del ajuste: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo fuente: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Imagen de build Radiance 2.5.0: `docker.io/stilldeadcode/radiance:2.5.0` (digest `sha256:25cdef937223b303d6c8657c902da018179a4af2bc97e3ad2c20450027cb82d1`)
- Commit del workspace de build: `6fb3c73` (sin URL publica en la informacion disponible)
- Paper, blog o demo adicionales: no disponible
