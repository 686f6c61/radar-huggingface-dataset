# strangelab/siglip2-base-patch16-naflex-fp16-storage

## Resumen

SigLIP 2 Base NaFlex en FP16 es una conversion de almacenamiento del checkpoint `google/siglip2-base-patch16-naflex`, publicada por Strange Lab. No se trata de un modelo nuevo ni de un reentrenamiento: mantiene intactos ambos codificadores (imagen y texto), los escalares de scoring y los procesadores originales, pero reduce el peso de los ficheros de 1500,99 MB a 750,52 MB almacenando los tensores en FP16. El objetivo declarado es unicamente reducir el tamano de descarga, no mejorar la latencia ni el rendimiento en inferencia.

El modelo subyacente es SigLIP 2, un codificador vision-lenguaje de tipo sigmoide (siglip) con atencion NaFlex, que permite procesar imagenes a resoluciones variables sin reescalado fijo a una cuadricula unica. Con 375.234.050 parametros y pipeline `zero-shot-image-classification`, esta pensado para clasificacion de imagenes contra etiquetas de texto arbitrarias, recuperacion imagen-texto y tareas de alineacion multimodal sin fine-tuning especifico.

Su relevancia practica es acotada pero clara: ofrece el comportamiento del modelo base de Google con la mitad de espacio en disco y en el repositorio de Hugging Face, bajo licencia Apache 2.0, lo que facilita su despliegue en entornos con almacenamiento limitado o en pipelines que descargan muchos checkpoints. La model card reporta coincidencia del 100 % con el checkpoint original en las pruebas de seleccion de etiqueta realizadas sobre un subconjunto de COCO y Open Images.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual vision-texto con atencion sigmoide y NaFlex) |
| Parametros totales | 375.234.050 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion imagen-texto, no generativo) |
| Tipos de cuantizacion | FP16 (pesos almacenados); calculo en float32 en el loader de CPU probado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,8 GB (fichero de pesos de 750,52 MB) |
| Modelo base | google/siglip2-base-patch16-naflex |
| Relacion con el base | quantized (conversion de almacenamiento) |
| Pipeline | zero-shot-image-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es la de SigLIP 2 Base con parche de 16 y atencion NaFlex: dos torres transformer, una para imagenes y otra para texto, entrenadas con una funcion de perdida sigmoide por pares en lugar del softmax contrastivo clasico de CLIP. NaFlex permite alimentar la torre visual con imagenes a distintas resoluciones y relaciones de aspecto, manteniendo la cuadricula de parches flexible, lo que mejora el rendimiento en imagenes no cuadradas o de alta resolucion sin recortes agresivos. El checkpoint incluye ambos codificadores completos, los escalares de scoring y los procesadores de imagen y tokenizador originales.

Este repositorio concreto no aporta entrenamiento propio: Strange Lab convirtio los pesos existentes de Google a FP16 para almacenamiento. La model card indica que el loader de Transformers probado en CPU realizaba el calculo en float32 para ambos checkpoints, por lo que la ganancia es de espacio en disco y de transferencia, no necesariamente de velocidad. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la informacion disponible; esos detalles corresponden al modelo original de Google, no a esta conversion.

## Capacidades

- Clasificacion zero-shot de imagenes contra conjuntos de etiquetas de texto arbitrarios, sin entrenamiento adicional.
- Recuperacion imagen-texto y text-image mediante similitud en el espacio compartido de ambos codificadores.
- Procesamiento de imagenes a resolucion variable gracias a la atencion NaFlex, sin reescalado fijo obligatorio.
- Extraccion de embeddings visuales y textuales para tareas posteriores (clustering, busqueda semantica, filtrado).
- Integracion directa con el pipeline `zero-shot-image-classification` de Transformers.
- Capacidades generativas: no dispone de ellas; no es un modelo de lenguaje.
- Tool calling, function calling y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes subidas por usuarios contra etiquetas de politica (por ejemplo, "contenido violento", "desnudo", "documento escaneado") sin entrenar un clasificador dedicado, aprovechando la naturaleza zero-shot del modelo.
- Etiquetado automatico de catalogos de e-commerce: asignar categorias a fotos de producto comparando cada imagen con una lista de nombres de categoria en texto, con la ventaja de que anadir una categoria nueva no requiere reentrenar.
- Organizacion de bibliotecas de imagenes y archivos multimedia: generar etiquetas descriptivas y agrupar fotos por similitud semantica usando los embeddings de ambas torres.
- Filtrado previo en pipelines de datos para entrenamiento: descartar o priorizar imagenes de un dataset segun su similitud con descripciones textuales, como paso de curacion antes de entrenar otros modelos.
- Accesibilidad y descripcion asistida: puntuar la coherencia entre una imagen y un texto alternativo candidato, util para validar o sugerir descripciones en sistemas de publicacion.
- Despliegue en entornos con almacenamiento limitado: al ocupar la mitad que el checkpoint original, es adecuado para contenedores, funciones serverless o dispositivos de borde donde el espacio de disco y el tiempo de descarga son criticos.
- Busqueda visual en aplicaciones moviles o web: indexar embeddings de imagenes y consultar por texto, con un modelo de 375 M de parametros que cabe en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, etc.) en la informacion disponible. La model card unicamente reporta pruebas de acuerdo con el checkpoint original de Google:

| Panel | Misma primera etiqueta | Misma primera imagen |
|---|---:|---:|
| COCO (96 fotos de validacion) | 100,0 % | 100,0 % |
| Open Images (32 fotos de validacion, Localized Narratives) | 100,0 % | 100,0 % |

Ademas, el pipeline normal selecciono la misma etiqueta principal en las 12 pruebas de tres etiquetas. El autor advierte que estas comprobaciones miden acuerdo sobre las fotos seleccionadas y que el rendimiento en CPU y en otro hardware quedo fuera de los criterios de publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 375 M de parametros, en FP16 los pesos ocupan aproximadamente 0,75 GB; con activaciones y procesamiento de imagen, un presupuesto de 1,5 a 2,5 GB de VRAM es realista para lotes pequenos, aunque no se han publicado mediciones concretas.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 funcionan sin problema, si bien el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos anos e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: pipeline de Transformers (probado en CPU por el autor), exportacion a ONNX, TorchScript o TensorRT para produccion; vLLM y llama.cpp no aplican porque no es un modelo generativo.
- Latencia y throughput: no disponibles; la model card indica explicitamente que el rendimiento en tiempo de ejecucion no formo parte de los criterios de publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| strangelab/siglip2-base-patch16-naflex-fp16-storage | 375 M | NaFlex (resolucion variable) | Apache 2.0 | Hugging Face | Conversion FP16 del base de Google; misma salida, mitad de espacio |
| google/siglip2-base-patch16-naflex | 375 M | NaFlex (resolucion variable) | Apache 2.0 | Hugging Face | Checkpoint original en precision completa; referencia de calidad |
| google/siglip2-base-patch16-224 | 375 M aprox. | 224x224 fijo | Apache 2.0 | Hugging Face | Variante con resolucion fija, mas simple pero menos flexible |
| openai/clip-vit-base-patch32 | 151 M | 224x224 fijo | MIT | Hugging Face | Alternativa clasica de CLIP, menor y con perdida softmax contrastiva |

La comparacion directa con CLIP no es equivalente en calidad: SigLIP 2 incorpora mejoras de entrenamiento y NaFlex, pero no se dispone de numeros de benchmark en la informacion proporcionada para cuantificar la diferencia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas; solo puntua similitud imagen-texto.
- La conversion a FP16 puede introducir diferencias numericas frente al checkpoint original en casos limite, aunque las pruebas de acuerdo reportadas no las detectaron en la muestra evaluada.
- Las pruebas de equivalencia se limitaron a 96 fotos de COCO, 32 de Open Images y 12 ensayos de tres etiquetas; es una muestra pequena y no cubre dominios especializados (medico, satelital, industrial).
- Riesgo de sesgo heredado del corpus de entrenamiento de SigLIP 2: puede rendir peor en culturas, idiomas o tipos de imagen infrarrepresentados; no se documentan analisis de sesgo en esta ficha.
- Idiomas soportados no documentados; el comportamiento multilingue depende del tokenizador y del entrenamiento original de Google.
- El autor no garantiza rendimiento de latencia ni throughput; no debe asumirse que la version FP16 sea mas rapida que el original.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de Google y de los datasets de evaluacion citados (COCO, Localized Narratives) si se redistribuyen datos derivados.
- El repositorio tiene muy pocas descargas y likes (23 y 0 en el momento de la consulta), por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-fp16-storage
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Revision concreta del base citada por el autor: https://huggingface.co/google/siglip2-base-patch16-naflex/tree/b53b807d3a2d5e2b3911292f2d69e5341cdc064c
- COCO (referencias de evaluacion): https://cocodataset.org/#captions-2015
- Localized Narratives: https://google.github.io/localized-narratives/
