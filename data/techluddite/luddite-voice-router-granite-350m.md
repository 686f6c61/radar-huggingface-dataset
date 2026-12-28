# TechLuddite/Luddite-Voice-Router-Granite-350M

## Resumen

Luddite-Voice-Router-Granite-350M es un ajuste fino por LoRA de `ibm-granite/granite-4.0-350m` (352 millones de parametros) desarrollado por TechLuddite para actuar como enrutador de acciones de escritorio de nivel 1 (*Tier-1*) en el asistente de voz Omarchy Voice (`omavoice`). Su funcion no es conversar, sino clasificar una transcripcion de voz en una de 15 herramientas predefinidas (`ROUTER_TOOLS`) y emitir la llamada estructurada correspondiente, o derivar la peticion a un modelo local o a un agente cuando la tarea excede sus capacidades.

El modelo resuelve un problema muy concreto: decidir, con latencia minima, si una frase dictada debe abrir una aplicacion, ajustar el brillo, cambiar de tema, mover una ventana, consultar la pantalla o escalar a un modelo mayor. Para ello se entreno sobre un dataset sintetico de 7.346 ejemplos de entrenamiento y 247 de evaluacion estrictamente separados, con el esquema exacto de 15 herramientas de Omarchy.

Es relevante ahora porque demuestra que un modelo de 350M ajustado con LoRA puede ejecutarse en hardware movil (Snapdragon 8 Gen 2, Adreno 740 con Vulkan) con 585 ms de latencia p50 y 228 MiB de RSS, manteniendo un 95,14 % de coincidencia exacta en herramienta y argumentos, frente al 29,15 % del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de atencion pura (28 capas, 0 capas Mamba), familia GraniteMoEHybrid segun tags |
| Parametros totales | 352M en el modelo base; 13,3M entrenables en el adaptador LoRA (3,64 %) |
| Parametros activos | No aplica (el modelo base declara 28 capas de atencion pura; no se documenta configuracion MoE activa) |
| Longitud de contexto | No disponible en la model card; en el ejemplo de despliegue se usa `-c 2560` |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M, Q4_0, F16; BF16 en safetensors; adaptador LoRA PEFT |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado), PEFT LoRA, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-350m` de IBM, un transformer de 352M de parametros con 28 capas de atencion pura y sin capas Mamba. Sobre el se aplico un adaptador LoRA con rango 32, alpha 64 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `input_linear` y `output_linear`, lo que supone 13,3M de parametros entrenables (3,64 % del total).

El entrenamiento uso enmascaramiento de perdida solo sobre el tramo de asistente, es decir, la secuencia exacta `<tool_call>\n{...}\n</tool_call><|end_of_text|>`, con `logits / 4` para respetar el `logits_scaling` de Granite 4.0. El calendario fue de 1,5 epocas, 345 pasos de optimizador, tamano de lote efectivo de 32, LR coseno de 2e-4, 30 pasos de calentamiento y precision BF16. El entrenamiento completo llevo 22 minutos en una RTX 3090 y el mejor `eval_loss` en el conjunto reservado fue de 0,01455. El dataset es sintetico, con 7.346 ejemplos de entrenamiento y 247 de evaluacion sin solapamiento exacto, generados con plantillas de fraseo disjuntas y aplicaciones, URL, consultas, temporizadores y temas de escalado reservados.

## Capacidades

- Enrutamiento de voz a llamadas a herramientas (`tool_choice="required"`) sobre un esquema de 15 herramientas: `set_theme`, `set_theme_bg`, `open_app`, `open_url`, `adjust_display`, `window_action`, `switch_workspace`, `see_screen`, `escalate(agent)`, `escalate(local)`, `multiturn` y otras.
- Generacion de JSON estructurado valido conforme al esquema de `ROUTER_TOOLS` en el 100,00 % de los 247 casos de evaluacion con Q8_0.
- Clasificacion de intencion con deteccion de falsos positivos: 0,00 % (0/49) de efectos secundarios en preguntas de conocimiento general, peticiones de codigo y negativos dificiles con palabras clave de escritorio.
- Escalado explicito a modelos mayores: deriva tareas de escritura, codigo, shell o conocimiento general a `escalate(target="local")` o `escalate(target="agent")`.
- Conversacion multiturno acotada al contexto de routing (`multiturn`).
- Capacidad de ejecucion local en `llama.cpp` (`llama-server`) con soporte de `cache_prompt` y salida con `logprobs`.
- No es un modelo de chat general, ni multimodal, ni de razonamiento matematico fiable.

## Casos de uso

- Asistente de voz de escritorio en Linux: integrado en Omarchy Voice mediante un servidor local en `127.0.0.1:8575`, clasifica la transcripcion STT y ejecuta la accion (abrir aplicacion, cambiar tema, lanzar URL) o la deriva a un modelo mayor.
- Automatizacion de escritorio con entrada por voz en portatiles modestos: el GGUF Q8_0 ocupa 361 MB y corre en CPU con `-ngl 0` o en GPU integrada, permitiendo dictado por comandos sin nube.
- Despliegue en movil y consolas Android: las evaluaciones en AYN Odin 2 Portal (Adreno 740, Vulkan, `-fa on`) reportan 584,7 ms p50 con 228 MiB de RSS, lo que lo hace viable como router embebido.
- Puerta de derivacion (gateway) de agentes: decide con 0,00 % de falsos positivos cuando una peticion debe ir a un agente complejo frente a cuando se resuelve con una herramienta local, evitando ejecuciones erroneas de acciones de escritorio.
- Control de ventanas y productividad: `window_action` y `switch_workspace` permiten ordenar escritorios y mover ventanas mediante comandos de voz con coincidencia exacta de herramienta y argumentos del 95,14 %.
- Prototipado de pipelines de function calling en el borde: sirve como referencia reproducible (dataset, generador y harness en el repositorio) para entrenar routers LoRA de bajo coste con presupuestos de inferencia de decenas de milisegundos en RTX 3090 (56 ms p50).
- Filtro de intencion en asistentes de terceros: al derivar correctamente conocimiento general y peticiones de codigo, puede usarse como primera capa barata antes de invocar un LLM grande.

## Benchmarks y rendimiento

Evaluacion con el esquema exacto de 15 herramientas de Omarchy (`tool_choice="required"`, `temperature=0.0`, `logprobs=True`, `cache_prompt=True`) sobre 247 prompts estrictamente reservados:

| Modelo / runtime | Hardware | Esquema valido | Precision nombre herramienta | Herramienta + argumentos exactos | Omavoice E2E pass | Efecto secundario FP | Latencia caliente (p50 / media / p95) | RSS |
|---|---|---:|---:|---:|---:|---:|---|---:|
| Base `granite-4.0-350m` (BF16) | RTX 3090 | 88,66 % | 46,15 % | 29,15 % | 17,81 % | 67,35 % (33/49) | — | — |
| Luddite-Voice-Router (BF16 fusionado) | RTX 3090 | 99,19 % | 97,57 % | 95,14 % | 93,93 % | 0,00 % (0/49) | — | — |
| Luddite-Voice-Router (Q8_0, `llama-server`) | RTX 3090 CUDA | 100,00 % | 97,98 % | 95,14 % | 94,33 % | 0,00 % (0/49) | 56 ms / 60 ms / 76 ms | — |
| Luddite-Voice-Router (Q8_0, `llama-server`) | AYN Odin 2 Portal (Adreno 740 Vulkan, `-fa on`) | 100,00 % | 97,98 % | 95,14 % | 94,33 % | 0,00 % (0/49) | 584,7 ms / 609,3 ms / 760,8 ms | 228 MiB |
| Luddite-Voice-Router (Q4_K_M, `llama-server`) | RTX 3090 CUDA | 97,57 % | 95,14 % | 92,31 % | 91,09 % | 0,00 % (0/49) | 55 ms / 63 ms / 76 ms | — |

Se reporta un 100,0 % de precision exacta en `set_theme`, `set_theme_bg`, `open_app`, `open_url`, `adjust_display`, `window_action`, `switch_workspace`, `see_screen`, `escalate(agent)`, `escalate(local)` y `multiturn`. No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 fusionado pesa unos 705 MB; el GGUF F16 unos 676 MB; Q8_0 361 MB; Q4_K_M 227 MB; Q4_0 218 MB. El adaptador LoRA ocupa unos 26 MB adicionales.
- GPU recomendadas: RTX 3090 como plataforma de referencia (eval y entrenamiento, 22 minutos de entrenamiento); cualquier GPU con 1 GB de VRAM libre puede ejecutar la version Q8_0 con `-ngl 99`. En movil, Adreno 740 (Snapdragon 8 Gen 2) con Vulkan y `-fa on`.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de VRAM efectivos; incluso en CPU con 361 MB de RAM para Q8_0 (228 MiB de RSS medidos en el dispositivo movil).
- Opciones de despliegue: `llama-server` de llama.cpp (configuracion recomendada con `--jinja --no-webui -fa on -c 2560 -np 1 -t 4`), llama.cpp con GGUF, y transformers con safetensors para la version fusionada o el adaptador PEFT.
- Latencia y throughput: 56 ms p50 y 76 ms p95 en RTX 3090 CUDA con Q8_0; 584,7 ms p50 y 760,8 ms p95 en Adreno 740 Vulkan. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en routing | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luddite-Voice-Router-Granite-350M | 352M (13,3M LoRA) | No disponible | 95,14 % exacto herramienta+args; 0,00 % FP | Apache 2.0 | Hugging Face (repo, LoRA y GGUF) |
| `ibm-granite/granite-4.0-350m` (base sin ajustar) | 352M | No disponible | 29,15 % exacto herramienta+args; 67,35 % FP | Apache 2.0 | Hugging Face |
| Modelos de function calling de mayor tamano (p. ej. familias instruct de 1B-8B) | Mayor | Mayor | No comparable con este esquema de 15 herramientas sin datos publicados | Variable | Variable |

No se dispone de datos comparativos con otros enrutadores de voz equivalentes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para routing de voz en ingles sobre el esquema de 15 herramientas `RoutedVoiceBrain` de Omarchy; no debe usarse como modelo de chat general.
- No soporta otros idiomas distintos del ingles.
- Aritmetica mental de dos digitos puede fallar ocasionalmente en `quick_reply`; para calculo o razonamiento debe delegarse al modelo escalado.
- El dataset es sintetico (7.346 + 247 ejemplos); el rendimiento en frases reales fuera de distribucion de las plantillas no esta documentado.
- La deteccion de intencion depende de que el esquema de herramientas sea el esperado; cambiar el esquema de `ROUTER_TOOLS` invalidaria el ajuste.
- Riesgo de alucinacion de llamadas a herramientas fuera del esquema con frases ambiguas: aunque el 100 % de esquemas validos se midio en el conjunto reservado, no hay garantia en produccion con ruido de transcripcion.
- Licencia Apache 2.0: uso comercial permitido con atribucion a IBM Corp. como autor del modelo base.
- El recuento de parametros no esta verificado por la plataforma y el repo ocupa 2,3 GB en total, incluyendo todos los artefactos.
- Requiere un servidor local con clave de API (`--api-key-file`) y configuracion manual de `~/.local/state/omarchy/voice-router.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechLuddite/Luddite-Voice-Router-Granite-350M
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Codigo fuente, generador de dataset y harness de evaluacion: https://github.com/TechLuddite/Luddite-Voice-Router
