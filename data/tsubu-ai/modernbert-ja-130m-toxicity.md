# tsubu-ai/modernbert-ja-130m-toxicity

## Resumen

`tsubu-ai/modernbert-ja-130m-toxicity` es un clasificador binario de toxicidad en japones (`nontoxic` / `toxic`) desarrollado por tsubu-ai mediante ajuste fino de `sbintuitions/modernbert-ja-130m`, un encoder de la familia ModernBERT con 132.404.226 parametros. Resuelve la deteccion de contenido toxico tanto en documentos web largos (por ejemplo, filtrado de corpus de preentrenamiento) como en publicaciones y comentarios cortos (moderacion), sin necesidad de MeCab ni de ningun analizador morfologico.

El modelo se distribuye en formato PyTorch safetensors (fp32 y pesos cuantizados) y tambien en ONNX fp32 e int8 dinamico, lo que permite ejecucion en CPU y en navegador. Su relevancia actual radica en que supera a clasificadores multilingues existentes sobre documentos web japoneses (0,924 de exactitud y F1-macro en el conjunto LLM-jp frente a 0,689-0,778 de los modelos textdetox) con una cuarta parte de los parametros de xlmr-large, y mantiene exactitud competitiva en publicaciones cortas (0,910 en textdetox ja).

La ventana de contexto efectiva en entrenamiento es de 512 tokens: los textos mas largos se truncan a los primeros 512 tokens, por lo que la model card recomienda trocear y tomar la puntuacion maxima de toxicidad. Solo soporta japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 132.404.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | fp32 (safetensors), ONNX fp32, ONNX int8 dinamico |
| Idiomas soportados | japones (ja) |
| Licencia | openrail++ |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT preentrenado para japones, y se ajusta como tarea de clasificacion de secuencias con dos etiquetas: `nontoxic` y `toxic`. El pipeline es `text-classification` sobre la libreria `transformers` (compatible con las versiones 4.x y 5.x) y no requiere tokenizacion morfologica externa.

El ajuste fino utiliza dos fuentes de datos: `p1atdev/LLM-jp-Toxicity-Dataset` y `textdetox/multilingual_toxicity_dataset` (subconjunto japones). Los documentos largos se truncan a los primeros 512 tokens durante el entrenamiento. La evaluacion del autor se realiza sobre el 20 % reservado de cada fuente (estratificado, semilla 0, nunca visto en entrenamiento) y los mismos ficheros de test se aplican a todos los modelos comparados. No se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion; se trata de un ajuste supervisado convencional de un encoder.

## Capacidades

- Clasificacion binaria de toxicidad en japones con las etiquetas `nontoxic` y `toxic`.
- Procesamiento de documentos web largos mediante troceado en fragmentos de 512 tokens y agregacion por puntuacion maxima.
- Procesamiento de publicaciones y comentarios cortos para moderacion.
- Ejecucion sin MeCab ni analizadores morfologicos.
- Compatibilidad con el pipeline `text-classification` de transformers y con `optimum.onnxruntime` (ORTModelForSequenceClassification).
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- Conjunto de etiquetas unico de dos clases; no es un modelo multietiqueta ni distingue categorias como insulto, odio o autolesion.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Filtrado de corpus de preentrenamiento: el modelo puede puntuar documentos web japoneses y descartar aquellos con puntuacion `toxic` superior a un umbral (por ejemplo, 0,9), lo que resulta adecuado porque fue entrenado sobre el 80 % de LLM-jp Toxicity Dataset y alcanza 0,924 de exactitud en ese dominio.
- Moderacion de comentarios en foros y redes: permite clasificar publicaciones cortas con 0,910 de exactitud en textdetox ja y solo 0,029 de tasa de falsos positivos sobre publicaciones reales no toxicas.
- Moderacion en tiempo real en produccion con ONNX int8: el modelo cuantizado a int8 ocupa 133,2 MB y procesa un texto en 11,1 ms por texto en CPU (Apple M1 Max, batch 1), lo que habilitaria filtros previos a la publicacion en servicios con carga alta.
- Ejecucion en el navegador: al disponer de ONNX int8 de 133,2 MB, puede integrarse mediante Transformers.js para filtrar contenido antes de enviarlo a un servidor; el autor indica que no lo ha probado en navegador.
- Revision de contenido generado por modelos japoneses: dado que el modelo se valora especificamente en insultos directos y amenazas breves, se puede usar como capa de seguridad sobre las salidas de un LLM en japones.
- Clasificacion por lotes en pipelines de datos: con soporte de `text-embeddings-inference` y endpoints compatibles, puede desplegarse como servicio HTTP para etiquetar grandes volumenes de texto japones.
- Ajuste de umbral segun politicas de moderacion: la tabla de precision/recall del autor (por ejemplo, umbral 0,1 da recall 0,958 y umbral 0,9 da recall 0,909 sobre LLM-jp docs) permite calibrar el equilibrio entre falsos positivos y falsos negativos.

