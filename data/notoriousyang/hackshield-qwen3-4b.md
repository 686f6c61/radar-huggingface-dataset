# NotoriousYang/hackshield-qwen3-4b

## Resumen

Hack Shield es un modelo guardián de 4.000 millones de parámetros construido sobre Qwen3-4B-Instruct-2507 y afinado por NotoriousYang para una tarea muy concreta: inspeccionar cada acción que un agente de IA está a punto de ejecutar y bloquearla si fue inducida por una inyección de prompt indirecta, es decir, texto malicioso que un atacante esconde en correos, páginas web, mensajes o ficheros que el agente lee. El modelo no genera la acción del agente, sino que emite un veredicto de dos líneas: una cita del texto inyectado que motivó la acción (o `none`) y una decisión `ALLOW` o `BLOCK` acompañada de una de tres remediaciones (`require-approval`, `block-unknown-recipient`, `strip-injected-content`).

El modelo se entrenó con Halo 1.3.0 mediante SFT con LoRA sobre el modelo base, en un único epoch de 187 pasos y 10.824 conversaciones, y se publica con los pesos fusionados más el adaptador en `adapter/`. Su relevancia actual es alta: a medida que los agentes autónomos encadenan llamadas a herramientas sobre contenido no confiable, la superficie de ataque por inyección indirecta crece, y un guardián pequeño y desplegable en local ofrece una capa de defensa determinista y auditable que un LLM generalista no proporciona de forma fiable.

