# tsubu-ai/modernbert-ja-130m-toxicity

## Resumen

modernbert-ja-130m-toxicity es un clasificador binario de toxicidad para japones (etiquetas `nontoxic` / `toxic`) desarrollado por tsubu-ai mediante fine-tuning de sbintuitions/modernbert-ja-130m. Resuelve un problema concreto: la deteccion de contenido toxico en japones, tanto en documentos web largos (por ejemplo, filtrado de corpus de preentrenamiento) como en publicaciones y comentarios cortos (moderacion de comunidades). A diferencia de aproximaciones basadas en analizadores morfologicos, no requiere MeCab ni dependencias de segmentacion adicionales.

El modelo tiene 132,4 millones de parametros y se distribuye en safetensors (fp32) y ONNX, incluida una version int8 cuantizada de 133,2 MB que mantiene la precision y reduce la latencia en CPU a unos 11 ms por texto. Su relevancia actual radica en que supera a clasificadores multilingues mucho mayores en documentos web japoneses (0,924 de F1-macro frente a 0,687 de un BERT multilingue de 178M) con un coste computacional muy inferior.

La ficha se basa exclusivamente en la model card y en los metadatos publicados en Hugging Face; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), clasificacion de secuencias |
| Parametros totales | 132.404.226 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | ONNX int8 dinamica (onnxruntime); pesos fp32 en safetensors |
| Idiomas soportados | Japones (ja) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificacion binaria de secuencias, partiendo de sbintuitions/modernbert-ja-130m (licencia MIT). La cabeza de clasificacion produce dos clases, `nontoxic` y `toxic`, sin prediccion de categorias especificas (obsceno, discriminatorio, violento, etc.).

El entrenamiento utilizo 5.403 textos: 1.477 documentos del LLM-jp Toxicity Dataset y 3.926 publicaciones de textdetox/multilingual_toxicity_dataset, tras eliminar duplicados. En el dataset LLM-jp se mapearon las etiquetas `toxic` y `has_toxic_expression` a `toxic`. Se entrenaron 3 epocas con learning rate 5e-5, batch 16, longitud maxima 512 y semilla 0, sobre una Apple M1 Max con backend MPS. El split es determinista (prep.py) y la evaluacion se realiza sobre el 20% reservado de cada fuente, estratificado y nunca visto en entrenamiento. No se menciona uso de RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Clasificacion binaria de toxicidad en japones (`nontoxic` / `toxic`).
- Procesamiento de documentos web largos y de publicaciones cortas con el mismo modelo.
- Funcionamiento sin analizador morfologico externo (sin MeCab).
- Inferencia en CPU eficiente, con variante ONNX int8 de 133,2 MB y ~11 ms por texto en M1 Max.
- Compatibilidad con transformers 4.x y 5.x, y con text-embeddings-inference y endpoints compatibles.
- Carga prevista en navegador mediante Transformers.js con cuantizacion q8 (no probado por el autor).
- No predice categorias de toxicidad; solo la etiqueta binaria.

## Casos de uso

- Filtrado de corpus de preentrenamiento: el modelo puede puntuar documentos web japoneses y descartar los marcados como toxicos antes de incluirlos en un dataset de entrenamiento; su F1-macro de 0,924 en documentos LLM-jp lo hace adecuado para esta tarea.
- Moderacion de comentarios en comunidades: con la variante ONNX int8 y ~11 ms por texto en CPU, se puede integrar en un pipeline de moderacion en tiempo real sin GPU.
- Prefiltrado en pipelines de anotacion humana: usar el clasificador como primera pasada para priorizar revision manual en flujos de moderacion de alto riesgo.
- Moderacion en el navegador: la carga via Transformers.js con q8 permite clasificar contenido en el cliente sin enviar texto a un servidor.
- Monitorizacion de foros y redes: procesar lotes de publicaciones cortas con la version PyTorch o ONNX para generar alertas sobre contenido toxico.
- Investigacion sobre toxicidad en japones: servir como baseline reproducible para comparar con clasificadores multilingues en documentos y publicaciones japonesas.
- Limpieza de datasets propios: dividir textos largos en fragmentos de 512 tokens y tomar la puntuacion maxima de toxicidad, tal como recomienda el autor.

## Benchmarks y rendimiento

Evaluacion sobre el 20% reservado de cada fuente (mismos ficheros de test para todos los modelos). La columna de latencia CPU corresponde a batch 1, 50 textos cortos, PyTorch en Apple M1 Max.

