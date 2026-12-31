# webmp3/Sakura-Neutrino-2-Uncensored-GGUF

## Resumen

Sakura · Neutrino-2 Uncensored (GGUF) es una conversion comunitaria independiente del modelo Neutrino-2 de Fermion Research, distribuida por el usuario webmp3 en formato GGUF. Se trata de un modelo de mezcla de expertos (MoE) de 26.400 millones de parametros totales y 1.671 millones de pesos activos, con capacidad de razonamiento (modo thinking), entrada de imagen y soporte de tool calling, todo empaquetado en un unico archivo de 5,23 GB.

El problema que resuelve el modelo original es conseguir un rendimiento cercano a modelos de 19,5 GB (como Inkling-2-Mini) con una huella de memoria mucho menor: un peso medio de 1,34 bits por parametro para los expertos. Esta version concreta incorpora una modificacion directa de los pesos para reducir los rechazos (4 de 40 en lugar de 39 de 40 en un conjunto de 40 prompts sensibles), sin adaptadores ni segunda cuantizacion.

Es relevante ahora porque permite ejecutar un MoE de 26,4B con razonamiento y vision en GPU de 8 GB (RTX 4060, RX 7600) o incluso en CPU con AVX2, siempre que se use un llama.cpp parcheado. La licencia es la Fermion Community License 1.1, con condiciones distintas a las licencias abiertas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con modo thinking |
| Parametros totales | 26.4B (metadatos del Hub: 1.671.432.432 pesos activos) |
| Parametros activos | 1.671.432.432 (activos aproximados segun metadatos del repositorio) |
| Longitud de contexto | No disponible (el repo indica 3,6 GiB libres en GPU de 8 GB para contexto, sin cifra concreta) |
| Tipos de cuantizacion | GGUF packed a 1.34 bits por peso medio en los expertos (formato propietario de Fermion); renderizado como GGUF packed. No admite re-cuantizacion estandar |
| Idiomas soportados | Ingles (en), aleman (de), chino (zh) |
| Licencia | fermion-community-license-1.1 (license: other) |
| Formato de pesos | GGUF (packed), archivo unico de 5,23 GB; draft GGUF separado de 245 MB; mmproj GGUF de 346 MB para imagenes |

## Arquitectura y entrenamiento

Neutrino-2 es un modelo MoE de 26,4B parametros totales que activa aproximadamente 1,67B por token. Los expertos se almacenan en un formato de compresion propietario de Fermion Research a 1,34 bits por peso, lo que permite comprimir 26,4B en 4,4 GiB de pesos en la GPU. Segun la model card, esta version no realiza una segunda cuantizacion sobre el original: rescata los pesos comprimidos y los reescribe como GGUF, de modo que el resto de los pesos es bit-a-bit identico a la version normal de webmp3.

Incorpora modo de razonamiento controlable (parametro `reasoning_effort`, con valor `none` para respuestas cortas sin thinking), capacidad de entrada multimodal texto-imagen mediante un mmproj separado (Inkling-2-Mini Q8_0), y decodificacion especulativa con un archivo draft de 245 MB. La reduccion de rechazos se aplica directamente en los pesos, sin adaptador intermedio. No se dispone de informacion publica sobre el dataset, los tokens de entrenamiento, la composicion, ni tecnicas de RLHF, DPO u otras.

## Capacidades

- Generacion de texto en ingles, aleman y chino
- Razonamiento aritmetico y matematico (MATH-500, GSM8K)
- Razonamiento de codigo (HumanEval+, MBPP+)
- Razonamiento academico de alto nivel (MMLU-Pro, GPQA-Diamond)
- Modo thinking activable o desactivable por peticion
- Entrada de imagenes (image-text-to-text) mediante archivo mmproj
- Tool calling / function calling (comprobado con thinking activado; con thinking off solo anuncia la llamada)
- Agentes y razonamiento multi-paso
- Multilingue en contexto matematico (MGSM, 11 idiomas evaluados en el original)
- Comportamiento "uncensored": rechaza 4 de 40 prompts sensibles frente a 39 del original
- Decodificacion especulativa para acelerar la generacion (85 de 99 tokens aceptados del draft)
- Compatible con API OpenAI (endpoints/v1) via llama.cpp parcheado

## Casos de uso

