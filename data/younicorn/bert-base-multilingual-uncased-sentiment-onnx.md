# Younicorn/bert-base-multilingual-uncased-sentiment-ONNX

## Resumen

`Younicorn/bert-base-multilingual-uncased-sentiment-ONNX` es una redistribucion en formato ONNX del modelo `Xenova/bert-base-multilingual-uncased-sentiment`, una adaptacion a ONNX de la familia BERT multilingue (bert-base-multilingual-uncased) especializada en analisis de sentimiento con salida de 1 a 5 estrellas. El autor publica en un unico repositorio ocho grafos ONNX con distintas precisiones (fp16, fp8, int16, mxfp4, q4a8, q4f16, q8, q8f16), cada uno acompanado de sus pesos externos en ficheros `*.onnx_data`, de forma que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve una tarea concreta: clasificacion de sentimiento multilingue en cinco clases, con etiquetas que van de 1 estrella (muy negativo) a 5 estrellas (muy positivo). Al ser una variante "uncased" de BERT multilingue, normaliza mayusculas y minusculas, y su vocabulario cubre 104 idiomas, lo que lo hace util para pipelines de moderacion, analisis de opiniones o enrutamiento de tickets en entornos con varios idiomas.

Su relevancia actual es practica: no aporta arquitectura nueva, sino un empaquetado listo para produccion con metricas de calidad, velocidad y VRAM medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. El tamano del repositorio es de 2,1 GB e incluye todos los grafos; la licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional), exportado a ONNX |
| Parametros totales | no disponible (el modelo base BERT base ronda 178 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4a8, q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | no disponible en la ficha; el modelo base es multilingue (bert-base-multilingual-uncased) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (calidad medida sobre `sentiment-fr`, velocidad y VRAM sobre RTX 4070 Ti, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad (score) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 335 MB | GPU, WebGPU | 81,67 % | 917,9 items/s | 807 MB |
| fp8 | 168 MB | CUDA, TensorRT | 82,00 % | no medida | no medida |
| int16 | 414 MB | NPU | 81,33 % | no medida | no medida |
| mxfp4 | 209 MB | TensorRT (GPU FP4), compiladores | 81,67 % | no medida | no medida |
| q4a8 | 375 MB | CPU | 81,67 % | 9,0 items/s (CPU) | no medida |
| q4f16 | 213 MB | GPU, WebGPU | 82,00 % | 879,8 items/s | 593 MB |
| q8 | 168 MB | CPU | 81,33 % | no medida | no medida |
| q8f16 | 255 MB | GPU, wasm | 81,67 % | 909,9 items/s | 681 MB |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base multilingue sin distinguir mayusculas: un encoder transformer bidireccional con atencion completa y cabeza de clasificacion sobre el token `[CLS]`, con cinco clases de salida (1 a 5 estrellas). El repositorio no entrena ningun modelo nuevo: parte de `Xenova/bert-base-multilingual-uncased-sentiment`, que a su vez deriva de la adaptacion de nlptown sobre `bert-base-multilingual-uncased`, y genera grafos ONNX en distintas precisiones a partir de un grafo float32 de referencia (no publicado).

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un modelo BERT de clasificacion, el ajuste fino habitual es supervisado sobre resenas etiquetadas. La innovacion tecnica del repositorio es el empaquetado multi-precision: ocho grafos con esquemas de cuantizacion distintos (incluidos FP8 E4M3 W8A8, MXFP4 con bloques de 32 e int16 con activaciones de 16 bits) y pesos externos, con eliminacion explicita de las variantes que perdian calidad respecto al float32. La calidad se mide como similitud coseno frente a las salidas del grafo float32 en entradas reales, y las metricas de tarea se reportan sobre el dataset `sentiment-fr`.

## Capacidades

- Clasificacion de sentimiento en cinco clases (1 a 5 estrellas) a partir de texto.
- Procesamiento multilingue heredado del modelo base (bert-base-multilingual-uncased); la lista exacta de idiomas no se detalla en la informacion disponible.
- Normalizacion de mayusculas y minusculas (variante uncased).
- Inferencia en multiples backends: ONNX Runtime en Python, C++, C# y transformers.js, ademas de WebGPU, wasm, TensorRT y NPU segun la precision.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de opiniones de clientes: clasificar resenas o comentarios en una escala de 1 a 5 estrellas para alimentar dashboards de satisfaccion; el modelo esta disenado exactamente para esta tarea y ofrece salidas calibradas por clase.
- Moderacion de comentarios en foros multilingues: puntuar el tono de los mensajes entrantes y derivar los de 1 estrella a revision humana, aprovechando la cobertura multilingue del modelo base.
- Enrutamiento de tickets de soporte: asignar prioridad segun el sentimiento detectado en el texto del ticket, con la ventaja de que las precisiones q8 y q4a8 corren en CPU a bajo coste.
- Monitorizacion de marca en redes sociales: procesar grandes volumenes de menciones en distintos idiomas y agregar la distribucion de sentimiento por periodo; la precision fp16 alcanza 917,9 items/s en una RTX 4070 Ti.
- Analisis de encuestas NPS con respuestas abiertas: convertir texto libre en una etiqueta ordinal de 1 a 5 para cruzar con la puntuacion numerica declarada.
- Inferencia en el navegador: usar las variantes q4f16 o q8f16 con transformers.js y WebGPU para clasificar texto en el cliente sin enviar datos a un servidor.
- Despliegue en dispositivos con NPU: la variante int16 esta pensada para aceleradores de 16 bits, util en entornos de borde con requisitos de eficiencia energetica.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de tarea y de sistema del propio autor, medidas sobre el dataset `sentiment-fr` y una RTX 4070 Ti con ONNX Runtime 1.29. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

| Precision | Metrica | Valor |
|---|---|---|
| fp16 | score sentiment-fr | 81,67 % |
| fp8 | score sentiment-fr | 82,00 % |
| int16 | score sentiment-fr | 81,33 % |
| mxfp4 | score sentiment-fr | 81,67 % |
| q4a8 | score sentiment-fr | 81,67 % |
| q4f16 | score sentiment-fr | 82,00 % |
| q8 | score sentiment-fr | 81,33 % |
| q8f16 | score sentiment-fr | 81,67 % |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM medida: 807 MB en fp16, 681 MB en q8f16 y 593 MB en q4f16 sobre RTX 4070 Ti; el resto de precisiones no reportan VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, q8f16 y q4f16; TensorRT para fp8 y mxfp4 (esta ultima requiere GPU con soporte FP4); WebGPU para fp16, q4f16 y q8f16; wasm para q8f16.
- Cabe holgadamente en GPU de consumo: con menos de 1 GB de VRAM en las variantes medidas, funciona en tarjetas de gama media y baja, e incluso en iGPU con WebGPU.
- CPU: q8 y q4a8 estan pensadas para CPU; q4a8 mide 9,0 items/s en CPU, un orden de magnitud por debajo de las variantes GPU.
- NPU: la variante int16 (A16W8) esta orientada a aceleradores de 16 bits.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, TensorRT y compiladores compatibles con MXFP4.
- Throughput medido en GPU: 917,9 items/s (fp16), 909,9 items/s (q8f16) y 879,8 items/s (q4f16). No hay datos de latencia individual ni de throughput para fp8, int16 y mxfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (bert-base-multilingual-uncased-sentiment-ONNX) | no disponible | no disponible | 81,33-82,00 % en sentiment-fr | MIT | ONNX multi-precision |
| Xenova/bert-base-multilingual-uncased-sentiment | mismo modelo base | no disponible | no disponible en esta ficha | MIT | ONNX/safetensors (transformers.js) |
| nlptown/bert-base-multilingual-uncased-sentiment | BERT base multilingue | no disponible | no disponible en esta ficha | MIT | safetensors/PyTorch |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas. No disponible para modelos de otras familias.

## Limitaciones y advertencias

- Es un clasificador de sentimiento, no un modelo generativo: no puede responder preguntas, resumir ni generar codigo.
- La calidad solo se ha medido sobre `sentiment-fr`; el comportamiento en otros idiomas del modelo base no esta verificado en esta ficha.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad coseno sin el.
- Las cifras de velocidad y VRAM solo cubren fp16, q4f16, q8f16 y q4a8 (CPU); para fp8, int16 y mxfp4 no hay mediciones de rendimiento.
- Riesgo de sesgo y alucinacion de etiqueta inherente a los clasificadores de sentimiento: textos ironicos, sarcasticos o de dominio especializado pueden recibir una puntuacion incorrecta.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y conviene conservar los avisos de copyright correspondientes.
- El repositorio pesa 2,1 GB por incluir todas las precisiones; en produccion conviene descargar solo el grafo necesario.
- No se especifican la longitud maxima de secuencia ni la lista exacta de idiomas soportados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bert-base-multilingual-uncased-sentiment-ONNX
- Modelo base: https://huggingface.co/Xenova/bert-base-multilingual-uncased-sentiment
