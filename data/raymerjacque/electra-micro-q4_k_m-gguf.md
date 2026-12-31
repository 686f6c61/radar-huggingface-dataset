# raymerjacque/Electra-Micro-Q4_K_M-GGUF

## Resumen

Electra-Micro V9 es un modelo multimodal de tipo image-text-to-text publicado por el usuario `raymerjacque` en Hugging Face, orientado a la distribucion MakuluLinux y a su sistema operativo asistido por IA (AI-OS, con nombre en clave Rift). Se presenta como un modelo de borde de ~1.7B a 2.0B parametros que combina vision, OCR, texto, voz y llamada a herramientas, con el objetivo declarado de ejecutarse integramente en VRAM de GPUs de 2 a 4 GB.

El artefacto distribuido es una cuantizacion GGUF Q4_K_M (`Electra-Micro-Q4_K_M.gguf`, 1,02 GiB) acompanada de un proyector multimodal en F16 (`mmproj-Electra-Micro-F16.gguf`, 361,4 MiB). Los metadatos del Hub registran 1.728.801.600 parametros totales. La model card describe un pipeline de post-entrenamiento en tres fases (SFT, DPO y GRPO/RLVR) sobre un modelo base pequeno con torre de vision congelada.

Resulta relevante por su encuadre en despliegue local extremo en Linux: automatizacion de escritorio por voz, enrutado de busquedas web, inspeccion de capturas de pantalla y OCR, y generacion de codigo ejecutable, todo con un modelo que cabe en GPUs de gama baja. Conviene senalar, no obstante, que la model card presenta contradicciones en la identificacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision congelada + proyector + nucleo de lenguaje); arquitectura interna detallada no disponible |
| Parametros totales | 1.728.801.600 (metry datos Hub); la model card lo denomina modelo de 2.0B |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M para el nucleo de lenguaje; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (`Electra-Micro-Q4_K_M.gguf`, `mmproj-Electra-Micro-F16.gguf`) |

## Arquitectura y entrenamiento

El artefacto es un GGUF cuantizado en Q4_K_M de un modelo multimodal con dos componentes separados: un nucleo de lenguaje y razonamiento de 1,02 GiB y un codificador de vision F16 de 361 MiB. Durante el post-entrenamiento, segun la model card, la torre de vision y el proyector multimodal permanecieron estrictamente congelados, de modo que el proyector F16 se hereda bit a bit de la version V7.

El pipeline descrito consta de tres fases. La primera es un SFT con 1.732 ejemplos (86,6% de replay de V7 y 229 filas nuevas, mas 17 de canario, para la compilacion 1.0.0.324 de AI-OS), con LoRA de rango 32, `lora_alpha=64`, tasa de aprendizaje 1,2e-4, 3 epocas y perdida media por muestra restringida al asistente. La segunda se divide en DPO con 572 pares de preferencias, orientado a evitar fugas de herramientas de voz hacia CLI o chat, y refuerzos de seguridad ante comandos destructivos. La tercera es RLVR mediante GRPO sobre 647 prompts deduplicados con recompensas de ejecucion de Python aislado, calificacion numerica, verificacion de esquemas de herramientas y seguridad en Linux. La exportacion se realizo fusionando en `torch.float16` antes de la conversion F16 a Q4_K_M.

Existe una discrepancia importante: la model card declara que el modelo se construye sobre `LiquidAI/LFM3-VL-2B`, mientras que los metadatos del Hub indican como modelo base `ibm-granite/granite-4.0-h-tiny`. La informacion disponible no permite resolver cual es correcta.

## Capacidades

- Generacion de texto y razonamiento conversacional, con soporte de rutas de razonamiento paso a paso.
- Vision y OCR: inspeccion de capturas de pantalla, interfaces de usuario y texto en imagenes mediante el pipeline `image-text-to-text`.
- Llamada a herramientas (tool calling) con esquemas JSON estrictos, incluido enrutado de `web_search` y herramientas de terminal (`ai_terminal`).
- Control de escritorio por voz: la model card menciona un enrutador de 93 herramientas agrupadas en dominios (personalizacion, control de energia, hardware, salud del sistema, multimedia, temporizadores, memoria personal, contexto de pantalla, cuentas en linea, fondos de pantalla).
- Voice Coder 2.0: 17 herramientas de trabajador con llamadas por lotes, pruebas HTTP, inspeccion de SQLite, generacion de imagenes, Git, terminal y `ask_user`, con planificacion de tipo Architect y aseguramiento de calidad visual.
- Automatizacion de CLI y DevOps en Debian, Ubuntu, Arch, Fedora, openSUSE, NixOS y contenedores Docker o Podman.
- Codigo ejecutable y matematicas, con filas verificadas en ejecucion real.
- Soporte de modo de etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio controlado por voz: el modelo enruta ordenes habladas a un catalogo de 93 herramientas agrupadas por dominio y emite respuestas habladas concisas; su tamano reducido permite mantenerlo residente en VRAM junto al resto del entorno grafico.
- Automatizacion de terminal en produccion: genera y corrige comandos de Linux con flags canonicos y recuperacion ante codigos de salida distintos de cero, util como capa de sugerencia en scripts de administracion.
- Inspeccion de capturas de pantalla y OCR en soporte tecnico: el proyector multimodal F16 procesa imagenes para extraer texto y diagnosticar estados de interfaz sin salir del equipo local.
- Enrutado de busquedas web en flujos de agentes: la model card reporta 58/65 en la suite de enrutado con cero falsos positivos en consultas locales, lo que permite decidir cuando lanzar una busqueda y cuando responder con conocimiento local.
- Generacion de codigo con ejecucion verificada: el entrenamiento RLVR con ejecucion aislada de Python y las 37 filas de codigo verificadas en vivo lo hacen adecuado para asistentes de codigo de proposito general en entornos con poca VRAM.
- Operaciones DevOps y contenedores: soporte declarado para Docker y Podman junto con administracion de paquetes en varias distribuciones, util en asistentes de incidentes que proponen comandos de remediacion.
- Flujos conversacionales de bajo coste: con 3.891 descargas registradas y un peso de 1,02 GiB, es viable distribuirlo en imagenes de sistema o en equipos de escritorio modestos.

