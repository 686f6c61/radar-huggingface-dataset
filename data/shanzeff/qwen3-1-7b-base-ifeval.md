# shanzeff/Qwen3-1.7B-Base-IFEval

## Resumen

Qwen3-1.7B-Base-IFEval es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario shanzeff como proyecto académico de clase. El objetivo concreto es mejorar la capacidad del modelo para seguir instrucciones verificables (por ejemplo, "responde en menos de 100 palabras", "no uses comas" o "termina con esta frase exacta"), evaluadas mediante los benchmarks IFEval e IFBench. El modelo parte de una arquitectura transformer densa de 1.700 millones de parámetros, con una longitud de contexto indicada en la model card de hasta 1.024 tokens durante el entrenamiento, y se distribuye en pesos completos en bf16.

El entrenamiento combina QLoRA SFT en dos rondas y DPO posterior, todo ejecutado en una única GPU de portátil de 6 GB. La contribución técnica más destacable es el diagnóstico de un fallo concreto: el modelo base no había visto nunca los tokens de chat que marcan el final de una respuesta, por lo que en la primera ronda de SFT aprendía a seguir instrucciones pero nunca terminaba de responder, agotando el límite de generación con bucles de repetición. La segunda ronda entrena explícitamente las cuatro filas de embeddings de los tokens de chat, lo que eleva la tasa de acierto en IFEval del 33,1 % del base al 61,2 % tras DPO, acercándose al 67,7 % del modelo instruct oficial de Qwen.

Su relevancia radica en que documenta de forma reproducible cómo la cuantización, el ajuste LoRA y el DPO afectan al seguimiento de instrucciones en modelos pequeños, y en que ofrece pesos finales fusionados y listos para usar con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B-Base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; no disponible la ventana máxima del modelo base |
| Tipos de cuantizacion | Pesos publicados en bf16; el entrenamiento uso NF4 (QLoRA); no se publican versiones GGUF ni cuantizaciones listas para usar |
| Idiomas soportados | Ingles (etiqueta `en` en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 1.700 millones de parámetros, derivado de Qwen/Qwen3-1.7B-Base. El proceso de ajuste se realizó en dos fases. La primera fue un SFT con QLoRA: el modelo base se cargó congelado en cuantización NF4 y se añadieron adaptadores LoRA con rango 16, alfa 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down, lo que supone 17,4 millones de parámetros entrenables (el 1,01 % del total). Se entrenaron 3.000 filas del subconjunto `filtered` de `argilla/ifeval-like-data`, con prompts de estilo IFEval y respuestas generadas por Qwen2.5-72B-Instruct que solo se conservaron si el verificador de reglas de IFEval las aprobaba. La tasa de aprendizaje fue de 2e-4 con decaimiento coseno, 16 filas por paso, 2 épocas, longitud máxima de 1.024 tokens y pérdida calculada solo sobre la respuesta.

La innovación clave aparece en la segunda ronda de SFT: además del adaptador LoRA, se entrenan las cuatro filas de embeddings correspondientes a los tokens de chat (`<|im_start|>`, `<|im_end|>` y las dos etiquetas think). El modelo base nunca había visto esos tokens, por lo que la primera ronda producía respuestas que no terminaban nunca y se cortaban en el límite de 1.024 tokens (535 de 541 respuestas cortadas en la época 1). Con el ajuste de los embeddings de fin de respuesta, las respuestas cortadas bajan a 90 y la tasa de acierto en IFEval sube del 40,5 % al 55,8 %. La fase posterior de DPO parte del SFT fusionado (época 2), se carga en NF4 con un adaptador LoRA nuevo de rango 16, usa como modelo de referencia el mismo modelo con el adaptador desactivado, β = 0,1, tasa 5e-5 coseno, 16 pares por paso, 2 épocas y 619 pares. Los pares se generaron muestreando 4 respuestas por prompt con temperatura 0,8 y filtrando con los verificadores de reglas de IFEval más el modelo de recompensa Skywork-Reward-V2-Qwen3-0.6B, que conservó 619 de los 859 pares candidatos.

## Capacidades

- Generación de texto en inglés con seguimiento estricto de instrucciones verificables: límites de longitud, restricciones de formato (sin comas, sin palabras concretas, mayúsculas), frases de cierre exactas y requisitos de estructura.
- Modo de conversación con plantilla de chat de Qwen3; la model card recomienda `enable_thinking=False` para generación directa.
- Capacidad de razonamiento básico heredada del modelo base, aunque no se ha evaluado de forma específica.
- Generación de código y matemáticas solo de forma incidental, sin evaluación publicada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad multimodal (visión o audio).
- Capacidades de agente y razonamiento multi-paso no evaluadas.
- Capacidad multilingüe limitada al inglés según la etiqueta del repositorio.

## Casos de uso

- Evaluación de investigación sobre seguimiento de instrucciones: sirve como referencia reproducible para medir cómo QLoRA, el entrenamiento de embeddings de chat y el DPO modifican la tasa de acierto en IFEval e IFBench en modelos de 1,7B parámetros, con todos los hiperparámetros documentados.
- Aplicaciones con restricciones de formato estrictas: el modelo puede generar resúmenes con límite de palabras, listas sin un carácter concreto o textos que deben terminar con una frase fija, útil en pipelines que validan la salida con reglas deterministas.
- Generación controlada en entornos con recursos muy limitados: al entrenarse en una GPU de 6 GB y publicarse en bf16, puede desplegarse en portátiles con GPU consumer para tareas de generación de texto en inglés donde la latencia importa más que la calidad máxima.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y la parada automática en `<|im_end|>` permiten integrarlo en un bucle de conversación multi-turno, aunque sin garantías de calidad equiparables al modelo instruct oficial.
- Filtrado y normalización de datos: puede reformatear textos según reglas explícitas (longitud, puntuación, estructura) en tareas de limpieza de corpus, siempre que se validen las salidas con verificadores.
- Base para nuevos ajustes: al estar bajo licencia Apache 2.0 y en formato safetensors estándar, puede usarse como punto de partida para experimentos de DPO o RLHF en dominios específicos con presupuesto de cómputo reducido.
- Benchmarking de infraestructura: su tamaño permite medir throughput y latencia de vLLM, TGI o transformers en GPUs pequeñas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes salvo donde se indica; decodificación greedy, máximo 1.024 tokens nuevos, thinking desactivado):

