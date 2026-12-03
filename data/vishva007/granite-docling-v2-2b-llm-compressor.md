# Vishva007/granite-docling-v2-2b-LLM-Compressor

## Resumen

Granite Docling V2 2B LLM-Compressor es una versión cuantizada a 4 bits del modelo multimodal `ibm-granite/granite-docling-v2-2b` de IBM, publicada por el usuario Vishva007. Se trata de un modelo de imagen-a-texto especializado en el análisis y conversión de documentos: reconocimiento óptico de caracteres (OCR), detección de maquetación, reconocimiento de tablas y de fórmulas matemáticas. El modelo base cuenta con 2.201.851.376 parámetros y una arquitectura de tipo vision-language model (VLM) con un codificador visual de 27 capas y 24 bloques de decodificador de lenguaje.

La relevancia de esta variante reside en su receta de cuantización selectiva: solo se cuantizan a 4 bits los 24 bloques del decodificador de lenguaje (96 capas lineales), mientras que el torreón visual, el conector, los embeddings, el `lm_head` y las tres capas MTP (Multi-Token Prediction) de decodificación especulativa se conservan en BF16. Esto permite reducir la huella de memoria hasta aproximadamente 2,67 GiB en vLLM sin degradar la precisión en OCR, bounding boxes o estructura de tablas, lo que la hace apta para despliegues en GPUs de consumo.

El modelo se distribuye con licencia Apache 2.0, soporta 12 idiomas (inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués) y emplea el formato de salida DocLang, un lenguaje estructurado con etiquetas especiales para bounding boxes de 512×512, lo que permite reconstruir documentos completos desde una imagen de página.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) con codificador visual de 27 capas, conector y decodificador de lenguaje de 24 bloques; incluye 3 capas MTP de decodificación especulativa |
| Parámetros totales | 2.201.851.376 (2,68B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens (configurado en vLLM con `--max-model-len 16384`) |
| Tipos de cuantización | W4A16 (INT4 pesos / BF16 activaciones), `group_size=32`, simétrico, vía Intel AutoRound (SignRound); exportación en `compressed-tensors` (`wint-a16`); variante alternativa en `auto-round`/`auto-gptq` |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`); repo de 2,7 GB |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por un codificador visual de 27 capas, un conector `GraniteDoclingConnector` y un decodificador de lenguaje de 24 bloques transformer. La variante cuantizada aplica Intel AutoRound (algoritmo SignRound) sobre las 96 capas lineales del decodificador de lenguaje, con `group_size=32`, cuantización simétrica, 1.200 iteraciones, 512 muestras y longitud de secuencia de 4.096. El proceso se ejecutó en una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2 y PyTorch 2.14.

La innovación principal es la preservación selectiva de precisión: el torreón visual, el conector, los embeddings acoplados (`133.800` tokens de vocabulario), el `lm_head` y las tres capas MTP (208M parámetros) se mantienen en BF16. Esto permite que la decodificación especulativa MTP funcione sin pérdida con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'` en vLLM. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Conversión de imagen de documento a texto estructurado en formato DocLang (XML con etiquetas estructurales y bounding boxes de 512×512).
- OCR multilingüe en 12 idiomas.
- Análisis de maquetación (layout analysis) con detección de regiones y coordenadas.
- Reconocimiento de estructura de tablas.
- Reconocimiento de fórmulas matemáticas.
- Decodificación especulativa MTP (Multi-Token Prediction) con 3 tokens especulativos para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Digitalización masiva de archivos documentales: el modelo convierte imágenes de páginas escaneadas en DocLang estructurado, que se deserializa con `DocLangDocDeserializer` y se exporta a Markdown, facilitando la indexación de corpus históricos o administrativos.
- Extracción de tablas de informes financieros: gracias al reconocimiento de estructura de tablas y bounding boxes, se pueden reconstruir tablas de balances y estados de resultados para su carga en bases de datos.
- Procesamiento de documentación técnica con fórmulas: el reconocimiento de fórmulas permite convertir papers y manuales científicos en texto estructurado listo para RAG.
- Pipeline de OCR multilingüe en atención al cliente: con soporte para 12 idiomas, se pueden procesar facturas, contratos y formularios en distintos idiomas europeos y asiáticos.
- Despliegue en GPUs de consumo para prototipado: con aproximadamente 2,67 GiB de huella en vLLM, cabe en GPUs consumer y permite iterar localmente antes de escalar a producción.
- Servicio de conversión de documentos como API: el servidor vLLM con cliente compatible con OpenAI permite exponer un endpoint de conversión de imagen a Markdown integrable en aplicaciones web.
- Análisis de maquetación para accesibilidad: la detección de regiones y coordenadas permite generar descripciones alternativas y estructuras navegables de documentos para lectores de pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un explorador de benchmarks (`https://docling.ai/benchmarks`) pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,67 GiB para el modelo + pesos MTP, y aproximadamente 3,04 GiB en total incluyendo CUDA graphs (según la model card, en vLLM).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización); cualquier GPU con al menos 4-6 GiB de VRAM libre para el despliegue en vLLM.
- Cabe en GPU de consumo: sí, dado el reducido footprint de aproximadamente 3 GiB.
- Opciones de despliegue: vLLM (recomendado, con kernels `compressed-tensors` o `INC`/`GPTQ`/`Marlin` según la variante) y Transformers (`AutoModelForImageTextToText` con `dtype=torch.bfloat16`). No se menciona soporte de llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa MTP con 3 tokens puede acelerar la generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B LLM-Compressor (este) | 2,68B | 16.384 tokens | W4A16 (`compressed-tensors`) | Apache 2.0 | Hugging Face |
| Granite Docling V2 2B AutoRound (misma familia) | 2,68B | 16.384 tokens | W4A16 (`auto-round`/`auto-gptq`) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b (base) | 2,68B | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (VLM para parsing de documentos) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede introducir degradación en tareas de OCR o estructura de tablas en documentos con tipografías o maquetaciones atípicas, aunque la receta preserva el torreón visual en BF16 para mitigarlo.
- Es imprescindible pasar `extra_body={"skip_special_tokens": False}` en el cliente: las etiquetas estructurales DocLang y los tokens de bounding box son tokens especiales y su eliminación deja texto plano sin estructura.
- El modelo está especializado en conversión de documentos; no se ha validado para razonamiento general, código o matemáticas fuera del contexto de fórmulas en documentos.
- Riesgo de alucinación en la transcripción de texto manuscrito o de baja calidad, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento originales.
- El modelo fue creado y actualizado el 30 de noviembre de 2026; con 42 descargas y 0 likes, tiene una validación comunitaria muy limitada.
- No se dispone de información sobre sesgos conocidos ni sobre evaluación de robustez en dominios específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/granite-docling-v2-2b-LLM-Compressor
- Variante AutoRound: https://huggingface.co/Vishva007/granite-docling-v2-2b-AutoRound
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Intel AutoRound: https://github.com/intel/auto-round
