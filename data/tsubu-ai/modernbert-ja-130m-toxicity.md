# tsubu-ai/modernbert-ja-130m-toxicity

## Resumen

`tsubu-ai/modernbert-ja-130m-toxicity` es un clasificador binario de toxicidad en japones (`toxic` / `nontoxic`) obtenido mediante fine-tuning de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT de 132,4 millones de parametros. Lo publica el usuario tsubu-ai y esta pensado para dos escenarios: el filtrado de documentos web largos en corpus de preentrenamiento y la moderacion de publicaciones y comentarios cortos. No requiere MeCab ni ningun otro analizador morfologico, lo que simplifica su despliegue en pipelines de datos y servicios de moderacion.

Su relevancia practica esta en el rendimiento sobre japones frente a clasificadores multilingues genericos: con 132,4M de parametros alcanza 0,924 de exactitud y F1-macro en documentos web de LLM-jp, frente a 0,689 de `textdetox/bert-multilingual-toxicity-classifier` (177,9M) y 0,778 de `textdetox/xlmr-large-toxicity-classifier-v2` (559,9M), aunque parte de esa diferencia se explica por entrenamiento in-domain. Ademas incluye variantes ONNX (fp32 e int8 dinamica) que reducen el archivo a 133,2 MB y bajan la latencia en CPU a 11,1 ms por texto.