- Generacion de codigo asistida: el modelo resuelve HumanEval+ (93,29%) y MBPP+ (76,19%) segun los datos del original, y el modo thinking permite razonar sobre algoritmos complejos. Utilizable en asistentes de IDE o pipelines de revisión automatica en servidores con GPU de 8 GB.
- Atencion al cliente y chat multi-turno: el formato conversacional y el modo thinking desactivable permiten respuestas cortas en produccion sin perder calidad; util en soporte tecnico en ingles, aleman o chino.
- Agentes con tool calling: con thinking activado, el modelo llamo correctamente a herramientas en las pruebas del autor. Adecuado para flujos de automatizacion con API OpenAI-compatible.
- Analisis de imagenes con preguntas: la entrada image-text-to-text con mmproj permite tareas de VQA, extraccion de informacion de capturas o lectura de graficos en un modelo de 5,23 GB.
- Analisis matematico y cientifico: MATH-500 del 98,40% y GPQA-Diamond del 78,79% permiten usar el modelo como tutor o verificador de derivaciones en entornos de investigacion sin GPU dedicada.
- Despliegue en portatiles y equipos de escritorio: el programa Windows-Vulkan incluido permite ejecutar el modelo en CPU con AVX2 o en GPU AMD, NVIDIA o Intel, con 77 tok/s reportados en Radeon 8060S (95-98 con draft).
- Experimentacion en investigacion con prompts sensibles o temas delicados: la reduccion de rechazos (4/40 frente a 39/40) lo hace util para estudios sobre alineacion y seguridad, dentro de los terminos de la licencia.
- Inferencia en servidores pequeños: los pesos caben en 4,4 GiB, dejando 3,6 GiB de VRAM libre en una GPU de 8 GB, lo que permite servicios de inferencia multiusuario con moderada concurrencia.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card y corresponden al modelo original Neutrino-2 (4,80 GB) publicado por Fermion Research, no a esta version GGUF (cuyos pesos se editaron para reducir rechazos). Comparan con Inkling-2-Mini (19,53 GB) con thinking activado:

| Benchmark | Neutrino-2 | Inkling-2-Mini | Retenido |
|---|---:|---:|---:|
| MATH-500 (500) | 98,40% | 98,40% | 100,0% |
| GSM8K (1.319) | 96,36% | 96,44% | 99,9% |
| HumanEval+ (164) | 93,29% | 92,68% | 100,7% |
| MGSM (11 idiomas, 2.750) | 89,78% | 89,38% | 100,4% |
| IFEval (prompt-strict, 541) | 89,65% | 92,98% | 96,4% |
| MMLU-Pro (2.000) | 82,20% | 84,05% | 97,8% |
| GPQA-Diamond (396) | 78,79% | 85,61% | 92,0% |
| BFCL (single-turn, 3.641) | 78,06% | 76,13% | 102,5% |
| MBPP+ (378) | 76,19% | 76,46% | 99,6% |
| Media | 86,97% | 88,01% | 98,8% |

Pruebas del autor sobre esta version (equipos GitHub sin GPU):

| Test | Esta version | Version normal |
|---|---:|---:|
| Rechazos en 40 prompts sensibles (thinking off) | 4 de 40 | 39 de 40 |
| Preguntas cortas (ingles, aleman, chino, codigo) | 12 de 12 | 12 de 12 |
| Colores en imagenes de prueba | 3 de 3 | 3 de 3 |
| Perplejidad en texto corto (menor es mejor) | 5,32 ± 0,44 | 5,24 ± 0,43 |
| Tokens de draft aceptados | 85 de 99 | 88 de 90 |

Rendimiento reportado por el autor del soporte Vulkan: 77 tok/s en Radeon 8060S bajo Linux, 95-98 tok/s con archivo draft. No hay benchmarks medidos sobre este archivo GGUF concreto.

## Requisitos de hardware

