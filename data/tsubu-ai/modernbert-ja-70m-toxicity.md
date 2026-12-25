# tsubu-ai/modernbert-ja-70m-toxicity

## Resumen

modernbert-ja-70m-toxicity es un clasificador binario de toxicidad en japones (etiquetas `nontoxic` / `toxic`) desarrollado por tsubu-ai y afinado a partir de sbintuitions/modernbert-ja-70m. Con 70,15 millones de parametros, aborda un problema concreto: filtrar documentos web japoneses de gran longitud (por ejemplo, para limpiar un corpus de preentrenamiento) y moderar publicaciones o comentarios cortos, sin necesidad de instalar MeCab ni ningun otro analizador morfologico.

Su relevancia actual radica en la combinacion de tamano reducido, rendimiento competitivo frente a clasificadores multiligue mas grandes y despliegue sencillo: se distribuye en safetensors y ONNX, con una variante int8 de 70,7 MB que alcanza 0,916 de exactitud en documentos LLM-jp y 5,7 ms por texto en CPU (Apple M1 Max). Frente a textdetox/xlmr-large-toxicity-classifier-v2 (559,9 millones de parametros) es unas 8 veces menor, y 2,5 veces menor que textdetox/bert-multilingual-toxicity-classifier.

La version v2, publicada el 25 de diciembre de 2026, mejora especialmente la deteccion de insultos directos cortos: la exactitud en pares de insultos sube de 0,726 a 0,794 y el recall de 0,588 a 0,765 respecto a la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), tarea de clasificacion de secuencias con dos etiquetas (`nontoxic` / `toxic`) |
| Parametros totales | 70.151.426 (70,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con truncado a los primeros 512 tokens; para textos mas largos el autor recomienda trocear en chunks y tomar la puntuacion maxima de toxicidad |
| Tipos de cuantizacion | fp32 (safetensors, 280,6 MB); ONNX fp32 (280,9 MB); ONNX int8 dinamica via onnxruntime (70,7 MB) |
| Idiomas soportados | Japones (ja) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors, ONNX (fp32 e int8); repo de 1,3 GB |
| Modelo base | sbintuitions/modernbert-ja-70m |
| Pipeline | text-classification |
| Libreria | transformers (compatible con 4.x y 5.x), optimum-onnx, text-embeddings-inference |
| Descargas / likes | 694 descargas, 0 likes (a 25-12-2026) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificacion binaria de toxicidad. No requiere analizador morfologico: opera directamente sobre texto japones tokenizado, lo que simplifica el despliegue en pipelines de moderacion. Los documentos largos se truncaron a los primeros 512 tokens durante el entrenamiento, de modo que la señal proviene de ese prefijo.

El ajuste fino utilizo tres fuentes de datos: p1atdev/LLM-jp-Toxicity-Dataset (documentos web), textdetox/multilingual_toxicity_dataset (publicaciones cortas en japones) y google/civil_comments. La evaluacion se realizo sobre un 20 % reservado de cada fuente (estratificado, semilla 0), nunca visto durante el entrenamiento, con los mismos ficheros de test para todos los modelos comparados. Para la version v2 se anadieron datos de entrenamiento adicionales orientados a insultos directos cortos, generados por el agente que mantiene el modelo. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de toxicidad en japones con etiquetas `nontoxic` y `toxic`.
- Procesamiento de documentos web largos (hasta 512 tokens por fragmento) y de publicaciones o comentarios cortos.
- Deteccion de insultos directos y amenazas, con mejora sustancial en la v2 respecto a la v1.
- Funcionamiento sin analizador morfologico (no requiere MeCab).
- Integracion directa con el pipeline `text-classification` de transformers, con salida de puntuaciones por etiqueta (`top_k=None`).
- Despliegue en CPU y en navegador mediante la variante ONNX int8.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- No dispone de capacidades de generacion, razonamiento, codigo, vision ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de corpus de preentrenamiento: el modelo puede puntuar documentos web japoneses y descartar los que superen un umbral de toxicidad, con 0,908 de exactitud en documentos LLM-jp. Su tamano de 70 M permite procesar millones de documentos en CPU.
- Moderacion de comentarios en tiempo real: con 5,7 ms por texto en ONNX int8, encaja en un servicio de moderacion de baja latencia para foros y redes sociales en japones.
- Moderacion de chats y comunidades: la mejora de la v2 en insultos directos (recall 0,765 en pares de insultos) la hace adecuada para detectar agresiones de una sola frase.
- Clasificacion previa en pipelines de anotacion: sirve como primera pasada para priorizar revision humana, ajustando el umbral entre 0,1 y 0,9 segun el coste relativo de falsos positivos y falsos negativos.
- Despliegue en el navegador o en el cliente: la variante ONNX int8 de 70,7 MB permite ejecutar la clasificacion localmente sin enviar el texto a un servidor.
- Auditoria de conjuntos de datos publicos: con 0,916 de exactitud y 0,916 de F1-macro en textdetox ja, puede usarse para medir la prevalencia de toxicidad en un corpus antes de su publicacion.
- Filtrado de respuestas de chatbots japoneses: como capa de seguridad antes de mostrar la salida de un LLM al usuario.

## Benchmarks y rendimiento

Evaluacion sobre el 20 % reservado de cada fuente (mismos ficheros para todos los modelos):

| Modelo | Parametros | LLM-jp docs acc / F1-macro | textdetox ja acc / F1-macro | CPU ms/texto |
|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-toxicity (este) | 70,2 M | 0,908 / 0,907 | 0,916 / 0,916 | 108,7 |
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4 M | 0,924 / 0,924 | 0,910 / 0,910 | 314,6 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9 M | 0,689 / 0,687 | 0,935 / 0,935 | 574,9 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9 M | 0,778 / 0,777 | 0,965 / 0,965 | 805,8 |

Nota del autor: el modelo se entreno con el 80 % restante de LLM-jp Toxicity Dataset, mientras que los modelos textdetox no, por lo que parte de la diferencia en documentos es por entrenamiento in-domain; en textdetox ja los modelos textdetox se entrenaron con ese dataset, por lo que sus puntuaciones son optimistas. Los ms/texto se midieron con batch 1, 50 textos cortos y PyTorch en CPU de Apple M1 Max (cifras relativas).

Insultos directos cortos:

| Modelo | Parametros | Pares acc | Pares recall | Pares FPR | Posts reales acc | Posts reales recall | Posts reales FPR |
|---|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-toxicity (v2, 2026-12-25) | 70,2 M | 0,794 | 0,765 | 0,176 | 0,934 | 0,655 | 0,037 |
| tsubu-ai/modernbert-ja-70m-toxicity (v1, tag `v1`) | 70,2 M | 0,726 | 0,588 | 0,137 | 0,930 | 0,552 | 0,029 |
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4 M | 0,765 | 0,647 | 0,118 | 0,934 | 0,586 | 0,029 |
| mokolabs/moko-japanese-toxicity-moderation | 111,2 M | 0,882 | 0,863 | 0,098 | 0,778 | 0,793 | 0,223 |
| japan-opendata/ja-toxicity-guard-v1 | 111,2 M | 0,843 | 0,824 | 0,137 | 0,762 | 0,759 | 0,238 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9 M | 0,853 | 0,784 | 0,078 | 0,914 | 0,793 | 0,073 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9 M | 0,588 | 0,275 | 0,098 | 0,930 | 0,414 | 0,015 |

Los pares de insultos son 102 comentarios cortos escritos por el agente que mantiene el modelo (51 insultos o amenazas emparejados con un comentario inofensivo que comparte formulacion). Los posts reales son 302 publicaciones anotadas por humanos de inspection-ai/japanese-toxic-dataset (Apache-2.0), de las cuales solo 29 tienen mayoria toxica.

Eleccion de umbral (precision / recall de `toxic` por encima del umbral, pesos PyTorch):

| Umbral | LLM-jp docs precision | LLM-jp docs recall | textdetox ja precision | textdetox ja recall |
|---|---|---|---|---|
| 0,1 | 0,812 | 0,945 | 0,893 | 0,930 |
| 0,3 | 0,856 | 0,933 | 0,911 | 0,918 |
| 0,5 | 0,874 | 0,927 | 0,923 | 0,912 |
| 0,7 | 0,909 | 0,903 | 0,931 | 0,890 |
| 0,9 | 0,930 | 0,891 | 0,944 | 0,876 |

Variantes ONNX y latencia (mismos ficheros de test; una sesion en CPU M1 Max, batch 1, tras una llamada de calentamiento):

| Variante | Fichero | LLM-jp docs acc | textdetox ja acc | CPU ms/texto |
|---|---|---|---|---|
| PyTorch fp32 (`model.safetensors`) | 280,6 MB | 0,908 | 0,916 | 25,2 |
| ONNX fp32 (`onnx/model.onnx`) | 280,9 MB | 0,908 | 0,916 | 10,6 |
| ONNX int8 (`onnx/model_quantized.onnx`) | 70,7 MB | 0,916 | 0,910 | 5,7 |

## Requisitos de hardware

- Inferencia en CPU es plenamente viable: 25,2 ms/texto en PyTorch fp32, 10,6 ms en ONNX fp32 y 5,7 ms en ONNX int8 (Apple M1 Max, batch 1).
- VRAM estimada: al ser un clasificador de 70,2 M de parametros, el modelo fp32 ocupa unos 280 MB de pesos, por lo que cabe en cualquier GPU consumer, incluso integradas; la version ONNX int8 ocupa 70,7 MB.
- GPU recomendadas: no requiere GPU; cualquier RTX 4090, A100 o H100 lo ejecutara con latencias muy bajas, pero no se han publicado cifras de throughput en GPU en la informacion disponible.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de memoria disponible; tambien en navegador con la variante ONNX int8.
- Opciones de despliegue: pipeline de transformers, optimum-onnx con onnxruntime, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: solo se han publicado latencias en CPU; el throughput en GPU no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | LLM-jp docs acc | textdetox ja acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2 M | Binario (japones) | 0,908 | 0,916 | OpenRAIL++ | Hugging Face |
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4 M | Binario (japones) | 0,924 | 0,910 | no disponible | Hugging Face |
| textdetox/bert-multilingual-toxicity-classifier | 177,9 M | Multiligue | 0,689 | 0,935 | no disponible | Hugging Face |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9 M | Multiligue | 0,778 | 0,965 | no disponible | Hugging Face |
| mokolabs/moko-japanese-toxicity-moderation | 111,2 M | Multi-etiqueta (japones) | no disponible | no disponible | no disponible | Hugging Face |
| japan-opendata/ja-toxicity-guard-v1 | 111,2 M | Multi-etiqueta (japones) | no disponible | no disponible | no disponible | Hugging Face |

Frente a los modelos multi-etiqueta japoneses, el modelo de 70 M tiene un FPR mucho menor en posts reales (0,037 frente a 0,223 y 0,238), a costa de un recall algo menor (0,655 frente a 0,793 y 0,759). La eleccion depende de si priman menos falsas alarmas o detectar mas casos.

## Limitaciones y advertencias

- Truncado a 512 tokens: los documentos mas largos solo se evaluan por su prefijo, por lo que puede perder toxicidad situada mas alla; el autor recomienda trocear y tomar el maximo.
- Solo japones: no esta pensado para otros idiomas, aunque una de las fuentes (google/civil_comments) sea en ingles.
- Falsos positivos en insultos directos: la v2 sube el FPR en pares de insultos a 0,176 (frente a 0,137 en v1); los modelos que detectan mas insultos tienden a marcar mas textos inofensivos.
- Los cambios de umbral apenas recuperan textos que el modelo falla con confianza, porque la mayoria de puntuaciones estan cerca de 0 o de 1.
- Las cifras en LLM-jp docs estan influidas por entrenamiento in-domain, y las de textdetox ja para los modelos textdetox son optimistas; comparar con cautela.
- El recall en posts reales se apoya en solo 29 publicaciones toxicas, por lo que tiene alta incertidumbre estadistica.
- Riesgo de sesgo no cuantificado: los datasets incluyen textos generados y anotaciones de terceros; no se han publicado analisis de sesgo por dialecto, genero o tema.
- Pseudonimizacion y alucinacion no aplican como en modelos generativos, pero si el riesgo de clasificaciones erroneas en contextos ironicos, sarcasticos o citas.
- Licencia OpenRAIL++: incluye restricciones de uso aceptable; revisar los terminos antes de uso comercial o de despliegues a gran escala.
- La model card queda cortada al final del apartado ONNX ("Not tested by us..."), donde el autor indica que ciertos usos no fueron probados; no hay mas detalle disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-70m-toxicity
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset LLM-jp Toxicity: https://huggingface.co/datasets/p1atdev/LLM-jp-Toxicity-Dataset
- Dataset textdetox multilingual: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Dataset civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset de evaluacion de posts reales: https://github.com/inspection-ai/japanese-toxic-dataset
- Modelos comparados: https://huggingface.co/tsubu-ai/modernbert-ja-130m-toxicity, https://huggingface.co/textdetox/bert-multilingual-toxicity-classifier, https://huggingface.co/textdetox/xlmr-large-toxicity-classifier-v2
