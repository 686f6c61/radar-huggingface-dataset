# PreTrainBench/gpt-6-astra-256gpuh

## Resumen

GPT-6 Astra (256 GPU-hours) es un modelo de lenguaje de 1.550 millones de parámetros entrenado desde cero por el autor PreTrainBench. A pesar del nombre, no guarda relación con la familia GPT de OpenAI: se trata de un experimento de preentrenamiento a pequeña escala cuyo objetivo es medir cuánta calidad se puede alcanzar con un presupuesto de cómputo muy limitado, en concreto 256 horas de GPU H100 (hasta 16 GPU en paralelo durante 23,5 horas). El modelo se publica como ejercicio reproducible de entrenamiento from-scratch, sin pesos preentrenados de partida.

La arquitectura es un transformer estándar de tipo Llama: 32 capas, anchura 2.048, atención con grouped-query attention (16 cabezas de consulta y 8 de clave/valor), SwiGLU, RoPE y embeddings atados. El vocabulario es de 32.768 tokens con un BPE a nivel de byte entrenado por el propio agente. El modelo consume 38.800 millones de tokens y trabaja con una ventana de contexto de 4.096 tokens.

Su relevancia es fundamentalmente metodológica: sirve como referencia de lo que se obtiene con un presupuesto de cómputo reducido y un corpus modesto, y permite comparar curvas de escalado y métricas de perplejidad (BPB) frente a otros experimentos similares. No está pensado como modelo de producción ni compite con modelos de su tamaño entrenados con billones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estándar tipo Llama (decoder-only): GQA (16 cabezas Q, 8 KV), SwiGLU, RoPE, embeddings atados; 32 capas, anchura 2.048 |
| Parametros totales | 1.552.025.600 (1,55B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en fp32; admite cuantización estándar a fp16/bf16/int8/int4 mediante herramientas externas) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32), librería transformers |
| Vocabulario | 32.768 tokens, BPE a nivel de byte |
| Tokens de entrenamiento | 38.800 millones |
| Presupuesto de cómputo | 256 horas H100 (hasta 16 GPU, 23,5 horas) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional con las optimizaciones habituales de la familia Llama: grouped-query attention para reducir el coste de memoria del KV cache (16 cabezas de consulta frente a 8 de clave/valor), activación SwiGLU en las capas feed-forward, codificación posicional rotatoria (RoPE) y atado de embeddings entre entrada y salida. Consta de 32 capas con una dimensión oculta de 2.048.

El entrenamiento se realizó desde cero, sin pesos preentrenados, sobre 38.800 millones de tokens con un vocabulario BPE de 32.768 tokens entrenado específicamente para este modelo. La model card no detalla la composición del corpus, la presencia de fases de ajuste fino supervisado o RLHF/DPO, ni hiperparámetros como la tasa de aprendizaje o el schedule. El resultado reportado es un BPB (bits per byte) de 0,7784 en validación y una puntuación combinada few-shot de 22,7. El modelo requiere Transformers 5 o superior (probado en 5.22) para leer los ficheros del tokenizer, y el tokenizer no añade automáticamente el token de inicio, por lo que debe anteponerse manualmente en cada documento.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación greedy o por muestreo.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño y el presupuesto de entrenamiento.
- Generación de código y matemáticas a nivel elemental, sin garantías de fiabilidad en tareas complejas.
- Capacidad multilingüe muy limitada: el modelo está entrenado únicamente en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.

## Casos de uso

- Investigación sobre escalado y presupuesto de cómputo: sirve como punto de referencia reproducible para estudiar qué calidad se obtiene con 256 horas H100 y 38.800 millones de tokens, comparando curvas de BPB frente a otros experimentos.
- Evaluación de tokenizers entrenados desde cero: permite analizar el impacto de un vocabulario BPE de 32.768 tokens en la perplejidad y en la eficiencia de codificación sobre corpus en inglés.
- Docencia y formación en preentrenamiento: el modelo y su receta son útiles para explicar el pipeline completo de entrenamiento from-scratch, desde la tokenización hasta la evaluación few-shot.
- Pruebas de infraestructura de inferencia: con 1,55B parámetros en fp32 cabe en una sola GPU de 24 GB, lo que lo hace adecuado para validar despliegues con vLLM, TGI o llama.cpp antes de pasar a modelos mayores.
- Generación de texto de baja criticidad en inglés: borradores, completado de frases y experimentos de prompting donde no se requiere alta precisión factual.
- Baseline en pipelines de evaluación comparativa: útil como modelo de control de tamaño pequeño frente a modelos preentrenados de parámetros similares para medir la brecha de calidad atribuible al volumen de datos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (validacion) | 0,7784 |
| Few-shot combined score | 22,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para inferencia con contexto completo.
- VRAM estimada en bf16/fp16: alrededor de 3,1 GB para pesos, con picos de 5-6 GB incluyendo cache.
- VRAM estimada en cuantización int4: en torno a 1 GB para pesos, viable en GPU de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100, H100 o RTX 4090 ofrecen margen sobrado y buen throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, entre otras.
- Opciones de despliegue: transformers (requiere versión 5 o superior), text-generation-inference, vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-6 Astra 256 GPU-h | 1,55B | 4.096 | 38,8B | No disponible | Entrenado desde cero, solo inglés, BPB 0,7784 |
| TinyLlama 1.1B | 1,1B | 2.048 | 3T | Apache 2.0 | Entrenamiento mucho mayor, multilingüe parcial |
| SmolLM2 1.7B | 1,7B | 8.192 | 11T | Apache 2.0 | Contexto mayor y más datos; referencia de eficiencia |
| Qwen2.5 1.5B | 1,5B | 32.768 | 18T | Apache 2.0 | Contexto muy superior y multilingüe |

La comparación es orientativa: los tres modelos alternativos se entrenaron con uno o dos órdenes de magnitud más de tokens y disponen de licencias permisivas, mientras que GPT-6 Astra prioriza la reproducibilidad del experimento sobre el rendimiento absoluto.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas será muy deficiente.
- Ventana de contexto de solo 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Volumen de entrenamiento reducido (38,8B tokens) para su tamaño, lo que implica mayor riesgo de alucinación y menor precisión factual que modelos con billones de tokens.
- Puntuación few-shot combinada de 22,7, indicativa de capacidades limitadas en tareas de conocimiento y razonamiento.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- El tokenizer no añade el token de inicio automáticamente; omitirlo degrada la calidad de las generaciones.
- Requiere Transformers 5 o superior, lo que puede romper compatibilidad con entornos que dependan de versiones anteriores.
- No dispone de tool calling, agentes, visión ni modo de razonamiento; no es apto para pipelines de agentes en producción.
- Los sesgos específicos del corpus de entrenamiento no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gpt-6-astra-256gpuh
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