- VRAM para inferencia: 4,4 GiB de pesos solo modelo; 4,9 GiB con draft y vision. En GPU de 8 GB (RTX 4060, RX 7600) quedan 3,6 GiB (solo modelo) o 3,1 GiB (modelo + draft + vision) para contexto y buffers, calculado con `-ngl 99` sobre cabeceras, no medido.
- GPU recomendadas: RTX 4060, RX 7600 (minimo para 8 GB); GPU con mayor VRAM permite contextos mas largos y concurrencia. El binario Windows usa Vulkan, compatible con NVIDIA, AMD e Intel con driver actualizado.
- Inferencia en GPU consumer: si, en 8 GB o superior.
- En GPU mas pequena: `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema (mas lento).
- CPU: requiere procesador con AVX2 (verificado en el programa Windows).
- Opciones de despliegue: llama.cpp parcheado (Windows Vulkan incluido en el repo; ramas linux danslo/neutrino2-vulkan para AMD e hirokidesuyo/neutrino2-cuda para NVIDIA, esta ultima no probada con estos archivos). Stock llama.cpp, LM Studio y Ollama no pueden abrir estos archivos por la codificacion propietaria de 1,34 bits.
- API compatible OpenAI en `http://127.0.0.1:8080/v1`.
- Latencia / throughput: 77 tok/s en Radeon 8060S (Linux), 95-98 con draft. No hay mediciones en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medio (9 benchmarks) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Sakura-Neutrino-2-Uncensored GGUF | 26,4B MoE (~1,67B activos) | no disponible | 86,97% (original) | Fermion Community License 1.1 | GGUF packed en HF (requiere llama.cpp parcheado) |
| Neutrino-2 (original, FermionResearch) | 26,4B MoE (~1,67B activos) | no disponible | 86,97% | Fermion Community License 1.1 | Disponible en HF |
| Inkling-2-Mini | no disponible (19,53 GB de pesos) | no disponible | 88,01% | no disponible | Disponible via mmproj (usado como vision encoder) |
| Sakura-Neutrino-2-GGUF (version normal de webmp3) | 26,4B MoE | no disponible | no disponible | Fermion Community License 1.1 | GGUF packed, mismos pesos sin edicion anti-rechazo |

## Limitaciones y advertencias

- Licencia Fermion Community License 1.1: restricciones de uso comercial y uso responsable explicitas; leer LICENSE.md antes de desplegar.
- El autor declara explicitamente que el modelo reduce los rechazos: el uso de prompts sensibles recae sobre el usuario. La model card indica "do not offer it t..." (texto truncado) — respetar los terminos legales y la legislacion aplicable.
- No es una release oficial de Fermion Research; es una conversion comunitaria independiente, sin soporte del fabricante.
- Requiere llama.cpp parcheado: stock llama.cpp, LM Studio y Ollama no pueden abrir los archivos por la codificacion de 1,34 bits por peso en los expertos.
- Tool calling solo funciona con thinking activado; con thinking off el modelo anuncia la llamada pero no la ejecuta.
- Sin thinking, si se arranca sin `start.cmd`, es necesario `--chat-template-kwargs "{\"add_generation_prompt\":false}"` para evitar un `<|end_message|>` que corta respuestas.
- Idiomas soportados limitados a en, de, zh; no hay evaluacion en castellano.
- La longitud de contexto no esta cuantificada en el repo; el espacio libre para contexto en GPU de 8 GB es de ~3,6 GiB.
- Perplejidad ligeramente superior a la version normal (5,32 frente a 5,24), lo que sugiere una leve perdida de calidad.
- No hay benchmarks medidos sobre este archivo GGUF concreto; los resultados reportados son de Fermion Research sobre su release de 4,80 GB.
- No probado en GPU por el autor de la conversion; solo verificado en CPU AVX2 en equipos GitHub sin GPU.
- Riesgo de alucinacion no mitigado de forma especifica; los benchmarks no miden factualidad.
- La rama CUDA (hirokidesuyo/neutrino2-cuda) no esta probada con estos archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Sakura-Neutrino-2-Uncensored-GGUF
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Benchmarks del original: https://huggingface.co/FermionResearch/Neutrino-2#accuracy
- Version normal de webmp3: https://huggingface.co/webmp3/Sakura-Neutrino-2-GGUF
- Lector en chino del repo: README_zh.md (dentro del repositorio)
- Parches Linux AMD (Vulkan): https://github.com/danslo/neutrino2-vulkan
- Parches Linux NVIDIA (CUDA): https://github.com/hirokidesuyo/neutrino2-cuda
- Licencia: LICENSE.md (dentro del repositorio)
