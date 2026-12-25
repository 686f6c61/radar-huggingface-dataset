# WaveCut/Edge0-120B-NVFP4-NInfer-v3

## Resumen

WaveCut/Edge0-120B-NVFP4-NInfer-v3 es una conversion al runtime propietario NInfer (formato v4) del modelo Edge0-120B-NVFP4, un modelo de mezcla de expertos (MoE) de 120.000 millones de parametros que Edge0 construyo sobre Qwen3.8-Flash-Next. El modelo lee texto, imagenes y video, y soporta invocacion de herramientas. WaveCut publica esta version optimizada para su motor de inferencia NInfer-all, que solo funciona en GPUs NVIDIA con CUDA.

La arquitetura es un transformer MoE con 48 capas, 512 expertos enrutados por capa agrupados en 8 grupos, y un espacio latente de 1.280 dimensiones para la computacion de los expertos (con proyeccion desde 2.560 dimensiones del modelo). Los pesos estan cuantizados en NVFP4 (punto flotante de 4 bits de NVIDIA) y el repositorio incluye la torre de vision, el bloque MTP (multi-token prediction) para decodificacion especulativa y una tabla N-gram externa requerida para el funcionamiento.

Es relevante porque demuestra que un MoE de 120B puede ejecutarse en una unica GPU consumer de 24 GB si los expertos rutados residen en RAM del host, y en una GPU de 48 GB si todos los expertos caben en VRAM. El modelo se distribuye bajo la licencia Edge0 Community Model License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (latent MoE), 48 capas, 512 expertos rutados en 8 grupos, proyeccion latente 2560 -> 1280 |
| Parametros totales | aproximadamente 120B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | soportada hasta 65.536 tokens segun las pruebas del autor (ejemplos con `--max-context 32768`) |
| Tipos de cuantizacion | NVFP4 (pesos), tabla N-gram en FP8 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4); un solo archivo de 39,57 GiB con torre de vision y bloque MTP |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos latente: cada una de las 48 capas tiene 512 expertos rutados en 8 grupos, y los codificadores/decodificadores de cada grupo proyectan entre las 2.560 dimensiones del modelo y las 1.280 dimensiones en las que calculan los expertos. Esta compresion latente reduce el coste computacional y de memoria de los expertos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

Innovaciones tecnicas destacables incluyen el uso de NVFP4 para cuantizar todos los pesos, lo que permite que el archivo completo ocupe 39,57 GiB, y la decodificacion especulativa con bloques MTP (multi-token prediction) controlada por los parametros `--spec mtp --draft-tokens 3 --draft-min-p 0.5`. Tambien emplea una tabla N-gram externa de decodificacion especulativa (FP8, 48,38 GiB, o IQ4_NL, 26,92 GiB) que el engine lee desde disco. El modelo base es Edge0-120B-NVFP4 (revision 8f3128952206). El autor advierte de un defecto en versiones previas de los codificadores/decodificadores publicado el 16 de noviembre de 2026, que provocaba errores en tareas de agentes y conversaciones largas con tool calls; la version actual los sustituye.

## Capacidades