La ficha se basa en la model card y los metadatos del Hub; no hay informacion adicional de busqueda web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuned para clasificacion de secuencias |
| Parametros totales | 132.404.226 (132,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (los textos largos se truncan a los primeros 512 tokens) |
| Tipos de cuantizacion | ONNX int8 dinamica (`onnx/model_quantized.onnx`); fp32 en PyTorch y ONNX |
| Idiomas soportados | Japones (ja) |
| Licencia | OpenRAIL++ (pesos); modelo base MIT; datos LLM-jp CC BY 4.0 y textdetox OpenRAIL++ |
| Formato de pesos | safetensors (PyTorch) y ONNX (`model.onnx`, `model_quantized.onnx`) |
| Tarea | text-classification (clasificacion binaria: `nontoxic` / `toxic`) |
| Tamano del repositorio | 1,2 GB |
| Modelo base | sbintuitions/modernbert-ja-130m |
| Libreria | transformers (compatible con 4.x y 5.x) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 130M preentrenado en japones por SB Intuitions y reentrenado como cabeza de clasificacion binaria. Al ser un encoder bidireccional, no genera texto: produce una puntuacion de toxicidad por secuencia. La tokenizacion no necesita analizador morfologico, lo que elimina una dependencia habitual en pipelines japoneses basados en MeCab.

El fine-tuning se hizo sobre 5.403 textos: 1.477 documentos de `p1atdev/LLM-jp-Toxicity-Dataset` (mapeando las etiquetas `toxic` y `has_toxic_expression` a `toxic`) y 3.926 publicaciones de `textdetox/multilingual_toxicity_dataset` en japones, con duplicados eliminados. Se entrenaron 3 epocas con learning rate 5e-5, batch 16, longitud maxima 512 y semilla 0, en una Apple M1 Max con backend MPS. El split es determinista (20% estratificado por fuente, semilla 0, nunca visto en entrenamiento) y los scripts `train_classifier.py` y `prep.py` se mencionan en la model card.

## Capacidades

- Clasificacion binaria de toxicidad en japones con etiquetas `toxic` y `nontoxic`.
- Procesamiento de documentos web largos (hasta 512 tokens por fragmento; para textos mayores se recomienda trocear y tomar la puntuacion maxima de toxicidad).
- Procesamiento de publicaciones y comentarios cortos para moderacion.
- Funciona sin analizador morfologico (no requiere MeCab).
- Inferencia en CPU, GPU o navegador mediante ONNX y Transformers.js (esta ultima no probada por el autor).
- Compatible con `text-embeddings-inference` y endpoints compatibles segun los tags del Hub.
- No predice categorias finas (obsceno, discriminatorio, violento, etc.): solo binario.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un clasificador.

## Casos de uso

- Limpieza de corpus de preentrenamiento en japones: aplicar el clasificador a documentos web antes de incorporarlos a un dataset de entrenamiento, descartando aquellos con puntuacion `toxic` alta. La ventana de 512 tokens obliga a trocear documentos largos y agregar por maximo.
- Moderacion de comentarios en plataformas japonesas: clasificar publicaciones cortas en tiempo real con la variante ONNX int8 (11,1 ms por texto en CPU), lo que permite procesar cientos de textos por segundo en un solo hilo.
- Filtrado previo a revision humana en foros y comunidades: usar un umbral alto (por ejemplo 0,9) para derivar solo los casos mas claros a revision, reduciendo la carga manual.
- Deteccion de toxicidad en datos de entrenamiento de asistentes conversacionales en japones: eliminar turnos ofensivos antes de construir datasets de SFT o RLHF.
- Analisis retrospectivo de contenido almacenado: reprocesar historicos de comentarios en lotes con ONNX fp32 (20,7 ms por texto en CPU) para auditar incidentes.
- Clasificacion en el navegador mediante Transformers.js: moderar formularios o chats en cliente sin enviar el texto a un servidor, usando el archivo int8 (el autor no lo ha probado en navegador).
- Pipeline de anonimizacion o curacion de datos para investigacion en ciencias sociales: etiquetar corpus japoneses de forma reproducible con un modelo pequeno y de licencia abierta.

## Benchmarks y rendimiento

Evaluacion sobre el 20% reservado de cada fuente (mismo conjunto de test para todos los modelos):

| Modelo | Parametros | LLM-jp docs acc / F1-macro | textdetox ja acc / F1-macro | CPU ms/texto |
|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4M | 0,924 / 0,924 | 0,910 / 0,910 | 314,6 |
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2M | 0,895 / 0,893 | 0,914 / 0,914 | 108,7 |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | 0,689 / 0,687 | 0,935 / 0,935 | 574,9 |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | 0,778 / 0,777 | 0,965 / 0,965 | 805,8 |

Notas del autor: en LLM-jp docs este modelo se entreno con el 80% restante del dataset, mientras que los modelos textdetox no, por lo que parte de la diferencia es in-domain. En textdetox ja los modelos textdetox se entrenaron con ese dataset (probablemente incluyendo esas filas), por lo que sus cifras son optimistas. Los tiempos en CPU se midieron con batch 1, 50 textos cortos y PyTorch en Apple M1 Max; son solo relativos.

Precision y recall de `toxic` segun umbral (pesos PyTorch, mismos conjuntos de test):

| Umbral | LLM-jp docs precision | LLM-jp docs recall | textdetox ja precision | textdetox ja recall |
|---|---|---|---|---|
| 0,1 | 0,873 | 0,958 | 0,905 | 0,918 |
| 0,3 | 0,891 | 0,939 | 0,909 | 0,914 |
| 0,5 | 0,896 | 0,939 | 0,915 | 0,908 |
| 0,7 | 0,899 | 0,921 | 0,922 | 0,904 |
| 0,9 | 0,898 | 0,909 | 0,937 | 0,894 |

Comparativa de variantes ONNX y PyTorch (Apple M1 Max, batch 1, tras un warm-up):

| Variante | Archivo | LLM-jp docs acc | textdetox ja acc | CPU ms/texto |
|---|---|---|---|---|
| PyTorch fp32 (`model.safetensors`) | 529,6 MB | 0,924 | 0,910 | 66,1 |
| ONNX fp32 (`onnx/model.onnx`) | 530,1 MB | 0,924 | 0,910 | 20,7 |
| ONNX int8 (`onnx/model_quantized.onnx`) | 133,2 MB | 0,927 | 0,917 | 11,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fp32 ocupa unos 530 MB de pesos; en GPU el consumo total con overhead de runtime se situa en torno a 1-2 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no hay recomendaciones publicadas; al ser un encoder de 132M, cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente y el modelo cabe tambien en GPU integradas.
- Cabe en GPU consumer y en CPU: si, sin problema. El autor mide inferencia en CPU Apple M1 Max (66,1 ms por texto en PyTorch fp32, 20,7 ms en ONNX fp32, 11,1 ms en ONNX int8).
- Opciones de despliegue: `transformers` pipeline, `optimum-onnx` con `onnxruntime`, Transformers.js (no probado por el autor), y los tags del Hub indican compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- Latencia y throughput estimados: 314,6 ms por texto en la tabla comparativa (medicion distinta a la de la tabla ONNX, con 50 textos cortos y batch 1); con ONNX int8, 11,1 ms por texto en CPU. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LLM-jp docs acc | textdetox ja acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-130m-toxicity | 132,4M | 512 tokens | 0,924 | 0,910 | OpenRAIL++ | Hugging Face, ONNX incluido |
| tsubu-ai/modernbert-ja-70m-toxicity | 70,2M | 512 tokens | 0,895 | 0,914 | no disponible en la informacion | Hugging Face |
| textdetox/bert-multilingual-toxicity-classifier | 177,9M | no disponible | 0,689 | 0,935 | no disponible en la informacion | Hugging Face |
| textdetox/xlmr-large-toxicity-classifier-v2 | 559,9M | no disponible | 0,778 | 0,965 | no disponible en la informacion | Hugging Face |

La comparativa de contexto y licencias de los modelos textdetox no aparece en la informacion proporcionada. El modelo de 130M es 4 veces mas pequeno que xlmr-large y mantiene precision competitiva en publicaciones cortas, con ventaja clara en documentos web japoneses.

## Limitaciones y advertencias

- Insultos cortos y directos sin palabras malsonantes pueden pasar como `nontoxic`: el ejemplo de la model card 「お前みたいなやつは消えろ」 se clasifica como `nontoxic` en el modelo de 70M y en el ONNX int8 de 130M (el PyTorch de 130M le asigna 0,85 de `toxic`). Para moderar comentarios cortos conviene validar con datos propios.
- Bajar el umbral ayuda poco: la mayoria de puntuaciones estan cerca de 0 o 1, por lo que el umbral es un ajuste fino y no recupera textos que el modelo falla con confianza.
- Conjunto de entrenamiento pequeno (5,4k textos): son esperables errores en jerga, sarcasmo y dominios no representados (chats de videojuegos, codigo, etc.).
- La etiqueta `toxic` sigue las definiciones de los dos datasets de origen (obsceno, discriminatorio, violento, ilegal, difamacion de personas o empresas, etc.); no es una valoracion legal. Para moderacion de alto impacto se recomienda revision humana.
- Solo clasificacion binaria: no predice categorias finas.
- Textos de mas de 512 tokens se truncan; hay que trocear y agregar manualmente.
- Licencia OpenRAIL++ heredada de `textdetox/multilingual_toxicity_dataset`, con sus restricciones de uso; conviene revisar las clausulas antes de uso comercial.
- Solo japones; no hay soporte multilingue.
- La integracion con Transformers.js no ha sido probada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-130m-toxicity
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset LLM-jp Toxicity: https://huggingface.co/datasets/p1atdev/LLM-jp-Toxicity-Dataset
- Dataset textdetox multilingue: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Modelo comparable de 70M: https://huggingface.co/tsubu-ai/modernbert-ja-70m-toxicity