| Modelo | Parametros | LLM-jp docs acc / F1-macro | textdetox ja acc / F1-macro | CPU ms/texto |
|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-toxicity (este) | 132,4M | 0,924 / 0,924 | 0,910 / 0,910 | 314,6 |
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2M | 0,895 / 0,893 | 0,914 / 0,914 | 108,7 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | 0,689 / 0,687 | 0,935 / 0,935 | 574,9 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | 0,778 / 0,777 | 0,965 / 0,965 | 805,8 |

Rendimiento por variante de despliegue (mismos ficheros de test, M1 Max, batch 1, tras un calentamiento):

| Variante | Fichero | LLM-jp docs acc | textdetox ja acc | CPU ms/texto |
|---|---|---|---|---|
| PyTorch fp32 | model.safetensors (529,6 MB) | 0,924 | 0,910 | 66,1 |
| ONNX fp32 | onnx/model.onnx (530,1 MB) | 0,924 | 0,910 | 20,7 |
| ONNX int8 | onnx/model_quantized.onnx (133,2 MB) | 0,927 | 0,917 | 11,1 |

Advertencias del autor: el modelo se entreno con el 80% del dataset LLM-jp, mientras que los modelos textdetox no, por lo que parte de la ventaja en documentos es in-domain. En textdetox ja, los modelos textdetox se entrenaron con ese dataset (probablemente incluyendo esas filas), por lo que sus puntuaciones son optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos de 529,6 MB) y unos 0,2 GB en int8 ONNX (133,2 MB); cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, aunque no se publican cifras de latencia en GPU.
- Cabe en GPU consumer: si, con margen amplio, e incluso en CPU y en navegador.
- Opciones de despliegue: transformers (pipeline de text-classification), optimum-onnx con onnxruntime, text-embeddings-inference, endpoints compatibles y Transformers.js (no probado por el autor).
- Latencia y throughput: 66,1 ms/texto en PyTorch fp32, 20,7 ms en ONNX fp32 y 11,1 ms en ONNX int8, medidos en CPU Apple M1 Max con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LLM-jp F1-macro | textdetox ja F1-macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4M | 512 | 0,924 | 0,910 | OpenRAIL++ | Hugging Face (safetensors, ONNX) |
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2M | 512 | 0,893 | 0,914 | no disponible | Hugging Face |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | no disponible | 0,687 | 0,935 | no disponible | Hugging Face |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | no disponible | 0,777 | 0,965 | no disponible | Hugging Face |

El modelo de 130M ofrece la mejor precision en documentos web japoneses de la comparativa, con un tamano cuatro veces menor que xlmr-large. En publicaciones cortas queda ligeramente por detras de los modelos textdetox, aunque estos ultimos se entrenaron con ese mismo dataset, lo que infla sus resultados.

## Limitaciones y advertencias

- Puede pasar por alto insultos cortos y directos sin descalificaciones: el autor cita 「お前みたいなやつは消えろ」 como ejemplo puntuado como `nontoxic` por el modelo de 70M y por la variante ONNX int8 de 130M (la version PyTorch de 130M lo clasifica como `toxic` con 0,85). Para moderar comentarios cortos conviene validar con datos propios y considerar un umbral mas bajo.
- Conjunto de entrenamiento pequeno (5.403 textos): se esperan errores en jerga, sarcasmo y dominios no cubiertos (chats de videojuegos, codigo, etc.).
- La definicion de "toxico" sigue la de los dos datasets de origen (obsceno, discriminatorio, violento, ilegal, difamacion de personas o empresas, etc.); no constituye un juicio legal. En moderacion de alto riesgo debe haber revision humana.
- Solo clasificacion binaria: no predice categorias (obsceno, discriminatorio, etc.).
- Contexto limitado a 512 tokens: los textos mas largos deben dividirse en fragmentos y agregarse (por ejemplo, tomando la puntuacion maxima).
- Licencia OpenRAIL++ heredada de textdetox/multilingual_toxicity_dataset: se aplican sus restricciones de uso, que condicionan el uso comercial.
- Los datos de entrenamiento son LLM-jp Toxicity Dataset (CC BY 4.0, © LLM-jp) y textdetox/multilingual_toxicity_dataset (OpenRAIL++); el modelo base es MIT.
- Solo soporta japones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-130m-toxicity
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset LLM-jp Toxicity Dataset: https://huggingface.co/datasets/p1atdev/LLM-jp-Toxicity-Dataset
- Dataset textdetox multilingue: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
