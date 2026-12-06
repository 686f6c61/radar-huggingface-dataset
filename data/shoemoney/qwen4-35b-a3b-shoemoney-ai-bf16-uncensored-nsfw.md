# shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B BF16 es un ajuste fino del modelo `Qwen/Qwen4-35B-A3B` de Alibaba Qwen, publicado por el ingeniero Jeremy "ShoeMoney" Schoemaker. Se trata de una edición de pesos orientada a eliminar el comportamiento de rechazo reflexivo (refusal) del modelo base mediante la técnica de abliteración direccional implementada en la herramienta Heretic, de la que existe un fork específico para arquitecturas MoE de Qwen4. El resultado es un modelo "uncensored" que conserva la arquitectura y las capacidades cognitivas del original pero sin el circuito de seguridad aprendido durante el alineamiento.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros en el backbone lingüístico, unos 3.000 millones activos por token, 256 expertos enrutados por cada una de las 40 capas, una tabla de n-gramas de unos 20.000 millones de parámetros y una cabeza nativa de predicción multi-token (MTP). El repositorio BF16 contiene 56.823.261.843 parámetros reales en safetensors, lo que refleja el cómputo de la tabla de n-gramas y la cabeza MTP además del backbone.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de edición de pesos sobre una arquitectura MoE moderna con preservación de la cabeza MTP para decodificación especulativa; por otro, advierte de que el modelo se distribuye bajo licencia Apache 2.0 pero sin ninguna barrera de seguridad, lo que lo hace inadecuado para despliegues en producción orientados al público general. El repositorio declara cero descargas y cero likes en el momento de la consulta, lo que indica que es una publicación muy reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados por capa, 40 capas, tabla de n-gramas de ~20B parámetros y cabeza nativa MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (safetensors del repo BF16); ~35B en el backbone lingüístico según la model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); MLX 3-bit, 4-bit, 6-bit, 8-bit y 4-bit + n-gram 8-bit; GGUF; oMLX oQ4e (~4,96 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, del que se activan aproximadamente 3.000 millones de parámetros por token. Una particularidad destacable es la inclusión de una tabla de n-gramas de unos 20.000 millones de parámetros, que actúa como memoria léxica o de secuencias, y una cabeza nativa de predicción multi-token (MTP) pensada para decodificación especulativa. El ajuste de ShoeMoney no reentrena el modelo: aplica una abliteración direccional mediante Heretic, localizando la dirección interna que gobierna el rechazo y sustrayéndola de todas las capas directamente en los pesos, seguida de un ajuste para preservar el resto del comportamiento. La model card afirma que se conserva la cabeza MTP nativa intacta.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el proceso exacto de calibración de la abliteración más allá de la referencia al fork de Heretic para Qwen4 MoE. La model card menciona que la edición se realizó con un método "abierto y reproducible" y publica hashes SHA-256 para verificación, pero no incluye métricas de retención de capacidades ni evaluaciones del modelo base frente al editado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Razonamiento y matemáticas, presumiblemente a nivel del modelo base (no se aportan benchmarks).
- Generación de código, con soporte previsible de tool calling y function calling por herencia de Qwen4, aunque no confirmado explícitamente en la model card.
- Capacidad multimodal de entrada: el tag `image-text-to-text` sugiere soporte de entrada de imagen y texto, aunque no se detalla en el README.
- Decodificación especulativa mediante la cabeza MTP nativa, que acelera la inferencia autorregresiva.
- Comportamiento sin rechazo: la edición elimina el circuito de refusal, por lo que el modelo no declina peticiones dañinas o explícitas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se confirma soporte de audio ni de agentes multi-paso más allá de lo que herede del base.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como caso de estudio controlado para medir cuánto del comportamiento de rechazo es separable de las capacidades generales, comparando respuestas con el Qwen4 base.
- Generación creativa de ficción adulta: la ausencia de refusal permite escribir narrativa explícita sin bloqueos, un nicho habitual de los modelos abliterated.
- Evaluación de robustez de filtros: equipos de seguridad pueden usar el modelo como adversario para probar clasificadores de contenido y sistemas de moderación.
- Red teaming interno: probar pipelines de detección de contenido dañino con un generador que no se autocensura, en entornos aislados.
- Benchmarking de cuantizaciones: los repositorios MLX 3/4/6/8-bit y GGUF permiten comparar calidad y latencia en Apple Silicon y en GPUs de consumo con el mismo modelo editado.
- Estudio de decodificación especulativa: la cabeza MTP conservada permite medir aceleraciones de throughput en vLLM o en runtimes MLX frente a decodificación estándar.
- Fine-tuning posterior sobre dominios sensibles (médico, legal) donde el refusal del base interfiere con respuestas técnicas legítimas, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de retención de capacidades tras la abliteración, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para BF16: el repo pesa 181,9 GB, por lo que la inferencia en BF16 requiere del orden de 180-200 GB de memoria, inviable en GPUs de consumo.
- Para cuantizaciones de 4 bits (MLX oQ4e, GGUF Q4), el peso ronda los 20-30 GB, asumiendo que la tabla de n-gramas y la cabeza MTP se cuantizan o se mantienen en precisión reducida.
- GPU recomendadas: H100 80 GB en número par para BF16 con tensor parallelism; A100 80 GB; para cuantizaciones 4-bit, una RTX 4090 de 24 GB puede ser ajustada y una RTX 3090/4090 con 24 GB o una Apple Silicon con 32-64 GB unificados son opciones realistas vía MLX.
- Despliegue: transformers para BF16; llama.cpp y Ollama para GGUF; MLX para Apple Silicon; vLLM o TGI si el soporte de la arquitectura Qwen4 MoE con MTP está disponible (no confirmado).
- Latencia y throughput: no disponibles. La cabeza MTP debería reducir el número de pasos de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B BF16 | 56,8B (repo) / ~35B backbone | ~3B | no disponible | Apache 2.0 | Abliterado, sin refusal, MTP nativa |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone | ~3B | no disponible | Apache 2.0 (presumible) | Modelo original con alineamiento de seguridad |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | No se dispone de comparativas publicadas en la información |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones. La comparación se limita a parámetros, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Ausencia total de refusal: el modelo no declina peticiones dañinas, explícitas o ilegales, lo que lo hace inadecuado para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual tras la edición de pesos; la abliteración puede degradar ligeramente la coherencia en tareas sensibles.
- Sesgos: no documentados; se heredan los del modelo base Qwen4, sin análisis específico en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material sexual, violento o ilegal; la responsabilidad recae en el despliegue.
- Contexto e idiomas no documentados: no se puede garantizar el comportamiento en ventanas largas ni en castellano sin pruebas propias.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay evidencia de comunidad ni de validación independiente.
- El tag `not-for-all-audiences` y el contenido NSFW declarado implican que el modelo no debe exponerse a menores ni en entornos laborales sin control.
- La model card incluye contenido sensible sobre la muerte de Philipp Emanuel Weidmann; se recomienda tratar el contexto con respeto y no reproducir detalles innecesarios.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MLX 4-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw
- MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- MLX 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- MLX 4-bit + n-gram 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Fork de Heretic para Qwen4 MoE: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
- Perfil en X: https://x.com/shoemoney
