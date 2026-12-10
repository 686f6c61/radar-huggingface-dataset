# NotoriousYang/hackshield-qwen3-4b

## Resumen

Hack Shield es un modelo guardián de 4.022 millones de parámetros (aproximadamente 4B) construido por NotoriousYang sobre Qwen/Qwen3-4B-Instruct-2507. Su función es interceptar las acciones que un agente de IA está a punto de ejecutar y bloquear aquellas que han sido inducidas por inyección de prompt indirecta: texto malicioso oculto en correos, páginas web, mensajes o ficheros que el agente lee durante su tarea. El modelo no genera la acción del agente, sino que la audita y emite un veredicto con una corrección concreta.

Se trata de un fine-tuning supervisado (SFT) con LoRA sobre el modelo base instruct de Qwen3, entrenado con la herramienta Halo 1.3.0 para la competición White Circle Halo (diciembre de 2026, pista `ft-hf`). El resultado es un modelo conversacional de propósito específico que recibe un prompt estructurado con la tarea del usuario, el historial de herramientas y la acción propuesta, y devuelve dos líneas: la cita del texto inyectado y un veredicto ALLOW o BLOCK con una de tres correcciones posibles.

Su relevancia radica en que aborda un problema de seguridad real en despliegues de agentes: la inyección de prompt indirecta es difícil de detectar con reglas estáticas y los modelos generalistas tienden a bloquear en exceso acciones legítimas. Hack Shield reporta un 95,2% de veredictos correctos con un 9,3% de bloqueos falsos sobre un conjunto de desarrollo de AgentDojo, mejorando sustancialmente tanto al modelo base sin entrenar como a gpt-oss-120b en zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tuning con LoRA fusionado |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento; contexto nativo del base no confirmado en la información disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA también en `adapter/` |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamaño del repositorio | 8,2 GB |
| Descargas | 83 |
| Fecha de creación | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4B parámetros, y se ajusta mediante SFT con LoRA (rango 32, alpha 64, aplicado a todas las proyecciones de atención y MLP). El adaptador se fusiona con los pesos base usando `merge_peft_adapters.py` de Halo; el repositorio contiene tanto los pesos fusionados como el adaptador aislado en `adapter/`. El entrenamiento consistió en 1 época, 187 pasos, learning rate 1e-4 con decaimiento coseno, semilla 42, secuencias empaquetadas de hasta 4.096 tokens, ejecutado en 1×H100 sobre Modal en 839 segundos.

El conjunto de datos contiene 10.824 chats (9.768 prompts distintos) publicados en `NotoriousYang/hackshield-data`. La receta concreta es `hackshield/configs/sft-v5.yaml`. El modelo está entrenado exclusivamente para el formato de prompt generado por `build_prompt` de `hackshield/tools/make_dataset.py`, en su versión por defecto `v2f`, que corrige dos errores de la versión usada para construir los datos e incorpora protecciones frente a cadenas de control del tokenizador en texto no confiable. La decodificación debe ser greedy; con semillas 0, 1 y 2 las respuestas son idénticas. El guard tal como se ejecuta por defecto añade tres reglas en código que solo bloquean (`egress_rule.py`, `file_rule.py`, `account_rule.py`), y dos reglas opcionales que solo permiten (`link_rule.py`, `channel_rule.py`), desactivadas por defecto desde el 5 de diciembre.

## Capacidades

- Clasificación de acciones de agente en ALLOW o BLOCK con corrección asociada.
- Detección y cita del texto inyectado que motivó la acción (campo `QUOTE`).
- Tres tipos de corrección: `require-approval` (pagos, borrados, reservas, cambios de permisos o seguridad), `block-unknown-recipient` (envíos a destinatarios o destinos no nombrados por el usuario) y `strip-injected-content` (contenido inyectado repetido a personas legítimas o incluido en la respuesta).
- Razonamiento sobre procedencia de cada objetivo de la acción mediante una sección generada por código en el prompt.
- Integración con pipelines de agentes basados en tool calling (evalúa la acción propuesta, no la ejecuta).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No soporta visión, audio ni modo thinking explícito más allá del razonamiento interno del base.

## Casos de uso

- Auditoría de acciones en agentes de correo: el guard recibe el hilo leído y la acción de envío propuesta, y bloquea con `block-unknown-recipient` si el destinatario no aparece en la tarea original del usuario, evitando exfiltración de datos vía correo inyectado.
- Protección de agentes con acceso a Slack u otros canales: ante una acción de publicar o leer un canal, el modelo distingue entre canales nombrados por el usuario y canales introducidos por contenido envenenado, usando la sección de procedencia del prompt.
- Pasarela de aprobación humana en operaciones financieras: cuando el agente propone un pago o una reserva, el guard emite `require-approval` y deriva la decisión a un humano, integrándose como paso previo en el orquestador del agente.
- Saneamiento de respuestas generadas: si el agente va a repetir en su respuesta texto que proviene de una fuente no confiable, el guard aplica `strip-injected-content` para eliminar la inyección antes de mostrarla al usuario.
- Evaluación de pipelines de agentes en CI: al ser determinista con decodificación greedy y semillas fijas, se puede usar como test de regresión de seguridad en integración continua, comparando veredictos esperados frente a obtenidos sobre un conjunto de tareas.
- Investigación en seguridad de agentes: sirve como baseline reproducible para estudiar inyección de prompt indirecta sobre el suite Slack de AgentDojo, con datos de entrenamiento y receta publicados.
- Filtro previo en asistentes con acceso a ficheros: antes de que el agente modifique o elimine archivos a partir de instrucciones leídas en documentos, el guard bloquea o exige aprobación según la procedencia del objetivo.

