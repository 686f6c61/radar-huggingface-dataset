# PollardWeights/GLM-5.3-Pollard

## Resumen

GLM-5.3-Pollard es una compilación cuantizada del modelo zai-org/GLM-5.3 (Z.ai), publicada por PollardWeights mediante su herramienta Pollard Weights. Se trata de una cuantización de asignación medida (measured-allocation), en la que la anchura de bits de cada unidad se decide por sensibilidad por capa en lugar de aplicar una compresión uniforme. El resultado es una versión de aproximadamente 1 bit por peso de experto enrutado que permite servir el modelo completo de 743.000 millones de parámetros en una única GPU con memoria unificada.

El build disponible en el repositorio es EXLR8 1-bit, almacenado en formato trellis y ejecutado con el motor de inferencia GR8 (KindlingAI). Ocupa 151 GB en disco y se sirve desde los aproximadamente 98 GB de memoria visible para GPU de un HP RTX Spark con 128 GB de memoria unificada. La arquitectura subyacente es un MoE con DeepSeek Sparse Attention y MLA, de 78 capas más una capa MTP.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización extrema sobre un modelo frontera; por otro, deja claro que el rendimiento medido en el build de 1 bit dista mucho del modelo original en precisión (KLD de 3,02 nats/token frente al FP8, con una concordancia top-1 del 37,1%). Es un artefacto experimental orientado a servir modelos grandes en hardware pequeño, no un sustituto directo del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3 MoE con DeepSeek Sparse Attention y MLA, 78 capas + MTP |
| Parametros totales | ~743,0 B |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (probado hasta 10,7K; prompts mas largos requieren mas memoria) |
| Tipos de cuantizacion | EXLR8 trellis ~1 bit por peso de experto enrutado (media 0,94 bits; 29% de unidades a anchura 0, resto 1 y 2 bits); atencion y capas densas en FP8 (MXFP8), q_b/o_proj en int4, indexer en BF16 |
| Idiomas soportados | en (entrenamiento y calibracion multilingue; el chat multilingue es el area mas debil) |
| Licencia | other (glm-5.3), heredada del modelo base |
| Formato de pesos | EXLR8 trellis (directorio `EXLR8/`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 78 capas y una capa MTP (multi-token prediction), 256 expertos enrutados por capa y atención dispersa estilo DeepSeek con MLA (multi-head latent attention). El build Pollard no reentrena el modelo: parte de los pesos del GLM-5.3 original y aplica una asignación de bits por unidad basada en la sensibilidad medida de cada capa, con un manifiesto (`exlr8-manifest-p2b-f32.json`) que fija las anchuras. Los expertos enrutados quedan en una media de 0,94 bits, con un 29% de unidades a anchura cero (eliminadas y enmascaradas del router), mientras que atención y capas densas se mantienen en FP8, con q_b y o_proj en int4 y el indexer en BF16, sumando unos 10 GB.

La innovación principal es la calibración de normas por capas al estilo RoCo: solo se ajustan los pesos RMSNorm de entrada, post-atención, q_a y kv_a de cada capa contra el original FP8, sin que ningún peso crezca. Según la model card, esta calibración eleva la precisión de forma notable: sin calibrar, el tool gate cae al 71,7% y el KLD sube a 6,41 nats/token; tras tres pasadas de calibración (documentación y código, luego tool calls, chat y matemáticas en varios idiomas, y finalmente conversaciones OpenAssistant en 11 idiomas) se alcanza el 95,0% de tool gate y 3,02 nats/token. El conjunto de evaluación KLD son dos secuencias de 2.048 tokens de OpenAssistant multilingüe, muestras de calibración retenidas (tool calls, chat, código, matemáticas) y documentación técnica, ninguna usada en la calibración.

## Capacidades

- Generación de texto conversacional y finalización de texto.
- Razonamiento con modo thinking (funciona, pero lento; se recomienda un presupuesto de 512 tokens).
- Tool calling y function calling: el chat template emite llamadas en sintaxis `glm47`, parseadas por el front end compatible con OpenAI de GR8; se pasan mediante `tools` en `/v1/chat/completions`.
- Razonamiento multi-paso y uso de agentes, heredado del modelo base (evaluado en benchmarks de agentes y terminal).
- Capacidades de código y matemáticas en el modelo base; en el build de 1 bit la calidad depende de la calibración y no hay medición específica publicada.
- Capacidades multilingües limitadas: el chat multilingüe es el punto más débil del build.
- Entrada exclusivamente de texto (sin visión ni audio).

## Casos de uso

- Servicio de un modelo frontera en hardware de una sola GPU: el build permite ejecutar los 743.000 millones de parámetros en un HP RTX Spark de 128 GB de memoria unificada, útil para laboratorios con presupuesto de hardware limitado que quieran experimentar con un MoE de gran escala.
- Pruebas de concepto de tool calling: con un 95,0% de acierto en el tool gate de 60 casos y una abstención del 100%, es adecuado para prototipar asistentes que invocan funciones en entornos controlados antes de pasar a un modelo mayor.
- Investigación en cuantización extrema: el repositorio incluye el script `glm_normcal.py` y el manifiesto de anchuras, lo que permite reproducir la calibración y comparar estrategias de asignación de bits.
- Evaluación de motores de inferencia: sirve para validar el soporte de GR8 para GLM-5.3 con TP=1 y kernels de expertos de 1 bit (K1), así como para medir latencia y throughput en hardware pequeño.
- Generación de documentación técnica y código en inglés: los conjuntos de calibración incluyen documentación y código, y el KLD en esos dominios es de aproximadamente 1,3 nats/token, el mejor registrado.
- Despliegue en entornos con restricciones de memoria: con 151 GB en disco y servicio desde ~98 GB de memoria visible, encaja en escenarios donde no cabe el modelo en FP8 ni en BF16.
- No recomendado para atención al cliente multilingüe en producción: las respuestas en español y francés pueden contener frases incorrectas o rotas, según la propia model card.

## Benchmarks y rendimiento

Resultados medidos en el build de 1 bit (EXLR8), según la model card:

| Metrica | Resultado |
|---|---|
| Tool calling (Pollard tool gate, 60 casos) | 95,0% (funcion 95,6%, llamada exacta 93,3%, abstencion 100%) |
| KLD frente al original FP8 (texto retenido, 4 x 2.048 tokens) | 3,02 nats/token |
| Concordancia top-1 | 37,1% |
| Decodificacion (una sesion, thinking off) | 8,9 tok/s, primer token ~0,8 s |
| Prefill | ~217 tok/s (prompt de 10.760 tokens) |
| Contexto servido | 32.768 tokens (probado a 10,7K) |
| Hardware | 1 x HP RTX Spark (128 GB memoria unificada) |

Evolucion de la calibracion de normas:

| Normas | Tool gate | KLD (nats/token) | Top-1 |
|---|---:|---:|---:|
| Tal cual cuantizado (sin calibrar) | 71,7% | 6,41 | 13,5% |
| Pasada 1 (docs, codigo) | 85,0% | no disponible | no disponible |
| Pasada 2 (+ tool calls, chat, matematicas, es/fr/de/it) | 93,3% | 3,59 | 34,4% |
| Pasada 3 (+ OpenAssistant, 11 idiomas) — esta release | 95,0% | 3,02 | 37,1% |

Benchmarks del modelo base GLM-5.3 publicados por Z.ai (no medidos en este build de 1 bit):

| Benchmark | GLM-5.3 (Z.ai) |
|---|---:|
| Terminal Bench 2.1 | 88,2 |
| Terminal Bench 3.0 | 28,3 |
| DeepSWE (v1.1) | 66,9 |
| NL2Repo | 58,0 |
| FrontierSWE | 78,1 |
| SWE-Marathon (v1.1) | 42,5 |
| CyberGym | 84,5 |
| Toolathlon Verified | 73,0 |
| AutomationBench (v1.0.6) | 48,2 |
| Agents' Last Exam (ALE-CLI) | 28,5 |
| HLE w/ Tools | 62,5 |
| GDPval-AA v2 | 1769 |

## Requisitos de hardware

- Memoria: el build se sirve desde los ~98 GB de memoria visible para GPU de un HP RTX Spark con 128 GB de memoria unificada. El repositorio ocupa 151 GB en disco.
- GPU recomendadas: HP RTX Spark (128 GB de memoria unificada) es el hardware de referencia. No hay datos publicados para A100, H100, RTX 4090 u otras GPU.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090, 3090, etc.) por el tamaño del modelo; requiere memoria unificada de gran capacidad o múltiples GPU, aunque el build está pensado para TP=1.
- Despliegue: requiere GR8 con soporte de GLM-5.3 en una sola GPU (TP=1) y kernels de expertos de 1 bit (K1). Ese soporte está pendiente de integrarse en el repositorio upstream de GR8; la model card se actualizará con la versión exacta. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes recomendados de servicio: `min_p 0.05`, `--default-thinking-budget 512`, contexto 32.768.
- Rendimiento medido: 8,9 tok/s en decodificación y ~217 tok/s en prefill con un prompt de 10.760 tokens; primer token en ~0,8 s.

