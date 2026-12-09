# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B MLX 3-bit es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, editada mediante ablación direccional con la herramienta Heretic para eliminar el comportamiento de rechazo (refusal) del modelo base. La publica Jeremy "ShoeMoney" Schoemaker, ingeniero de infraestructura de IA, orientada a ejecución en Apple Silicon. Se distribuye bajo licencia Apache 2.0.

El modelo base es un Mixture of Experts (MoE) de aproximadamente 35B parámetros en el backbone lingüístico con unos 3B activos por token, 256 expertos enrutados en cada una de sus 40 capas, una tabla de n-gramas de unos 20B parámetros y una cabeza nativa de predicción multi-token (MTP). Esta versión conserva la cabeza MTP intacta, lo que permite decodificación especulativa sobre el propio modelo.

La relevancia de esta ficha es doble: por un lado, muestra el estado de las técnicas de edición de pesos (ablación direccional automática) aplicadas a un MoE grande; por otro, ilustra los riesgos de desplegar un modelo sin circuitos de rechazo en producción. El repo ocupa 30,9 GB y acumula 507 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados por capa (40 capas), tabla de n-gramas de ~20B y cabeza nativa de predicción multi-token (MTP) |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B en el backbone lingüístico |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oMLX v0.8.5 oQ3e, enhanced e imatrix-calibrated); el autor publica además 4, 6 y 8 bits, BF16 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 30,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa a lo largo de 40 capas, con unos 3B parámetros activos por token sobre un backbone de ~35B. A esto se suma una tabla de n-gramas de aproximadamente 20B parámetros y una cabeza nativa de predicción multi-token, que en esta versión se mantiene intacta para habilitar decodificación especulativa. El total contabilizado en safetensors asciende a 56.823.261.843 parámetros.

Sobre los pesos oficiales, el autor aplica ablación direccional con un fork de Heretic: localiza la dirección interna que gobierna el rechazo en cada capa y la elimina directamente en los pesos, con un ajuste posterior para preservar el resto del comportamiento. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La cuantización se realizó con oMLX v0.8.5, esquema oQ3e con calibración imatrix.

## Capacidades

- Generación de texto y conversación multi-turno en el backbone MoE del modelo base.
- Decodificación especulativa nativa gracias a la cabeza MTP conservada.
- Razonamiento y generación de código heredados del modelo base (sin datos específicos publicados).
- Comportamiento sin rechazo: el autor afirma "cero rechazos" tras la ablación direccional.
- Contenido NSFW y sin censura, según declara el autor.
- Tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre edición de pesos: comparar el comportamiento del modelo base frente a esta versión ablacionada permite medir el efecto de Heretic sobre un MoE grande, con la cabeza MTP intacta como control.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa adulta donde el modelo base rechazaría la petición; el autor lo orienta explícitamente a contenido NSFW.
- Prototipado local en Apple Silicon: al estar en MLX 3 bits (30,9 GB), permite ejecutar un MoE de ~35B en equipos con memoria unificada amplia sin GPU dedicada.
- Evaluación de riesgos y red teaming: útil como sujeto de pruebas para medir la eficacia de filtros externos y salvaguardas de despliegue cuando el modelo carece de rechazo interno.
- Experimentos de decodificación especulativa: la cabeza MTP conservada permite estudiar aceleración de inferencia en MLX sobre hardware Apple.
- Investigación sobre alineación y seguridad: analizar qué se pierde y qué se conserva al eliminar la dirección de rechazo en las 40 capas de un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona métricas de recuento de rechazos y una puntuación KL medidas con Heretic, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 30,9 GB en 3 bits; se necesita memoria unificada de al menos ~32 GB en Apple Silicon, con margen recomendable de 36-48 GB para contexto y overhead.
- Hardware objetivo: chips Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con memoria unificada suficiente; el formato MLX no está pensado para GPU NVIDIA.
- GPU consumer: no aplica de forma directa; en Apple, un Mac con 36 GB o más de memoria unificada es el mínimo práctico.
- Despliegue: librería MLX (mlx-lm); el autor publica además variantes GGUF para llama.cpp/Ollama y BF16 para otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 3-bit (este) | 56,8B totales | ~3B | no disponible | Apache 2.0 | MLX 3 bits |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone | ~3B | no disponible | Apache 2.0 | safetensors/BF16 |
| ShoeMoney Qwen4-35B-A3B MLX 6-bit | 56,8B totales | ~3B | no disponible | Apache 2.0 | MLX 6 bits |
| ShoeMoney Qwen4-35B-A3B GGUF | 56,8B totales | ~3B | no disponible | Apache 2.0 | GGUF |

La comparación relevante es frente al modelo base (con rechazo y sin edición de pesos) y frente a las otras cuantizaciones del mismo autor (6 bits, 8 bits, BF16, GGUF), que ofrecen mayor fidelidad numérica a costa de tamaño. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Modelo sin circuitos de rechazo: el autor declara "cero rechazos" y ausencia de red de seguridad; no es apto para despliegues públicos sin filtros externos.
- Contenido NSFW y marcado como not-for-all-audiences; requiere control de acceso y moderación propia.
- Riesgo elevado de generar contenido dañino, ilegal o sexual explícito; la responsabilidad recae en el operador.
- La cuantización a 3 bits degrada la calidad frente a BF16 o 6/8 bits; conviene validar tareas sensibles con las variantes superiores.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingüe ni ventanas largas sin verificación.
- Riesgo de alucinación inherente al modelo base, agravado por la edición de pesos; no hay evaluaciones publicadas que lo cuantifiquen.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones legales sobre el contenido generado (NSFW, difamación, menores) siguen recayendo en el usuario.
- Verificar los hashes SHA-256 indicados por el autor antes de ejecutar copias descargadas de terceros.
- El modelo card incluye contenido sensible (referencias a un fallecimiento y recursos de prevención del suicidio); conviene revisarlo antes de reutilizar el texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de Heretic usado: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Variante MLX 6 bits: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 8 bits: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante MLX 4 bits + n-gram 8 bits: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
