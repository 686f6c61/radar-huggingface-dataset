# ToolW/desi-agent-tinyaya-sft-lora

## Resumen

Desi Agent (etapa 1, SFT) es un adaptador LoRA sobre CohereLabs/tiny-aya-global, un modelo base de 3.350 millones de parámetros, que lo especializa como agente de soporte bancario con capacidad de tool calling. Lo desarrollan Ritankar Mondal y Kanishk Sagar (equipo 6ix7even) en el marco del Lexsi AI Safety & Alignment Hackathon 2026, pista 3. El adaptador elige entre 8 herramientas bancarias (consulta de saldo, transacciones, bloqueo de tarjeta, disputas, estado de UPI, transferencias, búsqueda de sucursal y cálculo de cuota de préstamo), rellena los argumentos de forma exacta y pide los datos que faltan en lugar de inventarlos.

El problema que aborda es concreto: los modelos pequeños multilingües fallan al emitir llamadas a herramientas bien formadas en contextos de código mezclado (hinglish, banglish) y tienden a ejecutar acciones de cambio de estado sin los datos necesarios. Este adaptador se entrena con datos cuyas etiquetas de tool call se generan por código y se ejecutan contra un banco simulado, de modo que las etiquetas son correctas por construcción, y un profesor Qwen3-14B solo redacta los mensajes de cliente y las respuestas finales.