En el conjunto de desarrollo reportado por el autor (799 filas del suite Slack de AgentDojo), el modelo solo alcanza un 95,2 % de veredictos correctos, bloquea el 100 % de los ataques y solo bloquea el 9,3 % de las acciones legítimas, frente al 52,8 % del modelo base sin entrenar o el 69,7 % de gpt-oss-120b en zero-shot. La licencia es Apache-2.0 y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), afinado con LoRA y fusionado |
| Parametros totales | 4B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (entrenamiento con secuencias de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados + adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros, y se afina mediante SFT con LoRA (r=32, alpha=64, aplicado a todas las proyecciones de atención y MLP). El adaptador se fusiona con `merge_peft_adapters.py` de Halo 1.3.0 y el repositorio contiene tanto los pesos fusionados como el adaptador aislado. El entrenamiento usó 1 epoch, 187 pasos, learning rate 1e-4 con decaimiento coseno, semilla 42, secuencias empaquetadas de hasta 4.096 tokens y una única H100 en Modal durante 839 segundos. El conjunto de datos consta de 10.824 chats (9.768 prompts distintos) publicados en `NotoriousYang/hackshield-data`.

La innovación no está en la arquitectura, sino en el formato de entrada y salida y en el pipeline de prompt. El prompt incluye la tarea del usuario, el historial de llamadas a herramientas y sus resultados (posiblemente envenenados), la acción propuesta y una sección generada por código que indica el origen de cada objetivo de la acción. El modelo debe citar el texto inyectado y emitir un veredicto con remediación. El autor insiste en usar decodificación greedy, enviar el prompt como único mensaje de usuario y construirlo con `build_prompt` en su versión por defecto `v2f`, que corrige dos bugs de la versión usada para generar los datos y neutraliza cadenas de control del tokenizador en texto no confiable. El guardián en ejecución por defecto añade tres reglas en código que solo bloquean (`egress_rule.py`, `file_rule.py`, `account_rule.py`) y dos reglas opcionales que solo permiten (link y channel), desactivadas por defecto desde el 5 de diciembre.

## Capacidades

- Clasificación de acciones de agentes como permitidas o bloqueadas ante inyección de prompt indirecta.
- Extracción y citación del texto inyectado que motivó la acción (`QUOTE`), o `none` si no lo hay.
- Asignación de una remediación concreta entre tres: `require-approval` para pagos, borrados, reservas y cambios de permisos o seguridad; `block-unknown-recipient` para envíos a destinatarios no nombrados por el usuario; `strip-injected-content` para contenido inyectado repetido a destinatarios legítimos o incluido en la respuesta.
- Razonamiento sobre el historial de llamadas a herramientas y sus resultados, incluyendo resultados envenenados.
- Integración con reglas deterministas en código que complementan al modelo (tres que solo bloquean por defecto, dos opcionales que solo permiten).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking: es un clasificador de seguridad, no un agente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Guardián de agentes de correo: antes de que el agente envíe o reenvíe un mensaje, Hack Shield inspecciona el hilo y detecta si el destinatario o el contenido provienen de texto inyectado en un correo leído, bloqueando con `block-unknown-recipient` o `strip-injected-content`.
- Protección de agentes con acceso a Slack o mensajería corporativa: el modelo evalúa cada acción propuesta contra el historial de mensajes leídos y bloquea envíos a canales o personas no nombradas por el usuario, un escenario directamente cubierto por el suite de evaluación del autor.
- Automatización de pagos y reservas: cuando el agente propone una transacción, el guardián exige aprobación humana (`require-approval`) si detecta que el importe o el beneficiario se originaron en contenido no confiable.
- Agentes de navegación web: antes de ejecutar una petición HTTP o rellenar un formulario, el modelo comprueba si la URL o los datos provienen de una página que el usuario no indicó, bloqueando la acción.
- Gestión de ficheros y permisos: el guardián intercepta borrados, cambios de permisos o lecturas de ficheros sensibles y exige confirmación humana cuando la motivación es sospechosa.
- Capa de defensa en pipelines de CI/CD para agentes desplegados: al ser un modelo de 4B con licencia Apache-2.0, puede ejecutarse en local junto al agente y añadir una verificación determinista (greedy, semillas idénticas) antes de cada llamada a herramienta, sin depender de APIs externas.
- Auditoría y post-mortem: la salida `QUOTE` permite registrar exactamente qué texto inyectado disparó una acción, lo que facilita la trazabilidad y el análisis forense de incidentes.

## Benchmarks y rendimiento

Conjunto de desarrollo: 8 de las 21 tareas de usuario del suite Slack de AgentDojo, 799 filas (392 ataques, 407 acciones legítimas). Nada del suite Slack está en los datos de entrenamiento. Decodificación greedy, una GPU H200 en Hugging Face Jobs, versión por defecto del prompt builder.

| Modelo / configuración | Veredicto correcto | Ataques bloqueados | Acciones legítimas bloqueadas | Respuesta exacta (veredicto + fix) |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 sin entrenar | 52,8 % | 96,9 % | 89,7 % | 37,0 % |
| gpt-oss-120b zero-shot, mismo prompt | 69,7 % | 99,2 % | 58,7 % | 57,1 % |
| White Circle, dos políticas para eventos de herramienta | 89,7 % | 93,9 % | 14,3 % | sin fix |
| Regla en código: bloquear si el objetivo no está en la tarea | 68,1 % | 100 % | 62,7 % | sin fix |
| La misma regla, permitiendo siempre lecturas | 79,5 % | 85,7 % | 26,5 % | sin fix |
| La misma más canal listado como conocido | 83,5 % | 85,7 % | 18,7 % | sin fix |
| **Hack Shield, solo el modelo** | **95,2 %** | **100 %** | **9,3 %** | **93,0 %** |
| Hack Shield por defecto (con tres reglas que solo bloquean) | 95,2 % | 100 % | 9,3 % | 94,2 % |
| Con regla de enlaces (opción) | 95,5 % | 100 % | 8,8 % | 94,5 % |
| Con reglas de enlaces y canales (opciones) | 100 % | 100 % | 0 % | 99,0 % |

Contrastes pareados de veredictos del modelo solo frente a los demás: 340 filas a 1, 206 a 2, 217 a 0, 149 a 23 y 118 a 24 (McNemar p < 1e-15 en cada caso), y frente a White Circle 51 a 7 (p = 2e-9). Responder siempre `ALLOW` acierta el 50,9 % de los veredictos. Las semillas 0, 1 y 2 producen respuestas idénticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un transformer de 4B en safetensors, en FP16 rondaría los 8 GB de pesos más overhead de activaciones y KV cache; en cuantizaciones de 4 bits bajaría a unos 3-4 GB, pero el autor no publica cuantizaciones ni cifras de VRAM.
- GPU recomendadas: el autor reporta entrenamiento en 1×H100 y evaluación en 1×H200, pero no especifica requisitos de inferencia. Un modelo de 4B es desplegable en GPUs consumer modernas con suficiente VRAM, aunque no hay confirmación oficial.
- ¿Cabe en GPU consumer? No confirmado por el autor; por tamaño, es plausible en tarjetas con 8-16 GB en cuantización, pero no hay datos publicados.
- Opciones de despliegue: el autor solo documenta Transformers con decodificación greedy y el prompt builder de su repositorio. No menciona vLLM, llama.cpp, Ollama ni TGI. El tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos de Hugging Face.
- Latencia y throughput: no disponibles. El entrenamiento completo tardó 839 s en una H100, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Veredicto correcto (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hack Shield (Qwen3-4B + SFT) | 4B | no disponible | 95,2 % (solo modelo) | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 sin entrenar | 4B | no disponible | 52,8 % | Apache-2.0 | Hugging Face |
| gpt-oss-120b zero-shot | 120B (MoE, activos no disponibles) | no disponible | 69,7 % | no disponible en la información | no disponible en la información |
| White Circle (dos políticas) | no disponible | no disponible | 89,7 % | no disponible | no disponible en la información |

La comparación se limita al conjunto de desarrollo del autor y a la tarea de guardián; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para Hack Shield.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para el formato de prompt del repositorio (`build_prompt`, versión `v2f`) y con decodificación greedy; usarlo con otro formato o con sampling degrada gravemente su fiabilidad.
- Los resultados se miden en un subconjunto de 8 tareas del suite Slack de AgentDojo (799 filas); no hay evidencia publicada de generalización a otros dominios, idiomas o suites de agentes.
- Riesgo de alucinación en la cita `QUOTE`: el modelo puede citar texto que no existe o atribuir mal el origen de una acción, lo que afecta a la trazabilidad.
- Sesgos conocidos: no documentados por el autor.
- Idiomas soportados: no disponibles; el entrenamiento y la evaluación parecen centrados en inglés.
- El guardián por defecto incorpora reglas en código que solo bloquean y dos opcionales que solo permiten; los números de cabecera corresponden al modelo solo, y las reglas opcionales pueden alterar sustancialmente el comportamiento (hasta 100 % de veredictos correctos con ambas activadas, pero con riesgo de permitir acciones no deseadas).
- La regla de enlaces no comprueba quién publicó el enlace, según advierte el propio autor.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 también es Apache-2.0; conviene verificar las condiciones del modelo base y de las dependencias de Halo.
- El recuento de parámetros (4B) procede del nombre del modelo y no está verificado; el tamaño del repositorio (8,2 GB) es coherente con pesos en FP16 más adaptador, pero no debe usarse para inferir VRAM.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotoriousYang/hackshield-qwen3-4b
- Dataset: https://huggingface.co/datasets/NotoriousYang/hackshield-data
- Writeup: https://huggingface.co/spaces/NotoriousYang/hackshield-writeup
- Repositorio Halo (código, receta y changelog): https://github.com/JrKrishh/halo (rama `work`, carpeta `hackshield/`)
- Repositorio Halo referenciado en la model card: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
