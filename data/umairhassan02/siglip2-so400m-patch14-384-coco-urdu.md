# umairhassan02/siglip2-so400m-patch14-384-coco-urdu

## Resumen

`umairhassan02/siglip2-so400m-patch14-384-coco-urdu` es un modelo de vision-lenguaje derivado de `google/siglip2-so400m-patch14-384` (SigLIP 2, familia de codificadores vision-lenguaje de Google, arXiv:2502.14786) por el autor Umair Hassan. Se trata de un ajuste fino cuyo lado texto se ha reentrenado con las descripciones en urdu del conjunto de datos COCO-Urdu, manteniendo intacto el lado vision. Su funcion es puntuar la correspondencia entre una imagen y un texto en urdu, lo que permite busqueda y recuperacion imagen-texto y clasificacion cero disparo con etiquetas en urdu.

El modelo parte de 1.136 millones de parametros (repo de 4,6 GB, pesos safetensors), de los cuales se entrenaron solo los 708 millones del codificador de texto. Con un presupuesto de 384 x 384 píxeles por imagen y 64 tokens de texto, el ajuste eleva la Recall@1 texto-imagen en urdu del 5,8 % del modelo original al 54,0 % sobre el split de test de COCO-Urdu (5.000 imagenes, 24.970 descripciones), y la Recall@1 imagen-texto hasta el 73,8 %. Es relevante para desarrolladores e investigadores que necesiten recuperacion multimodal en urdu, un idioma historico con poca cobertura en modelos vision-lenguaje, y lo hace con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador de vision y codificador de texto tipo transformer) |
| Parametros totales | 1.136.008.498 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64 tokens de texto (fijado en entrenamiento); imagenes a 384 x 384 |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; sustancialmente en bf16) |
| Idiomas soportados | urdu (solo urdu en el ajuste; el modelo base era multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SigLIP 2 sigue un esquema de codificadores duales: un codificador de imagen y un codificador de texto que generan embeddings normalizados cuya similaridad coseno se puntua con una funcion de perdida sigmoide (no softmax contrastiva), como en SigLIP 2. El ajuste afecta solo al torre de texto (708 M de 1.136 M parametros); el torre de imagen conserva los pesos originales de `google/siglip2-so400m-patch14-384`.

El entrenamiento se realizo con 292.318 descripciones en urdu correspondientes a 58.547 imagenes del split de entrenamiento de COCO-Urdu. Se hicieron 2 epocas con tamano de lote 256, optimizador AdamW, tasa de aprendizaje 2e-5, weight decay 0,01 y precision bf16. Las imagenes se procesan a 384 x 384 y el texto se trunca a 64 tokens en entrenamiento e inferencia. La model card indica que todas las configuraciones se aplicaron sin ajustes sobre el split de test y que la ganancia se comprobo con un control entrenado con las descripciones inglesas (Recall@1 texto-imagen del 9,3 % frente al 54,0 % con urdu), lo que confirma que la mejora proviene de las descripciones en urdu y no de mas entrenamiento sobre COCO.

## Capacidades

- Recuperacion texto-imagen en urdu: dada una consulta en urdu, ranking de imagenes por similaridad coseno.
- Recuperacion imagen-texto en urdu: dada una imagen, localizacion de descripciones en urdu compatibles.
- Clasificacion cero disparo de imagenes con etiquetas en urdu (pipeline `zero-shot-image-classification`).
- Embeddings de imagen y de texto separados (`get_image_features`, `get_text_features`) para construir indices y hacer busqueda vectorial.
- Emparejamiento o verificacion de similitud imagen-texto para filtrado y moderacion basada en texto en urdu.
- No dispone de generacion de texto, razonamiento generativo, tool calling, agentes, entrada de audio ni modo de pensamiento.
- Capacidades multilingues limitadas al urdu en el ajuste; el resto de idiomas no se reevaluaron.

## Casos de uso

- Busqueda de imagenes por consulta en urdu: se indexan los embeddings del torre de vision con siglip2-so400m-patch14-384-coco-urdu y se buscan con embeddings de la consulta en urdu; el modelo obtiene Recall@10 texto-imagen del 87,0 % en COCO-Urdu.
- Catalogos y archivos con etiquetas en urdu: clasificacion cero disparo de imagenes contra una lista de etiquetas en urdu usando el pipeline `zero-shot-image-classification`, sin entrenamiento adicional.
- Moderacion de contenido en urdu: puntuar si una imagen y un texto en urdu son coherentes para detectar publicaciones con pie de foto no coincidente.
- Accesibilidad y traduccion asistida: localizar descripciones en urdu asociadas a una imagen (Recall@5 imagen-texto del 92,1 %) para generar metadatos alternativos.
- Anotacion de conjuntos de datos en urdu: dado un conjunto de imagenes y un pool de descripciones en urdu, emparejar cada imagen con su texto mas probable para reducir el etiquetado manual.
- Filtrado de datos de entrenamiento multimodal en urdu: usar la similitud imagen-texto para descartar pares con baja puntuacion antes de entrenar un modelo generativo.
- Sistemas de recomendacion de imagen por texto en urdu: puntuar candidatas de forma vectorial con embeddings precalculados, con latencia de milisegundos por consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de COCO-Urdu (5.000 imagenes, 24.970 descripciones), Recall@K en porcentaje (no verificados por el Hub):

| Modelo | Texto a imagen R@1 | R@5 | R@10 | Imagen a texto R@1 | R@5 | R@10 |
|---|---:|---:|---:|---:|---:|---:|
| Modelo original (siglip2-so400m-patch14-384) | 5,8 | 14,3 | 20,2 | 16,3 | 32,2 | 40,8 |
| Ajustado con descripciones en ingles (media de 3 semillas) | 9,3 | 21,2 | 28,7 | 22,0 | 41,7 | 51,5 |
| Ajustado con COCO-Urdu (media de 3 semillas) | 54,0 | 79,3 | 87,0 | 73,9 | 92,2 | 96,0 |
| **Este modelo** (semilla 0) | **54,03** | **79,2** | **87,02** | **73,76** | **92,06** | **95,96** |

Los resultados del `model-index` de la model card coinciden con la fila "Este modelo" (semilla 0), con valores no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,6 GB en bf16/fp16 (pesos completos) mas el coste del procesador de imagen y los lotes; típicamente 5 a 6 GB en fp16 para lotes pequenos.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para servidores y cargas por lotes; en consumer cabe en RTX 3090, 4090, 4080 y 4080 Super con bf16/fp16, y con cuantizacion o reduccion a fp8 en GPUs de 8 a 12 GB (requiere conversor propio; no hay checkpoints cuantizados publicados).
- Opciones de despliegue: transformers (probado con 4.57.6 por el autor), vLLM no esta orientado a codificadores duales de este tipo y no se menciona; no hay versiones GGUF ni integraciones con Ollama o TGI en los materiales. El Hub marca `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. Para recuperacion a gran escala se recomienda precalcular los embeddings con el torre de imagen (una pasada por imagen) y usar bases vectoriales con genericamente una consulta de texto por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Idioma principal | Licencia | Recuperacion en urdu (R@1 texto-imagen) |
|---|---|---|---|---|---|
| umairhassan02/siglip2-so400m-patch14-384-coco-urdu | 1.136 M | 64 tokens | urdu | Apache 2.0 | 54,03 (COCO-Urdu, autor) |
| google/siglip2-so400m-patch14-384 | 1.136 M | no disponible | multilingue amplio | Apache 2.0 | 5,8 (misma evaluacion, autor) |
| Ajuste de referencia con descripciones en ingles (COCO-Urdu) | 1.136 M | 64 tokens | ingles | Apache 2.0 | 9,3 (media de 3 semillas, autor) |
| Otros modelos de la familia COCO-Urdu (mencionados por el autor, no identificados) | no disponible | no disponible | urdu | no disponible | 54,0 (media de 3 semillas; este modelo es el mejor en todas las metricas segun el autor) |

La comparativa se limita al ecosistema SigLIP 2 y COCO-Urdu que reporta el autor; no hay datos de benchmarks para modelos generativos de imagenes en urdu.

## Limitaciones y advertencias

- Entrenado y evaluado solo con descripciones traducidas automaticamente; el rendimiento sobre urdu escrito por personas no se ha medido y puede ser inferior.
- Entrenado con descripciones cortas de fotografias cotidianas (COCO); otros estilos de texto (tecnico, artistico, largo) e imagenes fuera de dominio no estan probados.
- No se ha reevaluado en otros idiomas; el ajuste solo en urdu puede haber degradado el rendimiento en ingles y en otros idiomas del modelo base.
- Hereda los sesgos de `google/siglip2-so400m-patch14-384` y de COCO; el autor desaconseja su uso para identificar personas o tomar decisiones sobre ellas.
- La ventana de texto es de 64 tokens: las consultas mas largas se truncan y pueden degradar la recuperacion.
- Los resultados publicados en `model-index` estan marcados como no verificados por el Hub y proceden de la evaluacion del autor.
- Requiere un cuidado practico de tokenizacion: la documentacion del autor indica que el cargador puede mostrar un aviso de patron regex incorrecto y que no debe activarse `fix_mistral_regex=True` con este tokenizador.
- No sustituye a un modelo generativo: no produce texto ni responde en lenguaje natural, solo puntua similitudes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umairhassan02/siglip2-so400m-patch14-384-coco-urdu
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Conjunto de datos COCO-Urdu: https://huggingface.co/datasets/umairhassan02/coco-urdu
- Codigo del proyecto: https://github.com/umair-hassan2/COCO-Urdu
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagenes de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg y http://images.cocodataset.org/val2017/000000000285.jpg
