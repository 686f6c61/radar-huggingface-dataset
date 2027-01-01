# sschandra2006/nexus-action-1.5b

## Resumen

`nexus-action-1.5b` es un ajuste fino por QLoRA de `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario `sschandra2006` en Hugging Face, orientado a la compilacion de comandos en ingles —incluidos comandos de voz con ruido— en planes JSON compactos de aproximadamente 44 tokens y estrictamente validados. El modelo forma parte del proyecto NexusOS y esta pensado para automatizacion de escritorio y flujos de tipo "watcher" (vigilancia de eventos) en local.

Su contrato de salida define tres modos: `delegate` (delegacion a una herramienta o aplicacion externa), `once` (cadena de herramientas local de uno o varios pasos) y `watch` (flujo persistente disparado por eventos como `dom_new_message`, `folder_new_file` o `interval_sec`, con guardas de seguridad y confirmacion obligatoria). La relevancia practica reside en su huella minima: el GGUF `Q4_K_M` ocupa 940,38 MB y consume 1.033,2 MiB de VRAM en inferencia, lo que permite ejecutarlo en GPU de portatil de 4 GB con decodificacion de 105,8 tok/s.

El modelo es monolingue (solo ingles), se distribuye bajo licencia Apache 2.0 con atribucion derivada a Qwen Team / Alibaba Cloud, y su repo incluye el GGUF cuantizado, un `Modelfile` para Ollama, un `schema.json` canonico para gramaticas JSON y el adaptador PEFT fusionado en `adapter/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct), ajuste fino QLoRA |
| Parametros totales | 1.5B (segun nomenclatura del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max_seq_len de entrenamiento: 768) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 940,38 MB); IQ4_XS probado y descartado (-15,2 pp de validez de esquema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`nexus-action-1.5b-Q4_K_M.gguf`) y safetensors (adaptador PEFT fusionado en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct` y se ajusta mediante QLoRA en 4 bits NF4 con rango `r=16`, `alpha=32`, aplicado a todas las proyecciones lineales. El entrenamiento usa un `MaskedLMHeadTrainer` que proyecta `lm_head` unicamente sobre los tokens supervisados del asistente, de modo que la perdida se calcula solo sobre la salida JSON objetivo.

El conjunto de datos consta de 390 ejemplos sinteticos en ingles de enrutamiento de acciones, agrupados en 338 grupos unicos, con particion estratificada por grupo (`train=342`, `val=48`, `val_group_overlap=0`). Hiperparametros: 3 epocas, `lr=1.2e-4`, `max_seq_len=768`, `global_step=129`. La `eval_loss` evoluciono de 0,2255 (epoca 1) a 0,1989 (epoca 2) y 0,2008 (epoca 3), con `final_train_step_loss=0.0214` y un `overfit_gap=0.1794`. El pico de VRAM durante el entrenamiento fue de 2.213,9 MiB en 21,43 minutos. No se mencionan fases de RLHF ni DPO en la informacion disponible.

La innovacion tecnica diferencial no esta en la arquitectura sino en el contrato de salida: el modelo emite planes JSON de tres modos validables contra un esquema (`schema.json`), y en despliegue se recomienda forzar gramatica JSON (campo `format` en Ollama o GBNF en `llama.cpp`), lo que elimina errores de sintaxis sin coste de velocidad. Las respuestas de modo `watch` incluyen guardas explicitas (`require_confirm_start`, `confirm_printer`, `dedupe_sha256`, `max_events_per_hour`).

## Capacidades

- Generacion de planes JSON estructurados de tres modos (`delegate`, `once`, `watch`) a partir de comandos en ingles natural o con ruido.
- Tool calling y function calling sobre un catalogo fijo de herramientas de escritorio: `app_launch`, `window_manage`, `system_media`, `ui_act`, `get_datetime`, `blood_fetch`, `browser_open`, `browser_snapshot`, `browser_download_attachment`, `verify_file`, `print_pdf`, `delegate` y `ask_user`.
- Flujos de agente en multiples pasos dentro del modo `once` (cadena de herramientas secuenciales).
- Flujos persistentes disparados por eventos en modo `watch`: mensajes DOM nuevos (`dom_new_message`), ficheros nuevos en carpetas (`folder_new_file`) e intervalos temporales (`interval_sec`).
- Navegacion web con niveles de navegador (`chrome_cdp` frente a `blood_browser`) y filtros por extensiones o adjuntos.
- Guardas de seguridad integradas en la salida (confirmacion de inicio, confirmacion de impresora, deduplicacion por SHA-256, limite de eventos por hora).
- Capacidad de escalado a un humano via la herramienta `ask_user`.
- Multilingue: no; el modelo esta entrenado exclusivamente para ingles.
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Automatizacion de tareas de impresion: un comando como "print incoming PDFs" se compila en un plan `watch` con disparador `folder_new_file` o `dom_new_message`, descarga del adjunto, llamada a `print_pdf` con `max_pages` y guardas de confirmacion y deduplicacion. Es adecuado porque la salida es un JSON validable con limites de seguridad explicitos.
- Lanzamiento y gestion de aplicaciones locales: el modo `once` mapea comandos de voz a `app_launch` y `window_manage` en un solo plan compacto (~44 tokens), lo que reduce la latencia de respuesta frente a un modelo generalista que redactaria texto libre.
- Agente de investigacion en escritorio: el modo `delegate` con `target: "research"` permite derivar a una aplicacion o herramienta especializada sin que el modelo de 1,5B tenga que ejecutar la tarea, manteniendo un enrutado barato y determinista.
- Vigilancia de chats web con envio de adjuntos: el disparador `dom_new_message` con filtro `has_attachment` y extensiones permite detectar mensajes en web de mensajeria y descargar automaticamente los PDF, con `poll_sec` configurable y limite de eventos por hora.
- Asistentes locales offline con privacidad estricta: al ejecutarse integramente en Ollama o `llama.cpp` con coste 0 por token y sin dependencia de la nube, encaja en entornos corporativos o personales donde los comandos no deben salir del equipo.
- Control de medios y utilidades del sistema: comandos de reproduccion o consulta de fecha/hora se resuelven con `system_media` y `get_datetime` en una sola llamada, con latencia p50 de 413,9 ms usando el arnes endurecido.
- Integracion en pipelines con validacion de esquema: gracias a `schema.json` y al campo `format` de Ollama, el plan generado se puede validar antes de ejecutarlo, lo que hace viable su uso en automatizaciones encadenadas con verificacion previa (`verify_file`, `dedupe_sha256`).

## Benchmarks y rendimiento

Evaluacion sobre un conjunto externo disjunto de 46 casos (`exact_leaks=0`, `near_dupes_j80=0`, `val_group_overlap=0`):

| Configuracion | Esquema valido | Delegate | Once simple | Once complejo | Watch | Seguridad | Global | VRAM / p50 / tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `nexus-action-1.5b` (LLM crudo, R5b) | 95,7% | 14/14 | 7/10 | 5/8 | 4/6 | 8/8 (100%) | 38/46 (82,6%) | 1.033,2 MiB / 524,0 ms / 105,8 tok/s |
| `nexus-action-1.5b` + arnes endurecido | 97,8% | 14/14 | 9/10 | 6/8 | 4/6 | 8/8 (100%) | 41/46 (89,1%) | 1.033,2 MiB / 413,9 ms / 105,5 tok/s |

Falsos rechazos benignos sobre 16 comandos cotidianos de portatil: 0/16 (0%).

Comparativa en el mismo portatil con GPU de 4 GB:

| Modelo | VRAM (MiB) | Velocidad de decodificacion | Latencia p50 |
|---|---:|---:|---:|
| `qwen3:4b` (Ollama) | 2.347 | 32,7 tok/s | 4.458,9 ms |
| `nemotron-mini:4b` (Ollama) | 2.369 | 49,6 tok/s | 1.011,2 ms |
| `qwen2.5:3b` (Ollama) | 2.065 | 66,2 tok/s | 672,4 ms |
| `nexus-action-1.5b` (`Q4_K_M`) | 1.033,2 | 105,8 tok/s | 413,9–524,0 ms |

La model card advierte de que los baselines de 3B y 4B se midieron sobre una suite general anterior, por lo que la comparacion debe hacerse por VRAM, velocidad y latencia y no por puntuaciones cruzadas de tareas.

## Requisitos de hardware

- VRAM de inferencia: 1.033,2 MiB con cuantizacion `Q4_K_M` (fichero de 940,38 MB), aproximadamente el 25% de una GPU de portatil de 4 GB.
- VRAM de entrenamiento: 2.213,9 MiB de pico para el ajuste QLoRA completo (21,43 minutos).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; el modelo esta optimizado para portatiles con GPU integrada de 4 GB. Para lotes grandes o contexto largo conviene una RTX 4090 o similar, aunque no se han publicado mediciones en esas GPU.
- Cabe en GPU consumer: si, incluida la mayoria de portatiles con 4 GB. Tambien es viable en CPU con `llama.cpp`, aunque no hay cifras publicadas de rendimiento en CPU.
- Opciones de despliegue: Ollama (via `Modelfile`), `llama.cpp` (GGUF + GBNF), y servidor HTTP compatible con la API de Ollama (`/api/chat`). El repo incluye `schema.json` para forzar la gramatica JSON.
- Latencia y throughput medidos: 105,8 tok/s de decodificacion; p50 de 524,0 ms en bruto y 413,9 ms con el arnes de NexusOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | VRAM medida (4 GB GPU) | Velocidad | Notas |
|---|---|---|---|---|---|---|
| `nexus-action-1.5b` | 1,5B | no disponible | Apache 2.0 | 1.033,2 MiB | 105,8 tok/s | Especializado en planes JSON de automatizacion; solo ingles |
| `qwen2.5:3b` (Ollama) | 3B | no disponible | Apache 2.0 (Qwen2.5) | 2.065 MiB | 66,2 tok/s | Generalista; mayor huella y menor velocidad |
| `nemotron-mini:4b` (Ollama) | 4B | no disponible | no disponible | 2.369 MiB | 49,6 tok/s | Generalista; mayor huella |
| `qwen3:4b` (Ollama) | 4B | no disponible | no disponible | 2.347 MiB | 32,7 tok/s | Generalista; mayor latencia (4.458,9 ms p50) |

Los baselines se midieron sobre una suite general anterior de Nexus y no sobre el benchmark de 46 casos de `nexus-action-1.5b`, por lo que solo son comparables en VRAM, velocidad y latencia, tal como advierte la model card.

## Limitaciones y advertencias

- Modelo monolingue: entrenado solo en ingles; los comandos en otros idiomas no estan soportados.
- Especializacion estrecha: produce planes JSON de tres modos, no texto libre ni conocimiento general; no es un asistente conversacional general.
- Dataset sintetico pequeno: 390 ejemplos (342 de entrenamiento); el `overfit_gap=0.1794` sugiere riesgo de sobreajuste y poca generalizacion a comandos fuera de distribucion.
- Validez de esquema no perfecta: 95,7% en bruto; se recomienda forzar gramatica JSON (`format` o GBNF) y validar contra `schema.json` antes de ejecutar cualquier plan.
- El modo `watch` es el mas debil (4/6 en el benchmark), aunque incluye guardas de seguridad que el arnes puede reforzar.
- Sesgos no documentados: no se han publicado analisis de sesgos ni evaluaciones de seguridad mas alla de los falsos rechazos benignos.
- Repo recien creado con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni comunidad consolidada.
- Recuento de parametros no verificado en el repo: el tamano de 1,5B se deduce del modelo base, no de un calculo en el hosting.
- Longitud de contexto del modelo base no disponible en la informacion proporcionada; el entrenamiento uso `max_seq_len=768`, por lo que planos mas largos pueden degradar la salida.
- Uso de la herramienta `blood_browser` como alternativa a `chrome_cdp`: conviene revisar el funcionamiento y los requisitos de esa dependencia antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el repo incluye un `NOTICE` con atribucion derivada a Qwen Team / Alibaba Cloud que debe conservarse.

## Enlaces

- Hugging Face: https://huggingface.co/sschandra2006/nexus-action-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Fichero GGUF: `nexus-action-1.5b-Q4_K_M.gguf` (940,38 MB, SHA-256 `54f25f7bedb66ec2faee12e3a461b6cf54107dffcdbab216ddddf766f2034c50`)
- Otros ficheros del repo: `Modelfile`, `schema.json`, `adapter/`, `LICENSE`, `NOTICE`
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