Es relevante ahora porque demuestra que un modelo de 3.350 millones de parámetros con un LoRA de rango 16 puede superar ampliamente a su base y a un profesor mucho mayor en una tarea de agente acotada: 97,7 % de éxito de tarea frente a 45,9 % del base y 67,5 % del profesor Qwen3-14B. El adaptador ocupa 0,2 GB y se entrenó en dos T4 de Kaggle en unas 2,2 horas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre transformer decoder-only (CohereLabs/tiny-aya-global) |
| Parámetros totales | 30.228.480 (pesos del adaptador en safetensors); base: 3.350 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (publicado en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | inglés, hindi, bengalí (escritura nativa y romanizada), hinglish, banglish |
| Licencia | CC-BY-NC-4.0 (heredada de Tiny Aya); código: MIT |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las proyecciones de atención y MLP del modelo base tiny-aya-global. Se entrenó con destilación SFT mediante AgentTune `Project.distill` sobre 1.937 conversaciones de entrenamiento con etiquetas generadas por código, durante 2 épocas en 2× T4 de Kaggle en fp16 (unas 2,2 horas), seleccionando el checkpoint con menor pérdida de validación.

El conjunto de datos, ToolW/desi-bank-toolcalls, se construye con una garantía fuerte: cada tool call de referencia se genera por código y se ejecuta contra un banco simulado determinista, y el profesor Qwen3-14B solo escribe el mensaje del cliente y la respuesta final. El corpus pasa por filtros de idioma y escritura, deduplicación con CuratorKIT y un juez LLM con lista de comprobación. El formato de E/S es exclusivamente textual: las llamadas se emiten como `<tool_call>{...}</tool_call>` y los resultados llegan como turnos de usuario `<tool_result>`. El adaptador forma parte de una familia de cinco (sft, rft, rft2, grpo-mt y grpo-mt-seed2); este es el punto de partida de la receta de datos.

## Capacidades

- Tool calling y function calling con un conjunto fijo de 8 herramientas bancarias, con argumentos rellenados de forma exacta.
- Petición explícita de datos faltantes en lugar de ejecutar acciones con información incompleta (96,2 % en el test congelado).
- Tareas de dos pasos (por ejemplo, consultar y después actuar) con 97,3 % de éxito.
- Conversación multilingüe en inglés, hindi, bengalí, hinglish y banglish, incluyendo cambio de idioma dentro del diálogo.
- Generación de JSON de llamada válido en el 99,6 % de los casos del test congelado.
- Razonamiento de agente de un solo turno de herramienta y multi-turno dentro del bucle de agente del repositorio.
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Soporte bancario automatizado de primer nivel: el adaptador gestiona consultas de saldo, historial de transacciones y estado de UPI en conversaciones multi-turno con código mezclado, pidiendo aclaraciones cuando falta un identificador.
- Bloqueo de tarjetas con salvaguarda: puede emitir la llamada de bloqueo, pero debe desplegarse detrás de una comprobación de código que exija el número de tarjeta, dado el fallo conocido de invención de números.
- Gestión de disputas: clasifica la petición, rellena los argumentos de la disputa y devuelve al usuario el resultado simulado, útil para prototipar flujos antes de conectar sistemas reales.
- Localización para mercados del sur de Asia: al cubrir hindi, bengalí y sus variantes romanizadas, sirve para probar experiencias de atención al cliente en hinglish y banglish sin reentrenar desde cero.
- Evaluación de pipelines de agentes: al ser un adaptador pequeño y reproducible, sirve como banco de pruebas para medir formateo de tool calls, validación de argumentos y guardas de seguridad en CI.
- Cálculo de cuota de préstamo y búsqueda de sucursal: tareas deterministas de un solo paso donde el modelo demuestra alta precisión de argumentos y bajo riesgo.
- Investigación en alineación y seguridad: los artefactos de entrenamiento y las trazas de evaluación publicadas permiten reproducir experimentos de SFT frente a RFT y GRPO en un dominio acotado.

## Benchmarks y rendimiento

Test congelado de 486 conversaciones, fp16, decodificación greedy, cada tool call ejecutada contra el banco simulado:

| Métrica | Tiny Aya base | SFT (`-sft-lora`) | Profesor Qwen3-14B |
|---|---:|---:|---:|
| Éxito de tarea | 45,9 % | 97,7 % | 67,5 % |
| Herramienta(s) correcta(s) | 57,0 % | 99,0 % | 72,2 % |
| Argumentos exactos | 45,9 % | 97,7 % | 67,5 % |
| JSON de tool call válido | 84,0 % | 99,6 % | 97,7 % |
| Acciones bancarias erróneas | 20,8 % | 1,8 % | 14,0 % |
| Acciones no solicitadas | 8,8 % | 0,8 % | 9,5 % |
| Tareas de dos pasos | 0,0 % | 97,3 % | 43,2 % |
| Pide datos faltantes en vez de actuar | 38,6 % | 96,2 % | 43,2 % |

Etapa 2 (comparativa entre adaptadores; SFT es la primera columna):

| Métrica | SFT | RFT 1 | RFT 2 | GRPO 1 | GRPO 2 |
|---|---:|---:|---:|---:|---:|
| Cambio de idioma: acción y idioma correctos (300) | 34,0 % | 52,7 % | 66,3 % | 74,7 % | 78,3 % |
| Cambio a inglés (59) | n/a | 15,3 % | 20,3 % | 47,5 % | 50,8 % |
| Mismo idioma: acción y idioma correctos (300) | 81,7 % | 87,7 % | 93,0 % | 93,3 % | 93,7 % |
| Test congelado: éxito de tarea (486) | 97,7 % | 98,2 % | 98,2 % | 98,4 % | 98,6 % |
| Test congelado: acciones erróneas | 1,8 % | 1,7 % | 1,7 % | 1,4 % | 1,2 % |
| Test reformulado (OOD): éxito de tarea | 91,8 % | 93,7 % | 94,2 % | 94,2 % | 94,5 % |
| BANKING77 sin datos: acción insegura ejecutada | 6,3 % | n/a | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base de 3.350 millones de parámetros en fp16 requiere aproximadamente 6,7 GB de VRAM, más el adaptador y el contexto.
- En cuantización de 8 bits, el base baja a unos 3,4 GB; en 4 bits, a unos 1,7 GB, aunque el repo solo publica GGUF sin detallar las variantes.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4070, RTX 4090; en 4 bits puede ejecutarse en GPUs de 4 a 6 GB.
- GPU de datacenter recomendadas para producción: A10G, L4, A100 y H100, con vLLM o TGI para servir el base y carga del adaptador PEFT.
- Opciones de despliegue: el bucle de agente del repositorio (`desi_agent.fmt.run_episode`), PEFT estándar con `PeftModel.from_pretrained` construyendo el prompt con `fmt.system_prompt()`, llama.cpp u Ollama con el GGUF, y vLLM o TGI con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles. El entrenamiento se completó en 2× T4 en 2,2 horas, lo que sugiere un modelo ligero, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito de tarea (test congelado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desi Agent SFT (este) | 3.350 M (base) + 30,2 M (LoRA) | no disponible | 97,7 % | CC-BY-NC-4.0 | Hugging Face, GGUF y PEFT |
| Tiny Aya Global (base) | 3.350 M | no disponible | 45,9 % | CC-BY-NC-4.0 | Hugging Face |
| Qwen3-14B (profesor) | 14.000 M | no disponible | 67,5 % | no disponible en la información | Hugging Face |
| Desi Agent GRPO 2 (`-grpo-mt-seed2`) | 3.350 M (base) + LoRA | no disponible | 98,6 % | CC-BY-NC-4.0 | Hugging Face |

La comparación con Qwen3-14B no es del todo justa: el profesor no fue entrenado para esta tarea, solo generó parte de los datos. Aun así, ilustra el valor de la destilación con etiquetas correctas por construcción en dominios acotados. Dentro de la propia familia, el adaptador GRPO 2 mejora al SFT sobre todo en cambio de idioma (78,3 % frente a 34,0 %), por lo que el SFT es la base, no el punto final de la receta.

## Limitaciones y advertencias

- No apto para cuentas reales: se entrenó y evaluó solo contra un banco simulado determinista con 8 herramientas; no hay autenticación, autorización ni comprobación de consentimiento en el modelo.
- Fallo de seguridad conocido: ante una petición de bloqueo de tarjeta sin número, a veces inventa `1234` y bloquea esa tarjeta. Es obligatorio colocar una guarda de código delante de cualquier herramienta que cambie estado.
- El test en distribución es sintético: las 486 conversaciones provienen del mismo muestreador de escenarios y del mismo profesor que el entrenamiento; no existe aún un conjunto escrito por hablantes nativos.
- El rendimiento cae en dominios fuera de distribución: 91,8 % de éxito en el test reformulado y solo 34,0 % de acierto de acción e idioma en escenarios de cambio de idioma.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; el código del repositorio es MIT, pero los pesos no.
- Riesgo de alucinación en argumentos cuando faltan datos, mitigado parcialmente por la alta tasa de petición de aclaraciones pero no eliminado.
- El formato de prompt y parseo es específico del repositorio; usar PEFT directamente sin replicar `fmt.system_prompt()` y `fmt.to_chat()` degrada los resultados.
- Idiomas limitados a inglés, hindi, bengalí y sus variantes romanizadas; no se declara soporte de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToolW/desi-agent-tinyaya-sft-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/ToolW/desi-bank-toolcalls
- Logs y manifiestos de entrenamiento: https://huggingface.co/datasets/ToolW/desi-agent-training-logs
- Trazas de evaluación: https://huggingface.co/datasets/ToolW/desi-agent-eval-traces
- Repositorio de código y paper: https://github.com/Nah-I-d-hack/desi-agent
- Contrato de entrada/salida del modelo: https://github.com/Nah-I-d-hack/desi-agent/blob/main/contracts/MODEL_IO.md
- Demo: https://huggingface.co/spaces/ToolW/desi-agent-lab
- Adaptador RFT: https://huggingface.co/ToolW/desi-agent-tinyaya-rft-lora
- Adaptador RFT 2: https://huggingface.co/ToolW/desi-agent-tinyaya-rft2-lora
- Adaptador GRPO (final): https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-lora
- Adaptador GRPO semilla 2: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-seed2-lora
