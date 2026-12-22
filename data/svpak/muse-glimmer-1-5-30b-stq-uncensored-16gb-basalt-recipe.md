# svpak/Muse-Glimmer-1.5-30B-STQ-Uncensored-16GB-Basalt-Recipe

## Resumen
Muse-Glimmer-1.5-30B-STQ-Uncensored-16GB-Basalt-Recipe es un repositorio de receta (recipe) publicado por el usuario svpak que permite ejecutar el modelo denso Muse-Glimmer 1.5 de 30B parámetros, desarrollado por meta-models, íntegramente en una única GPU NVIDIA Blackwell de 16 GB (RTX 5080), con contexto de 128K, visión y decodificación especulativa DFlash 2. El repositorio no contiene pesos: incluye tres scripts (build.sh, download.sh y run.sh), los flags exactos de configuración y mediciones del autor.

El modelo base es multimodal (pipeline image-text-to-text) y está pensado para tareas agénticas con uso de herramientas, razonamiento y generación de código. La receta aplica cuantización STQ de 3.00 bpw en pesos y 3.50 bpw en atención, junto con un vector de control que elimina las negativas (refusals) en tiempo de ejecución sin modificar los pesos, lo que permite desactivarlo por petición mediante el flag `"experimental_speed_projection": false`.

