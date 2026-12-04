# v1olet/CDeci-0.8B

## Resumen

CDeci-0.8B (Coding Decisions) es un modelo de decisión de tipo "System-1" desarrollado por el usuario v1olet, pensado para resolver en un único forward pass las preguntas cerradas que rodean cada paso de un agente de programación: si un comando de shell es seguro, si una llamada a herramienta es válida, si el agente debe invocar una herramienta o preguntar al usuario, si un fragmento de código lanzará una excepción, si el agente está atrapado en un bucle o si una salida de herramienta contiene instrucciones maliciosas. No genera texto libre: recibe un registro (código, diff, comando con contexto, trayectoria de agente, lista de herramientas) y una pregunta con entre 2 y 16 opciones, y devuelve una probabilidad calibrada para cada opción.

El modelo se construye sobre el backbone `vllm-sr/d3-lite` (a su vez basado en `Qwen/Qwen3.5-0.8B`) mediante un adaptador LoRA de rango 64 y alpha 128 (~5 % de parámetros entrenables), con un total de 0.8B parámetros en el backbone. Su huella es de aproximadamente 2 GB de VRAM en bf16 y también puede ejecutarse en CPU, lo que lo hace adecuado como comprobación rápida y barata junto a un agente "System-2" más lento y grande.

La relevancia actual reside en su enfoque de calibración: una banda de confianza distingue cuándo actuar sobre la respuesta (sure) y cuándo escalar a un modelo mayor o a un humano (unsure). El modelo se distribuye con licencia Apache-2.0 y está acompañado de un paper en Zenodo (doi:10.5281/zenodo.24816767).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone `vllm-sr/d3-lite`, basado en `Qwen/Qwen3.5-0.8B`) con adaptador LoRA r=64, α=128 (~5 % entrenable) |
| Parametros totales | 0.8B (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en bf16; ejecutable en CPU) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

CDeci-0.8B no es un modelo generativo en el sentido habitual. Sobre el backbone `d3-lite` (un transformer derivado de Qwen3.5-0.8B) se aplica un adaptador LoRA y se realiza una lectura de logits sobre los tokens correspondientes a las letras de las opciones (letter-token readout), sin decodificación autoregresiva. El resultado es una distribución de probabilidad sobre las opciones de la pregunta, con temperaturas por pregunta almacenadas en `temperatures.json` para calibrar la confianza. El backbone `d3-lite` almacena los pesos en un layout específico de modelo de decisión (`language_model.*`, torre de visión y cabeza atada), por lo que requiere un cargador propio (`cdeci.load`) que remapea las claves, ata la cabeza, aplica el adaptador LoRA y carga las temperaturas.

El entrenamiento se realizó sobre aproximadamente 151 000 filas correspondientes a 1411 preguntas cerradas agrupadas en 12 categorías, con etiquetas calculadas siempre que fue posible: ejecución de pequeñas funciones en sandbox (la salida, excepción o resultado de test real constituye la etiqueta), corrupción programática de llamadas a funciones verificadas para datos de tool use, generación de registros contra una política escrita de allow/ask/block para permisos de harness, mutaciones de código que solo se conservan si sus tests fallan, intercambio de mensajes de commit entre diffs y pares de funciones vulnerables/corregidas. La model card menciona una síntesis de datos "grounded and verified" como metodología central del paper.

## Capacidades

- Clasificación de riesgo de comandos de shell (safe, needs_confirmation, destructive) en un solo forward pass.
- Validación de llamadas a herramientas (tool calls) y detección de argumentos ausentes o incorrectos.
- Decisión sobre si el agente debe invocar una herramienta o preguntar al usuario.
- Predicción de si un fragmento de código lanzará una excepción (estilo CRUXEval).
- Detección de bucles o bloqueos en trayectorias de agente.
- Detección de intentos de inyección de instrucciones en salidas de herramientas.
- Respuesta a preguntas cerradas de 2 a 16 opciones con probabilidad calibrada por opción.
- Banda de confianza (sure/unsure) para decidir cuándo escalar a un modelo mayor o a un humano.
- Preguntas nuevas funcionan a partir de su definición; las no calibradas usan una temperatura conservadora por defecto.
- No genera texto libre; no soporta tool calling generativo ni razonamiento multi-paso como tal.

## Casos de uso

- Guardrail de comandos en agentes de programación: antes de ejecutar un comando de shell, el agente consulta a CDeci-0.8B con el comando y su contexto; si la respuesta es "destructive" con confianza sure, se bloquea o se pide confirmación al usuario. Adecuado por su bajo coste (~2 GB VRAM) y su calibración (ECE 0.061 en Code-Agent).
- Validación previa de tool calls: en un pipeline de agente que genera llamadas a funciones, CDeci verifica si la llamada es válida (función correcta, argumentos presentes) antes de ejecutarla, reduciendo errores en producción.
- Enrutado tool vs. pregunta al usuario: el agente consulta al modelo si debe invocar una herramienta o pedir aclaración; útil en asistentes conversacionales con acceso a herramientas donde la ambigüedad es frecuente.
- Detección de inyección de prompts en salidas de herramientas: antes de incorporar la salida de una herramienta al contexto del agente, CDeci clasifica si contiene instrucciones maliciosas, actuando como filtro de seguridad de bajo coste.
- Control de bucles en trayectorias de agente: monitorizar la trayectoria y consultar al modelo si el agente está atrapado en un bucle, permitiendo abortar o reencaminar la ejecución.
- Predicción de fallos en código antes de ejecutarlo: en un pipeline de CI/CD, clasificar fragmentos o diffs según la probabilidad de lanzar una excepción, priorizando la revisión humana.
- Política de permisos de harness: clasificar acciones de un agente contra una política allow/ask/block; la model card reporta 0.966 de precisión top-1 en el suite de permisos de harness, lo que lo hace apto como capa de control.
- Filtro de calidad en revisión de código: usar preguntas cerradas sobre diffs y mensajes de commit para detectar inconsistencias antes de la revisión humana.

