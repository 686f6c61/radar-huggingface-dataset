# tssandor/pdf-text-quality-small

## Resumen

pdf-text-quality-small es un clasificador de texto multilingue desarrollado por MerahModels (autor tssandor) que resuelve un problema concreto en pipelines de extraccion documental: determinar si el texto extraido de una pagina PDF es utilizable o esta corrupto y requiere un paso de OCR o un modelo vision-lenguaje. Cuando se extrae texto con herramientas como pypdf o pymupdf, muchas paginas devuelven cadenas no vacias pero ilegibles (codificaciones de fuente desplazadas, nombres de glifos crudos, caracteres de reemplazo o espaciado roto), y ejecutar OCR en cada pagina resulta caro e innecesario.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue, y se distribuye con pesos PyTorch, ONNX en fp32 y ONNX cuantizado en int8. Con 140.642.306 parametros, clasifica cada pagina en dos categorias (CLEAN o GARBLED) y devuelve ademas una probabilidad calibrada que permite ajustar el umbral segun el coste relativo de falsos positivos y falsos negativos. Su licencia MIT y su ejecucion en CPU en decenas de milisegundos por pagina lo hacen adecuado para produccion sin GPU.

Es relevante ahora porque los pipelines RAG y de parsing documental a gran escala necesitan decidir de forma barata que paginas merecen un modelo caro, y este clasificador actua como filtro previo. Cubre 26 idiomas y 10 sistemas de escritura, con un tokenizador de byte-fallback que conserva caracteres que otros encoders descartan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/mmBERT-small), clasificacion de secuencia |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado y evaluado a 256 tokens (el modelo mini reporta resultados a 512); el maximo nativo del encoder base no se detalla en la informacion disponible |
| Tipos de cuantizacion | int8 ONNX (135,7 MiB), fp32 ONNX y pesos PyTorch |
| Idiomas soportados | 26: en, de, fr, es, it, pt, nl, pl, hu, id, tr, vi, cs, sv, fi, ro, ru, uk, el, ar, he, hi, th, zh, ja, ko |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 e int8), tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a multilingue, y anade una cabeza de clasificacion binaria sobre la representacion de la secuencia. El tokenizador emplea byte-fallback, lo que permite representar caracteres de reemplazo (U+FFFD), simbolos de area de uso privado y anomalias de espaciado en lugar de descartarlos silenciosamente; esta caracteristica es clave para detectar texto corrupto, ya que las senales de corrupcion suelen residir precisamente en esos caracteres.

Segun la model card, los datos de entrenamiento provienen de corpus abiertos: wikimedia/wikipedia, common-pile/comma_v0.1_training_dataset, PleIAs/common_corpus y codeparrot/github-code-clean. Se menciona un modelo interno mmBERT-base entrenado unicamente como profesor de destilacion y no publicado, lo que indica que el modelo small se obtuvo por destilacion. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion precisa del dataset de corrupcion sintetica ni si se aplico RLHF o DPO (no procede en un clasificador). La calibracion de probabilidades se realiza con una temperatura de 1,5559 almacenada en calibration.json.

## Capacidades

- Clasificacion binaria de calidad de texto extraido de PDF: etiqueta CLEAN (0) o GARBLED (1).
- Salida de probabilidad calibrada p_garbled entre 0,0 y 1,0 para ajustar el umbral de decision.
- Deteccion de codificaciones de fuente desplazadas, nombres de glifos crudos, caracteres de reemplazo, espaciado roto y OCR historico degradado.
- Distingue paginas limpias complejas (tablas financieras, listas de numeros de referencia, fragmentos de codigo, texto CJK vertical) para evitar falsos positivos.
- Multilingue en 26 idiomas y 10 sistemas de escritura, incluidos arabe, hebreo, hindi, tailandes, chino, japones y coreano.
- Ejecucion en CPU sin GPU, tanto en Python (onnxruntime o transformers) como en JavaScript/TypeScript mediante @huggingface/transformers.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Filtro previo en pipelines RAG: antes de indexar documentos, el clasificador decide en milisegundos que paginas conservan su capa de texto y cuales se envian a OCR o a un VLM, reduciendo el coste computacional de la ingestion.
- Parsing documental a gran escala: en un lote de miles de PDFs, se aplica el modelo a cada pagina extraida y se enrutan solo las marcadas como GARBLED al motor de OCR, con un umbral ajustable segun el presupuesto.
- Digitalizacion de archivos historicos: las paginas con OCR antiguo degradado, columnas pegadas o letras sobreimpresas se detectan y se reenvian a un OCR moderno, mientras las limpias se conservan.
- Procesamiento de facturas y tablas financieras: el modelo esta entrenado para no marcar como corruptas las tablas numericas y listas de referencias, de modo que se evita OCR innecesario en documentos contables.
- Extraccion de codigo desde PDFs tecnicos: los fragmentos de codigo y listados se clasifican como CLEAN y se mantienen, evitando la perdida de fidelidad que introduciria un OCR sobre texto ya digital.
- Despliegue en el navegador o en el borde: al disponer de ONNX int8 y soporte de transformers.js, puede ejecutarse en clientes web o entornos sin GPU para validar texto antes de subirlo a un servidor.
- Preprocesado multilingue: en corpus con documentos en arabe, chino, japones o hindi, el tokenizador de byte-fallback detecta corrupciones que otros clasificadores pasarian por alto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el dataset tssandor/pdf-text-quality-bench, con cuantizacion int8, 256 tokens y batch de 1:

| Split | Metrica | Valor |
|---|---|---|
| test | F1 | 0,9888 |
| test | ROC-AUC | 1,0 |
| dev | F1 | 0,9735 |
| dev | ROC-AUC | 0,9988 |

Datos operativos declarados: aproximadamente 33 ms por pagina en CPU con el modelo int8 de 135,7 MiB. El modelo mini hermano reporta 0,9438 F1 a 256 tokens y 0,9888 F1 a 512 tokens, con unos 16 ms por pagina y 66,6 paginas/s en modo batched. No se han publicado en la informacion disponible comparaciones con otros clasificadores de calidad de texto.

## Requisitos de hardware

- Inferencia en CPU: el modelo int8 ONNX ocupa 135,7 MiB de pesos mas 32,8 MiB de tokenizer.json, y funciona con onnxruntime en CPU sin GPU.
- VRAM estimada: no requiere GPU; en caso de usarse, el modelo completo en fp32 cabe holgadamente en cualquier GPU consumer (menos de 1 GB de pesos).
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 4090, A100, H100) aceleraria el procesamiento por lotes, pero el diseno esta orientado a CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, incluidos navegadores via transformers.js.
- Opciones de despliegue: onnxruntime, transformers (PyTorch), @huggingface/transformers (JS/TS), text-embeddings-inference segun los tags del repositorio.
- Latencia estimada: unos 33 ms por pagina en CPU con int8 a 256 tokens; el modelo mini alcanza unos 16 ms por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test) | Licencia | Enfoque |
|---|---|---|---|---|---|
| tssandor/pdf-text-quality-small | 140,6 M | 256 tokens | 0,9888 | MIT | Clasificador de calidad de texto PDF |
| tssandor/pdf-text-quality-mini | No disponible | 256/512 tokens | 0,9438 (256) / 0,9888 (512) | MIT | Version podada de 10 capas, mas rapida en CPU |
| mmBERT-base (profesor interno) | No disponible | No disponible | No disponible | No publicado | Profesor de destilacion, no distribuido |

No se dispone en la informacion proporcionada de otros clasificadores de calidad de texto comparables de terceros.

## Limitaciones y advertencias

- No es un modelo generativo ni un OCR: solo clasifica texto ya extraido; las paginas sin capa de texto (menos de unos 30 caracteres) deben enrutarse deterministicamente a OCR antes de llamar al modelo.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el ROC-AUC de 1,0 en test debe interpretarse con cautela.
- La evaluacion se realiza a 256 tokens; textos mas largos se truncan con una estrategia cabeza-cola, lo que puede perder senales de corrupcion en el centro del documento.
- El umbral de decision debe calibrarse por dominio; la probabilidad calibrada ayuda, pero los falsos positivos y negativos tienen costes distintos en cada pipeline.
- Aunque cubre 26 idiomas, el rendimiento por idioma individual no se detalla en la informacion disponible.
- Riesgo de confusion en paginas con contenido mixto (texto limpio y zonas corruptas) que el modelo debe resumir en una sola etiqueta por pagina.
- Licencia MIT, permisiva para uso comercial y modificacion; no obstante, conviene revisar las licencias de los corpus de entrenamiento citados.
- No sustituye a una validacion humana en flujos de alta criticidad documental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tssandor/pdf-text-quality-small
- Modelo mini: https://huggingface.co/tssandor/pdf-text-quality-mini
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
