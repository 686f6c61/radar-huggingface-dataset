# tensorwire/UI-Mate-9B-int8b64

## Resumen

UI-Mate-9B-int8b64 es una versión cuantizada a 8 bits del modelo multimodal tencent/UI-Mate-9B, publicada por el autor tensorwire el 29 de diciembre de 2026. El modelo original lo desarrolla Tencent y está orientado a la comprensión y el razonamiento sobre interfaces de usuario: recibe imagen más texto y genera respuestas conversacionales, según indica el pipeline `image-text-to-text`. La cuantización reduce el formato de los pesos del modelo de texto a un esquema propietario denominado int8b64, dejando el resto de componentes en FP16 y FP32.

La relevancia de esta publicación es logística más que algorítmica: empaqueta los 9B parámetros nominales del modelo base en 11,44 GB de archivos safetensors, un tamaño apto para GPUs de consumo con 12-16 GB si el motor de inferencia soporta el formato. Sin embargo, el modelo solo es ejecutable con el motor Tensorwire: no es un GGUF para llama.cpp, y transformers y vLLM no pueden cargar este layout como modelo, según advierte la propia model card.

No se dispone de información sobre idiomas soportados, arquitectura detallada, datos de entrenamiento ni benchmarks del modelo original en la información proporcionada; los apartados correspondientes lo indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención lineal (según la model card: "linear-attention layer"); detalles completos no disponibles |
| Parámetros totales | Modelo base de 9B (denominación del repo; recuento sin verificar) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8b64 (pesos de 8 bits con bloques de 64 y una escala FP16 por bloque) en capas lineales y cabeza de salida; FP16 en embeddings, normas y torre de visión; FP32 en cuatro tensores pequeños por capa de atención lineal |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario Tensorwire (32 archivos `L00000.safetensors`–`L00031.safetensors`, `skeleton.safetensors`, `vision.safetensors`, más `chain-freeze.json` e índice) |

## Arquitectura y entrenamiento

El modelo base, tencent/UI-Mate-9B, es un modelo multimodal de 9B parámetros que recibe imágenes y texto. La única información arquitectónica concreta de esta ficha proviene de la model card de la cuantización: el modelo de texto contiene 32 capas, algunas de ellas con atención lineal, y dispone de una torre de visión separada (`vision.safetensors`). Los embeddings, las normas de atención y MLP y la torre de visión se conservan en FP16; cuatro tensores pequeños por capa de atención lineal se guardan en FP32.

En cuanto al proceso de cuantización, tensorwire convierte las capas lineales y la cabeza de salida del modelo de texto a int8b64: cada fila de una matriz de pesos se divide en bloques de 64 pesos, cada peso es un entero con signo de 8 bits y cada bloque tiene una única escala FP16. Los tensores FP16 originales eran BF16 y se truncaron a FP16, con pérdida de precisión en valores muy pequeños. La model card no ofrece datos sobre datos de entrenamiento, tokens, RLHF, DPO ni métodos de alineación del modelo original.

## Capacidades

- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), orientada a interfaces de usuario según la denominación del modelo.
- Generación de respuestas conversacionales multi-turno (tag `conversational`).
- Capacidad de generación de texto y diálogo, según las etiquetas del repo.
- Capacidades de razonamiento sobre capturas de pantalla: la model card indica que el formato se verificó con preguntas de texto y recomienda probarlo con capturas propias antes de confiar en él.
- Soporte de tool calling, function calling, agentes, matemáticas, código o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede describir qué elementos aparecen en una captura de pantalla y responder preguntas sobre ellos, útil para generar aserciones en suites de QA. La model card advierte que se debe validar con capturas propias antes de usarlo en producción.
- Asistentes conversacionales de soporte con capturas de pantalla: un usuario pega una imagen de una interfaz y pregunta cómo resolver un problema; el modelo responde en formato conversacional, lo que encaja con el pipeline image-text-to-text.
- Extracción de información de interfaces: transcripción de etiquetas, mensajes de error o valores visibles en una pantalla para pipelines de documentación o monitorización.
- Accesibilidad: generación de descripciones de elementos de interfaz para lectores de pantalla o para personalizar la navegación.
- Análisis de cobertura de UI: comparar estado esperado y estado real de una pantalla en entornos de staging, combinando texto de requisitos e imagen.
- Evaluación comparativa de cuantizaciones: este repositorio sirve como referencia para medir la degradación de int8b64 frente al modelo original en tareas de comprensión visual, ejecutando el mismo conjunto de preguntas con ambos motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones del modelo original en la tarjeta de Tencent corresponden a los pesos originales ejecutados con el software del fabricante, no a esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11,44 GB (8,18 GB int8b64, 2,95 GB FP16 y menos de 0,01 GB FP32); el pico de memoria en ejecución sería superior a ese tamaño por buffers de KV cache, cuya magnitud no está disponible, pero debe situarse en torno a 12-16 GB como mínimo para caber en una GPU.
- GPU recomendadas: no disponible; por tamaño de los pesos, encaja en GPUs de consumo con 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti) y en GPUs de centro de datos (A100, H100, L40S) siempre que se disponga del motor Tensorwire.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 16 GB o más; en GPUs de 12 GB el margen sería muy ajustado.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp, Ollama, vLLM ni transformers, según la model card; para esos entornos se debe usar el repositorio original `tencent/UI-Mate-9B`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tencent/UI-Mate-9B (original) | 9B (sin verificar) | No disponible | Apache-2.0 | Hugging Face; compatible con vLLM/transformers según la model card |
| tensorwire/UI-Mate-9B-int8b64 | 9B (cuantizado a 8 bits) | No disponible | Apache-2.0 | Hugging Face; requiere motor Tensorwire |
| Otros modelos de la categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos de 8 bits son cercanos a los originales, pero no idénticos; las respuestas pueden diferir de las del modelo original.
- El formato int8b64 es propietario y requiere el motor Tensorwire; los `.safetensors` se pueden leer con cualquier lector safetensors, pero no se pueden cargar como modelo en transformers ni vLLM.
- El truncado de BF16 a FP16 de los tensores FP16 puede introducir pérdida de precisión en valores muy pequeños.
- No se incluyen `preprocessor_config.json` ni `processor_config.json` del fabricante; el motor Tensorwire aplica su propia configuración de imagen, lo que puede provocar discrepancias en el preprocesado.
- La cuantización no ha sido revisada por Tencent; es trabajo de tensorwire.
- Los límites, riesgos y avisos de uso de la model card del modelo original también se aplican a esta versión.
- Riesgo de alucinación, sesgos conocidos y limitaciones lingüísticas específicas: no disponibles en la información proporcionada.
- Licencia Apache-2.0: las condiciones completas están en el archivo `LICENSE` del repo, que copia la licencia del repositorio GitHub de UI-Mate de Tencent; incluye referencias a componentes de terceros y sus licencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/UI-Mate-9B-int8b64
- Modelo base: https://huggingface.co/tencent/UI-Mate-9B
- Licencia: https://github.com/Tencent/UI-Mate/blob/main/LICENSE
