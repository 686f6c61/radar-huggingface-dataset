# umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp

## Resumen

Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp es una cuantización de 4/6 bits del modelo multimodal Qwen4-35B-A3B (Qwen, 35B parámetros totales con 3B activos en arquitectura MoE) a la que se le ha aplicado una ablación de la dirección de rechazo ("abliterated") para eliminar las respuestas de negativa del modelo base. Lo desarrolla el usuario umixer, que combina el trabajo de cuantización de mlx-community con los vectores de ablación extraídos del GGUF de SC117, todo ello empaquetado para el runtime oMLX sobre Apple Silicon.

El modelo resuelve el problema de ejecutar un VLM MoE de 35B en hardware de consumo Apple con un peso efectivo de 6,065 bits por peso (5,377 en el backbone de lenguaje), manteniendo visión, cabecera MTP para decodificación especulativa y un contexto declarado de 984k tokens. Es relevante porque demuestra una técnica de "requantización preservadora de rejilla" que permite trasplantar deltas de ablación sobre pesos ya cuantizados sin re-cuantizar desde cero, verificando la fidelidad byte a byte mediante SHA-256.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; no hay información pública sobre benchmarks, idiomas o datos de entrenamiento del modelo base más allá de lo citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabecera MTP y encoder de visión |
| Parametros totales | 56.823.261.843 (según safetensors); denominación comercial 35B |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | 984k tokens (modelo base) |
| Tipos de cuantizacion | oQ4e (expertos intermedios 4 bits/g64), oQ6e (bordes y backbone 6 bits/g64), esqueleto 8 bits, n-gram 6 bits/g32; media efectiva 6,065 bits/peso (5,377 en backbone de lenguaje) |
| Idiomas soportados | no disponible (la model card solo menciona salida opcional en chino tradicional mediante `generation_config-zh.json`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 3.260 claves), librería mlx; requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con aproximadamente 35B parámetros totales y 3B activos, equipado con encoder de visión (pipeline image-text-to-text) y una cabecera MTP (multi-token prediction) para decodificación especulativa. Esta variante no entrena nada: es una recombinación a nivel de byte de dos packs de cuantización de mlx-community (oQ4e-mtp para expertos intermedios de las capas 6–33 y oQ6e-mtp para bordes, backbone, esqueleto de 8 bits, n-gram y cabecera MTP), con las 3.260 claves verificadas por SHA-256.

La innovación técnica es el trasplante de ablación mediante "requantización preservadora de rejilla": se extrajo el delta de ablación de SC117 como vectores rank-2 P3-LoRA en F16 (156 tensores correspondientes a 78 proyecciones de escritura en el residual stream: 26 capas × down de expertos fusionados, down de experto compartido y salida GDN/atención), y se re-seleccionaron los códigos cuantizados como `clip(round((w−b)/s), 0, n_bins)` manteniendo escalas y sesgos congelados. Las 156 claves de escala/sesgo quedaron idénticas byte a byte al origen y las 3.026 claves no quirúrgicas idénticas al build mix6. La calidad post-cirugía reporta coseno de 0,9943–0,9944 en expertos fusionados de 4 bits y ≥ 0,99992 en las familias de 8 bits. No se dispone de información sobre el dataset de entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño con solo 3B parámetros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo el encoder de visión del modelo base.
- Decodificación especulativa mediante cabecera MTP sincronizada con la actualización oficial de Qwen del 2026-12-07.
- Contexto largo de hasta 984k tokens según el modelo base.
- Comportamiento "abliterated": se elimina la dirección de rechazo, de modo que las sondas narrativas entran directamente en la historia sin respuestas de negativa, manteniendo (según el autor) precisión factual y registro directo.
- Soporte opcional de salida en chino tradicional mediante una lista de 27.663 tokens suprimidos en `generation_config-zh.json`.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon de un VLM de 35B: con 23,74 GB residentes observados (SSD N-gram Offload) en un M5 Max de 128 GB, permite ejecutar un modelo multimodal grande en un portátil de gama alta sin GPU dedicada.
- Análisis de documentos con imágenes y texto largo: el contexto de 984k tokens y el encoder de visión permiten procesar informes, capturas o páginas escaneadas junto con instrucciones extensas en una sola pasada.
- Generación creativa sin fricción: la ablación elimina las negativas de rechazo, lo que resulta adecuado para escritura de ficción, narrativa o guiones donde el modelo base tendería a rechazar contenido sensible.
- Prototipado de asistentes conversacionales multi-turno: el contexto largo y la decodificación MTP (149 tok/s en carga en frío según el autor) permiten conversaciones extensas con baja latencia en hardware de consumo.
- Investigación sobre alineación y seguridad: sirve como caso de estudio reproducible de ablación de dirección de rechazo sobre pesos cuantizados, con verificación SHA-256 de fidelidad byte a byte.
- Despliegue de demostraciones locales de VLM: la carga en frío de 15 s y el runtime oMLX ≥ 0.8.5 facilitan entornos de demo en macOS sin infraestructura de servidor.
- Localización a chino tradicional: el `generation_config-zh.json` permite forzar salida en zh-TW suprimiendo tokens de chino simplificado y otros caracteres no deseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un apartado "Benchmark: LIVECODEBENCH head-to-..." que aparece truncado y no incluye cifras. Los únicos datos de rendimiento reportados son operativos: carga en frío de 15 s, 149 tok/s en verificación de carga en frío y 23,74 GB residentes con SSD N-gram Offload (42,13 GB estimados con la tabla n-gram en memoria).