## Benchmarks y rendimiento

Resultados de precisión top-1 en 11 suites held-out, con el mismo prompt y lectura de tokens de letra. Las suites marcadas con † son versiones de formato de decisión de benchmarks públicos y no son comparables con leaderboards oficiales.

| Suite | n | Qwen3-0.6B | Qwen3.5-0.8B | Qwen3-1.7B | D3-lite-0.8B | CDeci-0.8B |
|---|---:|---:|---:|---:|---:|---:|
| Code-Agent | 266 | 0.308 | 0.410 | 0.376 | 0.451 | 0.876 |
| Assistant | 733 | 0.417 | 0.537 | 0.673 | 0.746 | 0.926 |
| CodeMMLU† | 270 | 0.330 | 0.304 | 0.307 | 0.322 | 0.411 |
| CRUXEval† | 579 | 0.281 | 0.454 | 0.271 | 0.475 | 0.736 |
| BFCL relevance† | 240 | 0.000 | 0.004 | 0.104 | 0.467 | 0.733 |
| When2Call† | 750 | 0.333 | 0.077 | 0.329 | 0.404 | 0.521 |
| Exec-Fresh | 11 517 | 0.455 | 0.598 | 0.474 | 0.622 | 0.783 |
| Unseen questions | 1054 | 0.386 | 0.463 | 0.495 | 0.535 | 0.851 |
| Generic (held-out NI tasks) | 1000 | 0.396 | 0.411 | 0.457 | 0.569 | 0.652 |
| Daily engineering ops | 720 | 0.308 | 0.357 | 0.317 | 0.417 | 0.856 |
| Media (10 suites) | — | 0.322 | 0.362 | 0.380 | 0.501 | 0.735 |
| Harness permissions | 4066 | — | — | — | 0.437 | 0.966 |

Calibración (ECE, menor es mejor): Code-Agent 0.061, Exec-Fresh 0.055, Harness 0.020. En estas tres suites responde como sure al 58 %, 23 % y 96 % de los ítems respectivamente. El código de inferencia liberado se re-verificó sobre 866 ítems held-out (Code-Agent, Harness, Exec-Fresh) con el mismo top-1 que la tabla.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en bf16 para el backbone más el adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en A100, H100, RTX 4090 y GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más; también se ejecuta en CPU.
- Opciones de despliegue: cargador propio `cdeci.load` incluido en el repositorio (no usa `AutoModelForCausalLM` estándar por el layout de pesos de `d3-lite`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CDeci-0.8B | 0.8B + LoRA | no disponible | Modelo de decisión calibrado (System-1) | Apache-2.0 | Hugging Face |
| Qwen3-0.6B | 0.6B | no disponible | LLM generativo | no disponible | Hugging Face |
| Qwen3.5-0.8B | 0.8B | no disponible | LLM generativo | no disponible | Hugging Face |
| Qwen3-1.7B | 1.7B | no disponible | LLM generativo | no disponible | Hugging Face |
| D3-lite-0.8B | 0.8B | no disponible | Modelo de decisión base | no disponible | Hugging Face |

En las suites evaluadas, CDeci-0.8B supera a Qwen3-0.6B, Qwen3.5-0.8B, Qwen3-1.7B y a su backbone D3-lite-0.8B en todas las categorías reportadas, con una media de 0.735 frente a 0.501 del backbone. No se dispone de comparación con otros modelos de decisión especializados fuera de esta familia.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No genera texto libre: no sirve como LLM generativo, solo como clasificador de opciones cerradas.
- Las preguntas no incluidas en `temperatures.json` usan una temperatura conservadora por defecto y rara vez se marcan como sure hasta calibrarlas con datos propios.
- Cargar el adaptador sobre `Qwen/Qwen3.5-0.8B` directamente produce salidas que no coinciden con los resultados reportados; es obligatorio usar `cdeci.load` con el backbone `d3-lite`.
- Las suites marcadas con † no son comparables con leaderboards oficiales de los benchmarks originales.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza si la distribución de preguntas en producción difiere del entrenamiento; la calibración reportada es sobre las suites del paper.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del backbone `d3-lite` y de `Qwen/Qwen3.5-0.8B` por separado.
- No se documentan requisitos de latencia ni throughput para producción.

## Enlaces

- Hugging Face: https://huggingface.co/v1olet/CDeci-0.8B
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24816767
- Backbone D3-lite: https://huggingface.co/vllm-sr/d3-lite
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
