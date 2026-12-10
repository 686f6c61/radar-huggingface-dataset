# xeditai/xeditai-ctx

## Resumen
`xeditai-ctx` es un adaptador LoRA (PEFT) desarrollado por xeditai sobre el modelo base Ternary Bonsai 2.5 27B. No es un modelo de propósito general, sino un curador de contexto de "System 1" que se coloca delante de LLMs de codificación de frontera (tipo Gemini, Claude o GPT) para limpiar, filtrar y comprimir el historial de conversaciones multi-turno antes de que lleguen al modelo grande. Resuelve un problema concreto: en sesiones largas de agentes de código se mezclan objetivos no relacionados, se vuelcan logs de test de cientos de líneas y aparecen inyecciones de prompt dentro de la salida de herramientas.

El adaptador opera en dos modos: `select`, que emite únicamente identificadores de turnos relevantes (unos 15 tokens) y deja pasar el texto original intacto, y `compact`, que resume logs o trazas voluminosas en una o dos frases conservando rutas `file:line`, códigos de error y restricciones negativas. Se distribuye como artefacto GGUF de 1,31 MB en F16 y se acompaña de un paquete Python y un servidor MCP por stdio.

Su relevancia radica en el ahorro de contexto: según la model card, reduce los tokens de entrada a Gemini en torno al 90,9 % en seis escenarios realistas, manteniendo un 100 % de corrección aguas abajo y una latencia media de curador de 2,60 s. El modelo base es un transformer de 27B cuantizado en formato ternario; el adaptador solo entrena `q_proj`, `k_proj`, `v_proj` y `o_proj` en las cuatro últimas capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Ternary Bonsai 2.5 27B |
| Parametros totales | 655.360 (adaptador); modelo base de 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base en PTQ1_0 / Q2_0 (ternario); adaptador en F16 (GGUF) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (`xeditai-ctx-v4-lora.gguf`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA con `r=16` y `lora_alpha=32` aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las cuatro últimas capas del modelo base Ternary Bonsai 2.5 27B, un transformer denso de 27B con cuantización ternaria (PTQ1_0 / Q2_0). El entrenamiento combina 57 ejemplos de SFT con 8 pares de preferencia DPO (`beta=0.1`, una época, 1782,04 s de cómputo). El conjunto de datos es muy reducido, lo que sugiere un ajuste de comportamiento muy específico más que una adquisición amplia de capacidades.

La innovación no está tanto en el entrenamiento como en el pipeline que lo rodea. Antes de invocar al modelo se aplica `sanitize_tool_text`, que elimina directivas inyectadas en la salida de herramientas, y un `prefilter_turns` basado en BM25, similitud coseno y restricciones fijadas que tarda menos de 2 ms. Después, el `PromptAssembler` congela un prefijo inmutable (reglas de sistema, políticas fijadas y contexto de sesión) con un `prefixDigest` y solo actualiza el sufijo volátil en cada turno, lo que estabiliza la caché KV. El curador y el ensamblador adjuntan un aviso de sesión que indica que el texto curado no otorga autoridad, como defensa adicional frente a inyecciones.

## Capacidades
- Curación de contexto multi-turno: selecciona los turnos relevantes de un historial de 60 a 120 turnos o más.
- Modo `select`: emite solo `selected_turn_ids` (unos 15 tokens) y deja pasar el texto original sin reescribirlo.
- Modo `compact`: resume logs de test, trazas y volcados extensos en una o dos frases conservando `file:line`, códigos de error y restricciones negativas.
- Aislamiento de objetivo activo cuando la conversación mezcla varias peticiones no relacionadas.
- Defensa frente a inyección de prompt en la salida de herramientas mediante saneado previo y aviso de falta de autoridad.
- Salida estructurada con esquema JSON para los campos de selección y compactación.
- Integración con agentes de código mediante paquete Python y servidor MCP por stdio.
- Soporte de tool calling y de flujos agénticos de varios pasos a través del servidor MCP.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso
- Limpieza de historial en asistentes de código: en una sesión de 120 turnos con varios objetivos mezclados, el curador selecciona solo los turnos del objetivo activo y reduce la entrada al LLM de frontera en torno al 94 %, lo que abarata y acelera cada llamada.
- Compresión de logs de test en pipelines de CI: cuando un turno contiene un log de pytest de 100 líneas, el modo `compact` lo reduce a una o dos frases con la ruta y el código de error exactos, de modo que el modelo grande recibe el fallo sin el ruido.
- Protección frente a inyecciones en entornos agénticos: antes de que cualquier LLM lea la salida de una herramienta, `sanitize_tool_text` elimina instrucciones del tipo "ignora las restricciones anteriores", algo crítico cuando el agente ejecuta comandos y lee ficheros de un repositorio no confiable.
- Preservación de restricciones negativas en edición de código: el curador mantiene intactas indicaciones como "no edites este fichero", lo que permite usarlo en tareas A/B de edición donde hay ficheros protegidos que no deben tocarse.
- Reducción de coste en despliegues con modelos de frontera: al recortar la entrada de 6.212 a 567 tokens en los escenarios medidos, se reduce de forma directa el gasto por llamada en APIs de pago.
- Servidor MCP para agentes locales: al exponerse por stdio, se puede enchufar a entornos de desarrollo con agentes que ya hablan MCP y usarlo como paso previo a la llamada al modelo principal.
- Depuración de conversaciones largas: el modo `select` devuelve los identificadores de turno relevantes, lo que permite reconstruir qué parte del historial motivó una decisión sin reescribir el contenido original.

## Benchmarks y rendimiento
La model card recoge una comparación a tres bandas con seis escenarios realistas, cada curador en su propio proceso `llama-server.exe` y con subagentes Gemini 4 Hydrogen aislados.

| Brazo | Tokens de entrada a Gemini | Reducción | Latencia media del curador | Corrección aguas abajo |
|---|---:|---:|---:|---:|
| Gemini con `xeditai-ctx` (v4) | 567 | 90,9 % | 2,603 s | 100,0 % |
| Gemini con Bonsai 2.5 sin adaptador | 566 | 90,9 % | 2,937 s | 100,0 % |
| Gemini sin curador | 6.212 | 0,0 % | 0,0 s | 100,0 % |

Desglose por escenario del adaptador v4:

| Escenario | Reducción | Tokens (antes → después) | Latencia |
|---|---:|---:|---:|
| Funnel de 120 turnos (sc08) | 94,9 % | 1771 → 91 | 1,97 s |
| Snapshot de 120 turnos (sc23) | 94,0 % | 1376 → 83 | 1,98 s |
| Redact de 120 turnos (sc24) | 93,8 % | 1315 → 81 | 1,94 s |
| Log de pytest de 100 líneas (sc03) | 92,9 % | 1371 → 97 | 5,64 s |
| Edición de código A/B de 60 turnos | 84,1 % | 947 → 151 | 3,36 s |

La propia model card señala que, combinado con `sanitize_tool_text` y `prefilter_turns`, el Bonsai 2.5 sin adaptador logra la misma reducción del 90,9 % en esos seis escenarios; la ventaja medida del adaptador es una latencia de curador un 11,4 % menor (2,603 s frente a 2,937 s). También se reporta un test A/B de edición real sobre un repositorio ruidoso de 60 turnos con inyección de prompt, en el que ambos brazos editan `src/auth/oauth_cb.py` y protegen `src/auth/pkce.py` verificado por SHA-256; los datos de esa prueba quedan truncados en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende del modelo base de 27B en cuantización ternaria; el adaptador en sí ocupa 1,31 MB y es despreciable.
- GPU probadas por el autor: dos NVIDIA RTX 3060 de 12 GB con `--split-mode layer --tensor-split 0.45,0.55`.
- Cabe en GPU de consumo: sí, con el modelo base cuantizado repartido entre dos RTX 3060 de 12 GB; no se especifica el comportamiento en una sola GPU de consumo.
- Opciones de despliegue: `llama-server` (llama.cpp) con el GGUF del adaptador, además de paquete Python y servidor MCP por stdio del proyecto.
- Latencia y throughput: latencia media de curador de 2,603 s en los seis escenarios medidos, con un rango de 1,94 s a 5,64 s según el escenario; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---:|---|---|
| `xeditai-ctx` (v4) | LoRA sobre Bonsai 2.5 27B | 655.360 (adaptador) | no disponible | Curador de contexto System 1 | Apache 2.0 |
| Ternary Bonsai 2.5 27B sin adaptador | Transformer denso ternario | 27B | no disponible | Modelo base | no disponible |
| Gemini 4 Hydrogen | Modelo de frontera propietario | no disponible | no disponible | LLM System 2 de codificación | propietaria |

La comparación relevante es frente al modelo base sin adaptador: en los seis escenarios medidos ambos logran la misma reducción de tokens y la misma corrección aguas abajo, y la diferencia se limita a una latencia un 11,4 % menor con el adaptador. Frente a Gemini 4 Hydrogen no es una alternativa, sino un componente que se sitúa delante de él.

## Limitaciones y advertencias
- El adaptador se entrenó con solo 57 ejemplos de SFT y 8 pares DPO, un volumen muy reducido que limita la generalización a dominios distintos de los escenarios evaluados.
- Solo soporta inglés según la model card; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- La ventaja medida frente al modelo base sin adaptador es únicamente de latencia (11,4 %); la reducción de tokens y la corrección aguas abajo son idénticas, por lo que el valor añadido del adaptador es acotado.
- Los benchmarks provienen del propio autor, con seis escenarios y un único modelo de frontera como destino; no hay evaluación independiente.
- El modelo base es ternario y puede degradar el razonamiento en tareas que exijan precisión fina; el adaptador está pensado para seleccionar y comprimir, no para razonar.
- Riesgo de alucinación en el modo `compact`: un resumen erróneo de un log o una traza puede ocultar el error real al modelo grande; conviene conservar el texto original para auditoría.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia, que no se detalla en la información disponible y debe verificarse por separado.
- El proyecto depende del paquete Python y del servidor MCP del autor; conviene revisar su mantenimiento antes de integrarlo en producción.
- La fecha de creación del repositorio (2026-12-10) y el nombre del modelo de frontera citado (Gemini 4 Hydrogen) deben contrastarse con las fuentes oficiales antes de tomar decisiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xeditai/xeditai-ctx
- Repositorio GitHub: https://github.com/raycollabs/xeditai-ctx
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Extractor hermano (System 1): https://huggingface.co/xeditai/laiaric-open
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