## Comparativa con modelos similares

No se dispone de datos medidos de alternativas comparables en la información proporcionada. La comparación cualitativa con el modelo base es la siguiente:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Pollard (EXLR8 1-bit) | ~743,0 B | 32.768 | EXLR8 trellis | other (glm-5.3) | Hugging Face, motor GR8 |
| zai-org/GLM-5.3 (FP8/BF16) | ~743,0 B | no disponible | safetensors (original) | other (glm-5.3) | Hugging Face, Z.ai |

No se han identificado en la información disponible otros builds cuantizados de GLM-5.3 ni modelos de tamaño y categoría equivalentes con los que establecer una comparación numérica fiable.

## Limitaciones y advertencias

- El chat multilingüe es el área más débil: el KLD multilingüe retenido es de 4-5 nats frente a ~1,3 en documentación y muestras de tool calls; las respuestas en español y francés pueden contener frases incorrectas o rotas.
- La concordancia top-1 con el original FP8 es solo del 37,1%, lo que implica una divergencia sustancial en la distribución de salida; no es un sustituto fiel del modelo completo.
- El modo thinking funciona pero es lento; se recomienda limitar el presupuesto a 512 tokens.
- Los hechos situados en partes profundas de documentos largos pueden devolverse incorrectos.
- El contexto servido es de 32.768 tokens y solo se ha probado hasta 10,7K; prompts más largos necesitan más memoria disponible.
- Dependencia de un motor de inferencia específico (GR8) cuyo soporte para este build aún no está en upstream; sin él, el modelo no es ejecutable con las herramientas habituales.
- La licencia es `other` (glm-5.3), heredada del modelo base; es necesario revisar el enlace de licencia de zai-org/GLM-5.3 antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-05; se trata de un artefacto reciente y sin validación comunitaria.
- Los benchmarks del modelo base (Terminal Bench, SWE, etc.) no se han medido en este build y no deben atribuírsele.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PollardWeights/GLM-5.3-Pollard
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE
- Pollard Weights (metodo y herramientas): https://github.com/WestWaters/pollard-weights
- GR8 (motor de inferencia EXLR8, KindlingAI): https://github.com/kindlingai/gr8
- pollard-modelkind (deteccion de sintaxis de tool calls): https://github.com/WestWaters/pollard-weights
