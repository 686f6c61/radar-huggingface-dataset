# raymerjacque/electra-micro-experimental

## Resumen

Electra-Micro V8 Experimental es un modelo multimodal de tipo imagen-texto y texto-voz desarrollado por el usuario raymerjacque para el proyecto MakuluLinux AI-OS (build 1.0.0.324), con identificador en el Hub `raymerjacque/electra-micro-experimental`. Se trata de una build de evaluacion experimental, separada del modelo de produccion `Electra-Micro-Q4_K_M-GGUF`, construida sobre la version V7 (que segun el autor mantiene un 93,4 % de replicacion sobre V7) y orientada a tareas de sistema operativo, vision, OCR, control de herramientas y "voice coder".

El modelo tiene aproximadamente 1.728.801.600 parametros (unos 1,73B, aunque el titulo de la model card indica 2.0B) y se distribuye en formato GGUF con cuantizacion Q4_K_M (~1,02 GiB) mas un proyector multimodal separado `mmproj` en F16 (~361 MiB). Su interes principal reside en que integra directamente en los pesos un system prompt de voz, listas de herramientas acotadas por dominio (93 herramientas de las builds 295-324 de AI-OS) y un agente de generacion de codigo con 17 herramientas de worker, lo que permite desplegar un asistente de escritorio Linux multimodal con llama.cpp en hardware de consumo.

La ficha se basa unicamente en los metadatos del Hub y en la model card; no hay paper, benchmarks publicados ni descargas registradas (0 descargas, 0 likes en la fecha de creacion), por lo que debe tratarse como una build experimental sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `image-text-to-text`; multimodal con proyector `mmproj` F16) |
| Parametros totales | 1.728.801.600 (~1,73B; la model card rotula "2.0B") |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (pesos) y F16 (proyector multimodal `mmproj`) |
| Idiomas soportados | No disponibles |
| Licencia | `other`, con nombre `lfm1.0` (LFM 1.0) |
| Formato de pesos | GGUF (repo de 1,5 GB) |
| Pipeline | image-text-to-text |
| Artefactos | `electra-micro-experimental-Q4_K_M.gguf` (~1,02 GiB) y `mmproj-electra-micro-experimental-F16.gguf` (~361 MiB) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna mas alla de su naturaleza multimodal imagen-texto con proyector separado (`mmproj`), lo que es compatible con un encoder visual acoplado a un modelo de lenguaje decodificador. Los metadatos del Hub indican ~1,73B de parametros totales, aunque la model card lo titula "V8 Experimental (2.0B Multimodal Vision + Text + Voice OS 324 + Voice Coder 2.0)"; esta discrepancia no se aclara en la documentacion.

En cuanto al entrenamiento, las etiquetas y la model card citan tecnicas de RL sobre verificabilidad (RLVR) y GRPO, ademas de una fase de ajuste sobre la version V7 del modelo (el autor reporta un 93,4 % de "V7 replay"). El entrenamiento se centra en capacidades muy especificas del proyecto: el system prompt exacto de voz de produccion (`VOICE_OS_SYSTEM_PROMPT` y `VOICE_CHAT_SYSTEM_PROMPT`), listas de herramientas acotadas por dominio generadas desde `router.py`, y un conjunto de correcciones puntuales de "debilidades V7" como la lectura correcta de `df -h` (`Avail` frente a `Used`), `systemctl enable --now`, `systemctl --user status`, `dpkg -S`, composiciones `tail -n +2 | cut -d',' -f2` y snippets de Python ejecutables. No se detallan volumenes de tokens, composicion del dataset, ni si hubo fases de DPO o RLHF adicionales.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla orientada a system prompt.
- Comprension de imagen y OCR, a traves del proyector multimodal F16 y el pipeline `image-text-to-text`.
- Tool calling extensivo: 93 herramientas integradas de AI-OS (control de UI RiftDive, `rift_customize`, `power_control`, `hardware_control`, `system_health_check`, `media_control`, `manage_timer`, `electra_canvas`, `personal_memory`, `screen_context`, `online_accounts`, `find_online_image`, `find_online_video` y `system_control(set_wallpaper|random_wallpaper)`, entre otras).
- Modo agente "Voice Coder 2.0": salida estricta en JSON con 17 herramientas de worker, llamadas por lotes con la estructura `{"tools": [...], "note": "..."}`, incluyendo `http_test`, `sqlite_inspect`, `generate_image`, `git_tool`, `run_terminal` y `ask_user`.
- Planificacion mediante `ARCHITECT_PROMPT` para descomponer tareas de codigo y sistema.
- Control de calidad de interfaz mediante "Vision UI QA", con respuestas cerradas `PASS` o `DEFECT: ...`.
- Interaccion de voz dentro del sistema operativo MakuluLinux (etiqueta `voice-os`), con prompt de sistema de voz de produccion.
- Capacidades multilingues: no disponibles.
- No se documenta decodificacion especulativa, ventana de contexto ampliada ni modos de razonamiento explicitos.