## Benchmarks y rendimiento

La model card publica resultados propios medidos en una AMD Radeon RX 5500M de 4 GB con `llama.cpp b12999-vulkan`, en un conjunto de 566 pruebas. No son benchmarks academicos estandar y no parecen comparables con MMLU, HumanEval o GSM8K.

| Suite | V7 | V9 |
|---|---:|---:|
| Tool calling (/50) | 49 (98%) | 50 (100,0%) |
| Comandos Linux y sandbox (/50) | 45 (90%) | 46 (92,0%) |
| Agentes y recuperacion de errores (/50) | 40 (80%) | 42 (84,0%) |
| Razonamiento, matematicas e IFEval (/50) | 43 (86%) | 40 (80,0%) |
| Chat general y conocimiento Linux (/50) | 49 (98%) | 46 (92,0%) |
| Codigo ejecutable (/50) | 38 (76%) | 41 (82,0%) |
| Vision y OCR (/50) | 49 (98%) | 48 (96,0%) |
| Nucleo de 350 pruebas con vision | 313 (89,4%) | 313/350 (89,4%) |
| Enrutado de `web_search` (/65) | 64 (98,5%) | 58/65 (89,2%) |
| Conocimiento en vivo (/20) | 16 (80%) | 15/20 (75,0%) |
| Voice OS heredado y anti-fuga (/50) | 49 (98,0%) | 49/50 (98,0%) |
| Suite AI-OS 1.0.0.324 (/48) | no disponible | 47/48 (97,9%) |

La model card reporta una velocidad de 86 a 95 tokens por segundo en la configuracion AMD RX 5500M 4 GB con Vulkan. El desglose completo de la suite AI-OS no aparece en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos (1,02 GiB de nucleo Q4_K_M mas 361,4 MiB de proyector F16) cabe integramente en GPUs de 2 a 4 GB, segun la model card. El espacio de cache KV no se cuantifica en la informacion proporcionada.
- GPU recomendadas: la model card cita AMD RX 5500M de 4 GB como referencia de medida; no se detallan GPU NVIDIA ni de datacenter.
- Cabida en GPU de consumo: si, en tarjetas de 4 GB o superiores; no se especifica el comportamiento en GPUs integradas.
- Opciones de despliegue: `llama-server` con `--jinja -fa on -ngl 99 -ctk q8_0 -ctv q8_0 -c 16384` y `--mmproj`; compatible con endpoints (`endpoints_compatible`). vLLM, Ollama o TGI no aparecen en la informacion disponible.
- Latencia y rendimiento: 86 a 95 tok/s declarados en AMD RX 5500M con `llama.cpp b12999-vulkan`; la suite AI-OS de 48 pruebas se ejecuta en 59,4 s segun la model card. No se publica latencia para NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Electra-Micro V9 (Q4_K_M) | 1.728.801.600 | no disponible | lfm1.0 | GGUF en Hugging Face | Vision, OCR, voz y tool calling |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | citado como base | Cualquier dato adicional no disponible |
| ibm-granite/granite-4.0-h-tiny | no disponible | no disponible | no disponible | citado como modelo base en metadatos Hub | Cualquier dato adicional no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Contradiccion en el modelo base: la model card indica `LiquidAI/LFM3-VL-2B` y los metadatos del Hub indican `ibm-granite/granite-4.0-h-tiny`. Esto afecta a la trazabilidad, a las obligaciones de licencia y a la comparabilidad de resultados.
- Licencia: el campo del Hub declara `license: other` con `license_name: lfm1.0`, que corresponde a la licencia del modelo base citado en la model card. Las condiciones exactas de uso comercial no aparecen en la informacion disponible y deben verificarse antes de un despliegue productivo.
- Idiomas: el campo de idiomas no esta disponible, por lo que no hay garantia de calidad multilingue. La documentacion se centra en ingles.
- Evaluacion no estandar: los benchmarks son suites propias del autor sobre casos concretos de Linux y voz. No hay resultados en MMLU, HumanEval o GSM8K que permitan contextualizar el rendimiento fuera de ese dominio.
- Regresiones respecto a V7: la model card reporta caidas en razonamiento y matematicas (-3), chat general (-3) y enrutado de `web_search` (-6). La mejora en la suite AI-OS no compensa esas caidas en todos los dominios.
- Riesgo de alucinacion y fugas de herramientas: el propio pipeline incluye una fase DPO para evitar que las herramientas de voz o `say=` se filtren en entornos de CLI y chat. Es una mitigacion declarada, no una garantia; conviene validar en produccion.
- Seguridad operativa: el modelo genera comandos de terminal y ejecuta logica de agente. Se recomienda sandbox obligatorio y confirmacion humana para operaciones destructivas, especialmente fuera del entorno MakuluLinux previsto.
- Repositorio: 1 like y un autor individual; el repo ocupa 7,0 GB. No se documenta mantenimiento continuado ni soporte de terceros.
- Tecnicas cuantitativas y comportamiento en hardware NVIDIA, asi como el maximo de contexto real, no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Q4_K_M-GGUF
- Modelo base citado en la model card: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo base citado en los metadatos del Hub: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Otros enlaces (paper, blog, repositorio, demo): no disponible en la informacion proporcionada.