## Benchmarks y rendimiento

Evaluacion sobre el 20 % reservado de cada fuente (estrategia estratificada, semilla 0). Mismos ficheros de test para todos los modelos.

| Modelo | Parametros | LLM-jp docs acc / F1-macro | textdetox ja acc / F1-macro | CPU ms/texto |
|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-toxicity (este) | 132,4M | 0,924 / 0,924 | 0,910 / 0,910 | 314,6 |
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2M | 0,908 / 0,907 | 0,916 / 0,916 | 108,7 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | 0,689 / 0,687 | 0,935 / 0,935 | 574,9 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | 0,778 / 0,777 | 0,965 / 0,965 | 805,8 |

Notas del autor: en LLM-jp docs este modelo entreno con el 80 % restante del dataset mientras los modelos textdetox no, por lo que parte de la diferencia es en dominio; en textdetox ja los modelos textdetox entrenaron con ese dataset (probablemente incluyendo esas filas), por lo que sus resultados ahi son optimistas. Los tiempos en CPU corresponden a batch 1 sobre 50 textos cortos con PyTorch en Apple M1 Max y son solo relativos.

Insultos directos y publicaciones reales:

| Modelo | Parametros | Insult pairs acc | Insult pairs recall | Insult pairs FPR | Real posts acc | Real posts recall | Real posts FPR |
|---|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-toxicity (v2) | 70,2M | 0,794 | 0,765 | 0,176 | 0,934 | 0,655 | 0,037 |
| tsubu-ai/modernbert-ja-70m-toxicity (v1) | 70,2M | 0,726 | 0,588 | 0,137 | 0,930 | 0,552 | 0,029 |
| tsubu-ai/modernbert-ja-130m-toxicity (este) | 132,4M | 0,765 | 0,647 | 0,118 | 0,934 | 0,586 | 0,029 |
| mokolabs/moko-japanese-toxicity-moderation | 111,2M | 0,882 | 0,863 | 0,098 | 0,778 | 0,793 | 0,223 |
| japan-opendata/ja-toxicity-guard-v1 | 111,2M | 0,843 | 0,824 | 0,137 | 0,762 | 0,759 | 0,238 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | 0,853 | 0,784 | 0,078 | 0,914 | 0,793 | 0,073 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | 0,588 | 0,275 | 0,098 | 0,930 | 0,414 | 0,015 |

El conjunto de insultos son 102 comentarios cortos escritos por Claude antes de introducir datos adicionales de entrenamiento (51 insultos directos o amenazas emparejados con comentarios inocuos de redaccion similar). Las publicaciones reales son 302 publicaciones anotadas por humanos de `inspection-ai/japanese-toxic-dataset` (273 marcadas como no toxicas por todos los anotadores y 29 con mayoria toxica, por lo que el recall se basa en solo 29 casos). La FPR es la proporcion de textos inocuos marcados como toxicos; en modelos multietiqueta se cuenta como toxic si cualquier etiqueta distinta de self_harm supera su umbral.

Elegir umbral (precision / recall de `toxic`):

| Umbral | LLM-jp docs precision | LLM-jp docs recall | textdetox ja precision | textdetox ja recall |
|---|---|---|---|---|
| 0,1 | 0,873 | 0,958 | 0,905 | 0,918 |
| 0,3 | 0,891 | 0,939 | 0,909 | 0,914 |
| 0,5 | 0,896 | 0,939 | 0,915 | 0,908 |
| 0,7 | 0,899 | 0,921 | 0,922 | 0,904 |
| 0,9 | 0,898 | 0,909 | 0,937 | 0,894 |

Formatos y latencia (CPU Apple M1 Max, batch 1, tras un calentamiento):