## Requisitos de hardware

- VRAM/RAM estimada: ~42,13 GB con la tabla n-gram en memoria; ~23,74 GB observados con SSD N-gram Offload activado.
- Tamaño en disco: 43,080 GB (40,12 GiB) en 10 shards.
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada; requiere Apple Silicon por el runtime MLX.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta build, que depende de MLX y oMLX.
- Opciones de despliegue: oMLX ≥ 0.8.5 con Trust Remote Code obligatorio (el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 149 tok/s en carga en frío según el autor; sin más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp | 56,8B totales / 3B activos | 984k | oQ4e/oQ6e mixta (6,065 bits/peso) | Apache 2.0 | MLX/oMLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 984k | pesos completos | Apache 2.0 | Hugging Face, múltiples runtimes |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | GGUF (UD) | Apache 2.0 | llama.cpp y derivados |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales / 3B activos | no disponible | oQ4e (4 bits/g64) | Apache 2.0 | MLX |

La comparativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo: el modelo puede producir contenido que el modelo base rechazaría, con implicaciones éticas y de seguridad en producción.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que supone un riesgo de seguridad si no se audita.
- Solo funciona con MLX/oMLX ≥ 0.8.5 en Apple Silicon; no es portable a GPUs NVIDIA ni a otros runtimes sin conversión.
- El consumo de memoria es elevado: ~42 GB con la tabla n-gram en memoria, lo que exige equipos con 64 GB o más de memoria unificada.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan evaluar la degradación tras la cuantización y la ablación.
- Idiomas soportados no documentados; la única referencia es la supresión opcional de tokens para forzar chino tradicional.
- La fidelidad reportada (coseno 0,9943 en expertos de 4 bits) implica que aproximadamente el 28% de los elementos se desplazan un paso de código, lo que puede introducir degradaciones sutiles no medidas.
- Licencia Apache 2.0 permite uso comercial, pero la condición de "abliterated" puede incumplir políticas de uso aceptable de plataformas o clientes.
- Sin likes ni validación comunitaria (0 likes, 419 descargas): modelo de autor individual sin revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de la ablación (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Build mix6 de origen: https://huggingface.co/umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp
- Pack oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Cuantizador oQ y runtime oMLX: https://github.com/jundot/omlx
- Técnica de supresión zh-TW: https://huggingface.co/KaedeTai/Qwen3.8-Flash-Next-Uncensored-oQ4e-mtp-zhTW
