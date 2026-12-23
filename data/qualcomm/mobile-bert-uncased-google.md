# qualcomm/Mobile-Bert-Uncased-Google

## Resumen

Mobile-Bert-Uncased-Google es una exportación optimizada del modelo MobileBERT de Google, publicada por Qualcomm dentro de su catálogo Qualcomm AI Hub Models. MobileBERT es un transformer ligero derivado de BERT, diseñado para aprendizaje autosupervisado de representaciones del lenguaje y utilizable como backbone en tareas de NLP o para masked language modeling. El modelo original se describe en el artículo arXiv:2004.02984 y su implementación de referencia está en el repositorio google-research de Google.

La versión de Qualcomm no es un modelo nuevo, sino un paquete de artefactos pre-exportados (ONNX, QNN_DLC y TFLite) compilados con Qualcomm AI Hub Workbench para ejecutarse en dispositivos con NPU de Qualcomm, como Snapdragon y Dragonwing. Con 25,3 millones de parámetros y un tamaño de checkpoint de 130 MB en float, está pensado para inferencia en el borde con latencias de pocos milisegundos.

Su relevancia radica en que facilita el despliegue de un backbone BERT compacto en hardware móvil y de borde con aceleración NPU, evitando al desarrollador el proceso de compilación y cuantización manual. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MobileBERT, bottleneck/inverted-bottleneck) |
| Parametros totales | 25,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica resolución de entrada 1x384) |
| Tipos de cuantizacion | float, w8a16, w8a16_mixed_fp16 (artefactos pre-exportados) |
| Idiomas soportados | no disponible (el nombre indica "uncased", orientado a inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

MobileBERT es un transformer de tipo BERT con una arquitectura de cuellos de botella (bottleneck) que reduce la anchura de las capas internas manteniendo la profundidad, de modo que el modelo resultante es mucho más pequeño que BERT-base (25,3 M frente a 110 M de parámetros) pero conserva la capacidad de representación. El modelo se entrena con objetivos de aprendizaje autosupervisado propios de BERT, como masked language modeling y predicción de la siguiente frase, y se destila a partir de BERT-base.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de inferencia específicas más allá de la propia arquitectura MobileBERT y de las optimizaciones de compilación de Qualcomm AI Hub Workbench (cuantización w8a16 y ejecución en NPU).

## Capacidades

- Generación de texto y masked language modeling (pipeline declarado como text-generation).
- Extracción de representaciones de texto como backbone para tareas NLP posteriores (clasificación, NER, similitud semántica).
- Ejecución acelerada en NPU de Qualcomm mediante artefactos ONNX, QNN_DLC y TFLite.
- Soporte de cuantización w8a16 y w8a16_mixed_fp16 para reducir el consumo de memoria.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo es "uncased" y la model card no declara idiomas.

## Casos de uso

- Clasificación de texto en el dispositivo: usar el backbone para tareas de categorización de mensajes, reseñas o tickets directamente en un móvil con NPU, con latencias de 4 a 13 ms según chipset.
- Detección de entidades nombradas en el borde: procesar texto localmente sin enviar datos a la nube, aprovechando los 25,3 M de parámetros para caber en memoria de dispositivo.
- Búsqueda semántica local: generar embeddings de frases para indexación y recuperación en aplicaciones móviles sin conexión.
- Filtrado de contenido en tiempo real: clasificar entradas de usuario en pipelines de moderación con inferencia en NPU y consumo de memoria inferior a 400 MB.
- Rellenado de texto en teclados predictivos: masked language modeling para sugerencias de palabras en aplicaciones de escritura móvil.
- Prototipado de pipelines NLP en borde: usar los artefactos ONNX/TFLite para validar modelos en dispositivos Snapdragon antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, GLUE, etc.) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia por chipset:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 3,675 | 0 - 222 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 4,396 | 0 - 228 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 4,71 | 0 - 185 | NPU |
| Snapdragon X2 Elite | ONNX | float | 4,709 | 1 - 1 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 5,883 | 1 - 223 | NPU |
| Snapdragon X Elite | ONNX | float | 11,197 | 80 - 80 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 13,301 | 0 - 370 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 4,264 | 0 - 358 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada: checkpoint de 130 MB en float; los artefactos w8a16 reducen el peso de los pesos, aunque la memoria pico medida en dispositivo oscila entre 1 MB y 370 MB según chipset.
- GPU recomendadas: no aplica GPU de escritorio; el modelo está orientado a NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, QCS8450, IQ-9075, IQ-X7181, Q-8750).
- Cabe en dispositivos móviles y de borde con NPU Qualcomm; no se documentan requisitos para GPU consumer convencionales.
- Opciones de despliegue: ONNX Runtime (1.30.0) con QAIRT 2.51, QNN_DLC con QAIRT 2.51, TFLite con QAIRT 2.51; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia estimada: entre 3,675 ms y 13,301 ms en float según chipset; 4,264 ms en w8a16 sobre Snapdragon 8 Elite Gen 5 For Galaxy Mobile. No se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mobile-Bert-Uncased-Google (Qualcomm) | 25,3 M | no disponible (entrada 1x384) | Apache 2.0 | HF + artefactos ONNX/QNN/TFLite |
| BERT-base uncased | 110 M | 512 tokens (referencia) | Apache 2.0 | HF |
| DistilBERT base uncased | 66 M | 512 tokens (referencia) | Apache 2.0 | HF |
| TinyBERT | ~14,5 M | 128 tokens (referencia) | Apache 2.0 | HF |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de calidad entre estos modelos.

## Limitaciones y advertencias

- El pipeline declarado es text-generation, pero MobileBERT es un modelo de masked language modeling y backbone, no un generador autoregresivo; puede no comportarse como un modelo de generación de texto convencional.
- El modelo es "uncased" y no declara idiomas soportados; se espera uso principal en inglés, con rendimiento limitado en castellano.
- No se documentan sesgos conocidos ni evaluaciones de alucinación; al ser un backbone, los riesgos dependen de la tarea y del fine-tuning posterior.
- La longitud de contexto no está especificada; la resolución de entrada 1x384 sugiere un límite de 384 tokens.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución.
- Los artefactos están optimizados para hardware Qualcomm; su uso en otras plataformas requiere reexportación.
- El repositorio tiene 3 descargas y 0 likes en el momento de la consulta, lo que indica baja adopción pública.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Mobile-Bert-Uncased-Google
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobile_bert_uncased_google
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobile_bert_uncased_google
- Implementación original de MobileBERT (Google Research): https://github.com/google-research/google-research/tree/master/mobilebert
- Artículo arXiv: https://arxiv.org/abs/2004.02984
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
