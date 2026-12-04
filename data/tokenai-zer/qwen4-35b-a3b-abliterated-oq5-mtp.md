# TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ5-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ5-mtp es una cuantización de 5 bits en formato MLX del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicada por el usuario TokenAI-zer. El modelo base declarado es la versión GGUF abliterated de orcarouter, que a su vez deriva de la familia Qwen4 de Alibaba, una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). El checkpoint real en safetensors contiene 56.823.261.843 parámetros, lo que sugiere que el recuento de 35B corresponde a los expertos activos o a una convención de nombrado distinta del total almacenado.

La publicación combina varias técnicas: cuantización oQ5 (5 bits) para Apple Silicon, soporte de decodificación especulativa mediante MTP (multi-token prediction) y capacidades multimodales de tipo image-text-to-text. Está pensada para ejecutarse en hardware Apple con el framework MLX, no en GPUs NVIDIA convencionales.

Es relevante por tres motivos: es un ejemplo temprano de cuantización MLX de un MoE grande con decodificación especulativa integrada, ofrece una variante sin censura (abliterated) para investigación sobre alineamiento y robustez, y demuestra el pipeline de conversión GGUF a MLX para modelos multimodales. La licencia es Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (safetensors); nombrado comercialmente como 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5 (5 bits, formato omlx para Apple Silicon) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), derivado de GGUF |
| Libreria | mlx |
| Tamano del repo | 41,9 GB |
| Acceso | Restringido (gated) |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated-GGUF |
| Tecnicas especiales | MTP (multi-token prediction), decodificacion especulativa, abliteration |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de la familia Qwen4, con enrutamiento disperso que activa aproximadamente 3.000 millones de parámetros por token sobre un total almacenado de 56.800 millones. El modelo incorpora un codificador visual para tareas image-text-to-text, lo que lo convierte en un modelo multimodal nativo. La variante "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo en el espacio de activaciones para eliminar el comportamiento de censura, un procedimiento habitual en la comunidad para obtener modelos sin restricciones de contenido.

El checkpoint publicado es una cuantización de 5 bits en formato oQ5 para MLX, derivada del GGUF de orcarouter. Incluye soporte de MTP (multi-token prediction), una técnica que permite decodificación especulativa al predecir varios tokens futuros con cabezas auxiliares, acelerando la generación en hardware Apple. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno en inglés y chino.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text).
- Generación de código y matemáticas, heredadas del modelo base Qwen4.
- Decodificación especulativa mediante MTP para acelerar la inferencia en Apple Silicon.
- Variante abliterated: responde sin rechazos de contenido en dominios que el modelo original filtraría.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües limitadas a inglés y chino según los tags.

## Casos de uso

- Investigación sobre alineamiento y robustez: la variante abliterated permite estudiar qué comportamientos se eliminan con la ablación de direcciones de rechazo y cómo afecta a la calidad general, comparando contra el modelo original.
- Inferencia local en Mac con Apple Silicon: el formato MLX oQ5 y el soporte MTP están optimizados para ejecutarse en chips M-series, permitiendo desplegar un MoE de 56.800 millones de parámetros en memoria unificada sin GPU dedicada.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite generar descripciones, responder preguntas sobre imágenes o extraer información de documentos escaneados en inglés y chino.
- Generación de contenido sin restricciones para entornos controlados: útil en investigación creativa o generación de datos sintéticos donde los filtros del modelo base introducirían sesgo en el corpus.
- Prototipado de asistentes bilingües inglés-chino: el soporte nativo de ambos idiomas permite construir interfaces conversacionales para usuarios de esas dos comunidades sin modelos auxiliares.
- Evaluación de decodificación especulativa: el checkpoint MTP sirve como banco de pruebas para medir la aceleración real de la decodificación especulativa en MLX frente a la decodificación autoregresiva estándar.
- Experimentación con cuantización de MoE multimodales: permite estudiar la pérdida de calidad al pasar de GGUF a oQ5 en un modelo con enrutamiento disperso y torre visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 41,9 GB en cuantización de 5 bits; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con margen para el contexto y la torre visual.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con 48 GB o más de memoria unificada. El formato MLX no está pensado para GPUs NVIDIA.
- GPU consumer: no aplica directamente; en el ecosistema Apple, un Mac Studio con M2 Ultra (192 GB) o M3 Ultra es el escenario ideal. Un MacBook Pro con M3 Max de 48 GB sería el mínimo práctico.
- Despliegue: framework MLX (librería `mlx`), con soporte del formato omlx. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan pesos MLX nativamente.
- Latencia y throughput: no disponibles. El soporte MTP sugiere aceleración mediante decodificación especulativa, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-oQ5-mtp (este) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors (oQ5) | Gated en HF |
| Qwen4-35B-A3B (original, referencia) | ~35B nominales / ~3B activos | no disponible | Apache 2.0 (presumible) | safetensors | HF |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF (base directo) | ~35B nominales / ~3B activos | no disponible | Apache 2.0 | GGUF | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo original; puede generar contenido dañino, ofensivo o inexacto sin filtros. No es adecuada para producción orientada al usuario final sin moderación externa.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el uso automatizado en pipelines.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Formato MLX exclusivo para Apple Silicon: no se puede desplegar en infraestructura NVIDIA estándar sin reconversión.
- La cuantización de 5 bits puede degradar la calidad respecto al modelo en precisión completa, especialmente en tareas de razonamiento matemático y código.
- Riesgo de alucinación inherente a los modelos de lenguaje; la abliteration puede aumentar la confianza en respuestas incorrectas al eliminar la cautela del modelo original.
- No se dispone de información sobre sesgos específicos, longitud de contexto real ni datos de entrenamiento; estos aspectos no se pueden evaluar con la información disponible.
- Aunque la licencia es Apache 2.0, el modelo base y la cadena de derivación pueden imponer condiciones adicionales; conviene verificar los términos del checkpoint original de Qwen4 antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ5-mtp
- Modelo base GGUF: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Framework MLX: https://github.com/ml-explore/mlx
- Documentación de MLX: https://ml-explore.github.io/mlx/
