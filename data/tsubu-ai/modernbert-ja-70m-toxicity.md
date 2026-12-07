# tsubu-ai/modernbert-ja-70m-toxicity

## Resumen

modernbert-ja-70m-toxicity es un clasificador binario de toxicidad para japonés desarrollado por tsubu-ai, obtenido mediante fine-tuning del modelo base sbintuitions/modernbert-ja-70m. Su función es etiquetar textos en japonés como `nontoxic` o `toxic`, y está diseñado para dos escenarios diferenciados: el filtrado de documentos web largos (por ejemplo, la limpieza de un corpus de preentrenamiento) y la moderación de publicaciones y comentarios cortos. Con 70,15 millones de parámetros y un repositorio de 0,6 GB, es un modelo compacto que no requiere analizadores morfológicos como MeCab.

La propuesta de valor del modelo es su relación entre tamaño y rendimiento en documentos web japoneses. Frente a clasificadores multilingües mucho mayores, como textdetox/bert-multilingual-toxicity-classifier (177,9 M) o textdetox/xlmr-large-toxicity-classifier-v2 (559,9 M), el modelo de 70 M obtiene una precisión claramente superior en el conjunto de documentos de LLM-jp (0,895 frente a 0,689 y 0,778), siendo entre 2,5 y 8 veces más pequeño. Además, se distribuye también en formato ONNX con cuantización int8 dinámica, lo que permite su ejecución en CPU y, potencialmente, en navegador.

El modelo se publica bajo licencia OpenRAIL++, heredada del dataset textdetox/multilingual_toxicity_dataset, con las restricciones de uso que esta implica. Está pensado como una pieza de infraestructura para pipelines de curación de datos y sistemas de moderación, no como un dictamen legal, y su autor recomienda revisión humana en contextos de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), fine-tuning para clasificación de secuencias |
| Parametros totales | 70.151.426 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (documentos más largos se truncan o se dividen en fragmentos) |
| Tipos de cuantizacion | fp32 (PyTorch y ONNX) e int8 dinámica (ONNX) |
| Idiomas soportados | japonés (ja) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-70m, un encoder ModernBERT adaptado al japonés, y se fine-tunea como clasificador binario de secuencias. El entrenamiento se realizó sobre 5.403 textos: 1.477 documentos del LLM-jp Toxicity Dataset y 3.926 publicaciones del textdetox/multilingual_toxicity_dataset, tras eliminar duplicados. En el caso de LLM-jp, las etiquetas `toxic` y `has_toxic_expression` se mapearon a la clase `toxic`. El proceso consistió en 3 épocas, tasa de aprendizaje 5e-5, tamaño de lote 16, longitud máxima de 512 tokens y semilla 0, ejecutado en una Apple M1 Max con MPS. La división de datos es determinista y se documenta mediante los scripts `train_classifier.py` y `prep.py`.

No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador. La innovación práctica principal no está en la arquitectura sino en el empaquetado: además de los pesos PyTorch en safetensors, se ofrece una versión ONNX con cuantización int8 dinámica que reduce el tamaño de 280,9 MB a 70,7 MB y mejora tanto la precisión medida como la latencia en CPU, lo que facilita el despliegue en entornos sin GPU.

## Capacidades

- Clasificación binaria de toxicidad en japonés, con etiquetas `nontoxic` y `toxic`.
- Procesamiento de documentos web largos mediante truncamiento a 512 tokens o fragmentación en trozos con agregación por puntuación máxima.
- Procesamiento de publicaciones y comentarios cortos para moderación.
- No requiere analizador morfológico externo (MeCab u otros), lo que simplifica el pipeline.
- Compatible con la librería transformers 4.x y 5.x mediante `pipeline("text-classification")`.
- Exportación ONNX para inferencia en CPU y uso potencial en navegador con Transformers.js (no verificado por el autor).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No predice categorías específicas de toxicidad (obsceno, discriminatorio, violento, etc.); solo la etiqueta binaria.

## Casos de uso

- Limpieza de corpus de preentrenamiento en japonés: el modelo puede puntuar documentos web antes de incorporarlos a un dataset de entrenamiento, descartando aquellos con contenido tóxico. Su buena precisión en documentos de LLM-jp (0,895) y su tamaño reducido lo hacen adecuado para procesar grandes volúmenes en CPU.
- Moderación de comentarios en foros y redes sociales: con inferencia ONNX int8 a aproximadamente 5,8 ms por texto en CPU (Apple M1 Max, lote de 1), puede integrarse en un servicio de moderación en tiempo casi real sin necesidad de GPU.
- Filtrado previo en pipelines de anotación humana: el clasificador actúa como primera pasada para priorizar los textos que requieren revisión manual, reduciendo el coste de moderación en comunidades japonesas.
- Análisis de toxicidad en investigación social: permite medir la prevalencia de contenido tóxico en corpus de comentarios o publicaciones japonesas, con la advertencia de que la definición de toxicidad sigue la de los datasets de origen.
- Despliegue en el navegador o en el borde: la versión ONNX cuantizada de 70,7 MB puede cargarse en aplicaciones web mediante Transformers.js para filtrar contenido generado por el usuario antes de enviarlo al servidor (el autor no lo ha probado).
- Prototipado rápido y evaluación de modelos: al ser un modelo pequeño y con licencia permisiva con restricciones, sirve como línea base para comparar clasificadores de toxicidad en japonés antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los resultados proceden de un 20 % reservado de cada fuente (estratificado, semilla 0, nunca visto en entrenamiento). Los mismos ficheros de test se usaron para todos los modelos.

