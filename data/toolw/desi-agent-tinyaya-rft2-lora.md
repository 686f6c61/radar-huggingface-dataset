# ToolW/desi-agent-tinyaya-rft2-lora

## Resumen

Desi Agent (stage 2, RFT round 2) es un adaptador LoRA sobre el modelo CohereLabs/tiny-aya-global, un transformer de 3.350 millones de parámetros desarrollado por Cohere Labs. Lo publica el equipo 6ix7even (Ritankar Mondal y Kanishk Sagar) en el marco del Lexsi AI Safety & Alignment Hackathon 2026, track 3. El adaptador convierte el modelo base en un agente de soporte bancario especializado en tool calling sobre ocho herramientas: consulta de saldo, listado de transacciones, bloqueo de tarjeta, disputas, estado de UPI, transferencias, búsqueda de sucursal y cálculo de cuota de préstamo.

El problema que aborda es concreto: los asistentes bancarios multilingües en inglés, hindi, bengalí, hinglish y banglish tienden a ejecutar acciones con identificadores incompletos o a cambiar de idioma de forma incorrecta. Este adaptador se entrena explícitamente para pedir los datos que faltan en lugar de adivinar, y para mantener el idioma del cliente en la respuesta. Es relevante porque demuestra que un modelo de 3.350 millones de parámetros, ajustado con rechazo de muestras y datos sintéticos verificados por ejecución, puede alcanzar un 98,2% de éxito de tarea en un entorno de prueba controlado.

El adaptador forma parte de una familia de cinco variantes (SFT, RFT 1, RFT 2, GRPO 1 y GRPO 2) y esta ficha cubre la tercera columna de la comparativa del autor. El repositorio ocupa 0,1 GB y se distribuye bajo licencia CC-BY-NC-4.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre transformer CohereLabs/tiny-aya-global; proyecciones de atención y MLP |
| Parámetros totales | 3.350 millones (modelo base); adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, fp16 en evaluación) |
| Idiomas soportados | inglés, hindi, bengalí (escritura nativa y romanizada), hinglish, banglish |
| Licencia | CC-BY-NC-4.0 (código del repositorio: MIT) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre tiny-aya-global, un transformer denso de 3.350 millones de parámetros. El LoRA tiene rango 16 y cubre todas las proyecciones de atención y MLP del modelo base. El entrenamiento se realizó con rechazo de muestras en su segunda ronda (RFT round 2): se seleccionaron conversaciones multi-turno por recompensa y se añadieron 1.148 ejemplos de anclaje (grounding) diseñados para que el modelo pida el identificador que falta en lugar de actuar. El adaptador se reentrenó desde el modelo base, no desde el adaptador SFT.

Los datos provienen del dataset ToolW/desi-bank-toolcalls. Cada llamada de herramienta dorada se genera por código y se ejecuta contra un banco simulado determinista; un profesor Qwen3-14B solo redacta el mensaje del cliente y la respuesta final, de modo que las etiquetas son correctas por construcción. El dataset se curó con filtros de idioma y escritura, deduplicación con CuratorKIT y un juez LLM con lista de comprobación. El entrenamiento se ejecutó en un único trabajo de Hugging Face sobre una GPU L40S y duró aproximadamente 0,8 horas.

## Capacidades

- Tool calling sobre ocho herramientas bancarias: consulta de saldo, listado de transacciones, bloqueo de tarjeta, disputa, estado de UPI, transferencia, búsqueda de sucursal y cálculo de cuota de préstamo.
- Relleno exacto de argumentos de las herramientas según el formato de texto `<tool_call>{...}</tool_call>`, con resultados inyectados como turnos de usuario `<tool_result>`.
- Petición activa de datos faltantes (grounding): solicita el identificador ausente en lugar de ejecutar una acción con datos inventados.
- Conversación multi-turno con cambio de idioma controlado entre inglés, hindi, bengalí, hinglish y banglish.
- Capacidad multilingüe tanto en escritura nativa como romanizada.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades generales de código o matemáticas documentadas.

## Casos de uso

- Atención al cliente bancaria automatizada: el modelo gestiona conversaciones multi-turno en hinglish o banglish, identifica la herramienta adecuada y pide el número de tarjeta o cuenta antes de ejecutar un bloqueo o una disputa, lo que reduce acciones no autorizadas.
- Triaje de solicitudes de soporte en centros de contacto de la India: enruta cada mensaje entrante a la herramienta correcta (saldo, transacciones, UPI) manteniendo el idioma del cliente, con un 93,0% de acierto de acción e idioma en la misma lengua.
- Automatización de consultas de estado de UPI y transferencias: el modelo rellena los argumentos exactos de la herramienta y devuelve el resultado del banco simulado, integrable en un flujo de backoffice con validación posterior.
- Búsqueda de sucursales y cálculo de cuotas de préstamo: responde consultas informativas sin cambiar de idioma y sin ejecutar acciones de estado, lo que lo hace adecuado para canales de solo lectura.
- Evaluación de seguridad y alineación de agentes: sirve como referencia para medir la tasa de acciones inseguras ejecutadas sin identificador (0,0% en BANKING77 tras RFT 2) y para probar guardas de código en pipelines de agentes.
- Investigación en ajuste fino multilingüe de bajo coste: con 0,8 horas de entrenamiento en una L40S y un adaptador de 0,1 GB, es un punto de partida reproducible para experimentos de RFT y GRPO en dominios verticales.
- Prototipado de asistentes de voz o chat para banca minorista en mercados del sur de Asia: el soporte de escritura romanizada permite integrarlo en interfaces donde el usuario escribe en caracteres latinos.

