# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B MLX 3-bit es una cuantización de 3 bits en formato MLX del modelo base Qwen/Qwen4-35B-A3B, publicada por el ingeniero Jeremy "ShoeMoney" Schoemaker. Sobre los pesos oficiales se aplicó una edición direccional de pesos mediante una bifurcación de la herramienta Heretic, que elimina la "dirección de rechazo" en todas las capas del modelo (técnica conocida como abliteration). El resultado es un modelo sin mecanismos de rechazo reflexivo, orientado a contenido sin censura y NSFW, y empaquetado específicamente para Apple Silicon.

El modelo conserva la arquitectura MoE del original: aproximadamente 35B parámetros en el backbone lingüístico con unos 3B activos por token, 256 expertos enrutados en cada una de las 40 capas, una tabla de n-gramas de unos 20B parámetros y una cabeza nativa de predicción multi-token (MTP) que se mantiene intacta tras la cuantización. El total real de parámetros en los safetensors asciende a 56.823.261.843, lo que refleja la suma del backbone, la tabla de n-gramas y la cabeza MTP.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización agresiva (3 bits, oQ3e calibrada con imatrix) de un MoE grande para hardware consumer de Apple; por otro, ejemplifica el ecosistema de modelos "abliterated" derivados de Qwen4, con implicaciones importantes de seguridad y licencia que se detallan más abajo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 256 expertos enrutados por capa (40 capas), tabla de n-gramas y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors); ~35B en el backbone lingüístico |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oMLX v0.8.5 oQ3e, mejorada y calibrada con imatrix); existen variantes 4, 6 y 8 bits en otros repos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 30,9 GB); también hay GGUF y BF16 en repos separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa, del que se activan aproximadamente 3B parámetros por token sobre un backbone de ~35B. Incorpora además una tabla de n-gramas de unos 20B parámetros y una cabeza nativa de predicción multi-token (MTP), que actúa como borrador para decodificación especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; esa información no está disponible en la documentación proporcionada.

La intervención de ShoeMoney no es un reentrenamiento, sino una edición de pesos: se localiza la dirección interna que gobierna el rechazo y se elimina de todas las capas mediante ablación direccional con una bifurcación de Heretic, ajustando después para preservar el resto del comportamiento. Sobre ese modelo editado se aplica la cuantización oQ3e de oMLX v0.8.5, calibrada con imatrix, manteniendo la cabeza MTP. La model card incluye hashes SHA-256 para verificar la integridad de las copias descargadas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Razonamiento y matemáticas: el backbone Qwen4 está diseñado para tareas de razonamiento, aunque no se aportan benchmarks en esta ficha.
- Generación de código y soporte de tool calling / function calling, presumiblemente heredados del base (no confirmado explícitamente en la model card).
- Razonamiento multi-paso y uso como agente: la cabeza MTP nativa permite decodificación especulativa, útil para acelerar generación en flujos agénticos.
- Capacidades multilingües: no disponibles en la documentación.
- Modo "sin rechazo": el modelo no activa mecanismos de negativa ante peticiones sensibles.
- Contenido NSFW y sin censura: capacidad declarada explícitamente por el autor.
- Sin visión ni audio: la model card no menciona capacidades multimodales.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo se comporta un LLM sin circuitos de rechazo, comparando respuestas con el base Qwen4-35B-A3B en tareas sensibles y midiendo diferencias de comportamiento.
- Generación creativa de ficción adulta: el modelo está pensado para escritura NSFW sin restricciones, con contexto conversacional multi-turno.
- Red teaming y evaluación de filtros: se puede usar como generador adversarial para probar clasificadores de contenido y sistemas de moderación en pipelines de producción.
- Desarrollo local en Apple Silicon: al estar en formato MLX 3-bit, permite ejecutar un MoE de ~35B en Macs con memoria unificada, útil para prototipado offline sin GPU dedicada.
- Aceleración de inferencia con MTP: la cabeza de predicción multi-token permite decodificación especulativa en MLX, adecuada para aplicaciones interactivas de baja latencia en Mac.
- Estudio de cuantización extrema: comparar la calidad de la variante 3-bit frente a las versiones 4, 6 y 8 bits del mismo autor para evaluar la degradación por cuantización en MoE.
- Fine-tuning posterior sobre dominio: al ser Apache 2.0 y estar en safetensors, puede servir de base para ajustes específicos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de rechazo y una puntuación KL para medir la fidelidad de la edición Heretic, pero no incluye los valores numéricos ni comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM/memoria unificada: el repo MLX 3-bit ocupa 30,9 GB, por lo que se necesita al menos ~32 GB de memoria unificada para cargarlo; con overhead de inferencia, se recomienda 48-64 GB.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Pro, Max y Ultra). No está pensado para GPUs NVIDIA.
- ¿Cabe en consumer GPU? No en el sentido habitual: no es un formato CUDA. En Mac, cabe en equipos con 36 GB o más de memoria unificada; en 32 GB justos puede ser ajustado.
- Despliegue: librería MLX (mlx-lm) y el runtime oMLX; para las variantes GGUF del mismo autor, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La cabeza MTP nativa debería mejorar la velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 3-bit (este) | 56,8B totales, ~3B activos | no disponible | MLX safetensors | Apache 2.0 | Sin rechazo, NSFW, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone, ~3B activos | no disponible | safetensors | Apache 2.0 | Modelo original con alineación estándar |
| ShoeMoney Qwen4-35B-A3B MLX 4/6/8-bit | mismos | no disponible | MLX safetensors | Apache 2.0 | Misma edición con mayor precisión de cuantización |
| ShoeMoney Qwen4-35B-A3B GGUF | mismos | no disponible | GGUF | Apache 2.0 | Alternativa para llama.cpp/Ollama |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de mecanismos de rechazo: el autor lo declara explícitamente ("zero refusals"). El modelo puede generar contenido dañino, ilegal o sexual sin filtro; no es apto para despliegues públicos sin moderación externa.
- Contenido NSFW y marcado not-for-all-audiences: no debe usarse en entornos con menores ni en aplicaciones de cara al usuario sin controles.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la edición de pesos puede alterar comportamientos más allá del rechazo.
- La edición abliterated puede degradar capacidades de razonamiento o instrucción; no hay benchmarks que lo cuantifiquen.
- Restricciones de plataforma: el formato MLX limita el uso a Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF o BF16.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, sobre material sexual o difamación); la responsabilidad recae en el desplegador.
- Idiomas y longitud de contexto no documentados: no se puede garantizar comportamiento multilingüe ni ventanas largas sin pruebas propias.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene verificar los hashes SHA-256 antes de ejecutar.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante MLX 4-bit + n-gram 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- Bifurcación de Heretic usada por el autor: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