## Casos de uso

- Asistente de escritorio Linux integrado en AI-OS: el modelo ejecuta directamente las 93 herramientas de sistema (control de energia, hardware, media, timers, memoria personal) gracias a que las listas de herramientas acotadas por dominio estan incorporadas en los pesos, lo que reduce el prompt necesario.
- Automatizacion de tareas de administracion con comandos correctos: los ajustes especificos en `df -h`, `systemctl enable --now`, `systemctl --user status`, `dpkg -S` y pipelines de `tail`/`cut` permiten generar comandos de diagnostico ejecutables sin post-procesado.
- Agente de programacion con bucle de herramientas: con `Voice Coder 2.0` el modelo emite lotes JSON de llamadas a herramientas (`git_tool`, `run_terminal`, `http_test`, `sqlite_inspect`), adecuado para automatizar tareas de repositorio y pruebas de endpoints desde un orquestador externo.
- Inspeccion visual de interfaz y OCR de capturas: el proyector multimodal permite enviar capturas de pantalla y recibir evaluaciones `PASS`/`DEFECT` o texto extraido, util para QA de UI y lectura de documentos escaneados.
- Generacion de imagen bajo demanda desde el agente: la herramienta `generate_image` integra la peticion de imagenes en el mismo flujo de tool calling que el resto de acciones de escritorio.
- Busqueda y descarga de recursos en linea: `find_online_image`, `find_online_video` y `online_accounts` permiten al agente resolver peticiones del usuario combinando busqueda y gestion de cuentas dentro de la misma conversacion.
- Despliegue en portatiles y equipos modestos de escritorio con llama.cpp: al ocupar ~1,02 GiB en Q4_K_M mas ~361 MiB de proyector, cabe en CPU con memoria unificada o en GPUs de gama de entrada para un copiloto local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de calidad que aporta el autor es la tasa de replicacion de la version V7 ("93,4 % V7 replay"), sin definicion del conjunto de evaluacion ni de la metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,02 GiB para los pesos Q4_K_M mas ~361 MiB del proyector F16; en la practica, entre 1,5 y 2,5 GiB considerando cache KV y overhead del runtime (el valor exacto depende de la longitud de contexto, que no se especifica).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; no hay requisitos documentados de A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas de gama de entrada como GTX 1650 4 GB, RTX 3050, RTX 4060 o superiores, asi como en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference. No se menciona soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

No es posible una comparativa cuantitativa: no hay benchmarks publicados ni modelos comparables documentados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Electra-Micro V8 Experimental | ~1,73B (rotulado 2.0B) | No disponible | Si (imagen-texto, OCR) | `other` / lfm1.0 | Experimental, 0 descargas |
| Electra-Micro-Q4_K_M-GGUF (produccion) | No disponible | No disponible | No disponible | No disponible | Referenciado como build de produccion, sin datos en la informacion disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Build experimental: es una compilacion de evaluacion separada del modelo de produccion; no hay descargas ni validacion comunitaria en el momento de la ficha (0 descargas, 0 likes).
- Licencia `other` con nombre `lfm1.0`: los terminos exactos del LFM 1.0 no se detallan en la model card; antes de uso comercial es imprescindible revisar el texto de la licencia.
- Riesgo de alucinacion en tool calling: el modelo emite JSON estricto y comandos de shell; sin validacion en el orquestador puede ejecutar acciones de sistema potencialmente destructivas (control de energia, hardware, terminal).
- Idiomas no declarados: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto, en particular para castellano.
- Longitud de contexto no disponible: no se puede dimensionar el uso en conversaciones largas ni en tareas con mucho historial.
- Dependencia fuerte del andamiaje de AI-OS: los prompts de sistema y las listas de herramientas estan acoplados a la build 1.0.0.324 de MakuluLinux; fuera de ese entorno el comportamiento puede degradarse.
- Discrepancia de tamano: los metadatos del Hub indican ~1,73B de parametros mientras la model card rotula "2.0B"; no hay explicacion del autor.
- Ausencia de mediciones de latencia, throughput o calidad en cargas reales.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos de mayor bit-depth, no cuantificada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raymerjacque/electra-micro-experimental
- Modelo de produccion referenciado: `Electra-Micro-Q4_K_M-GGUF` (no se proporciona URL en la informacion disponible)
- Paper, blog, repositorio o demo: no disponibles
