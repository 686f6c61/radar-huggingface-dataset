# qualcomm/Mobile-Bert-Uncased-Google

## Resumen

Mobile-Bert-Uncased-Google es una adaptación del modelo MobileBERT original de Google, empaquetada por Qualcomm para su despliegue optimizado en dispositivos con chipset Snapdragon y otras plataformas de cómputo de la compañía. MobileBERT es un transformer de tipo BERT comprimido mediante destilación, diseñado para obtener representaciones lingüísticas eficientes con un coste computacional muy reducido. El modelo original se describe en el paper arXiv:2004.02984 y su implementación de referencia está en el repositorio google-research de Google.

Este repositorio no contiene un modelo entrenado desde cero, sino los artefactos pre-exportados (ONNX, QNN_DLC y TFLITE) que Qualcomm AI Hub Models genera a partir del checkpoint original, junto con métricas de rendimiento medidas en NPU de distintos chipsets. El modelo tiene 25,3 millones de parámetros y ocupa unos 130 MB en precisión float, lo que lo sitúa en la categoría de modelos ultraligeros para NLP en el borde.

Su relevancia actual radica en que permite ejecutar tareas de representación lingüística y enmascaramiento de tokens en tiempo real (del orden de 4 a 13 ms por inferencia según el chipset) directamente en la NPU de dispositivos móviles, sin necesidad de conexión a la nube. Es un componente útil como backbone para clasificación, extracción de características o filtrado previo en pipelines de NLP embebidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MobileBERT, destilado y comprimido) |
| Parámetros totales | 25,3 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (resolución de entrada 1x384) |
| Tipos de cuantización | float, w8a16, w8a16_mixed_fp16 |
| Idiomas soportados | no disponible (variante uncased, presumiblemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (repo de 0,5 GB) |

## Arquitectura y entrenamiento

MobileBERT es una variante de BERT diseñada para reducir el coste de inferencia manteniendo la profundidad de la red. Emplea un transformer de 24 capas con un diseño de cuello de botella (bottleneck) que reduce la dimensión de las representaciones internas, combinado con destilación de conocimiento desde un BERT-base. El resultado es un modelo con 25,3 M de parámetros (frente a los 110 M de BERT-base) que conserva una arquitectura profunda pero mucho más estrecha.

El modelo original fue entrenado con objetivos de modelado de lenguaje enmascarado (MLM) y predicción de siguiente frase, sobre corpus en inglés sin distinción de mayúsculas (uncased). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no forman parte del paradigma de entrenamiento de BERT. La innovación técnica destacable es la exportación optimizada por Qualcomm AI Hub Workbench, que compila el grafo para ejecutarse en la NPU de los chipsets Snapdragon y Dragonwing con precisión float y cuantización w8a16.

## Capacidades

- Generación de representaciones lingüísticas (embeddings contextuales) para tareas downstream.
- Modelado de lenguaje enmascarado (masked language modeling).
- Uso como backbone para clasificación de texto, análisis de sentimiento, NER y otras tareas de NLP.
- Inferencia en dispositivo (on-device) en la NPU de chipsets Qualcomm.
- Ejecución con múltiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- Soporte de cuantización w8a16 y w8a16_mixed_fp16 para reducir huella de memoria.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible (variante uncased, presumiblemente solo inglés).

## Casos de uso

- Clasificación de texto en el dispositivo: usar los embeddings del modelo como entrada a una cabeza de clasificación ligera para filtrar correo no deseado o categorizar mensajes sin enviar datos a la nube, aprovechando su huella de 130 MB en float.
- Extracción de características para búsqueda semántica local: generar embeddings de fragmentos de texto en tiempo real en móviles, con latencias de 4 a 13 ms por inferencia según el chipset.
- Detección de intención en asistentes de voz embebidos: integrar el modelo como backbone para clasificar la intención del usuario antes de invocar comandos locales, con consumo mínimo de NPU.
- Anonimización y filtrado previo en pipelines de datos: usar el modelado de lenguaje enmascarado para detectar entidades o patrones sensibles en texto antes de su procesamiento posterior.
- Procesamiento de formularios y texto corto en aplicaciones Android: clasificar campos o validar contenido en el propio terminal gracias a los artefactos ONNX y TFLITE pre-exportados.
- Prototipado de NLP en el borde con Qualcomm AI Hub: exportar el modelo con formas de entrada personalizadas mediante la librería ai-hub-models para adaptarlo a un caso concreto de clasificación o extracción.
- Evaluación comparativa de backends de inferencia: usar los distintos artefactos (ONNX, QNN_DLC, TFLITE) para medir latencia y memoria en distintos chipsets antes de elegir el runtime de producción.

## Benchmarks y rendimiento

La model card proporciona métricas de latencia y memoria de inferencia medidas en NPU, no resultados de benchmarks de calidad NLP (MMLU, GLUE, etc.).

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 3,675 | 0 - 222 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 4,396 | 0 - 228 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 4,710 | 0 - 185 | NPU |
| Snapdragon X2 Elite | ONNX | float | 4,709 | 1 - 1 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 5,883 | 1 - 223 | NPU |
| Qualcomm Dragonwing Q-8750 | ONNX | float | 5,883 | 1 - 223 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 7,839 | 0 - 396 | NPU |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | float | 10,712 | 0 - 82 | NPU |
| Snapdragon X Elite | ONNX | float | 11,197 | 80 - 80 | NPU |
| Qualcomm Dragonwing IQ-X7181 | ONNX | float | 11,197 | 80 - 80 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 12,853 | 0 - 5 | NPU |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 13,180 | 0 - 4 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 13,301 | 0 - 370 | NPU |
| Qualcomm QCS8450 | ONNX | float | 13,301 | 0 - 370 | NPU |

No se han publicado resultados de benchmarks de calidad NLP (GLUE, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 130 MB en float; con cuantización w8a16 se reduce aproximadamente a la mitad.
- GPU recomendadas: no aplica en el contexto de destino; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Snapdragon X Elite y X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550).
- Cabe en cualquier dispositivo móvil moderno; la memoria pico medida oscila entre 1 MB y 396 MB según chipset y precisión.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLite; exportación personalizada con la librería ai-hub-models de Qualcomm.
- Latencia: entre 3,675 ms y 13,301 ms por inferencia en NPU según el chipset, con entrada 1x384.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mobile-Bert-Uncased-Google (este) | 25,3 M | 384 | Apache 2.0 | Hugging Face, Qualcomm AI Hub | Optimizado para NPU Qualcomm |
| BERT-base uncased | 110 M | 512 | Apache 2.0 | Hugging Face | Mayor calidad, mayor coste |
| DistilBERT base uncased | 66 M | 512 | Apache 2.0 | Hugging Face | Destilado de BERT, sin optimización para NPU |
| TinyBERT | ~14,5 M | 128-512 | Apache 2.0 | Hugging Face | Más pequeño, menor calidad en tareas complejas |

No se dispone de datos de benchmarks comparativos de calidad en la información proporcionada.

## Limitaciones y advertencias

- El pipeline declarado es text-generation, pero MobileBERT es un modelo de representaciones y modelado enmascarado, no un generador autoregresivo de texto libre; su uso como generador puede dar resultados pobres.
- Ventana de contexto limitada a 384 tokens, insuficiente para documentos largos.
- Variante uncased y presumiblemente solo en inglés; no se declaran idiomas soportados.
- Riesgo de alucinación y sesgos heredados del corpus de entrenamiento original de BERT, no documentados en esta ficha.
- Los artefactos están optimizados para hardware Qualcomm; en otras plataformas habrá que usar el checkpoint original o exportar de nuevo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Google y de los artefactos de Qualcomm AI Hub.
- No dispone de tool calling, agentes ni capacidades multimodales; no es adecuado para tareas de razonamiento complejo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Mobile-Bert-Uncased-Google
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobile_bert_uncased_google
- Repositorio ai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobile_bert_uncased_google
- Implementación original de MobileBERT (Google Research): https://github.com/google-research/google-research/tree/master/mobilebert
- Paper MobileBERT: https://arxiv.org/abs/2004.02984
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
