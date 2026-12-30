# Shokou1/Qwen4-35B-A3B-FugueQuant

## Resumen

Qwen4-35B-A3B-FugueQuant es una conversión cuantizada del modelo Qwen4-35B-A3B, publicado por el usuario Shokou1 bajo el formato propietario FugueQuant. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, entrenado para tareas de generación de texto, razonamiento y código. La versión FugueQuant reduce el conjunto de pesos textuales a un único archivo de 12,70 GB (12.702.368.916 bytes) con verificación SHA-256.

La conversión es una compresión con pérdida (lossy) de terceros, realizada sin entrenamiento ni calibración adicional. El archivo `.fq` no es un formato estándar: no puede cargarse directamente con `from_pretrained` ni con herramientas GGUF. Es necesario decodificarlo mediante la librería FugueQuant para reconstruir un estado de pesos en safetensors que un runtime compatible con Qwen4 pueda consumir. La reconstrucción completa requiere al menos 114 GB adicionales de espacio libre.

El modelo incluye únicamente el backbone de lenguaje, los expertos enrutados, las tablas de frases y los pesos de predicción multi-token; los 333 tensores de visión, el tokenizador, la configuración y el motor de inferencia quedan fuera del archivo y deben obtenerse de la revisión original del modelo base. El repositorio tiene actualmente 0 descargas y 0 likes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capa de atención lineal (`linear_attn`) en los bloques del backbone; detalles completos no disponibles |
| Parametros totales | 35.000 millones (según nombre del modelo base) |
| Parametros activos | 3.000 millones (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QM41 (formato FugueQuant, compresión con pérdida); el original conserva 35 elementos enteros en int64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FugueQuant `.fq` (archivo único de 12,70 GB); requiere decodificación a safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos, lo que permite mantener un coste de inferencia próximo a un modelo denso de 3B. El archivo de FugueQuant incluye 1.133 entradas que cubren el backbone de lenguaje, los expertos enrutados, tablas de frase y los pesos de predicción multi-token (MTP), con una capa de atención lineal (`in_proj_a`) visible en las claves del modelo. Los detalles de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La conversión a FugueQuant (versión 0.2, variante QM41) se realiza sin entrenamiento ni calibración: transforma directamente los pesos originales en un formato comprimido con pérdida. El lector restaura con ceros las filas finales no utilizadas de la última tabla de frase. Para reconstruir el modelo multimodal completo es necesario aportar por separado los 333 tensores de visión del repositorio original mediante el parámetro `--vision-from`.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de 35B/3B activos.
- Predicción multi-token (MTP), lo que habilita técnicas de decodificación especulativa si el runtime lo soporta.
- Atención lineal en parte de las capas del backbone, orientada a eficiencia en contextos largos.
- Capacidad multimodal en el modelo base (visión) siempre que se añadan los 333 tensores de visión del repositorio original.
- Capacidades de código, matemáticas y tool calling del modelo base: no verificadas en la información proporcionada (heredadas del modelo base, sin confirmación explícita en esta ficha).

## Casos de uso

- Inferencia local con presupuesto de memoria reducido: tras decodificar el archivo `.fq`, el modelo puede ejecutarse en un runtime compatible con Qwen4 ocupando menos espacio en disco que los pesos originales, gracias a la compresión de 12,7 GB.
- Despliegue en entornos con almacenamiento limitado: el archivo único simplifica la distribución y verificación (SHA-256) de los pesos en pipelines internos.
- Serving en GPU de gama alta: el MoE 35B/3B activos permite throughput elevado en vLLM o TGI una vez reconstruido a safetensors, ya que cada token activa solo ~3B parámetros.
- Integración multimodal: combinando el archivo reconstruido con los 333 tensores de visión originales se obtiene el modelo completo para tareas de texto e imagen.
- Prototipado e investigación de cuantización: el formato QM41 con validación por checksum y lectura parcial de tensores sirve para estudiar técnicas de compresión con pérdida sobre MoE.
- Decodificación especulativa y MTP: los pesos de predicción multi-token incluidos permiten acelerar la generación si el runtime implementa dicha capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se implica ninguna garantía de rendimiento ni de calidad para esta conversión.

## Requisitos de hardware

- Almacenamiento: 12,70 GB para el archivo `.fq` más al menos 114 GB adicionales para la reconstrucción completa de los pesos de texto a safetensors.
- Memoria para inferencia: no disponible; depende del runtime y de la cuantización final aplicada tras decodificar (el dashboard no especifica VRAM). Como referencia del modelo base 35B/3B, la inferencia completa en bf16 requeriría en torno a 70 GB de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base de 35B suele requerir A100/H100 o varias RTX 4090 para pesos sin cuantizar.
- Capacidad en GPU de consumo: no disponible; depende de cuantizaciones adicionales aplicadas tras la reconstrucción.
- Opciones de despliegue: decodificación obligatoria con la librería FugueQuant (`pip install fuguequant` desde el repositorio GitHub v0.2), seguida de un runtime compatible con Qwen4. GGUF tools y `from_pretrained` no pueden leer el archivo directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base oficial; incluye visión, tokenizador y configuración |
| Qwen4-35B-A3B-FugueQuant (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | FugueQuant `.fq` | Conversión lossy de 12,7 GB; requiere decodificación previa y aportar visión aparte |
| Otros modelos comparables | no disponible | — | — | — | — |

## Limitaciones y advertencias

- Conversión con pérdida (lossy): la model card no garantiza calidad ni rendimiento respecto al modelo original.
- El archivo `.fq` no es compatible con herramientas GGUF ni con `from_pretrained`; es imprescindible decodificarlo antes de usar.
- Requiere al menos 114 GB de espacio libre adicional además del archivo para reconstruir los pesos de texto.
- No incluye los 333 tensores de visión, tokenizador, configuración ni motor de inferencia; deben obtenerse por separado del repositorio original (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`).
- Riesgo de sesgos y alucinación propio del modelo base: no disponible.
- Idiomas soportados no confirmados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la conversión es de terceros y puede introducir errores no presentes en el modelo oficial.
- Repositorio sin descargas ni valoraciones (0 descargas, 0 likes), por lo que su fiabilidad en producción no está avalada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-FugueQuant
- Modelo base (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Repositorio FugueQuant: https://github.com/ShokouP/FugueQuant
- Guía de decodificación y repacking: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/QWEN4.md
- Guía en chino: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/QWEN4.zh-CN.md
- Archivo de pesos: https://huggingface.co/Shokou1/Qwen4-35B-A3B-FugueQuant/resolve/main/qwen4-35b-a3b-12.70GB.fq
