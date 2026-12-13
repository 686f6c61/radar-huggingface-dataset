# Soulitude/Hush-Nano-Chat

## Resumen

Hush-Nano-Chat es un modelo de lenguaje causal de muy pequeno tamano (22,75 millones de parametros) desarrollado por Soulitude. Se trata de la version ajustada con instrucciones (SFT) del modelo base Hush-Nano, un transformer de 12 capas entrenado desde cero sobre 8.550 millones de tokens de texto en ingles. El modelo esta disenado especificamente para experimentacion con modelos de lenguaje de escala nano (SLM), no para uso en produccion.

El modelo resuelve el problema de disponer de un punto de partida ligero y totalmente abierto para investigar el ajuste por instrucciones en modelos de muy pocos parametros. Su arquitectura incorpora tecnicas modernas habituales en modelos mayores (RMSNorm, RoPE, SwiGLU, QK-Norm, GQA con 6 cabezas de consulta y 3 de clave-valor, embeddings atados) pero a una escala que permite entrenar y ejecutar en hardware muy modesto. El contexto maximo es de 1.024 tokens y el modelo esta pensado para prompts de un solo turno en ingles.

Su relevancia actual es principalmente educativa y de investigacion: permite reproducir el ciclo completo de preentrenamiento y SFT en un unico modelo de 0,1 GB, con licencia Apache 2.0 y pesos en safetensors. No obstante, sus capacidades de razonamiento, seguimiento de instrucciones y fiabilidad factual son muy limitadas por su tamano, y el propio autor advierte de que las respuestas pueden ser inexactas, incompletas o incoherentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RMSNorm, RoPE, SwiGLU, QK-Norm y embeddings atados |
| Parametros totales | 22.752.128 (22,75 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16/INT8/INT4 posible via herramientas estandar, no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Hush-Nano-Chat es un transformer causal decoder-only de 12 capas con normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU, QK-Norm y embeddings de palabra atados (tied word embeddings). La atencion usa Grouped Query Attention con 6 cabezas de consulta y 3 de clave-valor, lo que reduce el coste de memoria del KV cache respecto a atencion multi-cabeza completa. El modelo base Hush-Nano se preentreno sobre 8.554.042.292 tokens distribuidos en tres subconjuntos: FineWeb-Edu (53,07 %), DCLM (33,79 %) y FineMath4plus (13,15 %), lo que da un sesgo hacia contenido educativo y matematico.

El ajuste por instrucciones (SFT) se realizo sobre una mezcla de `unsloth/alpaca-cleaned`, `databricks/databricks-dolly-15k` y `HuggingFaceH4/no_robots`. El formato de entrenamiento es `<|bos|>User:\n{instruccion + input}\nAssistant:\n{respuesta}<|eos|>`, y solo la respuesta del asistente y el token EOS contribuyen a la perdida. No se documenta el uso de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto causal en ingles con prompts de un solo turno.
- Seguimiento basico de instrucciones gracias al ajuste SFT sobre Alpaca, Dolly y No Robots.
- Razonamiento aritmetico y de sentido comun muy limitado (evaluado en ArithMark-2/3, PIQA, ARC y HellaSwag).
- Respuesta a preguntas de conocimiento general acotado por el corpus de preentrenamiento (FineWeb-Edu, DCLM, FineMath4plus).
- Soporte de plantilla de chat via `apply_chat_template` con roles user/assistant.
- Capacidades multilingues: no disponibles (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Experimentacion academica con SLM: el modelo sirve como banco de pruebas para estudiar el efecto del SFT en modelos de 22 M de parametros, comparando el checkpoint base Hush-Nano con Hush-Nano-Chat en tareas controladas.
- Prototipado rapido de pipelines de generacion de texto: al ocupar 0,1 GB, permite iterar sobre plantillas de prompt y decodificacion en CPU antes de escalar a modelos mayores.
- Educacion y docencia: util para explicar el ciclo completo de preentrenamiento, tokenizacion y ajuste por instrucciones en un modelo que cabe en cualquier portatil.
- Generacion de texto de relleno o sintetico: adecuado para crear datos de prueba en entornos de desarrollo donde no se requiere calidad factual.
- Evaluacion de infraestructura de inferencia: sirve para validar integraciones con transformers, plantillas de chat y `trust_remote_code` sin consumir recursos de GPU.
- Investigacion sobre limitaciones de escala: permite medir empiricamente donde fallan los modelos nano (coherencia multi-turno, contexto de 1.024 tokens, ingles unicamente) y documentar cotas inferiores de rendimiento.

## Benchmarks y rendimiento

Resultados de exactitud normalizada zero-shot, evaluados en fp32 con EleutherAI/lm-evaluation-harness (datos de la model card):

| Modelo | PIQA | ARC-Easy | ARC-Challenge | HellaSwag | ArithMark-3 | ArithMark-2 |
|---|---|---|---|---|---|---|
| Hush-Nano | 58,27 % | 38,93 % | 21,84 % | 28,89 % | 37,30 % | 28,84 % |
| Hush-Nano-Chat | 59,09 % | 39,94 % | 22,44 % | 28,75 % | 37,60 % | 27,56 % |

El ajuste SFT mejora ligeramente PIQA, ARC-Easy, ARC-Challenge y ArithMark-3, pero empeora HellaSwag y ArithMark-2, lo que sugiere un intercambio entre seguimiento de instrucciones y conocimiento general. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,75 M de parametros, ~91 MB de pesos); en fp16 ~46 MB; en int8 ~23 MB. El KV cache para 1.024 tokens es despreciable.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso CPU. No requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en Raspberry Pi o entornos CPU-only.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada por el autor). vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo y requeririan conversion de pesos y soporte del codigo custom.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos en GPU y decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Hush-Nano-Chat | 22,75 M | 1.024 | Apache 2.0 | Ingles | SLM ajustado con SFT, requiere codigo custom |
| Hush-Nano (base) | 22,62 M | 1.024 | Apache 2.0 | Ingles | Checkpoint de preentrenamiento sin SFT |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Ingles | Modelo SLM de Hugging Face, mucho mayor y con mejor rendimiento esperado |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Ingles | SLM de referencia, ordenes de magnitud mayor |

