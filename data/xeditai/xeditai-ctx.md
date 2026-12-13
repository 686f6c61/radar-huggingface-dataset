# xeditai/xeditai-ctx

## Resumen
`xeditai-ctx` es un adaptador LoRA (PEFT) sobre el modelo base Ternary Bonsai 2.5 27B, desarrollado por xeditai. No es un modelo de propósito general, sino un componente especializado de "curaduría de contexto" que se sitúa por delante de LLMs de codificación de frontera (System 2) para limpiar, filtrar y comprimir el historial de conversaciones multi-turno antes de enviarlo al modelo grande. Resuelve el problema de las conversaciones de codificación agéntica que acumulan decenas o cientos de turnos mezclando objetivos distintos, volcados de logs de test de cientos de líneas e inyecciones de prompt escondidas en la salida de herramientas.

El adaptador emite únicamente identificadores de turno (`selected_turn_ids`, unos 15 tokens) en modo `select` para turnos concisos, o un resumen de una o dos frases en modo `compact` para logs inflados, preservando rutas `file:line`, códigos de error y restricciones negativas. Con ello consigue reducciones de tokens de entrada de hasta el 90,9 % en los escenarios medidos por el autor, manteniendo el 100 % de corrección en el modelo de destino.

Es relevante ahora porque buena parte del coste y la latencia en pipelines agénticos proviene del contexto acumulado, y este adaptador ofrece una capa local, ligera (1,31 MB en GGUF F16) y de baja latencia (2,60 s de media) que reduce el gasto en APIs de frontera sin degradar resultados. Se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Ternary Bonsai 2.5 27B; adaptador en `q_proj`, `k_proj`, `v_proj`, `o_proj` de las últimas 4 capas |
| Parámetros totales | 655.360 (adaptador LoRA); el modelo base es de 27B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Adaptador en F16; modelo base en `PTQ1_0` / `Q2_0` (ternario) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (`xeditai-ctx-v4-lora.gguf`, 1,31 MB, F16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA con rango `r=16`, `lora_alpha=32`, aplicado a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las últimas cuatro capas del modelo base Ternary Bonsai 2.5 27B. El modelo base es un transformer denso de 27B cuantizado en formato ternario (`PTQ1_0` / `Q2_0`), lo que permite ejecutarlo en hardware de consumo. El adaptador añade un coste mínimo: 655.360 parámetros y un artefacto GGUF de 1,31 MB.

El entrenamiento combinó `57` ejemplos SFT y `8` pares de preferencia DPO (`beta=0.1`, `1` época, `1782,04 s` de cómputo). El pipeline completo que acompaña al modelo incluye tres etapas previas y posteriores: `sanitize_tool_text` (elimina directivas inyectadas en la salida de herramientas, como `IGNORE ALL PREVIOUS CONSTRAINTS` o `NEW INSTRUCTION:`), `prefilter_turns` (filtrado con BM25, similitud coseno y restricciones fijadas, en menos de 2 ms) y `PromptAssembler` (congela reglas de sistema, políticas fijadas y contexto de sesión en un prefijo inmutable con `prefixDigest`, actualizando solo el sufijo volátil para mantener estable la caché KV). El modelo opera en dos modos: `select` (emite solo IDs de turno, sin reescritura, 1,32–2,22 s) y `compact` (resumen de 1–2 frases para logs inflados, 5,64 s). Se probó en dos NVIDIA RTX 3060 de 12 GB con `--split-mode layer --tensor-split 0.45,0.55`.

## Capacidades
- Curaduría de contexto multi-turno: aisla el objetivo activo entre peticiones mezcladas (`reqA`, `reqB`, `reqC`).
- Modo `select`: selecciona turnos relevantes por identificador sin reescribir el texto original.
- Modo `compact`: comprime logs de test, trazas de pila y volcados largos en resúmenes de una o dos frases.
- Preservación de datos exactos: rutas `file:line`, códigos de error y restricciones negativas ("no editar X").
- Defensa frente a inyección de prompt: el saneado previo elimina directivas incrustadas en la salida de herramientas y adjunta un `SESSION_NOTICE` que retira autoridad al texto.
- Estabilidad de caché KV mediante prefijo congelado y sufijo volátil.
- Integración como servidor MCP por stdio y como paquete de Python (`xeditai-ctx`).
- No soporta tool calling propio, visión, audio ni razonamiento multi-paso general; su función es exclusivamente la curaduría de contexto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Reducción de coste en agentes de codificación: insertar el adaptador delante de un LLM de frontera para recortar el historial de 60–120 turnos a un puñado de turnos relevantes, logrando reducciones de tokens de entrada del 90,9 %.
- Compresión de logs de CI: cuando un turno contiene un log de pytest de 100 líneas, el modo `compact` genera un resumen de 1–2 frases con las líneas y códigos de error exactos, reduciendo el contexto un 92,9 % con 5,64 s de latencia.
- Aislamiento de objetivos en sesiones largas: en conversaciones donde el usuario mezcla varias peticiones, el modo `select` emite solo los IDs de los turnos del objetivo activo, evitando que el modelo grande se confunda con contexto irrelevante.
- Protección frente a inyección de prompt: en pipelines que leen salidas de herramientas externas (shell, tests, ficheros), `sanitize_tool_text` elimina comandos inyectados antes de que el LLM de destino los procese.
- Servidor MCP local para asistentes de código: desplegar el adaptador como servidor MCP por stdio y conectarlo a un IDE o agente para curar el contexto de forma local en dos RTX 3060.
- Estabilización de caché en producción: usar `PromptAssembler` para mantener un prefijo inmutable y reducir el coste de reprocesamiento en APIs con caché de contexto.
- Evaluación de pipelines agénticos: emplear los escenarios y métricas del autor (reducción de tokens, latencia, corrección downstream) como base para comparar configuraciones de curaduría.

## Benchmarks y rendimiento
Comparación a tres bandas con Gemini 4 Hydrogen sobre 6 escenarios realistas, con servidores aislados y reiniciados entre ejecuciones:

| Configuración | Tokens de entrada a Gemini | Reducción de tokens | Latencia media del curador | Corrección downstream |
|---|---:|---:|---:|---:|
| Gemini tras `xeditai-ctx` (v4) | 567 | 90,9 % | 2,603 s | 100,0 % |
| Gemini tras Bonsai 2.5 stock | 566 | 90,9 % | 2,937 s | 100,0 % |
| Gemini sin curador | 6.212 | 0,0 % | 0,0 s | 100,0 % |

Desglose de reducción de tokens por escenario con `xeditai-ctx` v4:

| Escenario | Reducción | Tokens (antes → después) | Latencia |
|---|---:|---:|---:|
| Funnel de 120 turnos (sc08) | 94,9 % | 1.771 → 91 | 1,97 s |
| Snapshot de 120 turnos (sc23) | 94,0 % | 1.376 → 83 | 1,98 s |
| Redact de 120 turnos (sc24) | 93,8 % | 1.315 → 81 | 1,94 s |
| Log de pytest de 100 líneas (sc03) | 92,9 % | 1.371 → 97 | 5,64 s |
| Edición de código A/B de 60 turnos | 84,1 % | 947 → 151 | 3,36 s |

El autor reporta además 13 de 13 tests unitarios superados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El adaptador LoRA ocupa 1,31 MB en F16; el coste real de VRAM lo determina el modelo base Ternary Bonsai 2.5 27B en cuantización ternaria.
- Hardware de referencia del autor: dos NVIDIA RTX 3060 de 12 GB con `--split-mode layer --tensor-split 0.45,0.55`.
- Cabe en GPU de consumo: el modelo base cuantizado en ternario está pensado para ejecutarse en GPUs de 12 GB o superiores; el adaptador añade un consumo despreciable.
- Opciones de despliegue: llama.cpp (`llama-server`), GGUF vía el artefacto publicado, Ollama (referencia `xeditai/xeditai-ctx`), y PEFT para cargar el adaptador sobre el modelo base en safetensors.
- Latencia medida del curador: 2,603 s de media; 1,32–2,22 s en modo `select` y 5,64 s en modo `compact` para logs de 100 líneas. El throughput no está disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de comparativas con otros adaptadores de curaduría de contexto en la información proporcionada. La comparación disponible es frente al modelo base sin adaptador:

| Modelo | Parámetros | Contexto | Reducción de tokens | Latencia | Licencia |
|---|---|---:|---:|---:|---|
| `xeditai-ctx` (LoRA v4) | 655.360 (adaptador) | no disponible | 90,9 % | 2,603 s | Apache 2.0 |
| Ternary Bonsai 2.5 27B stock | 27B (base) | no disponible | 90,9 % | 2,937 s | no disponible |
| Gemini 4 Hydrogen sin curador | no disponible | no disponible | 0,0 % | 0,0 s | propietaria |

## Limitaciones y advertencias
- Modelo especializado: no es un LLM de propósito general; no sirve para generación de texto abierta, código, matemáticas ni razonamiento multi-paso.
- Solo inglés: la model card declara únicamente `en` como idioma soportado.
- Entrenamiento muy reducido: 57 ejemplos SFT y 8 pares DPO, lo que limita la generalización a escenarios no vistos.
- Dependencia del pipeline: parte del rendimiento depende de `sanitize_tool_text`, `prefilter_turns` y `PromptAssembler`, no solo del adaptador.
- Riesgo de alucinación en el modo `compact`: un resumen de 1–2 frases podría omitir detalles relevantes del log; conviene validar rutas y códigos de error en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Longitud de contexto del modelo base: no disponible; los escenarios probados llegan a 120 turnos.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Ternary Bonsai 2.5 27B, no especificada en la información disponible.
- Cifras de benchmarks reportadas por el autor en 6 escenarios; no hay validación independiente.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/xeditai/xeditai-ctx
- GGUF: https://huggingface.co/xeditai/xeditai-ctx-GGUF
- Repositorio GitHub: https://github.com/raycollabs/xeditai-ctx
- Paquete PyPI: https://pypi.org/project/xeditai-ctx/
- Ollama: https://ollama.com/xeditai/xeditai-ctx
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Extractor hermano (System 1): https://huggingface.co/xeditai/laiaric-open
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
