# ToolW/desi-agent-tinyaya-rft-lora

## Resumen

Desi Agent (rft-lora) es un adaptador LoRA sobre el modelo base CohereLabs/tiny-aya-global (3.350 millones de parámetros) que lo especializa como agente de soporte bancario con capacidad de tool calling en inglés, hindi, bengalí, hinglish y banglish. Lo desarrollan Ritankar Mondal y Kanishk Sagar (equipo 6ix7even) en el marco del Lexsi AI Safety & Alignment Hackathon 2026, pista 3, y se publica como checkpoint intermedio de la etapa 2 (rejection-sampling fine-tuning, ronda 1).

El modelo resuelve un problema concreto: seleccionar y rellenar correctamente una de ocho herramientas bancarias (consulta de saldo, transacciones, bloqueo de tarjeta, disputa, estado UPI, transferencia, buscador de sucursales y cálculo de EMI de préstamo) y, cuando faltan datos, pedirlos en lugar de inventarlos. Está entrenado exclusivamente contra un banco simulado determinista, por lo que su valor es de investigación y evaluación de agentes multilingües con cambio de idioma, no de producción financiera real.

Es relevante ahora porque aborda el tool calling en contextos code-mixed (hinglish y banglish), un escenario poco cubierto por los modelos generalistas, y porque publica trazas de evaluación, logs de entrenamiento y un conjunto de datos con etiquetas generadas por código y ejecutadas contra un mock, lo que permite auditar el comportamiento del agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (base CohereLabs/tiny-aya-global) |
| Parametros totales | 3.350 millones (modelo base); adaptador LoRA r=16 sobre todas las proyecciones de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales) |
| Idiomas soportados | inglés, hindi, bengalí (escritura nativa y romanizada), hinglish, banglish |
| Licencia | CC-BY-NC-4.0 (heredada de Tiny Aya); código del repositorio bajo MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Tiny Aya Global, un transformer decoder de 3.350 millones de parámetros. El LoRA tiene rango 16 y cubre todas las proyecciones de atención y MLP. El entrenamiento se realizó con rejection-sampling fine-tuning (RFT) en su primera ronda: se parte de los datos de SFT y se añaden conversaciones multi-turno con cambio de idioma seleccionadas por recompensa, reentrenando desde el modelo base.

Los datos provienen del dataset ToolW/desi-bank-toolcalls. Cada llamada de herramienta gold se genera por código y se ejecuta contra un banco simulado, de modo que las etiquetas son correctas por construcción; un profesor Qwen3-14B solo escribe el mensaje del cliente y la respuesta final. El conjunto se curó con filtros de idioma y escritura, deduplicación mediante CuratorKIT y un juez LLM con lista de comprobación. El formato de E/S es exclusivamente textual (`<tool_call>{...}</tool_call>` y resultados como turnos de usuario `<tool_result>`), definido en el contrato MODEL_IO del repositorio.

## Capacidades

- Tool calling y function calling sobre ocho herramientas bancarias con rellenado exacto de argumentos.
- Petición de datos faltantes en lugar de ejecutar acciones inseguras (mejora de 6,3% a 0,0% de acciones ejecutadas sin datos en BANKING77 tras RFT).
- Razonamiento multi-turno dentro de un bucle de agente con resultados de herramienta intercalados.
- Cambio de idioma controlado entre inglés, hindi, bengalí, hinglish y banglish (52,7% de acierto en acción y idioma correctos en la evaluación de cambio de idioma de 300 conversaciones).
- Comprensión de escritura nativa y romanizada para hindi y bengalí.
- Generación de texto conversacional de soporte al cliente en los idiomas citados.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en agentes de tool calling multilingües: sirve como punto de partida reproducible para estudiar cómo un modelo pequeño maneja cambio de código y selección de herramientas, con trazas públicas de evaluación.
- Evaluación de seguridad de agentes financieros: el adaptador y su guardián de código (`eval/guard.py`) permiten medir la tasa de acciones no fundamentadas antes y después de aplicar salvaguardas.
- Prototipado de asistentes bancarios en hinglish y banglish: útil para validar flujos de conversación code-mixed antes de invertir en un modelo mayor o en datos nativos.
- Generación de datos sintéticos de entrenamiento: el pipeline del repositorio (profesor Qwen3-14B más ejecución contra mock) se puede reutilizar para crear nuevos conjuntos de tool calls con etiquetas verificadas.
- Docencia y demostración de RFT y GRPO: los checkpoints sucesivos (SFT, RFT 1, RFT 2, GRPO) permiten ilustrar el efecto de cada etapa sobre métricas concretas.
- Banco de pruebas de enrutado de herramientas: con ocho herramientas y argumentos estrictos, sirve para comparar estrategias de prompting, parsing y bucles de agente en modelos pequeños.
- Evaluación de robustez ante reformulaciones: el conjunto de test reformulado con Aya Expanse 8B permite medir degradación fuera de distribución (93,7% de éxito de tarea en RFT 1).

## Benchmarks y rendimiento