La comparativa con SmolLM-135M y TinyLlama-1.1B es orientativa: no se dispone de benchmarks cruzados en la informacion proporcionada, y ambos modelos superan ampliamente a Hush-Nano-Chat en parametros y contexto. Hush-Nano-Chat se situa en la categoria de modelos nano, por debajo de los SLM habituales de 100 M a 1 B de parametros.

## Limitaciones y advertencias

- Tamano muy reducido (22,75 M de parametros): el seguimiento de instrucciones, el razonamiento y la fiabilidad factual estan severamente limitados; el autor advierte de respuestas inexactas, incompletas o incoherentes.
- Contexto maximo de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no se documenta soporte multilingue.
- Disenado para prompts de un solo turno; el comportamiento en conversaciones multi-turno no esta garantizado.
- Riesgo elevado de alucinacion por el corpus de preentrenamiento acotado y la falta de RLHF/DPO.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo custom del autor; revisar el codigo antes de desplegar en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion por su baja calidad y fiabilidad.
- Sesgos: no documentados por el autor; se heredan los sesgos de FineWeb-Edu, DCLM y FineMath4plus, con posible sesgo hacia contenido educativo y matematico.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Soulitude/Hush-Nano-Chat
- Modelo base: https://huggingface.co/Soulitude/Hush-Nano
- Dataset SFT Alpaca cleaned: https://huggingface.co/datasets/unsloth/alpaca-cleaned
- Dataset SFT Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SFT No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Harness de evaluacion: https://github.com/EleutherAI/lm-evaluation-harness
