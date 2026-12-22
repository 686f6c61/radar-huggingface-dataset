# tsubu-ai/modernbert-ja-70m-toxicity

## Resumen

`tsubu-ai/modernbert-ja-70m-toxicity` es un clasificador binario de toxicidad en japones (`nontoxic` / `toxic`) afinado a partir del modelo base `sbintuitions/modernbert-ja-70m`. Lo desarrolla el usuario tsubu-ai y esta disenado para dos escenarios: filtrar documentos web largos en corpus de preentrenamiento y moderar publicaciones o comentarios cortos. Al estar basado en ModernBERT, no requiere MeCab ni ningun otro analizador morfologico, lo que simplifica su despliegue en produccion.

Con 70,15 millones de parametros, una ventana de 512 tokens y pesos en safetensors y ONNX, el modelo ocupa 0,6 GB en el repositorio. Su interes practico es la relacion tamano/rendimiento: segun la evaluacion del autor, supera con claridad a clasificadores multilingues de toxicidad en documentos web japoneses siendo 2,5 veces menor que `bert-multilingual` y 8 veces menor que `xlmr-large`. Incluye variantes ONNX fp32 e int8 con latencias de 10,2 y 5,8 ms por texto en CPU (Apple M1 Max), lo que permite moderacion en tiempo real sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 70.151.426 (70,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento; para textos largos, dividir en fragmentos y tomar la puntuacion maxima) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 dinamico (onnxruntime) |
| Idiomas soportados | japones (ja) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors (fp32, 280,6 MB), ONNX fp32 (280,9 MB), ONNX int8 (70,7 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 70,2 M de parametros afinado para clasificacion de secuencias con dos etiquetas (`nontoxic` y `toxic`). Se entreno sobre 5.403 textos (1.477 documentos de LLM-jp Toxicity Dataset y 3.926 publicaciones de textdetox/multilingual_toxicity_dataset, con duplicados eliminados). En LLM-jp, las etiquetas `toxic` y `has_toxic_expression` se mapearon a `toxic`. El entrenamiento fue de 3 epocas, learning rate 5e-5, batch 16, longitud maxima 512 y semilla 0, ejecutado en Apple M1 Max (MPS) con los scripts `train_classifier.py` y `prep.py` para la particion determinista.

La particion de evaluacion reserva un 20% estratificado de cada fuente (semilla 0) que no se uso en entrenamiento. El modelo base `sbintuitions/modernbert-ja-70m` tiene licencia MIT y se distribuye como checkpoint de ModernBERT en japones. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un clasificador y no de un modelo generativo.

## Capacidades

- Clasificacion binaria de toxicidad en japones con etiquetas `nontoxic` y `toxic`.
- Procesamiento de documentos web largos mediante fragmentacion en bloques de hasta 512 tokens y agregacion por puntuacion maxima.
- Moderacion de publicaciones y comentarios cortos.
- Funciona sin analizador morfologico externo (sin MeCab).
- Compatible con `transformers` 4.x y 5.x mediante `pipeline("text-classification")`.
- Inferencia en CPU y en navegador mediante ONNX (Transformers.js no verificado por el autor).
- No predice categorias finas (obsceno, discriminatorio, violento, etc.): solo la etiqueta binaria.
- No dispone de tool calling, modo de razonamiento ni capacidades generativas.

## Casos de uso

- Filtrado de corpus de preentrenamiento: procesar documentos web japoneses por bloques de 512 tokens, calcular la puntuacion `toxic` de cada bloque y descartar el documento si alguno supera el umbral. Es el escenario para el que se entreno con LLM-jp Toxicity Dataset y donde obtiene 0,895 de accuracy frente a 0,689 de `bert-multilingual`.
- Moderacion de comentarios en tiempo real: con la variante ONNX int8 a 5,8 ms por texto en CPU, se puede integrar en el flujo de publicacion de una plataforma para bloquear o marcar contenido antes de que se muestre, sin GPU dedicada.
- Moderacion previa en foros y redes sociales: el modelo devuelve probabilidades cercanas a 0 o 1, de modo que un umbral de 0,9 ofrece precision de 0,912 en documentos y 0,946 en publicaciones cortas, adecuado para revision humana solo de los casos dudosos.
- Clasificacion por lotes en pipelines de datos: al caber en 0,6 GB de repositorio y ejecutarse en CPU, se puede desplegar en contenedores pequenos dentro de un pipeline de limpieza de datasets o de entrenamiento continuo.
- Filtrado de conjuntos de datos de terceros: util para investigadores que quieran depurar datasets japoneses antes de publicarlos o entrenar con ellos, con la ventaja de que no depende de librerias de tokenizacion morfologica.
- Despliegue en navegador o en el cliente: la variante ONNX int8 de 70,7 MB permite cargar el modelo en Transformers.js para prefiltrar contenido en el propio navegador (no verificado por el autor).
- Clasificacion en entornos con restricciones de memoria: la cuantizacion int8 reduce el tamano a un cuarto del fp32 manteniendo 0,905 y 0,916 de accuracy en los dos conjuntos de prueba.

## Benchmarks y rendimiento

Evaluacion sobre el 20% reservado de cada fuente, con los mismos ficheros de prueba para todos los modelos:

| Modelo | Parametros | LLM-jp docs acc / F1-macro | textdetox ja acc / F1-macro | CPU ms/texto |
|---|---|---|---|---|
| `tsubu-ai/modernbert-ja-70m-toxicity` | 70,2 M | 0,895 / 0,893 | 0,914 / 0,914 | 108,7 |
| `tsubu-ai/modernbert-ja-130m-toxicity` | 132,4 M | 0,924 / 0,924 | 0,910 / 0,910 | 314,6 |
| `textdetox/bert-multilingual-toxicity-classifier` | 177,9 M | 0,689 / 0,687 | 0,935 / 0,935 | 574,9 |
| `textdetox/xlmr-large-toxicity-classifier-v2` | 559,9 M | 0,778 / 0,777 | 0,965 / 0,965 | 805,8 |

Notas del autor: los 370 documentos de LLM-jp son de la particion no vista, pero el modelo se entreno con el otro 80% del dataset, por lo que parte de la diferencia es in-domain; los modelos textdetox se entrenaron con textdetox/multilingual_toxicity_dataset, por lo que su resultado en esa fuente es optimista. Los tiempos de CPU son de batch 1, 50 textos cortos, PyTorch en Apple M1 Max; solo son comparables entre si.

Rendimiento por variante de formato (mismos ficheros de prueba, batch 1, Apple M1 Max tras un calentamiento):

| Variante | Fichero | LLM-jp docs acc | textdetox ja acc | CPU ms/texto |
|---|---|---|---|---|
| PyTorch fp32 | `model.safetensors` (280,6 MB) | 0,895 | 0,914 | 25,2 |
| ONNX fp32 | `onnx/model.onnx` (280,9 MB) | 0,895 | 0,914 | 10,2 |
| ONNX int8 | `onnx/model_quantized.onnx` (70,7 MB) | 0,905 | 0,916 | 5,8 |

Precision y recall de `toxic` segun umbral (pesos PyTorch):

| Umbral | LLM-jp docs precision | LLM-jp docs recall | textdetox ja precision | textdetox ja recall |
|---|---|---|---|---|
| 0,1 | 0,879 | 0,927 | 0,919 | 0,902 |
| 0,3 | 0,883 | 0,915 | 0,930 | 0,900 |
| 0,5 | 0,884 | 0,879 | 0,937 | 0,892 |
| 0,7 | 0,906 | 0,879 | 0,941 | 0,886 |
| 0,9 | 0,912 | 0,879 | 0,946 | 0,878 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos fp32 ocupan 280,6 MB y la variante ONNX int8 70,7 MB, por lo que cabe en cualquier equipo con CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo documenta ejecucion en CPU (Apple M1 Max).
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1 GB de memoria libre puede cargar los pesos fp32; la variante int8 reduce el requisito a menos de 200 MB.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `optimum-onnx` con `onnxruntime` (`ORTModelForSequenceClassification`), Transformers.js en navegador (no verificado por el autor) y text-embeddings-inference segun los tags del Hub.
- Latencia y throughput: 25,2 ms/texto en PyTorch fp32, 10,2 ms/texto en ONNX fp32 y 5,8 ms/texto en ONNX int8, en batch 1 sobre Apple M1 Max. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LLM-jp docs acc | textdetox ja acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tsubu-ai/modernbert-ja-70m-toxicity` | 70,2 M | 512 | 0,895 | 0,914 | OpenRAIL++ | Hugging Face |
| `tsubu-ai/modernbert-ja-130m-toxicity` | 132,4 M | 512 | 0,924 | 0,910 | no disponible | Hugging Face |
| `textdetox/bert-multilingual-toxicity-classifier` | 177,9 M | no disponible | 0,689 | 0,935 | no disponible | Hugging Face |
| `textdetox/xlmr-large-toxicity-classifier-v2` | 559,9 M | no disponible | 0,778 | 0,965 | no disponible | Hugging Face |

La comparativa se limita a los cuatro modelos incluidos en la evaluacion del autor. Frente a los clasificadores multilingues de textdetox, el modelo de 70 M gana en documentos web japoneses (0,895 frente a 0,689 y 0,778) y queda ligeramente por detras en publicaciones cortas (0,914 frente a 0,935 y 0,965), donde los modelos textdetox estan entrenados con esa misma fuente. Frente a la variante de 130 M del mismo autor, pierde 0,029 puntos en documentos y gana 0,004 en publicaciones cortas, con un coste de CPU tres veces menor.

## Limitaciones y advertencias

- Insultos cortos y directos sin palabras malsonantes pueden escaparse: el ejemplo 「お前みたいなやつは消えろ」 se clasifica como `nontoxic` en el modelo de 70 M y en el ONNX int8 de 130 M, aunque el PyTorch de 130 M le asigna 0,85 a `toxic`.
- Conjunto de entrenamiento pequeno (5.403 textos): se esperan errores en jerga, sarcasmo y dominios ausentes de los datos, como chats de videojuegos o codigo.
- La etiqueta `toxic` sigue la definicion de los dos datasets de origen (obsceno, discriminatorio, violento, ilegal, difamacion de personas o empresas, etc.); no es una valoracion legal y en moderacion de alto impacto requiere revision humana.
- No predice categorias finas: solo devuelve `toxic` o `nontoxic`.
- La mayoria de puntuaciones estan cerca de 0 o 1, por lo que ajustar el umbral apenas recupera textos que el modelo falla con confianza.
- Los textos superiores a 512 tokens se truncan; es necesario fragmentar y agregar manualmente.
- Licencia OpenRAIL++ heredada de textdetox/multilingual_toxicity_dataset: aplican sus restricciones de uso, que deben revisarse antes de un despliegue comercial.
- El rendimiento en navegador con Transformers.js no ha sido verificado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-70m-toxicity
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset LLM-jp Toxicity: https://huggingface.co/datasets/p1atdev/LLM-jp-Toxicity-Dataset
- Dataset textdetox multilingue: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