| Modelo | Parametros | LLM-jp docs acc / F1-macro | textdetox ja acc / F1-macro | CPU ms/texto |
|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-toxicity (este) | 70,2 M | 0,895 / 0,893 | 0,914 / 0,914 | 108,7 |
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4 M | 0,924 / 0,924 | 0,910 / 0,910 | 314,6 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9 M | 0,689 / 0,687 | 0,935 / 0,935 | 574,9 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9 M | 0,778 / 0,777 | 0,965 / 0,965 | 805,8 |

El autor advierte de que este modelo se entrenó con el 80 % restante del dataset LLM-jp, mientras que los modelos textdetox no, por lo que parte de la diferencia en esa columna se debe a entrenamiento en dominio. En textdetox ja, los modelos textdetox sí se entrenaron con ese dataset (probablemente incluyendo esas filas), por lo que sus puntuaciones ahí son optimistas.

Rendimiento de las variantes de inferencia (mismos ficheros de test, Apple M1 Max, lote de 1, tras un calentamiento):

| Variante | Fichero | LLM-jp docs acc | textdetox ja acc | CPU ms/texto |
|---|---|---|---|---|
| PyTorch fp32 | model.safetensors (280,6 MB) | 0,895 | 0,914 | 25,2 |
| ONNX fp32 | onnx/model.onnx (280,9 MB) | 0,895 | 0,914 | 10,2 |
| ONNX int8 | onnx/model_quantized.onnx (70,7 MB) | 0,905 | 0,916 | 5,8 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los pesos (280,6 MB) más activaciones; en la práctica cabe en cualquier GPU consumer, incluso integrada.
- GPU recomendadas: no requiere GPU. Cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, ONNX Runtime mediante optimum-onnx, y Transformers.js en navegador (no verificado por el autor). También es compatible con text-embeddings-inference según los tags del repositorio.
- Latencia y throughput: en CPU Apple M1 Max, lote de 1, aproximadamente 25,2 ms por texto en PyTorch fp32, 10,2 ms en ONNX fp32 y 5,8 ms en ONNX int8. No se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LLM-jp docs acc | textdetox ja acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2 M | 512 | 0,895 | 0,914 | OpenRAIL++ | Hugging Face, ONNX |
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4 M | 512 | 0,924 | 0,910 | no disponible en la información | Hugging Face |
| textdetox/bert-multilingual-toxicity-classifier | 177,9 M | no disponible | 0,689 | 0,935 | no disponible en la información | Hugging Face |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9 M | no disponible | 0,778 | 0,965 | no disponible en la información | Hugging Face |

La comparativa muestra que el modelo de 70 M sacrifica algo de precisión en documentos LLM-jp frente a su hermano de 130 M (0,895 frente a 0,924) a cambio de ser casi la mitad de tamaño y unas tres veces más rápido en CPU. Frente a los clasificadores multilingües, es claramente superior en documentos web japoneses y competitivo en publicaciones cortas, con un tamaño mucho menor. La columna de contexto de los modelos textdetox no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Puede pasar por alto insultos cortos y directos sin términos despectivos explícitos. Ejemplo documentado: 「お前みたいなやつは消えろ」 se clasifica como `nontoxic` por el modelo de 70 M y por el fichero ONNX int8 del de 130 M (el de 130 M en PyTorch lo clasifica como `toxic` con 0,85). Para moderar comentarios cortos, conviene validar con datos propios y considerar un umbral más bajo.
- El conjunto de entrenamiento es pequeño (5.403 textos), por lo que se esperan errores en jerga, sarcasmo y dominios no representados (chats de videojuegos, código, etc.).
- La etiqueta `toxic` sigue las definiciones de los dos datasets de origen (obsceno, discriminatorio, violento, ilegal, difamación de personas o empresas, etc.); no constituye un juicio legal. En moderación de alto riesgo debe haber revisión humana.
- No predice categorías específicas de toxicidad; solo la etiqueta binaria.
- El modelo está entrenado únicamente para japonés; no se debe esperar buen rendimiento en otros idiomas.
- Los documentos largos se truncan a 512 tokens en entrenamiento; para textos más largos hay que dividir en fragmentos y agregar la puntuación máxima, lo que puede omitir toxicidad distribuida a lo largo del documento.
- La licencia OpenRAIL++ impone restricciones de uso heredadas del dataset textdetox/multilingual_toxicity_dataset; es necesario revisarlas antes de un uso comercial.
- Las puntuaciones de los modelos textdetox en textdetox ja son optimistas según el propio autor, por lo que las comparaciones deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-70m-toxicity
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset LLM-jp Toxicity: https://huggingface.co/datasets/p1atdev/LLM-jp-Toxicity-Dataset
- Dataset textdetox multilingüe: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