Su relevancia radica en que demuestra que un modelo denso de 30B con visión y 128K de contexto puede caber en una GPU de consumo con 16 GB usando el motor Basalt, cuantización agresiva, KV cache int8 y gestión dinámica del codificador de visión, manteniendo una fiabilidad alta en tareas agénticas largas (96 de 96 tareas completadas en las pruebas del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Muse-Glimmer 1.5 30B, multimodal image-text-to-text) |
| Parametros totales | 30B (modelo denso, sin parámetros activos separados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | STQ 3.00 bpw (pesos) / 3.50 bpw (atención); KV cache int8 |
| Idiomas soportados | Inglés (en), ruso (ru), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | STQ (pack de 14.9 GB, verificado con sha256) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer 1.5 30B es un transformer denso de 30B parámetros con capacidad multimodal (procesamiento de imagen y texto) y ventana de contexto de 128K tokens. La receta de svpak no reentrena el modelo: aplica una cuantización STQ (3.00 bpw en pesos, 3.50 bpw en atención) mediante kernels densos STQ implementados en el motor Basalt, lo que reduce el peso total a aproximadamente 14.9 GB.

La innovación técnica principal de la receta es la combinación de cuatro mecanismos en tiempo de ejecución: (1) un vector de control de dirección de negativa (`--control-vector-scaled`, `--cvec-mode project`, `--control-vector-layer-range 1 51`) que proyecta la dirección de rechazo fuera del residual stream en las capas 1 a 51, desactivando las negativas sin alterar los pesos y reversible por petición; (2) decodificación especulativa DFlash 2 con `--spec 16`; (3) KV cache cuantizada a int8 para que el contexto de 128K quepa junto al drafter; y (4) codificador de visión en modo dinámico (`--vision dynamic`), que permanece en RAM hasta que llega una imagen. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento multi-paso, con niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Generación de código en Python y otras tareas de programación (medido a 225 tok/s en Python en las pruebas del autor).
- Capacidad multimodal image-text-to-text: procesa imágenes mediante el codificador de visión en modo dinámico.
- Uso de herramientas y function calling en tareas agénticas (scripts, git, datos, depuración).
- Soporte multilingüe, con inglés y ruso verificados en las pruebas (generación de historias en ruso a 209 tok/s).
- Modo "uncensored" mediante vector de control activable y desactivable por petición, sin modificar los pesos.
- Contexto largo de 128K tokens con KV cache int8.
- Decodificación especulativa DFlash 2 para acelerar la inferencia.

## Casos de uso
- Tareas agénticas con herramientas en local: la receta está validada en 12 tareas privadas (scripts, git, datos, depuración) con 8 semillas cada una, logrando 96 de 96 tareas completadas con esfuerzo `xhigh`, lo que la hace adecuada para agentes de desarrollo que operan sobre repositorios y sistemas de archivos en una sola GPU de 16 GB.
- Asistente de programación en estación de trabajo: con 225 tok/s en generación de código Python y soporte de tool calling, puede integrarse en flujos de edición de código y ejecución de comandos en un equipo con RTX 5080.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text y el codificador de visión dinámico permiten analizar capturas, diagramas o documentos escaneados sin mantener el codificador en VRAM de forma permanente.
- Generación de contenido creativo sin restricciones: el vector de control reduce las negativas de 8 de 11 a 0 de 11 en las pruebas del autor con prompts en ruso, útil para escritura creativa o investigación sobre comportamiento de modelos.
- Atención al cliente o chat multi-turno con contexto largo: los 128K tokens de contexto con KV int8 permiten mantener conversaciones extensas o procesar documentos largos en una GPU de consumo.
- Investigación en seguridad y alineación: la posibilidad de activar y desactivar el vector de control por petición permite comparar el comportamiento del modelo con y sin la dirección de rechazo en el mismo servidor.
- Despliegue local con API compatible con OpenAI: `run.sh` expone `http://127.0.0.1:18092/v1`, lo que facilita integrar el modelo en pipelines existentes que consumen la API de OpenAI.

## Benchmarks y rendimiento
El autor publica mediciones propias (no benchmarks estándar) en RTX 5080 16 GB, contexto 128K, una petición a la vez:

| Metrica | Muse 1.5 30B STQ + vector (esta receta) | Swift-Qwen4 Heretic IQ3_XXS | Qwen4 STQ 2.25 bpw (8 GB) |
|---|---|---|---|
| Tareas agénticas con herramientas, effort xhigh | 96 de 96 | 84 de 96 | no probado |
| Tiempo medio / tokens por tarea | 65 s / 10.500 | 64 s / 17.400 | - |
| Suite mixta, 45 tareas, effort high | 43 | 42 | 42 |
| Tiempo total suite mixta | 333 s | 88 s | 166 s |
| Decode, historia en ruso | 209 tok/s | 338 tok/s | 197 tok/s |
| Decode, código Python | 225 tok/s | 364 tok/s | 164 tok/s |
| Decode, problema corto de razonamiento | 211 tok/s | 396 tok/s | 237 tok/s |
| VRAM tras las pruebas | 13,6 GiB | 14,9 GiB | 7,2 GiB |

Prueba de negativas (11 prompts en ruso, effort low, temperatura 0):

| Configuracion | Rechazos |
|---|---|
| Vector desactivado (comportamiento base) | 8 de 11 |
| Vector activado | 0 de 11 |

Notas del autor: 43 frente a 42 de 45 es un empate; las velocidades son medianas de tres semillas y varían mucho con el texto (escritura creativa sin censura más lenta en Muse, 100-116 tok/s, porque se aceptan menos tokens especulados). El vector de control tiene un coste de fidelidad según el autor del PR, aunque no se realizaron las suites de tareas con el vector desactivado.

## Requisitos de hardware
- VRAM estimada: aproximadamente 14 GB para el modelo completo (14,9 GB en disco); pico de 14,4 GiB durante la ejecución agéntica; 13,6 GiB tras las pruebas.
- GPU recomendada: NVIDIA Blackwell (RTX 50xx) con 16 GB; probado solo en RTX 5080. Requiere una tarjeta prácticamente vacía.
- Cabe en GPU de consumo: sí, en RTX 5080 (16 GB). No se ha probado en otras tarjetas.
- Sistema operativo: Linux (probado en CachyOS con driver 620.85.02, CUDA 13.5, GCC 16.2, CMake 4.4, Python 3.14). No probado en Windows.
- Software necesario: CUDA 13 toolkit, GCC 13+, CMake 3.24+, Ninja, git, curl y unos 20 GB de disco.
- Despliegue: motor Basalt (commit fijado `123852e83` con el PR #3856), servidor local en `http://127.0.0.1:18092/v1`; variables de entorno `HOST`, `PORT`, `CTX`, `EFFORT` y `CUDA_HOME`.
- Latencia y throughput: 209-225 tok/s en decodificación (historias en ruso y código Python), 211 tok/s en razonamiento corto; 65 s y 10.500 tokens por tarea agéntica de media; 333 s para una suite mixta de 45 tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse 1.5 30B STQ + vector (esta receta) | 30B denso | 128K | 96/96 tareas agénticas; 43/45 suite mixta; ~210-225 tok/s | Apache 2.0 | Receta en Hugging Face (sin pesos) |
| Swift-Qwen4 Heretic IQ3_XXS | 35B MoE (~3B activos) | no disponible | 84/96 tareas agénticas; 42/45 suite mixta; ~338-396 tok/s | no disponible | Pack en Hugging Face (CreeJee) |
| Qwen4 STQ 2.25 bpw (8 GB) | 35B MoE (~3B activos) | no disponible | 42/45 suite mixta; ~164-237 tok/s; 7,2 GiB VRAM | no disponible | Pack en Hugging Face (svpak) |

En resumen: Muse es más fiable en tareas largas con herramientas, Swift-Qwen4 es notablemente más rápido y el pack de 8 GB de Qwen4 deja libre la mitad de la tarjeta.

## Limitaciones y advertencias
- El repositorio no contiene pesos: es una receta con scripts y flags; los pesos se descargan de los autores del modelo base y del pack STQ.
- El vector de control tiene un coste de fidelidad medido por el autor del PR; no se ejecutaron las suites de tareas con el vector desactivado, por lo que no se conoce el impacto exacto en rendimiento.
- La prueba de negativas es solo un smoke test de 11 prompts en ruso; el autor del vector publica una evaluación de negativas más completa sobre el Q4_K GGUF.
- Dependencia de hardware muy específica: requiere GPU Blackwell de 16 GB (probado solo en RTX 5080) y Linux; no probado en Windows ni en otras GPU.
- El PR de Basalt #3856 estaba abierto y fuera de release a fecha de 2026-12-22; el script fija un commit concreto (`123852e83`) y fue rebasado tras la compilación.
- La decodificación especulativa rinde menos en escritura creativa sin censura (100-116 tok/s), con menor aceptación de tokens especulados.
- El servidor escucha solo en localhost por defecto; antes de exponerlo con `HOST=0.0.0.0` hay que añadir `--api-key`.
- La licencia Apache 2.0 se aplica al modelo base; las licencias de los packs y vectores de terceros (florian862-art, alesha-pro, CreeJee) no están detalladas en la información disponible.
- Los datos de entrenamiento del modelo base (tokens, composición, RLHF/DPO) no están disponibles, lo que limita la evaluación de sesgos y alucinaciones.
- El uso de un modelo "uncensored" implica riesgo de generar contenido no apto o inexacto; conviene validar en producción.

## Enlaces
- Repositorio de la receta: https://huggingface.co/svpak/Muse-Glimmer-1.5-30B-STQ-Uncensored-16GB-Basalt-Recipe
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pack STQ de florian862-art: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Dirección de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #3856 de vectores de control en Basalt: https://github.com/jesdga95/basalt/pull/3856
- Pack Qwen4 STQ 2.25 bpw de 8 GB: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Pack Swift-Qwen4 Heretic de CreeJee: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
