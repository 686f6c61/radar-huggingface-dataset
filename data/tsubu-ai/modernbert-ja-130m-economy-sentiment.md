# tsubu-ai/modernbert-ja-130m-economy-sentiment

## Resumen

modernbert-ja-130m-economy-sentiment es un clasificador de sentimiento economico y empresarial en japones, desarrollado por tsubu-ai. Se trata de un fine-tuning del modelo base sbintuitions/modernbert-ja-130m, un transformer encoder de la familia ModernBERT adaptado al japones, que clasifica textos cortos sobre ventas, clientes, pedidos, precios, contratacion o perspectivas en cinco niveles: bad, slightly_bad, unchanged, slightly_good y good.

El modelo resuelve un problema concreto: convertir comentarios cualitativos en japones sobre la marcha del negocio en una etiqueta ordinal y en una puntuacion continua estilo indice de difusion, util para agregar series temporales de coyuntura economica. Se entrena sobre comentarios de la Encuesta de Vigilantes de la Economia (景気ウォッチャー調査) del Gabinete de Japon, lo que lo alinea con la terminologia y el registro del ambito economico en lugar de resenas o redes sociales.

Es relevante porque los modelos genericos de sentimiento en japones rinden mal en texto economico (accuracy de 3 clases en torno a 0,55-0,58 en la evaluacion del autor), mientras que este clasificador alcanza 0,745 de accuracy y 0,753 de macro-F1 en 3 clases sobre un test temporal posterior a todo el entrenamiento. Ademas, no requiere MeCab ni otro analizador morfologico, pesa 132,4 M de parametros y dispone de una version ONNX int8 de 133 MB que corre a unos 9,7 ms por texto en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base sbintuitions/modernbert-ja-130m) |
| Parametros totales | 132.405.765 (132,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa max_length 192) |
| Tipos de cuantizacion | ONNX int8 dinamica (onnxruntime); pesos PyTorch fp32 |
| Idiomas soportados | japones (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8 cuantizado) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo ModernBERT en su variante japonesa de 130 M de parametros, con una cabeza de clasificacion de cinco clases. No emplea analizador morfologico externo: el tokenizador es un PreTrainedTokenizerFast, lo que simplifica el despliegue. El autor indica que el modelo se probo con transformers 5.23 y que la configuracion del tokenizador permite cargarlo tambien en transformers 4.57.

El entrenamiento parte de 60.000 comentarios muestreados (semilla 0) del tramo 2015-01 a 2024-08 del split de entrenamiento del dataset retarfi/economy-watchers-survey, fusionando los juicios "actual" y "futuro", y eliminando textos que aparecian en validacion o test. Se entrenaron 3 epocas con learning rate 5e-5 y batch 32. La evaluacion usa el corte temporal propio del dataset: el test cubre de 2025-10 a 2026-10, de modo que todos los meses de test son posteriores a todos los de entrenamiento, lo que mide generalizacion temporal real y no fuga de datos. La exportacion ONNX se hizo con torch.onnx.export, opset 17, y la cuantizacion int8 dinamica con onnxruntime.

## Capacidades

- Clasificacion de sentimiento economico en cinco niveles ordinales: bad, slightly_bad, unchanged, slightly_good, good.
- Agregacion a tres clases (negativo, neutro, positivo) sumando probabilidades, con accuracy de 0,747 y macro-F1 de 0,755 en el test del autor.
- Puntuacion continua 0-1 por texto usando los pesos de la encuesta (0, 0,25, 0,5, 0,75, 1), promediable para construir una serie tipo indice de difusion.
- Procesamiento de texto japones sin MeCab ni analizador morfologico.
- Inferencia en CPU y en navegador mediante ONNX int8; compatible con text-embeddings-inference y endpoints.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Agregacion de coyuntura economica: procesar los comentarios mensuales de encuestas o paneles de empresas y promediar la puntuacion 0-1 para obtener una serie estilo indice de difusion, replicando la metodologia de la Encuesta de Vigilantes de la Economia.
- Analisis de resultados trimestrales: clasificar los parrafos de perspectivas de los informes de resultados (決算短信) de empresas cotizadas para medir el tono sobre demanda, precios y contratacion.
- Monitorizacion de noticias economicas: etiquetar titulares y cuerpos de noticias en japones para construir indicadores de sentimiento sectorial a lo largo del tiempo.
- Procesamiento de informes internos de ventas: clasificar diarios de campo o informes de comerciales sobre pedidos, clientes y precios, y detectar de forma temprana deterioro en regiones o lineas de producto.
- Analisis de encuestas abiertas: codificar respuestas de texto libre de clientes o empleados en cinco niveles y reducir el trabajo manual de codificacion en estudios de mercado.
- Enriquecimiento de paneles de datos alternativos: generar una variable de sentimiento por documento para alimentar modelos de prevision economica o nowcasting, con latencia de 9,7 ms por texto en CPU con ONNX int8.
- Filtrado y triaje en atencion al cliente B2B: priorizar mensajes de clientes que expresan deterioro de negocio para escalado a equipos comerciales.

## Benchmarks y rendimiento

Evaluacion sobre 5.000 comentarios de test (2025-10 a 2026-10, semilla 0):