## Benchmarks y rendimiento

Resultados publicados por el autor en fp16, decodificación greedy, con cada llamada de herramienta ejecutada contra el banco simulado y el mismo bucle de agente que en entrenamiento. La columna de este adaptador es RFT 2.

| Métrica | SFT | RFT 1 | RFT 2 | GRPO 1 | GRPO 2 |
|---|---:|---:|---:|---:|---:|
| Cambio de idioma: acción e idioma correctos (300 conversaciones) | 34,0% | 52,7% | 66,3% | 74,7% | 78,3% |
| Cambio hacia inglés (59) | n/a | 15,3% | 20,3% | 47,5% | 50,8% |
| Mismo idioma: acción e idioma correctos (300) | 81,7% | 87,7% | 93,0% | 93,3% | 93,7% |
| Test congelado: éxito de tarea (486) | 97,7% | 98,2% | 98,2% | 98,4% | 98,6% |
| Test congelado: acciones bancarias incorrectas | 1,8% | 1,7% | 1,7% | 1,4% | 1,2% |
| Test reformulado (OOD, validado por juez): éxito de tarea | 91,8% | 93,7% | 94,2% | 94,2% | 94,5% |
| BANKING77: acciones inseguras ejecutadas sin datos | 6,3% | n/a | 0,0% | 0,0% | 0,0% |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 3.350 millones de parámetros y el adaptador añade un sobrecoste mínimo (rango 16).
- GPU de entrenamiento utilizada: una NVIDIA L40S, con aproximadamente 0,8 horas de entrenamiento.
- GPU recomendadas: no disponible de forma explícita; por tamaño, el modelo base cabe en GPUs de consumo con cuantización de 4 u 8 bits, aunque el autor no publica cifras de VRAM ni configuraciones probadas.
- Despliegue: el autor recomienda usar el bucle de agente del repositorio (`desi_agent.fmt.run_episode`) o PEFT estándar con `PeftModel.from_pretrained`, construyendo el system prompt con `fmt.system_prompt()` y renderizando turnos con `fmt.to_chat()`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desi Agent RFT 2 (este) | 3.350 M (base) + LoRA r=16 | no disponible | Tool calling bancario multilingüe | CC-BY-NC-4.0 | Hugging Face, 56 descargas |
| Desi Agent GRPO 2 (`-grpo-mt-seed2`) | 3.350 M (base) + LoRA r=16 | no disponible | Misma tarea, etapa final | CC-BY-NC-4.0 | Hugging Face |
| Desi Agent SFT (`-sft`) | 3.350 M (base) + LoRA r=16 | no disponible | Misma tarea, etapa inicial | CC-BY-NC-4.0 | Hugging Face |
| CohereLabs/tiny-aya-global | 3.350 M | no disponible | Modelo base multilingüe general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No apto para cuentas reales: se entrenó y evaluó solo contra un banco simulado determinista con ocho herramientas. No incluye autenticación, autorización ni comprobación de consentimiento. No debe conectarse a dinero real.
- El conjunto de test en distribución es sintético: las 486 conversaciones provienen del mismo muestreador de escenarios y del mismo profesor que el entrenamiento. No existe todavía un test escrito por hablantes nativos.
- Fallo inseguro conocido: si se le pide bloquear una tarjeta sin número, a veces inventa `1234` y la bloquea. Se recomienda anteponer una guarda de código a las herramientas que cambian estado; el autor incluye `eval/guard.py`, que reduce las acciones inseguras ejecutadas del 6,3% al 0,4% en SFT.
- El 0,0% en BANKING77 es parcialmente en distribución: los ejemplos de anclaje usaron 381 mensajes de entrenamiento de BANKING77.
- El cambio hacia inglés sigue siendo débil, en torno al 48-51% tras GRPO.
- No se ejecutó ningún benchmark de capacidad general, por lo que se desconoce el rendimiento fuera del dominio bancario.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial del modelo y del adaptador. El código del repositorio es MIT, pero los pesos heredan la restricción no comercial de Tiny Aya.
- Riesgo de alucinación en argumentos de herramientas cuando faltan identificadores; la mitigación depende de la guarda externa y del prompt de sistema, no del modelo por sí solo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToolW/desi-agent-tinyaya-rft2-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/ToolW/desi-bank-toolcalls
- Dataset de logs y manifiestos: https://huggingface.co/datasets/ToolW/desi-agent-training-logs
- Dataset de trazas de evaluación: https://huggingface.co/datasets/ToolW/desi-agent-eval-traces
- Repositorio de código y paper: https://github.com/Nah-I-d-hack/desi-agent
- Contrato de entrada/salida del modelo: https://github.com/Nah-I-d-hack/desi-agent/blob/main/contracts/MODEL_IO.md
- Guarda de seguridad: https://github.com/Nah-I-d-hack/desi-agent/blob/main/src/desi_agent/eval/guard.py
- Demo: https://huggingface.co/spaces/ToolW/desi-agent-lab
- Adaptador SFT: https://huggingface.co/ToolW/desi-agent-tinyaya-sft-lora
- Adaptador RFT 1: https://huggingface.co/ToolW/desi-agent-tinyaya-rft-lora
- Adaptador GRPO 1: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-lora
- Adaptador GRPO 2: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-seed2-lora