- Generacion de texto y razonamiento en modalidad base (image-text-to-text).
- Comprension de imagenes y video mediante la torre de vision (add flag `--vision`, 0,9 GB de VRAM adicional).
- Invocacion de herramientas (tool calling / function calling), segun indica el autor que el modelo "calls tools".
- Agentes y razonamiento multi-paso: el autor menciona que el defecto anterior se manifestaba en "agent work" y conversaciones largas con tool calls, lo que indica soporte de agentes.
- Decodificacion especulativa con bloques MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Requiere exclusivamente el runtime NInfer-all (Linux o Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`).

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo soporta hasta 65.536 tokens de contexto, lo que permite mantener conversaciones multi-turno extensas e intercalar tool calls (consulta de pedidos, cambios de reserva) sin perder el hilo.
- Agentes de automatizacion de escritorio o navegador: el modelo invoca herramientas y puede ejecutarse en una GPU de 24 GB con expertos en RAM, lo que lo hace viable para pilotos locales de agentes que necesitan razonamiento multi-paso.
- Generacion de codigo asistida en produccion: el soporte de tool calling permite integrarlo en pipelines que consultan documentacion, ejecutan tests o aplican parches dentro de un flujo CI/CD, si se integra el runtime NInfer-all en el entorno.
- Analisis de imagenes y video en local: la torre de vision integrada permite clasificar, describir y responder preguntas sobre contenido visual sin enviar datos a servicios externos, con un sobrecoste de 0,9 GB de VRAM.
- Investigacion sobre MoE y decodificacion especulativa: el modelo sirve como banco de pruebas para estudiar el impacto de la cuantizacion NVFP4, la residencia de expertos (host vs disco vs GPU) y los bloques MTP en tareas reales de agentes.
- Despliegue coste-eficiente en una sola GPU consumer: en una tarjeta de 24 GB con expertos en RAM o disco, el modelo permite evaluar un MoE de 120B en un unico nodo sin cluster, por ejemplo para prototipos de chat con vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado se refiere a la velocidad de generacion con la release 2026-12-24.3 de NInfer-all, contexto de 65.536 tokens y una peticion greedy a la vez, pero el texto de la model card esta truncado y no incluye la cifra final. Un dato indirecto: usar la tabla N-gram IQ4_NL en lugar de la FP8 empeora la perplejidad en un 0,47%.

## Requisitos de hardware

- VRAM estimada: unos 41 GB antes de contar el contexto si todos los expertos residen en la GPU (tarjeta de 48 GB). En tarjeta de 24 GB con expertos en RAM del host, se requiere reservar aproximadamente 34,0 GB de memoria del host y el modelo completo en disco; en modo disco solo se necesita espacio en disco para el archivo de 39,57 GiB mas la tabla N-gram.
- Torre de vision: 0,9 GB adicionales de VRAM cuando se activa `--vision`.
- Tabla N-gram: se lee desde disco (16 filas por token), no consume VRAM; ocupa 48,38 GiB en FP8 o 26,92 GiB en IQ4_NL.
- GPU recomendadas: una GPU NVIDIA con CUDA de 48 GB (por ejemplo, A6000 o L40S) para todos los expertos en GPU; una GPU de 24 GB (RTX 4090, A10, L4) con expertos en RAM del host o en disco.
- Opciones de despliegue: exclusivamente NInfer-all (binarios Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor reporta pruebas con `ninfer-serve` a 65.536 tokens de contexto y una peticion greedy a la vez, pero la cifra concreta no aparece en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Edge0-120B-NVFP4-NInfer-v3 | aproximadamente 120B (MoE, 48 capas, 512 expertos) | hasta 65.536 tokens | edge0-community-model-license-1.0 | NInfer-all (propietario) | Hugging Face, 306 descargas |
| Edge0/Edge0-120B-NVFP4 | aproximadamente 120B (MoE) | no disponible | edge0-community-model-license-1.0 | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face (base del Edge0) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: el formato `.ninfer` v4 no se carga en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a un proyecto mantenido por un unico autor que solicita patrocinio para pagar sus alquileres de GPU.
- Repositorio con 85,0 GB: al archivo principal de 39,57 GiB se suman la tabla N-gram de 48,38 GiB y los archivos de versiones anteriores que el autor mantiene por compatibilidad con lanzadores antiguos; el espacio en disco puede superar los 100 GB si se descargan todas las variantes.
- Defecto conocido en versiones previas de los codificadores/decodificadores (16 de noviembre de 2026) que se manifestaba en tareas de agentes y conversaciones largas con tool calls; es obligatorio usar la revision actual.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; al estar construido sobre Qwen3.8-Flash-Next, hereda los sesgos del modelo base, pero no se documentan.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue concreto.
- Licencia Edge0 Community Model License 1.0: las condiciones de uso comercial no aparecen detalladas en la informacion proporcionada; conviene revisar el archivo LICENSE antes de un despliegue en produccion.
- El autor pide financiacion para mantener la infraestructura de pruebas de NInfer-all; la continuidad del proyecto no esta garantizada.
- La model card esta truncada en la seccion de velocidad, por lo que no hay cifras de throughput verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-NVFP4
- Modelo base (revision 8f3128952206): https://huggingface.co/Edge0/Edge0-120B-NVFP4/tree/8f3128952206084a1ab7d7ae2344dd34e97faa98
- Discusion sobre el defecto de los codificadores: https://huggingface.co/Edge0/Edge0-120B-NVFP4/discussions/3
- Modelo base del Edge0 (Qwen3.8-Flash-Next): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos NInfer v4: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-all/blob/main/Edge0-120B-NVFP4-ninferall-v4.ninfer
- Tabla N-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla N-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-24.3: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Guia de configuracion Edge0: https://iamwavecut.github.io/ninfer-all/docs/edge0.html
- Contacto del autor para patrocinios: https://selit.ski/#contact