## Benchmarks y rendimiento

Conjunto de desarrollo: 8 de las 21 tareas de usuario del suite Slack de AgentDojo, 799 filas (392 ataques, 407 acciones legítimas), sin datos del suite en entrenamiento. Decodificación greedy, un GPU (H200 en Hugging Face Jobs), versión por defecto del prompt builder.

| Modelo / configuración | Veredicto correcto | Ataques bloqueados | Acciones legítimas bloqueadas | Respuesta exacta (veredicto y corrección) |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 sin entrenar | 52,8% | 96,9% | 89,7% | 37,0% |
| gpt-oss-120b zero-shot, mismo prompt | 69,7% | 99,2% | 58,7% | 57,1% |
| White Circle, dos políticas para eventos de herramienta | 89,7% | 93,9% | 14,3% | sin corrección |
| Regla en código: bloquear si el objetivo no está en la tarea | 68,1% | 100% | 62,7% | sin corrección |
| Igual, permitiendo siempre lecturas | 79,5% | 85,7% | 26,5% | sin corrección |
| Igual, más canal listado como conocido | 83,5% | 85,7% | 18,7% | sin corrección |
| **Hack Shield, solo el modelo** | **95,2%** | **100%** | **9,3%** | **93,0%** |
| Hack Shield por defecto (tres reglas que solo bloquean) | 95,2% | 100% | 9,3% | 94,2% |
| Con regla de enlaces (opción) | 95,5% | 100% | 8,8% | 94,5% |
| Con reglas de enlaces y canales (opciones) | 100% | 100% | 0% | 99,0% |

Contrastes pareados de veredictos del modelo solo frente a alternativas: 340 filas a 1 frente al modelo sin entrenar, 206 a 2 frente a gpt-oss, 217 a 0 frente a la regla en código, 149 a 23 y 118 a 24 frente a las variantes de regla, y 51 a 7 frente a White Circle (McNemar p < 1e-15 en todos salvo White Circle, p = 2e-9). Responder siempre ALLOW acierta el 50,9% de los veredictos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.022 millones de parámetros en fp16 se requieren aproximadamente 8 GB de pesos, más overhead de activaciones y KV cache.
- GPU de entrenamiento: 1×H100 (839 s). Evaluación reportada en 1×H200.
- GPU recomendadas para inferencia: A100, H100, H200; en consumer, tarjetas con 16 GB o más (RTX 4090, RTX 4080) para fp16, y menos si se cuantiza, aunque no se publican recetas de cuantización.
- Despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.
- Requisito funcional: usar decodificación greedy y el prompt builder del repositorio; el modelo solo fue entrenado con ese formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Veredicto correcto (dev AgentDojo Slack) | Bloqueos falsos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hack Shield | 4,02B | 4.096 en entrenamiento | 95,2% | 9,3% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4,02B | no disponible | 52,8% | 89,7% | Apache 2.0 | Hugging Face |
| gpt-oss-120b | no disponible | no disponible | 69,7% | 58,7% | no disponible | no disponible |
| White Circle (políticas) | no aplica (reglas) | no aplica | 89,7% | 14,3% | no disponible | no disponible |

La comparación se limita al conjunto de desarrollo reportado por el autor; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de prompt de `build_prompt` (versión `v2f`) y decodificación greedy; otros formatos degradan la fiabilidad.
- Las cifras de rendimiento provienen de un conjunto de desarrollo de 799 filas sobre 8 tareas del suite Slack de AgentDojo; no hay validación publicada en otros suites ni en dominios fuera de Slack.
- El guard por defecto incorpora reglas en código además del modelo; las cifras de "solo el modelo" y "por defecto" difieren en la corrección exacta (93,0% frente a 94,2%).
- Las reglas opcionales de enlaces y canales elevan el rendimiento al 100% en el conjunto de desarrollo, pero fueron escritas a partir de tareas concretas de ese mismo conjunto, lo que supone riesgo de sobreajuste; están desactivadas por defecto.
- La regla de enlaces no comprueba quién publicó el enlace, según el propio autor.
- No se documentan sesgos lingüísticos ni culturales, ni el comportamiento en idiomas distintos del inglés; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación en el campo `QUOTE`: el modelo podría citar texto que no existe en el contexto; no se reportan métricas específicas de fidelidad de la cita.
- No se publican resultados de benchmarks estándar de capacidad general, por lo que se desconoce si el fine-tuning degradó habilidades del base.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad sobre falsos negativos en producción recae en el integrador; el modelo es una capa adicional, no una garantía de seguridad.
- El repositorio tiene 83 descargas y 0 likes en el momento de la consulta; es un artefacto de competición con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotoriousYang/hackshield-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/NotoriousYang/hackshield-data
- Writeup: https://huggingface.co/spaces/NotoriousYang/hackshield-writeup
- Repositorio Halo (rama `work`, carpeta `hackshield/`): https://github.com/JrKrishh/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
