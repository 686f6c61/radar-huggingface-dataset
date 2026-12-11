# Smiling17/qwen35-2b-ocr-wise-v5-a08

## Resumen

Smiling17/qwen35-2b-ocr-wise-v5-a08 es un ajuste fino (fine-tuning) de un modelo multimodal de la familia Qwen 3.5, derivado a su vez del checkpoint Smiling17/qwen35-2b-ocr-v4-merged. Lo desarrolla el usuario Smiling17 y esta publicado en Hugging Face con licencia Apache 2.0. El pipeline declarado es image-text-to-text, lo que indica que acepta imagenes y texto como entrada y genera texto, orientado presumiblemente a tareas de reconocimiento optico de caracteres (OCR) y comprension de documentos, a juzgar por el sufijo "ocr" del nombre.

El modelo cuenta con aproximadamente 2.274 millones de parametros (2,27 B) segun los pesos en safetensors, lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware modesto. El repositorio ocupa 4,6 GB, coherente con un modelo de ese tamano en precision de 16 bits. Se ha entrenado con Unsloth y la libreria TRL de Hugging Face, segun indica la model card, lo que sugiere un proceso de ajuste supervisado (SFT) o preferencias sobre el checkpoint base.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con una model card minima que no documenta datos de entrenamiento, benchmarks ni detalles de arquitectura. Resulta util como referencia para quien quiera evaluar variantes OCR de Qwen 3.5 de 2 B, pero no debe considerarse un modelo con validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5; detalles no disponibles |
| Parametros totales | 2.274.069.824 (2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precision completa (probablemente bf16/fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Por el tag `qwen3_5` y el pipeline `image-text-to-text`, se trata de un modelo de la familia Qwen 3.5 con capacidad multimodal, probablemente con un codificador visual acoplado a un decoder de lenguaje. El tamano de 2,27 B parametros y el tag `transformers` apuntan a un transformer denso, sin indicios de arquitectura MoE ni hibrida. No se especifica el numero de capas, dimension oculta, cabezas de atencion ni el tipo de atencion empleado.

En cuanto al entrenamiento, la unica informacion disponible es que se ha realizado con Unsloth y TRL, lo que implica un ajuste fino sobre el checkpoint base Smiling17/qwen35-2b-ocr-v4-merged. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra etapa de alineamiento, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica si se congelaron los pesos del codificador visual durante el ajuste.

## Capacidades

- Generacion de texto e inferencia multimodal: acepta entradas de imagen y texto y produce texto, segun el pipeline declarado.
- Reconocimiento optico de caracteres (OCR): el nombre del modelo y su linaje ("ocr-v4-merged") sugieren especializacion en extraccion de texto de imagenes, aunque la model card no lo confirma explicitamente.
- Comprension de documentos: por extension del punto anterior, es plausible su uso en tareas de lectura de documentos, aunque no esta documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Capacidades especiales (modo thinking, vision, audio): vision probablemente si (pipeline image-text-to-text); modo thinking y audio no disponibles.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede recibir la imagen de un documento y devolver el texto transcrito, aprovechando su especializacion OCR. Adecuado por su tamano reducido, que permite procesar lotes grandes en una sola GPU.
- Extraccion de datos de facturas y recibos: dado un escaneo, generar una representacion textual estructurada de los campos relevantes. La naturaleza image-text-to-text lo hace apto para este flujo, aunque la calidad depende de datos no documentados.
- Procesamiento de formularios en papel: convertir formularios manuscritos o impresos en texto editable, integrable en un pipeline de digitalizacion con transformers.
- Indexacion de archivos historicos: alimentar un sistema de busqueda o RAG con el texto extraido de imagenes de archivo, usando el modelo como etapa de OCR previa al embedding.
- Asistencia a la accesibilidad: transcribir texto presente en imagenes para lectores de pantalla o sistemas de sintesis de voz, en entornos de habla inglesa.
- Prototipado rapido en investigacion: al ser un modelo de 2,27 B con licencia Apache 2.0, sirve como base para experimentos de ajuste fino adicional en tareas de vision-lenguaje sin restricciones de uso comercial.
- Clasificacion de documentos por contenido visual: usar la salida textual del modelo como entrada a un clasificador posterior (por ejemplo, para separar tipos de documentos en un archivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los pesos de 2,27 B ocupan aproximadamente 4,5 GB, mas el codificador visual y las activaciones; se estiman entre 6 y 8 GB de VRAM para inferencia con contexto moderado. En cuantizacion de 8 bits, en torno a 3-4 GB; en 4 bits, alrededor de 2 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: una RTX 3090 o RTX 4090 (24 GB) es mas que suficiente para bf16; una RTX 4060 Ti de 16 GB o incluso una RTX 3060 de 12 GB deberian bastar para inferencia en bf16 con contexto limitado.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas en cuantizacion, y en 12-16 GB en precision completa.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), vLLM (compatible con arquitecturas transformer estandar, aunque no confirmado para esta variante multimodal), llama.cpp/Ollama solo si se generan pesos GGUF, que no estan en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-wise-v5-a08 | 2,27 B | no disponible | imagen-texto | Apache 2.0 | Hugging Face, 0 descargas |
| Smiling17/qwen35-2b-ocr-v4-merged (modelo base) | no disponible (probablemente ~2 B) | no disponible | imagen-texto | no disponible | Hugging Face |
| Qwen2-VL-2B (referencia de la familia Qwen) | ~2 B | 32 768 tokens (segun documentacion publica de Qwen2-VL) | imagen-texto | Apache 2.0 | Hugging Face, ampliamente usado |

La comparacion con Qwen2-VL-2B se incluye como referencia de categoria (modelo multimodal de ~2 B), pero no se dispone de datos de rendimiento de este ajuste fino que permitan una comparacion cuantitativa. No se conocen otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: no documenta dataset, proceso de entrenamiento, evaluacion ni limitaciones, lo que impide validar su calidad real.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con baja calidad o ruido.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar su uso en documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un ajuste fino sobre un modelo base de procedencia no documentada en detalle, conviene verificar la licencia del checkpoint original de Qwen 3.5 antes de un despliegue en produccion.
- Sin garantias de soporte: el autor no ofrece documentacion adicional ni issues resueltos; el mantenimiento futuro es incierto.
- Posible sobreajuste al dominio OCR: al estar especializado, puede degradarse en tareas generales de vision-lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-wise-v5-a08
- Modelo base: https://huggingface.co/Smiling17/qwen35-2b-ocr-v4-merged
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