| Modelo | Parametros | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 |
|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-economy-sentiment (este) | 132,4 M | 0,679 / 0,504 | 0,745 / 0,753 |
| tsubu-ai/modernbert-ja-70m-economy-sentiment | 70,2 M | 0,677 / 0,513 | 0,743 / 0,751 |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6 M | no disponible | 0,578 / 0,591 |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2 M | no disponible | 0,547 / 0,541 |
| Siempre "unchanged" (baseline) | no aplica | 0,468 / no disponible | 0,468 / no disponible |

Rendimiento por variante de formato (mismos 5.000 comentarios; latencia medida en CPU Apple M1 Max, batch 1, 100 comentarios, mediana de 3 rondas):

| Variante | Fichero | Tamano | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 | ms/texto en CPU |
|---|---|---|---|---|---|
| PyTorch fp32 | model.safetensors | 530 MB | 0,679 / 0,504 | 0,745 / 0,753 | 56,6 |
| ONNX fp32 | onnx/model.onnx | 530 MB | 0,679 / 0,504 | 0,745 / 0,753 | 19,1 |
| ONNX int8 | onnx/model_quantized.onnx | 133 MB | 0,682 / 0,499 | 0,747 / 0,754 | 9,7 |

## Requisitos de hardware

- Inferencia trivial en CPU: el modelo completo en fp32 ocupa unos 530 MB y el ONNX int8 unos 133 MB, por lo que cabe en cualquier portatil o contenedor con poca memoria.
- VRAM estimada en GPU: menos de 1 GB en fp32; no requiere GPU dedicada.
- GPU recomendadas: cualquiera con al menos 1-2 GB de memoria libre (GTX 1650, RTX 3060, RTX 4090, A100, H100); el cuello de botella es el preprocesado y el batching, no la memoria.
- Cabe en GPU de consumo sin problema, e incluso en navegador via Transformers.js con dtype q8 (no probado por el autor).
- Despliegue: transformers pipeline, onnxruntime, text-embeddings-inference y endpoints compatibles; tambien exportable a llama.cpp no aplica (no es un modelo generativo), pero si a entornos ONNX.
- Latencia: 9,7 ms por texto en CPU M1 Max con ONNX int8; 19,1 ms con ONNX fp32; 56,6 ms con PyTorch fp32. Throughput no publicado, pero el batching con onnxruntime permite procesar miles de textos por minuto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento (3 clases acc/F1) |
|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-economy-sentiment | 132,4 M | no disponible | Sentimiento economico japones, 5 niveles | CC-BY-4.0 | 0,745 / 0,753 |
| tsubu-ai/modernbert-ja-70m-economy-sentiment | 70,2 M | no disponible | Sentimiento economico japones, 5 niveles | no disponible | 0,743 / 0,751 |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6 M | no disponible | Sentimiento general japones, 3 clases | no disponible | 0,578 / 0,591 |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2 M | no disponible | Sentimiento general japones, 3 clases | no disponible | 0,547 / 0,541 |

La comparacion con los dos modelos generales es out-of-domain (entrenados con resenas y tuits), por lo que la diferencia refleja sobre todo el dominio y no solo la calidad del modelo. Frente a la variante de 70 M del mismo autor, el modelo de 130 M no mejora de forma significativa en 3 clases, aunque si ofrece mayor capacidad en 5 clases.

## Limitaciones y advertencias

- Solo japones: no soporta otros idiomas y el rendimiento fuera del japones no esta caracterizado.
- Dominio restringido a texto economico y empresarial; en resenas de producto, redes sociales o texto literario la calibracion puede degradarse.
- El techo de accuracy en 5 clases es bajo (0,679): la etiqueta es el juicio global del encuestado y la misma frase puede clasificarse en niveles vecinos por distintas personas, segun el propio autor.
- Riesgo de sesgo de anotacion: los comentarios provienen de una encuesta oficial japonesa con una poblacion concreta de encuestados, lo que puede introducir sesgos regionales y sectoriales.
- No es un modelo generativo: no produce explicaciones ni razonamiento, solo probabilidades por clase; no debe usarse para generar texto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos del dataset de origen (retarfi/economy-watchers-survey) si se redistribuyen datos derivados.
- El modelo se creo en noviembre de 2026 y se actualizo en diciembre de 2026; con 69 descargas y 0 likes, la validacion por la comunidad es practicamente nula.
- La version ONNX int8 mantiene la precision (0,682 en 5 clases) pero pierde ligeramente macro-F1 en 5 clases (0,499 frente a 0,504); para maximizar F1 conviene usar fp32.
- No probado por el autor en Transformers.js; la integracion en navegador es una expectativa, no una garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-130m-economy-sentiment
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/retarfi/economy-watchers-survey
- Variante de 70 M del mismo autor: https://huggingface.co/tsubu-ai/modernbert-ja-70m-economy-sentiment
- Modelo comparado koheiduck: https://huggingface.co/koheiduck/bert-japanese-finetuned-sentiment
- Modelo comparado christian-phu: https://huggingface.co/christian-phu/bert-finetuned-japanese-sentiment
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Paper de referencia citado en los tags (arXiv 2407.14727): https://arxiv.org/abs/2407.14727
