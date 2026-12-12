# thammegowda/Inkling-2-Mini-pi-adapted-vq3dc

## Resumen

Inkling-2-Mini-pi-adapted-vq3dc es un checkpoint cuantizado del modelo multimodal Inkling-2-Mini de Thinking Machines, adaptado mediante LoRA para uso como agente de codificacion y empaquetado en el formato propietario `kidi-inkling2-vq3d-compact-v2` del motor de inferencia Kidi. Lo publica el desarrollador thammegowda como artefacto listo para ejecutar sin recuantizacion local, reduciendo los pesos base de 19,5 GB a un unico fichero safetensors de 8,18 GiB.

El modelo combina una arquitectura MoE con atencion densa, torre de vision y una adaptacion LoRA fusionada (`r=32`, `lora_alpha=64`, escala 2.0) sobre las proyecciones de atencion de las 24 capas. Esta adaptacion, entrenada sobre el dataset UltraTerminal, reduce las llamadas a herramientas entre un 22% y un 33% y los tokens de salida entre un 38% y un 40% en benchmarks agenticos respecto al modelo base.

Su relevancia practica reside en que permite ejecutar un agente de codificacion multimodal con vision (inspeccion de capturas de Playwright, diffs de UI) en hardware de consumo, con una cache KV extremadamente compacta (~6,0 KiB/token) que posibilita sesiones de hasta ~350K tokens en 11-12 GiB de RAM/VRAM totales. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo en bucle (looped-core), atencion densa y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | ~350K tokens (con cache KV vq3d en ~11-12 GiB) |
| Tipos de cuantizacion | VQ3D (expertos MoE capas 6-17), VQ4D (capas 0-5 y 18-23), Q4-g32-MSE (atencion densa, embeddings, LM head, vision), BF16/FP32 (routers, norms, convoluciones, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unico fichero, formato `kidi-inkling2-vq3d-compact-v2`) + `mtp.safetensors` para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, una arquitectura MoE con un nucleo en bucle (layers 6-17) y capas prelude y tail (0-5 y 18-23). Sobre el se fusiono el adaptador LoRA de harness-hub/Inkling-2-Mini-pi-adapted, entrenado sobre el dataset harness-hub/UltraTerminal, que modifica las 96 matrices de proyeccion de atencion (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`) en las 24 capas. La fusion se realizo en FP32 y se convirtio a BF16 con redondeo round-to-nearest-even.

La cuantizacion utiliza tres esquemas diferenciados: VQ3D (codebook 3D de 256 entradas con rotacion de Hadamard) para los expertos del nucleo en bucle, VQ4D (codebook 4D de 256 entradas) para preservar la fidelidad de las capas de entrada y salida, y Q4-g32-MSE (INT4, grupo 32, escalas F16) para atencion densa, embeddings, LM head y la torre de vision. Los routers, normas y convoluciones cortas permanecen en BF16/FP32 sin cuantizar. La torre de vision completa (140 proyecciones lineales) se empaqueta en Q4 y se ejecuta directamente en ese formato, ocupando 174,3 MiB frente a 607 MiB en BF16.

El checkpoint incluye `mtp.safetensors` para decodificacion especulativa multi-token (`--mtp`) en Kidi sobre Apple Metal, y admite una cache KV en VQ3D con escalas F16 y rotacion de Hadamard que reduce el coste por token a ~6,0 KiB (aproximadamente 5 veces menos que BF16).

## Capacidades

- Generacion de texto y razonamiento multi-paso para tareas agenticas.
- Generacion y edicion de codigo, con soporte para tareas autonomas de un solo disparo.
- Vision: procesamiento de imagenes y texto (pipeline image-text-to-text), incluyendo capturas de pantalla de paginas web, capturas de Playwright y diffs de UI.
- Tool calling / function calling optimizado mediante el adaptador `pi`, con reduccion de llamadas a herramientas del 22-33%.
- Ejecucion de agentes con contexto largo (~350K tokens) para sesiones de codificacion prolongadas.
- Decodificacion especulativa multi-token (MTP) en Apple Metal.
- Integracion con servidor compatible con OpenAI (`kidi serve`).
- Interfaz de terminal (TUI) y entorno web tipo IDE con arbol de ficheros, editor CodeMirror, visor de diffs y terminal integrada.
- Control de esfuerzo de razonamiento en vivo (`/set effort high`).
- Soporte de MCP (Model Context Protocol) segun la interfaz web de Kidi.

## Casos de uso

- Agente de codificacion en terminal: ejecutar `kidi agent` sobre un workspace para tareas como resumir la arquitectura de un repositorio y lanzar la suite de tests; el contexto de ~350K tokens permite mantener el estado del proyecto durante sesiones largas.
- Revision de cambios de interfaz: usar la torre de vision Q4 para inspeccionar capturas de Playwright y diffs de UI, comparando estados visuales antes y despues de un cambio sin salir del flujo del agente.
- Automatizacion de tareas autonomas en CI: invocar `kidi agent -p "<tarea>"` en modo one-shot para ejecutar tareas de refactorizacion o diagnostico dentro de pipelines, aprovechando la reduccion de tokens de salida del adaptador `pi`.
- Servidor de API compatible con OpenAI: desplegar `kidi serve` en un puerto local para exponer el modelo a herramientas existentes que consuman la API de OpenAI, con precision `vq3d` y cache compacta.
- Asistente de desarrollo en equipo sobre hardware de consumo: ejecutar el modelo en una GPU consumer o Apple Silicon con 11-12 GiB de RAM/VRAM, habilitando prototipado local sin dependencia de la nube.
- Entorno web de desarrollo asistido: lanzar `kidi agent --web` para trabajar con arbol de ficheros, editor, visor de diffs y terminal integrada, ajustando modelo, precision y esfuerzo en caliente.
- Analisis de repositorios con contexto masivo: cargar un proyecto completo en la ventana de contexto gracias a la cache KV VQ3D de ~6,0 KiB/token para responder preguntas sobre el codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta mejoras relativas del adaptador `pi` frente al modelo base en benchmarks agenticos: reduccion de llamadas a herramientas del ~22-33% y de tokens de salida del ~38-40%.

## Requisitos de hardware

- VRAM/RAM estimada: ~11-12 GiB totales para contexto de ~350K tokens con cache KV `vq3d`; el checkpoint en disco ocupa 8,18 GiB (8,01 GiB LLM + 174 MiB vision).
- GPU recomendadas: NVIDIA con CUDA 13+ (compilacion `make release-cuda`); Apple Silicon con Metal; CPU como fallback.
- Cabe en GPU consumer: si, en tarjetas con 12 GiB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) y en equipos Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: motor Kidi (binario C++23 unico, sin PyTorch ni stack Python ML), con modos `kidi agent`, `kidi agent --web` y `kidi serve` (API compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta soporte de decodificacion especulativa MTP en Apple Metal para acelerar la generacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Formato propietario: el checkpoint solo es cargable por el motor Kidi (`kidi-inkling2-vq3d-compact-v2`); no es directamente utilizable en vLLM, llama.cpp, Ollama u otros runners.
- Idiomas soportados no documentados: no se especifica cobertura multilingue, por lo que el rendimiento fuera del ingles es incierto.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; como modelo generativo, es susceptible de inventar APIs, rutas o resultados de tests.
- Sesgos: no se documentan analisis de sesgo ni composicion del dataset de entrenamiento (UltraTerminal) mas alla de su nombre.
- Parametros totales y activos no publicados: dificulta estimar coste computacional teorico y comparar con alternativas.
- Dependencia de toolchain: requiere compilacion con CUDA 13+ para NVIDIA o instalacion via pip con extras `[hf]` para Apple/CPU; la ruta CUDA exige clonar con submodulos y compilar.
- Compatibilidad de cuantizacion: la calidad de VQ3D/VQ4D en los expertos MoE puede degradar tareas de precision numerica alta; no se publican metricas de perdida por cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y del dataset UltraTerminal de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thammegowda/Inkling-2-Mini-pi-adapted-vq3dc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Dataset de adaptacion: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Repositorio del motor Kidi: https://github.com/thammegowda/kidi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