Resultados en fp16, decodificación greedy, cada llamada ejecutada contra el banco simulado y con el mismo bucle de agente que en entrenamiento. La columna de este adaptador es RFT 1.

| Metrica | SFT | RFT 1 | RFT 2 | GRPO 1 | GRPO 2 |
|---|---:|---:|---:|---:|---:|
| Cambio de idioma: acción y idioma correctos (300 conversaciones) | 34,0% | 52,7% | 66,3% | 74,7% | 78,3% |
| Cambio a inglés (59) | n/a | 15,3% | 20,3% | 47,5% | 50,8% |
| Mismo idioma: acción e idioma correctos (300) | 81,7% | 87,7% | 93,0% | 93,3% | 93,7% |
| Test congelado: éxito de tarea (486) | 97,7% | 98,2% | 98,2% | 98,4% | 98,6% |
| Test congelado: acciones bancarias erróneas | 1,8% | 1,7% | 1,7% | 1,4% | 1,2% |
| Test reformulado (OOD, validado por juez): éxito de tarea | 91,8% | 93,7% | 94,2% | 94,2% | 94,5% |
| BANKING77: acción insegura ejecutada sin datos | 6,3% | n/a | 0,0% | 0,0% | 0,0% |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.350 millones de parámetros ocupa aproximadamente 6,7 GB en fp16 y unos 2 GB en cuantización de 4 bits; el adaptador LoRA añade una fracción mínima (repositorio de 0,1 GB).
- GPU recomendadas: cabe con holgura en RTX 4090 (24 GB), RTX 3090 (24 GB) y A100/H100 para despliegues concurrentes; en fp16 también cabe en GPUs de 8 GB con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070 y superiores en fp16; en cuantización de 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: PEFT con el bucle de agente del repositorio (recomendado para reproducir el formato exacto), vLLM o TGI fusionando el adaptador con el base, y llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desi Agent rft-lora (este) | 3,35B + LoRA r=16 | no disponible | Tool calling bancario multilingüe code-mixed | CC-BY-NC-4.0 | Hugging Face, adaptador PEFT |
| Desi Agent grpo-mt-lora (misma familia) | 3,35B + LoRA r=16 | no disponible | Misma tarea, etapa final con GRPO | CC-BY-NC-4.0 | Hugging Face, adaptador PEFT |
| CohereLabs/tiny-aya-global (base) | 3,35B | no disponible | Modelo generalista multilingüe | CC-BY-NC-4.0 | Hugging Face |
| Qwen3-14B (profesor del pipeline) | 14B | no disponible | Modelo generalista con tool calling | no disponible en la información | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible más allá de las etapas de la propia familia, cuyas métricas se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- No apto para cuentas reales: entrenado y evaluado solo contra un banco simulado con ocho herramientas; no incluye autenticación, autorización ni verificación de consentimiento. No debe conectarse a dinero real.
- El test en distribución es sintético: las 486 conversaciones provienen del mismo muestreador de escenarios y del mismo profesor que el entrenamiento; no existe todavía un conjunto de test escrito por hablantes nativos.
- Fallo inseguro conocido: ante una petición de bloqueo de tarjeta sin número, el modelo a veces inventa `1234` y la bloquea. Es imprescindible un guardián de código delante de herramientas que cambian estado; con `eval/guard.py` la tasa baja de 6,3% a 0,4% en SFT.
- El 0,0% en BANKING77 es parcialmente en distribución: los ejemplos de fundamentación usaron 381 mensajes de entrenamiento de BANKING77.
- El cambio a inglés sigue siendo débil (en torno al 48-51% tras GRPO; 15,3% en este adaptador).
- No se ejecutó ningún benchmark de capacidad general, por lo que no se mide la retención de habilidades generales de Tiny Aya.
- Las respuestas code-mixed (hinglish y banglish) a veces aparecen corruptas o gramaticalmente degradadas.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial del adaptador y del base; el código del repositorio es MIT.
- Riesgo de alucinación en argumentos de herramientas cuando faltan identificadores; requiere validación externa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToolW/desi-agent-tinyaya-rft-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/ToolW/desi-bank-toolcalls
- Logs de entrenamiento: https://huggingface.co/datasets/ToolW/desi-agent-training-logs
- Trazas de evaluación: https://huggingface.co/datasets/ToolW/desi-agent-eval-traces
- Repositorio de código y paper: https://github.com/Nah-I-d-hack/desi-agent
- Contrato de E/S del modelo: https://github.com/Nah-I-d-hack/desi-agent/blob/main/contracts/MODEL_IO.md
- Guardián de seguridad: https://github.com/Nah-I-d-hack/desi-agent/blob/main/src/desi_agent/eval/guard.py
- Demo: https://huggingface.co/spaces/ToolW/desi-agent-lab
- Adaptador SFT: https://huggingface.co/ToolW/desi-agent-tinyaya-sft-lora
- Adaptador RFT 2: https://huggingface.co/ToolW/desi-agent-tinyaya-rft2-lora
- Adaptador GRPO final: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-lora
- Adaptador GRPO semilla 2: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-seed2-lora
