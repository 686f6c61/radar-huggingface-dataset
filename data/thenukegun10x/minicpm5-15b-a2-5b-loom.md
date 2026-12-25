# thenukegun10x/MiniCPM5-15B-A2.5B-Loom

## Resumen

MiniCPM5-15B-A2.5B-Loom es una conversión cuantizada y empaquetada en el formato contenedor `.loom` de los modelos openbmb/MiniCPM5-15B-A2.5B y openbmb/MiniCPM5-15B-A2.5B-DSpark, publicada por el usuario thenukegun10x. No se trata de un entrenamiento nuevo, sino de un artefacto de despliegue creado con la herramienta `loom_pack` para el motor Loom Inference Engine (v0.0.2-alpha), orientado a GPUs AMD RDNA 4 (`gfx1201`) sobre Windows x64. Incluye tanto el modelo objetivo MoE cuantizado en INT4/INT8 como el modelo borrador DSpark para decodificación especulativa.

El interés de esta publicación es doble: por un lado, ofrece una ruta práctica para ejecutar un MoE de 15 B de parámetros totales con 2,5 B activos en una GPU de consumo con 16 GB de VRAM (RX 9070 XT); por otro, incorpora decodificación especulativa con un borrador de 5 capas, con una aceleración medida de 197,4 tok/s a 310,6 tok/s en el benchmark indicado por el autor. Todo el artefacto se distribuye bajo licencia Apache 2.0, la misma que los modelos de origen de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) de tipo transformer; borrador DSpark de 5 capas (`Qwen3DSparkModel`) |
| Parametros totales | 15 B (según el nombre del modelo base: MiniCPM5-15B-A2.5B) |
| Parametros activos | 2,5 B (según el nombre del modelo base) |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecución usa `--max-seq 4096` |
| Tipos de cuantizacion | Expertos MoE en INT4 simétrico-g32 (`rwht-128`); atención, proyecciones densas y `lm_head` en INT8 (`rwht-128`); borrador en INT8 simétrico per-channel sin rotación |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.loom` (contenedor propietario del motor Loom); modelo base 8,70 GiB y borrador 441,21 MiB |

## Arquitectura y entrenamiento

El modelo objetivo es una conversión de openbmb/MiniCPM5-15B-A2.5B, un modelo de mezcla de expertos con 15 B de parámetros totales y 2,5 B activos por token. En esta conversión, los 668 tensores del modelo se han empaquetado con expertos en INT4 simétrico con grupos de 32 y transformación rotacional `rwht-128`, mientras que la atención, las proyecciones densas y la cabeza de salida (`lm_head`) se mantienen en INT8 con la misma rotación. El contenedor incluye tokenizador y plantilla de chat embebidos (`TTOK`).

El componente DSpark es un modelo borrador de 5 capas (`Qwen3DSparkModel`) con `block=7`, tomas en las capas `[1, 7, 13, 19, 25]` y `markov_rank=256`. Se cuantiza en INT8 per-channel sin rotación y comparte el embedding y el `lm_head` del modelo objetivo, lo que explica su reducido tamaño (441,21 MiB). El borrador está vinculado por UUID al fichero base, por lo que no puede emparejarse con otra build `.loom`. La model card no proporciona datos sobre el corpus de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO en los modelos originales.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código; el ejemplo de la model card solicita una función Python para comprobar si un número es primo.
- Decodificación autorregresiva (AR) estándar y decodificación especulativa con el borrador DSpark.
- Inferencia con caché KV en BF16 y longitud máxima configurable (`--max-seq`, `--chunk-size`).
- Servido por HTTP con una API compatible con `/v1/responses` (formato OpenAI Responses) mediante `loom_serve.exe`.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente de código local en Windows: el contenedor incluye plantilla de chat y tokenizador, y se ejecuta con `loom_run.exe` en una GPU RDNA 4 de 16 GB, lo que permite generar funciones y fragmentos de código sin depender de la nube.
- Servicio HTTP compatible con OpenAI Responses: `loom_serve.exe` expone `/v1/responses` en un puerto local, de modo que herramientas clientes existentes pueden apuntar al endpoint sin cambios de código.
- Decodificación especulativa en entornos con VRAM limitada: el borrador DSpark de 441 MiB eleva el rendimiento medido de 197,4 a 310,6 tok/s en el benchmark del autor, útil cuando la latencia perceptible importa.
- Pruebas de cuantización y evaluación de motores de inferencia: el artefacto es un caso concreto de INT4-g32 para expertos combinado con INT8 para capas densas, útil para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base.
- Procesamiento de texto bilingüe inglés-chino: el soporte declarado de ambos idiomas permite tareas de resumen, traducción o generación en esos dos idiomas.
- Investigación sobre decodificación especulativa con borradores pequeños: la configuración concreta (`block=7`, `taps=[1,7,13,19,25]`, `markov_rank=256`) y la tasa de aceptación medida (61,9 %) sirven como referencia reproducible en pruebas de aceptación de borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye mediciones de rendimiento de inferencia del autor en una RX 9070 XT (`gfx1201`) con caché KV en BF16:

| Carga de trabajo | Resultado |
|---|---|
| Decodificación AR, contexto corto (31 tokens) | 197,4 tok/s (5,07 ms/token) |
| Decodificación DSpark (`prime_py`, 79 tokens, 61,9 % de aceptación, verificación 11,21 ms) | 310,6 tok/s (3,22 ms/token, 3,16 tokens por ronda) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base ocupa 8,70 GiB y el borrador 441,21 MiB en disco; la model card indica que cabe cómodamente en 16 GB de VRAM (RX 9070 XT) sin desbordamiento.
- GPU recomendadas: RX 9070 XT (`gfx1201`, 16 GB), probada; Radeon AI PRO R9700 (`gfx1201`, 32 GB), compatible a nivel binario pero no probada según el autor.
- GPU de consumo: sí, el caso de referencia es una GPU de consumo AMD RDNA 4 con 16 GB. No se menciona compatibilidad con GPU NVIDIA ni con ROCm fuera de `gfx1201`.
- Opciones de despliegue: exclusivamente el motor Loom (`loom_run.exe` para CLI y `loom_serve.exe` para HTTP), distribución `loom-0.0.2-alpha-windows-x64-gfx1201.zip`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.loom`.
- Latencia y throughput: 5,07 ms/token en AR y 3,22 ms/token con DSpark según las mediciones del autor en RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Loom (esta ficha) | 15 B totales, 2,5 B activos | No especificada (ejemplo a 4096) | Apache 2.0 | `.loom`, motor Loom, Windows x64, `gfx1201` |
| openbmb/MiniCPM5-15B-A2.5B | 15 B totales, 2,5 B activos | No disponible | Apache 2.0 | Pesos originales de OpenBMB; formatos de despliegue no detallados |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | Modelo borrador de 5 capas | No disponible | Apache 2.0 | Pesos originales de OpenBMB |
| Otras conversiones cuantizadas de MiniCPM5 | 15 B totales, 2,5 B activos | No disponible | Apache 2.0 (modelo base) | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a OpenBMB y se publica como versión `0.0.2-alpha`.
- El borrador DSpark está vinculado por UUID al fichero base `minicpm5-15b-a2.5b-i4.loom` y no funciona con otras builds `.loom`.
- El fichero base se empaquetó con `--no-checksums`, sin CRC32C interno; la integridad debe verificarse con `SHA256SUMS.txt`.
- Solo se ha probado en Windows x64 con RX 9070 XT (`gfx1201`); RDNA 4 de 32 GB es compatible pero no está probado, y no hay datos de otras arquitecturas de GPU.
- El formato `.loom` requiere el motor Loom; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp o TGI.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- No hay benchmarks de calidad publicados, por lo que el impacto de la cuantización INT4/INT8 en precisión no está cuantificado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones al respecto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución a OpenBMB y el aviso de modificación del fichero `NOTICE`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thenukegun10x/MiniCPM5-15B-A2.5B-Loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo borrador DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Motor Loom (repositorio): https://github.com/Thenukegun10x/Loom
- Releases de Loom v0.0.2-alpha: https://github.com/Thenukegun10x/Loom/releases/tag/v0.0.2-alpha
- Limitaciones conocidas de Loom: https://github.com/Thenukegun10x/Loom#known-limitations
