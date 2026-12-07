# tsubu-ai/modernbert-ja-70m-economy-sentiment

## Resumen

modernbert-ja-70m-economy-sentiment es un clasificador de sentimiento economico y empresarial en japones, desarrollado por tsubu-ai. Se trata de un fine-tuning del modelo base sbintuitions/modernbert-ja-70m, un transformer encoder de arquitectura ModernBERT con 70,2 millones de parametros, especializado en asignar textos cortos en japones a una de cinco categorias de percepcion de la coyuntura economica: bad, slightly_bad, unchanged, slightly_good y good.

El modelo resuelve un problema concreto: la clasificacion automatica de comentarios sobre situacion de negocio (ventas, clientes, pedidos, precios, contratacion, perspectivas) sin necesidad de instalar analizadores morfologicos como MeCab. Esta entrenado sobre los comentarios de la Encuesta de Economistas de Coyuntura (景気ウォッチャー調査) del Gabinete del Gobierno de Japon, lo que lo hace directamente aplicable a la construccion de indices de sentimiento economico a partir de texto.

Su relevancia actual radica en que ofrece una alternativa ligera (0,6 GB de repositorio, 71 MB en ONNX int8) y precisa para el analisis de coyuntura en japones, un nicho donde los modelos de sentimiento genericos entrenados en resenas o tuits rinden notablemente peor, como demuestran los resultados de evaluacion publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 70.152.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_length 192) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime); fp32 en safetensors y ONNX |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8 cuantizado) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una arquitectura de transformer encoder que incorpora mejoras de eficiencia respecto a BERT clasico (attention con rotatory positional embeddings y capas optimizadas), en su variante japonesa de 70 millones de parametros publicada por sbintuitions bajo licencia MIT. Sobre esta base se anade una cabeza de clasificacion de cinco clases para la tarea de sentimiento economico.

El entrenamiento se realizo sobre 60.000 comentarios muestreados (semilla 0) del split de entrenamiento del dataset retarfi/economy-watchers-survey, correspondientes al periodo 2015-01 a 2024-08, fusionando los juicios "current" y "future". Se eliminaron los textos que aparecian tambien en validacion o test. La configuracion fue de 3 epocas, learning rate 5e-5, batch de 32, longitud maxima de 192 tokens y semilla 0. No se menciona el uso de RLHF ni DPO, al tratarse de una tarea de clasificacion supervisada. El tokenizador usa PreTrainedTokenizerFast, lo que evita dependencias de analisis morfologico externo.

## Capacidades

- Clasificacion de texto en japones en cinco niveles de sentimiento economico (bad, slightly_bad, unchanged, slightly_good, good).
- Procesamiento de comentarios cortos (mediana de 53 caracteres) sobre ventas, clientes, pedidos, precios, contratacion y perspectivas.
- Calculo de una puntuacion continua mediante el valor esperado de las cinco probabilidades (0 = bad ... 4 = good), analogo al indice de difusion de la encuesta.
- Funcionamiento sin analizador morfologico (no requiere MeCab ni similares).
- Inferencia en CPU y navegador mediante ONNX, incluida cuantizacion int8 dinamica.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un clasificador puro, no un modelo generativo.

## Casos de uso

- Construccion de indices de coyuntura a partir de texto: agregar las probabilidades de miles de comentarios empresariales para generar un indice de sentimiento mensual comparable al diffusion index oficial, usando el valor esperado de las cinco clases.
- Analisis de encuestas internas de satisfaccion o clima de negocio: procesar respuestas abiertas de empleados o franquiciados y clasificarlas automaticamente en los cinco niveles para detectar deterioro o mejora de la percepcion.
- Monitorizacion de resenas y comentarios de clientes en japones: clasificar opiniones sobre atencion, precios o disponibilidad de producto y priorizar las negativas para su gestion.
- Analisis de informes y notas de sucursal: procesar los comentarios periodicos que las empresas envian a sus centrales para construir paneles de situacion por region o sector.
- Filtrado y enriquecimiento de datasets financieros: etiquetar automaticamente grandes volumenes de texto japones con sentimiento economico para alimentar modelos posteriores o estudios academicos.
- Despliegue en entornos con recursos limitados: gracias a su tamano (71 MB en int8 ONNX) y a su latencia de 7,3 ms por texto en CPU, puede ejecutarse en servidores sin GPU o incluso en el navegador con Transformers.js.
- Investigacion en economia aplicada: generar variables de sentimiento a partir de texto para modelos de nowcasting o estudios de series temporales, con la ventaja de que el modelo esta entrenado en el mismo dominio que la encuesta oficial.