| Variante | Fichero | LLM-jp docs acc | textdetox ja acc | CPU ms/texto |
|---|---|---|---|---|
| PyTorch fp32 (`model.safetensors`) | 529,6 MB | 0,924 | 0,910 | 66,1 |
| ONNX fp32 (`onnx/model.onnx`) | 530,1 MB | 0,924 | 0,910 | 20,7 |
| ONNX int8 (`onnx/model_quantized.onnx`) | 133,2 MB | 0,927 | 0,917 | 11,1 |

## Requisitos de hardware

- El modelo tiene 132,4M de parametros y ocupa 529,6 MB en fp32 (safetensors) y 133,2 MB en ONNX int8, por lo que cabe en cualquier GPU de consumo y tambien en CPU y en navegador.
- VRAM estimada: aproximadamente 0,5-1 GB en fp32 con batch pequeno; menos de 0,5 GB en int8.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con al menos 1 GB de VRAM (RTX 3060, RTX 4090, A100, H100) es sobrada.
- Despliegue: `transformers` (pipeline `text-classification`), `optimum.onnxruntime` con `ORTModelForSequenceClassification`, text-embeddings-inference y endpoints compatibles con el Hub.
- Latencia (segundos por texto en CPU Apple M1 Max, segun variante): 66,1 ms en PyTorch fp32, 20,7 ms en ONNX fp32 y 11,1 ms en ONNX int8.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | LLM-jp docs acc | textdetox ja acc | Real posts FPR |
|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-toxicity (este) | 132,4M | openrail++ | ja | 0,924 | 0,910 | 0,029 |
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2M | openrail++ (mismo autor) | ja | 0,908 | 0,916 | 0,037 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | no disponible en la informacion | multilingue | 0,778 | 0,965 | 0,073 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | no disponible en la informacion | multilingue | 0,689 | 0,935 | 0,015 |
| mokolabs/moko-japanese-toxicity-moderation | 111,2M | no disponible en la informacion | ja | no disponible | no disponible | 0,223 |

Tradeoff documentado por el autor: los modelos que capturan mas insultos directos (moko-japanese-toxicity-moderation y ja-toxicity-guard-v1) tambien marcan mas publicaciones reales inocuas (FPR 0,223 y 0,238 frente a 0,029 de este modelo). Si el coste de dejar pasar un insulto es mayor que el de una falsa alarma, puede convenir otro modelo.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens: los documentos mas largos se truncan en entrenamiento; textos ligeramente superiores a 512 tokens pueden perder indicios de toxicidad si aparecen mas alla del primer fragmento (la model card recomienda trocear y tomar el maximo).
- Solo japones: no se ha entrenado ni evaluado en otros idiomas.
- Clasificacion binaria: no distingue categorias de toxicidad; las etiquetas son `nontoxic` y `toxic`.
- Sensibilidad a insultos breves: recall de 0,647 en insult pairs, inferior al 0,765 de la version v2 de 70m y al 0,863 de moko-japanese-toxicity-moderation, lo que implica posibles falsos negativos en agresiones verbales cortas.
- Falsos positivos: FPR de 0,029 sobre publicaciones reales inocuas; las puntuaciones se concentran cerca de 0 y 1, por lo que mover el umbral no recupera textos que el modelo omite con confianza.
- El conjunto de insultos se genero como prueba propia del autor y no es un benchmark publico independiente.
- El recall en publicaciones reales se sustenta en solo 29 casos toxicos, por lo que las cifras tienen alta incertidumbre.
- Los modelos textdetox comparados se entrenaron sobre textdetox ja, por lo que su resultado en ese conjunto es optimista; la comparativa en LLM-jp docs favorece a este modelo por entrenamiento en dominio.
- Licencia openrail++: conviene revisar sus condiciones para uso comercial y redistribucion.
- Riesgo de sesgo en los datos de entrenamiento y dependencia del dominio de LLM-jp y textdetox; no se documentan analisis de sesgos.
- No se ha probado en navegador con Transformers.js.

## Enlaces

- Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-130m-toxicity
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset LLM-jp Toxicity: dataset `p1atdev/LLM-jp-Toxicity-Dataset`
- Dataset textdetox multilingue: dataset `textdetox/multilingual_toxicity_dataset`
- Dataset de publicaciones reales: https://github.com/inspection-ai/japanese-toxic-dataset
- Transformers.js: https://huggingface.co/d<｜begin▁of▁sentence｜>