| Modelo | IFEval pass | IFEval pass sin corte | IFBench pass | IFBench pass sin corte | Calidad (Skywork reward) | Longitud media (tokens) | Cortados a 1.024 (de 541) |
|---|---|---|---|---|---|---|---|
| Base (punto de partida) | 33,1 | 27,2 | 13,0 | 10,3 | −1,03 | 402 | 123 |
| SFT run 1, época 1 | 37,7 | 0,4 | no evaluado | no evaluado | −3,83 | 1.016 | 535 |
| SFT run 1, época 2 | 40,5 | 0,2 | no evaluado | no evaluado | −3,79 | 1.022 | 540 |
| SFT run 2, época 1 | 52,3 | 44,0 | no evaluado | no evaluado | 0,60 | 391 | 121 |
| SFT run 2, época 2 | 55,8 | 49,4 | 13,7 | 12,7 | 0,99 | 332 | 90 |
| SFT run 2 + DPO (reglas) | 58,8 | 49,4 | 14,0 | 11,7 | 0,96 | 398 | 120 |
| SFT run 2 + DPO (reglas + reward model) | 61,2 | 50,1 | 17,3 | 14,3 | 1,19 | 410 | 115 |
| Qwen3-1.7B instruct oficial (objetivo) | 67,7 | 64,5 | 18,0 | 16,3 | 2,71 | 303 | 39 |

La métrica "pass sin corte" cuenta solo respuestas que terminan por sí solas antes del límite de 1.024 tokens. El modelo final queda 6,5 puntos por debajo del instruct oficial en IFEval y 0,7 puntos en IFBench, pero con una calidad de respuesta (1,19 frente a 2,71) y una tasa de cortes (115 frente a 39) claramente peores.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos, más memoria para el contexto y el caché KV; alrededor de 4-5 GB en la práctica.
- VRAM estimada con cuantización de 4 bits: en torno a 1-1,5 GB para pesos, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; el propio entrenamiento se realizó en una GPU de portátil de 6 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o superiores; también en GPUs de 8 GB.
- Opciones de despliegue: transformers con `device_map="auto"`, vLLM (la model card incluye ejemplo con `LLM(...)`) y text-generation-inference, ya que el repositorio está etiquetado como compatible con endpoints. No se menciona compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval pass | IFBench pass | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Base-IFEval (este) | 1,7B | 1.024 tokens en entrenamiento | 61,2 | 17,3 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-1.7B instruct oficial | 1,7B | no disponible | 67,7 | 18,0 | Apache 2.0 | Hugging Face, modelo oficial de Qwen |
| Qwen3-1.7B-Base (punto de partida) | 1,7B | no disponible | 33,1 | 13,0 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base-IFEval-LoRA (adaptadores del mismo autor) | 1,7B + LoRA | no disponible | incluido en la tabla anterior | incluido en la tabla anterior | Apache 2.0 | Hugging Face |

El modelo se sitúa entre el base sin ajustar y el instruct oficial: supera ampliamente al base en seguimiento de instrucciones verificables, pero no alcanza al instruct oficial en calidad de respuesta ni en tasa de terminación correcta.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos; al derivar de Qwen3-1.7B-Base, hereda los sesgos del corpus de entrenamiento original, no analizados en esta ficha.
- Riesgo de alucinación: no evaluado; el entrenamiento se centró en reglas de formato y no en veracidad factual.
- Bucles de repetición: 115 de 541 respuestas se cortan en el límite de 1.024 tokens por repetición, frente a 39 del instruct oficial; la model card recomienda usar `enable_thinking=False` y la parada en `<|im_end|>` está configurada en `generation_config.json`.
- Calidad de respuesta inferior: el modelo de recompensa Skywork otorga 1,19 frente a 2,71 del instruct oficial, lo que indica respuestas menos útiles aunque cumplan las reglas.
- Idioma: solo inglés; el rendimiento en castellano no está evaluado y probablemente sea bajo.
- Contexto: el entrenamiento se limitó a 1.024 tokens; no se documenta la ventana máxima real del modelo base ni el comportamiento con entradas más largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un proyecto académico sin garantías de soporte ni mantenimiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación externa.
- No se publican pesos cuantizados oficiales; cualquier cuantización adicional debe generarse por el usuario y validarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanzeff/Qwen3-1.7B-Base-IFEval
- Repositorio de adaptadores LoRA del mismo autor: https://huggingface.co/shanzeff/Qwen3-1.7B-Base-IFEval-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/argilla/ifeval-like-data
- Modelo de recompensa usado en DPO: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-0.6B