## Benchmarks y rendimiento

Evaluacion sobre 5.000 comentarios de test del periodo 2025-10 a 2026-10 (split temporal del dataset, todos los meses de test posteriores a los de entrenamiento), semilla 0:

| Modelo | Parametros | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 |
|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-economy-sentiment (este) | 70,2M | 0,677 / 0,513 | 0,743 / 0,751 |
| tsubu-ai/modernbert-ja-130m-economy-sentiment | 132,4M | 0,679 / 0,504 | 0,745 / 0,753 |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6M | no disponible | 0,578 / 0,591 |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2M | no disponible | 0,547 / 0,541 |
| Siempre "unchanged" (baseline) | no aplica | 0,468 / no disponible | 0,468 / no disponible |

Rendimiento por variante de inferencia (Apple M1 Max, CPU, batch 1, 100 comentarios de test, mediana de 3 rondas):

| Variante | Fichero | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 | ms/texto en CPU |
|---|---|---|---|---|
| PyTorch fp32 (model.safetensors) | 281 MB | 0,677 / 0,513 | 0,743 / 0,751 | 30,5 |
| ONNX fp32 (onnx/model.onnx) | 281 MB | 0,677 / 0,513 | 0,743 / 0,751 | 11,6 |
| ONNX int8 (onnx/model_quantized.onnx) | 71 MB | 0,681 / 0,503 | 0,743 / 0,750 | 7,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (281 MB de pesos) y aproximadamente 100-200 MB en int8; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia de 7,3 ms por texto en ONNX int8. Cualquier GPU consumer (GTX 1060 o superior) acelera la inferencia, aunque el cuello de botella no es el modelo.
- Cabe en GPU consumer: si, en todas las tarjetas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime (CPU), Transformers.js (navegador, no probado por el autor), text-embeddings-inference segun los tags del repositorio, y endpoints compatibles.
- Latencia y throughput: 30,5 ms/texto en PyTorch fp32, 11,6 ms en ONNX fp32 y 7,3 ms en ONNX int8, medidos en Apple M1 Max con batch 1. El throughput escala con el batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 3 clases macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-economy-sentiment | 70,2M | no disponible (max 192 en entrenamiento) | 0,751 | CC BY 4.0 | Hugging Face |
| tsubu-ai/modernbert-ja-130m-economy-sentiment | 132,4M | no disponible | 0,753 | no disponible | Hugging Face |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6M | no disponible | 0,591 | no disponible | Hugging Face |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2M | no disponible | 0,541 | no disponible | Hugging Face |

La comparativa muestra que el modelo de 70M iguala practicamente al de 130M del mismo autor (0,751 frente a 0,753 de macro-F1 en 3 clases) y supera ampliamente a los modelos genericos de sentimiento en japones aplicados fuera de dominio, con un coste computacional menor.

## Limitaciones y advertencias

- Dominio restringido: entrenado con comentarios cortos en primera persona de gerentes de tienda, personal de empresa y agentes de empleo (mediana de 53 caracteres). Titulares de noticias, informes de analistas y redes sociales son dominios distintos y deben validarse antes de usarse.
- Juzga condiciones de negocio, no emocion general: "El tifon cerro nuestra tienda tres dias" se clasifica como bad; "Me encanto esta pelicula" queda fuera de alcance.
- Las clases extremas good (aproximadamente 2%) y bad (6-9%) son raras en la encuesta, por lo que se predicen con menor fiabilidad que las tres centrales.
- Deriva temporal y de precios: el periodo de la encuesta cubre la COVID-19 y la inflacion reciente; la redaccion sobre shocks futuros puede leerse peor.
- No es asesoramiento financiero ni una prevision de mercado.
- Licencia CC BY 4.0 para los pesos: permite uso comercial con atribucion. Los datos de entrenamiento provienen de la Encuesta de Economistas de Coyuntura del Gabinete de Japon (CC BY 4.0), y el Gabinete no respalda el modelo.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificaciones erroneas en textos ambiguos o fuera de dominio.
- El modelo base sbintuitions/modernbert-ja-70m tiene licencia MIT, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-70m-economy-sentiment
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset de entrenamiento: https://huggingface.co/datasets/retarfi/economy-watchers-survey
- Paper de referencia (Suzuki & Sakaji 2024): https://arxiv.org/abs/2407.14727
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
