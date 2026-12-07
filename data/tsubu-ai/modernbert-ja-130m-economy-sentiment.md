# tsubu-ai/modernbert-ja-130m-economy-sentiment

## Resumen

modernbert-ja-130m-economy-sentiment es un clasificador de sentimiento economico y empresarial en japones, desarrollado por tsubu-ai. Se trata de un ajuste fino (fine-tuning) del modelo base sbintuitions/modernbert-ja-130m, un encoder de la familia ModernBERT con 132,4 millones de parametros, especializado en asignar a textos breves en japones una de cinco etiquetas de coyuntura: `bad`, `slightly_bad`, `unchanged`, `slightly_good` y `good`.

El modelo resuelve un problema concreto: la clasificacion automatica del tono de negocio en comentarios de primera persona sobre ventas, clientes, pedidos, precios, contratacion o perspectivas. Se entrena con comentarios de la Encuesta de Observadores de la Economia (景気ウォッチャー調査) del Gabinete del Gobierno de Japon, lo que lo orienta a la agregacion de indicadores de sentimiento economico a partir de texto, en lugar del analisis de sentimiento generico de opiniones o redes sociales.

Su relevancia practica radica en que no requiere un analizador morfologico externo como MeCab, ofrece versiones ONNX (fp32 e int8) para inferencia en CPU y navegador, y publica una evaluacion con particion temporal estricta (entrenamiento hasta 2024-08, test de 2025-10 a 2026-10), lo que aporta una medida realista de su capacidad de generalizacion fuera del periodo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), ajustado para clasificacion de texto |
| Parametros totales | 132.405.765 (132,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como spec oficial; el entrenamiento y la inferencia usan max_length 192 tokens |
| Tipos de cuantizacion | ONNX dynamic int8 (`onnx/model_quantized.onnx`); pesos PyTorch fp32; ONNX fp32 |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY 4.0 (pesos); modelo base MIT; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Etiquetas de salida | 5 clases: bad, slightly_bad, unchanged, slightly_good, good |
| Tamano del repositorio | 1,2 GB |
| Libreria | transformers (probado con transformers 5.23) |
| Pipeline | text-classification |
| Modelo base | sbintuitions/modernbert-ja-130m |
| Dataset de entrenamiento | retarfi/economy-watchers-survey |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT, una arquitectura de encoder transformer con atencion bidireccional, pensada para tareas de comprension y clasificacion. Sobre esa base se anade una cabeza de clasificacion de cinco clases. El ajuste fino se realizo sobre 60.000 comentarios muestreados (semilla 0) del split de entrenamiento del dataset retarfi/economy-watchers-survey, correspondientes al periodo 2015-01 a 2024-08, fusionando los juicios "current" y "future". Se eliminaron los textos que tambien aparecian en validacion o test para evitar fuga de datos.

Los hiperparametros de entrenamiento fueron 3 epocas, learning rate 5e-5, batch de 32, longitud maxima de 192 tokens y semilla 0. Los scripts empleados (`prep.py`, `train_classifier.py`, `compare.py`) estan referenciados en la model card. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo coherente con una tarea supervisada de clasificacion. La innovacion destacable es la exportacion a ONNX con cuantizacion dinamica int8, que reduce el tamano de 530 MB a 133 MB y el tiempo de inferencia en CPU de 19,1 ms a 9,7 ms por texto en un Apple M1 Max, manteniendo la precision.

## Capacidades

- Clasificacion de sentimiento economico en japones en cinco niveles, orientada a comentarios sobre coyuntura empresarial.
- Procesamiento de textos cortos de primera persona (mediana de 53 caracteres) sin necesidad de analizador morfologico.
- Calculo de una puntuacion continua mediante el valor esperado de las cinco probabilidades (0 = bad ... 4 = good), analogo al indice de difusion de la encuesta original.
- Inferencia en CPU y navegador mediante ONNX (fp32 e int8) y compatibilidad con Transformers.js (no probada por el autor).
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador puro.
- Capacidad multilingue limitada al japones; no se documenta soporte para otros idiomas.

## Casos de uso

- Agregacion de indices de coyuntura: procesar lotes de comentarios de encuestas o informes internos y convertir cada texto en una etiqueta de cinco niveles para construir un indice de difusion propio, replicando la metodologia de la Encuesta de Observadores de la Economia.
- Analisis de informes de ventas y diarios de tienda: clasificar comentarios de responsables de tienda o comerciales sobre afluencia, ticket medio o pedidos para detectar deterioro o mejora de la actividad por region o sector.
- Monitorizacion de noticias y comunicados economicos: etiquetar titulares o notas breves sobre precios, empleo o demanda y generar alertas cuando la proporcion de etiquetas negativas supera un umbral.
- Procesamiento de encuestas abiertas: sustituir o complementar la codificacion manual de respuestas de texto libre en cuestionarios de satisfaccion o clima empresarial, con la ventaja de no requerir MeCab ni infraestructura de NLP compleja.
- Analisis de resenas y feedback B2B: aplicar el modelo a comentarios de clientes corporativos sobre suministro, plazos o costes para priorizar cuentas con senales de deterioro, siempre que el texto se ajuste al dominio de comentarios breves de negocio.
- Despliegue ligero en el borde o en navegador: usar la version ONNX int8 (133 MB, 9,7 ms por texto en CPU M1 Max) para clasificar en tiempo real en un panel web o en un dispositivo sin GPU.
- Enriquecimiento de series temporales economicas: generar una variable de sentimiento a partir de texto para alimentar modelos de previsions o estudios academicos sobre la relacion entre lenguaje y ciclo economico.

## Benchmarks y rendimiento

Evaluacion con particion temporal del dataset: entrenamiento de 2015-01 a 2024-08, test de 2025-10 a 2026-10 (todos los meses de test posteriores a los de entrenamiento). Se usan 5.000 comentarios de test muestreados con semilla 0, las mismas filas para todos los modelos. La metrica de 3 clases agrupa bad+slightly_bad / unchanged / slightly_good+good.

| Modelo | Parametros | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 |
|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-economy-sentiment (este) | 132,4 M | 0,679 / 0,504 | 0,745 / 0,753 |
| tsubu-ai/modernbert-ja-70m-economy-sentiment | 70,2 M | 0,677 / 0,513 | 0,743 / 0,751 |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6 M | no disponible | 0,578 / 0,591 |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2 M | no disponible | 0,547 / 0,541 |
| Siempre `unchanged` (baseline) | no aplica | 0,468 / no disponible | 0,468 / no disponible |

Rendimiento por variante de inferencia (mismos 5.000 comentarios de test; latencia en CPU Apple M1 Max, batch 1, 100 comentarios, mediana de 3 rondas):

| Variante | Fichero | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 | ms/texto en CPU |
|---|---|---|---|---|
| PyTorch fp32 | model.safetensors (530 MB) | 0,679 / 0,504 | 0,745 / 0,753 | 56,6 |
| ONNX fp32 | onnx/model.onnx (530 MB) | 0,679 / 0,504 | 0,745 / 0,753 | 19,1 |
| ONNX int8 | onnx/model_quantized.onnx (133 MB) | 0,682 / 0,499 | 0,747 / 0,754 | 9,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es muy pequeno. En fp32 ocupa aproximadamente 530 MB de pesos; en ONNX int8, unos 133 MB. Con overhead de runtime, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. La inferencia en CPU es plenamente viable.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU y en navegador.
- Opciones de despliegue: transformers con pipeline de text-classification, onnxruntime (CPU), text-embeddings-inference, endpoints de Hugging Face y Transformers.js (no probado por el autor).
- Latencia y throughput: 56,6 ms/texto en PyTorch fp32, 19,1 ms/texto en ONNX fp32 y 9,7 ms/texto en ONNX int8, medidos en CPU Apple M1 Max con batch 1. No se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento 3 clases (acc/F1) |
|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-economy-sentiment | 132,4 M | 192 tokens en entrenamiento | CC BY 4.0 | Sentimiento economico japones, 5 niveles | 0,745 / 0,753 |
| tsubu-ai/modernbert-ja-70m-economy-sentiment | 70,2 M | 192 tokens en entrenamiento | no disponible en la informacion | Sentimiento economico japones, 5 niveles | 0,743 / 0,751 |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6 M | no disponible | no disponible en la informacion | Sentimiento general japones, 3 niveles | 0,578 / 0,591 |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2 M | no disponible | no disponible en la informacion | Sentimiento general japones, 3 niveles | 0,547 / 0,541 |

La comparativa muestra que los modelos de sentimiento general japones, entrenados con resenas o tuits, rinden muy por debajo en texto economico (uso fuera de dominio), mientras que la variante de 70M de tsubu-ai alcanza practicamente el mismo rendimiento que la de 130M con la mitad de parametros.

## Limitaciones y advertencias

- Dominio restringido: entrenado con comentarios breves de primera persona de responsables de tienda, personal de empresa y agentes de empleo (mediana de 53 caracteres). Titulares de noticias, informes de analistas y redes sociales son dominios distintos y deben validarse con datos propios.
- Evalua condiciones de negocio, no emocion general: "El tifon cerro la tienda tres dias" se clasifica como `bad`, mientras que "Me encanto esta pelicula" queda fuera de alcance.
- Las clases extremas `good` (aproximadamente 2%) y `bad` (aproximadamente 6-9%) son raras en la encuesta, por lo que se predicen con menos fiabilidad que las tres centrales; el macro-F1 de 5 clases (0,504) refleja esta dificultad.
- Deriva linguistica y de precios: el periodo de la encuesta cubre la COVID-19 y la inflacion reciente; la redaccion sobre shocks futuros puede leerse peor.
- Solo japones; no se documenta soporte para otros idiomas.
- No es asesoramiento financiero ni previsions de mercado.
- Licencia CC BY 4.0 en los pesos: permite uso comercial con atribucion. El modelo base es MIT y los datos de entrenamiento son CC BY 4.0, con la salvedad de que el Gabinete del Gobierno de Japon no respalda el modelo.
- La version Transformers.js no fue probada por el autor; la compatibilidad es una expectativa, no una garantia.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-130m-economy-sentiment
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/retarfi/economy-watchers-survey
- Paper de referencia del dataset (Suzuki & Sakaji 2024): https://arxiv.org/abs/2407.14727
- Variante de 70M del mismo autor: https://huggingface.co/tsubu-ai/modernbert-ja-70m-economy-sentiment
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
