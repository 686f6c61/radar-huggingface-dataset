# TechLuddite/Luddite-Voice-Router-Granite-350M

## Resumen

Luddite-Voice-Router-Granite-350M es un modelo de 352 millones de parámetros obtenido mediante ajuste fino con LoRA sobre `ibm-granite/granite-4.0-350m` de IBM. Lo desarrolla el usuario TechLuddite y su propósito no es la generación de texto abierta, sino actuar como enrutador de acciones de escritorio para el asistente de voz Omarchy Voice (`omavoice`): recibe una petición en lenguaje natural y emite una llamada a herramienta válida frente a un esquema fijo de 15 herramientas (`tool_choice="required"`).

El modelo resuelve un problema muy concreto de los asistentes de voz locales: decidir qué acción ejecutar (abrir una URL, dictar texto, cambiar el tema, gestionar ventanas, buscar en la web o escalar a un agente) sin producir efectos secundarios falsos. Sobre el modelo base, el ajuste eleva la tasa de esquema válido del 88,66 % al 100 % y reduce la tasa de efectos secundarios falsos del 67,35 % al 0 % en el conjunto de evaluación estándar de 247 casos.

Su relevancia actual radica en que cabe en hardware de consumo e incluso en un móvil con GPU Adreno 740 (228 MiB de RSS y 585 ms de latencia p50 con el GGUF Q8_0 en Vulkan), lo que lo hace apto para asistentes de voz completamente locales. La arquitectura es la del modelo base, Granite 4.0: transformer puro de atención con 28 capas y sin capas Mamba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer puro de atención (28 capas, cero capas Mamba), familia Granite 4.0 (`granitemoehybrid` en los tags de Hugging Face) |
| Parametros totales | 350 M (352 M segun la model card); 13,3 M entrenables en el adaptador LoRA (3,64 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; el ejemplo de despliegue usa `-c 2560` |
| Tipos de cuantizacion | BF16 (checkpoint fusionado), GGUF F16, Q8_0, Q4_K_M y Q4_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 para los pesos (heredada de IBM Granite 4.0); MIT para el codigo, el dataset y el arnes de evaluacion |
| Formato de pesos | safetensors (BF16), adaptador PEFT LoRA y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-350m`, un transformer denso de 352 M de parámetros con 28 capas de atención pura y ninguna capa de estado (Mamba). Sobre esa base se aplica un ajuste fino LoRA con rango 32, `lora_alpha=64` y `lora_dropout=0.05` en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `input_linear` y `output_linear`, lo que supone 13,3 M de parámetros entrenables. Los pesos resultantes se fusionan y se publican como checkpoint BF16, además del adaptador PEFT por separado.

El entrenamiento emplea un dataset sintetico de 8.357 ejemplos de enrutamiento de voz en ingles, con un 40,4 % de ejemplos multiturno que incluyen turnos previos no relacionados para evitar que el modelo se quede "pegado" al historial (history stickiness). El dataset simula particularidades de STT real (mayusculizacion y puntuacion estilo Parakeet) y cubre casos de escalado fuera de alcance. La funcion de perdida es entropia cruzada enmascarada solo sobre el tramo de finalizacion del asistente (`<tool_call>\n{...}\n</tool_call><|end_of_text|>`), con `logits / 4` para coincidir con el `logits_scaling` de Granite 4.0. El calendario es de 1,5 epocas, 393 pasos de optimizador, tamano de lote efectivo 32, LR coseno 2e-4 y 30 pasos de calentamiento, en BF16 sobre una RTX 3090 durante unos 25 minutos. La mejor `eval_loss` en hold-out fue 0,01502.

## Capacidades

- Generacion de llamadas a herramienta y function calling estricto sobre un esquema fijo de 15 herramientas (enrutamiento de voz para Omarchy).
- Decodificacion forzada de esquema: 100 % de esquema valido en los conjuntos de evaluacion publicados.
- Razonamiento multiturno con resistencia a la "fijacion" al historial: 40,4 % de ejemplos multiturno en entrenamiento y 3,85 % de efectos secundarios falsos en el conjunto de estres adversarial de 72 casos.
- Cobertura de acciones de escritorio: `desktop_action`, `dictate_text`, `web_search`, `window_action`, `set_theme`, `set_theme_bg`, `open_url`, `adjust_display`, `switch_workspace`, `see_screen`, `escalate(agent)` y `escalate(local)`.
- Escalado controlado: el modelo emite llamadas de escalado a agente o a modelo local cuando la peticion cae fuera de alcance.
- Generacion de texto en ingles como capacidad residual del modelo base, aunque no es el objetivo del ajuste.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente de voz de escritorio local en Linux con Omarchy: el modelo recibe la transcripcion y decide la accion; su tasa de esquema valido del 100 % evita errores de parseo en el bucle del asistente.
- Automatizacion de dictado: la herramienta `dictate_text` permite insertar texto transcrito en la aplicacion activa; el modelo selecciona la herramienta y sus argumentos a partir de la peticion del usuario.
- Control de ventanas y espacios de trabajo: `window_action` y `switch_workspace` cubren operaciones habituales de gestor de ventanas, con una tasa de exactitud de herramienta y argumentos del 96,76 % en BF16 sobre el conjunto estandar.
- Cambio de tema y ajuste de pantalla: `set_theme`, `set_theme_bg` y `adjust_display` permiten frases como "pon el tema oscuro" o "baja el brillo" sin ambiguedad.
- Busqueda web y apertura de URL: `web_search` y `open_url` habilitan peticiones como "busca noticias de clima" o "abre el correo", con 0 % de efectos secundarios falsos en evaluacion estandar.
- Escalado a agentes: `escalate(agent)` y `escalate(local)` derivan las peticiones que superan el ambito del enrutador, lo que es clave en produccion para no ejecutar acciones no deseadas.
- Despliegue en dispositivos moviles o de bajo consumo: con el GGUF Q8_0 en Vulkan sobre Adreno 740 obtiene 97,17-97,98 % de exactitud de nombre de herramienta, 94,33-95,55 % de Omavoice E2E y 228 MiB de RSS, lo que lo hace viable en un telefono o en un mini-PC sin GPU dedicada.
- Enrutado de comandos en pipelines internos: la salida JSON de `<tool_call>` (etiquetas tool_call) se puede parsear directamente para disparar scripts o APIs internas.

## Benchmarks y rendimiento

Evaluacion estandar (247 prompts estrictamente en hold-out, `tool_choice="required"`, `temperature=0.0`, `cache_prompt=True`):

| Modelo / Runtime | Hardware | Esquema valido | Exactitud herramienta | Herramienta+args exactos | Omavoice E2E | Efectos secundarios falsos | Latencia p50 / media / p95 | RSS |
|---|---|---|---|---|---|---|---|---|
| Base `granite-4.0-350m` (BF16) | RTX 3090 | 88,66 % | 46,15 % | 29,15 % | 17,81 % | 67,35 % (33/49) | no disponible | no disponible |
| Luddite v3 (BF16 fusionado) | RTX 3090 | 100,00 % | 97,57 % | 96,76 % | 95,14 % | 0,00 % (0/49) | no disponible | no disponible |
| Luddite v3 (Q8_0, `llama-server`) | RTX 3090 CUDA | 100,00 % | 97,17 % | 96,36 % | 95,55 % | 0,00 % (0/49) | 56 / 60 / 76 ms | no disponible |
| Luddite v3 (Q8_0, `llama-server`) | Adreno 740 Vulkan | 100,00 % | 97,17-97,98 % | 95,14-96,36 % | 94,33-95,55 % | 0,00 % (0/49) | 584,7 / 609,3 / 760,8 ms | 228 MiB |
| Luddite v3 (Q4_K_M, `llama-server`) | RTX 3090 CUDA | 100,00 % | 95,95 % | 91,90 % | 91,09 % | 0,00 % (0/49) | 55 / 60 / 75 ms | no disponible |

Evaluacion de estres multiturno adversarial (72 casos, `data/eval_hard.jsonl`):

| Modelo / Runtime | Esquema valido | Exactitud herramienta | Herramienta+args exactos | Omavoice E2E | Efectos secundarios falsos |
|---|---|---|---|---|---|
| v2 (BF16, anterior) | 90,28 % | 29,17 % | 22,22 % | 22,22 % | 86,54 % (45/52) |
| v3 (BF16 fusionado) | 100,00 % | 94,44 % | 94,44 % | 90,28 % | 5,77 % (3/52) |
| v3 (Q8_0, `llama-server`) | 100,00 % | 95,83 % | 95,83 % | 95,83 % | 3,85 % (2/52) |
| v3 (Q4_K_M, `llama-server`) | 100,00 % | 91,67 % | 91,67 % | 90,28 % | 7,69 % (4/52) |

Segun la model card, las herramientas `desktop_action`, `dictate_text`, `web_search`, `window_action`, `set_theme`, `set_theme_bg`, `open_url`, `adjust_display`, `switch_workspace`, `see_screen`, `escalate(agent)`, `escalate(local)` y `multiturn` alcanzan un 100,0 % de exactitud en el conjunto estandar en BF16.

## Requisitos de hardware

- Checkpoint BF16 fusionado: alrededor de 705 MB de pesos, apto para cualquier GPU con 2 GB de VRAM o superior.
- GGUF Q8_0 (recomendado): 361 MB en disco; 228 MiB de RSS medidos en Adreno 740, por lo que cabe en dispositivos con 1 GB de RAM o mas.
- GGUF Q4_K_M: 227 MB; Q4_0: 218 MB; F16: 676 MB.
- GPU de escritorio: los benchmarks se han ejecutado en una RTX 3090 con CUDA y `llama-server` (latencia p50 de 55-56 ms y p95 de 75-76 ms).
- Movil y hardware empotrado: probado en AYN Odin 2 Portal (Snapdragon 8 Gen 2, Adreno 740) via Vulkan con `-fa on`, con latencia p50 de 584,7 ms.
- Cabe en cualquier GPU de consumo actual (GTX 1060 6 GB, RTX 3060, RTX 4090, Apple Silicon) dada su huella inferior a 1 GB en cuantizacion.
- Opciones de despliegue: `llama-server` de llama.cpp (comando de ejemplo con `--jinja --api-key-file`, `-ngl 99 -fa on -c 2560 -np 1 -t 4`), transformers (checkpoint BF16 o adaptador PEFT) y endpoints compatibles con la API OpenAI.
- Throughput y latencia: no se publican metricas de tokens por segundo; solo latencias p50, media y p95 descritas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enrutamiento de voz / tool calling especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luddite-Voice-Router-Granite-350M | 352 M | No disponible (ejemplo con `-c 2560`) | Si; 100 % de esquema valido y 0 % de efectos secundarios falsos | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| `ibm-granite/granite-4.0-350m` (base) | 352 M | No disponible | Parcial; 88,66 % de esquema valido y 67,35 % de efectos secundarios falsos en el mismo esquema | Apache 2.0 | Hugging Face |
| qwen2.5-0.5b / 1.5b con ajuste de tool calling | 0,5-1,5 B | No disponible | No disponible para este esquema concreto | Apache 2.0 (Qwen 2.5) | Hugging Face |
| Llama 3.2 1B | 1,2 B | No disponible | No disponible para este esquema concreto | Licencia comunitaria Llama 3.2 | Hugging Face |

No se han publicado comparativas del autor frente a otros enrutadores de voz; la comparacion con modelos alternativos de la misma tarea se limita a "no disponible".

## Limitaciones y advertencias

- Ambito restringido: el ajuste esta entrenado exclusivamente para enrutamiento de voz en ingles sobre el esquema `RoutedVoiceBrain` de 15 herramientas de Omarchy; fuera de ese esquema o en otro idioma el rendimiento no esta garantizado.
- Idioma: solo ingles; no hay evaluacion en castellano ni en otros idiomas.
- Alucinacion y errores: aunque la tasa de esquema valido es del 100 % en evaluacion, el modelo puede elegir la herramienta correcta con argumentos incorrectos (3,24 % de fallos Herramienta+args en BF16 sobre el conjunto estandar).
- Efectos secundarios falsos: 0 % en el conjunto estandar pero 3,85 % (2/52) en el conjunto de estres adversarial. En produccion conviene validar argumentos antes de ejecutar acciones con efectos como `open_url` o `dictate_text`.
- Cuantizacion: Q4_K_M y Q4_0 degradan la exactitud (hasta 91,90 % de Herramienta+args exactos en Q4_K_M), por lo que la model card recomienda Q8_0 para evitar perdidas.
- Longitud de contexto: no se especifica en la ficha; la configuracion de despliegue de ejemplo usa 2.560 tokens, por lo que no conviene asumir ventanas largas.
- Licencia: los pesos son Apache 2.0, pero el codigo, el dataset y el arnes de evaluacion son MIT; conviene revisar la atribucion de IBM como origen del modelo base.
- Dependencia de Omarchy: el uso previsto requiere el cliente `omavoice` y el archivo de configuracion `~/.local/state/omarchy/voice-router.json`; para otros entornos habra que adaptar el esquema de herramientas.
- El recuento de parametros del campo de Hugging Face no es verificado; el dato de 352 M procede de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechLuddite/Luddite-Voice-Router-Granite-350M
- Repositorio de codigo, generador de dataset y arnes de evaluacion: https://github.com/TechLuddite/Luddite-Voice-Router
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
