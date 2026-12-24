# turkishai/modernbert-tr-base

## Resumen

ModernBERT-TR es un encoder de tipo masked language modelling (fill-mask) entrenado especificamente para turco por ytu-ce-cosmos (Universidad Tecnica de Yildiz), y redistribuido en un espejo comunitario por turkishai. Se basa en la arquitectura ModernBERT, con atencion global y local alternada, y cuenta con 149,4 millones de parametros, 22 capas y una ventana de contexto de 8.192 tokens, muy superior a la de los BERT tradionales de 512 tokens.

El modelo se entrena desde inicializacion aleatoria sobre un mix de datos predominantemente turco (81,4 % turco, 8,5 % ingles, 10 % codigo y 0,1 % texto paralelo) y una extension de contexto con fuentes turcas de formato largo (PDF, documentos legales y documentos largos). Es relevante para tarefes de comprension del turco que requieren representaciones de encoder de alta calidad: clasificacion, inferencia entre pares, recuperacion y masked language modelling.

El repo `turkishai/modernbert-tr-base` es un espejo de `ytu-ce-cosmos/modernbert-tr-base` sin cambios en los pesos: solo se anadieron la nota de atribucion y la documentacion de licencia. La licencia es Apache 2.0, lo que facilita su uso comercial y su adaptacion a tareas aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder tipo transformer con atencion global y local alternada) |
| Parametros totales | 149,4 M (149.378.392 en metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | tr (turco); el mix de entrenamiento incluye ingles y codigo en menor proporcion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

Datos adicionales de arquitectura: 22 capas, anchura oculta de 768, 12 cabezas de atencion, feed-forward GLU de anchura 1.152, tokenizador WordPiece con distincion de mayusculas y 50.008 tokens. Tamano del repositorio: 2,2 GB.

## Arquitectura y entrenamiento

ModernBERT-TR es un encoder basado en ModernBERT, con atencion alternada global y local que permite ampliar la ventana de contexto de forma efficiente. Se entrena desde inicializacion aleatoria con secuencias empaquetadas (packed sequences), enmascaramiento dinamico, precision BF16 y el optimizador StableAdamW, con un tamano de lote efectivo de 1,05 millones de tokens.

El entrenamiento se estructura en fases. La fase de 1k pretraining consume 200.000 millones de tokens con longitud de 1.024, con warmup de 6.000 millones de tokens hasta 5e-4 y tasa de aprendizaje constante, enmascarando el 30 % de los tokens. Le sigue un short decay de 20.000 millones de tokens con decaimiento de 5e-4 a 0 y mascara de 0,15, y una continuacion de baja tasa (100.000 millones de tokens a 1e-4, mascara de 0,10) con rollback a unos 40.000 millones de tokens. La extension de contexto a 8k consiste en una continuacion de 50.000 millones de tokens a longitud de 8.192 con tasa constante de 2e-4 y mascara de 0,30, seguida de un terminal decay de 20.000 millones de tokens con decaimiento a 0 y mascara de 0,10. El mix de 1k es aproximadamente 81,4 % turco, 8,5 % ingles, 10,0 % codigo y 0,1 % texto paralelo; el mix de 8k anade fuentes turcas de formato largo (PDF, legales y documentos largos).

La revision `main` combina un 50 % del soup con decaimiento de 1k y un 50 % del terminal decay de 8k. Existen revisiones adicionales: `1k-no-decay`, `1k-decay` y `8k-no-decay`.

## Capacidades

- Masked language modelling (fill-mask) en turco, tarea principal del modelo.
- Representaciones de encoder para clasificacion de texto aguas abajo.
- Inferencia entre pares factual que, en el articulo sobre TrGLUE, es la tarea de entailment/acceptabilidad.
- Recuperacion de pasajes y tareas de retrieval (el modelo lidera esta categoria en la evaluacion por capacidades).
- Clasificacion textual (el modelo lidera esta categoria).
- Aceptabilidad linguistica (empata con TabiBERT).
- Ventana de 8.192 tokens para documentos largos, como PDF, textos legales y noticias extensas.
- Fine-tuning con task-specific fine-tuning: el modelo se evalua con ajuste especifico en 28 tareas de TabiBench y con el protocolo de cinco semillas de TrGLUE.
- Linear probing con encoder congelado (encoder-fast-eval), que es el escenario donde obtiene su mejor posicion.
- Soporte de ONNX ademas de safetensors.
- No es un modelo generativo ni de chat: no hay tool calling, agentes, vision ni audio documentados.

## Casos de uso

- Busqueda semantica y recuperacion de documentos en turco: el encoder genera representaciones para indexar y consultar documentos largos (hasta 8.192 tokens) sin trocear en exceso, lo que reduce la perdida de contexto en frases y referencias.
- Clasificacion de tickets y correos de atencion al cliente en turco: se fine-tune la cabeza de clasificacion sobre datos propios y el modelo aprovecha la ventana larga para incorporar el hilo completo de una conversacion.
- Analisis de documentos legales turcos: el modelo se entreno con fuentes legales y documentos largos en la fase de 8k, por lo que es adecuado para extraer o clasificar clausulas en contratos extendidos.
- Deteccion de sesgos y aceptabilidad linguistica: la evaluacion muestra que empata con TabiBERT en aceptabilidad; puede emplearse en revisiones de calidad de texto turco generado.
- Modulos de reordenacion en pipelines de RAG en turco: con 149,4 M de parametros, el coste de inferencia es bajo y permite puntuar pares consulta-documento como reranker ligero en produccion.
- Embeddings para clustering y deduplicacion de corpus turcos: las representaciones del encoder sirven para agrupar noticias o preguntas frecuentes y detectar duplicados en colecciones grandes.
- Evaluacion y benchmarking interno de modelos turcos: al estar disponible en safetensors y ONNX, y con revisiones trazables, puede usarse como baseline en comparativas de tareas turcas.

## Benchmarks y rendimiento

El modelo se evalua con ajuste especifico en 28 tareas de TabiBench, con el protocolo fijo de cinco semillas de TrGLUE y con linear probing de encoder congelado (encoder-fast-eval). El resumen publicado indica que ModernBERT-TR lidera la evaluacion con encoder congelado y queda en segunda posicion tanto en TabiBench como en TrGLUE, por detras de TabiBERT.

En el analisis por capacidades (media de ranking en 47 tareas, menor es mejor), lidera clasificacion, inferencia entre pares y retrieval, y empata con TabiBERT en aceptabilidad.

| Benchmark | Posicion de ModernBERT-TR | Comparativa documentada |
|---|---|---|
| TabiBench (28 tareas con fine-tuning) | 2.º | Por detras de TabiBERT |
| TrGLUE (protocolo de 5 semillas) | 2.º | Por detras de TabiBERT |
| encoder-fast-eval (encoder congelado) | 1.º | Lidera frente a TabiBERT, BERTurk y mmBERT |
| Ranking por capacidad (47 tareas) | 1.º en clasificacion, inferencia entre pares y retrieval; empate en aceptabilidad | Frente a TabiBERT, BERTurk y mmBERT |

No se han publicado valores numericos por metrica (acuracy, F1, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card solo muestra graficos comparativos de totales y de rango medio por capacidad. No inventamos cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 0,6 GB de pesos (149,378 M x 4 bytes), mas activaciones; en BF16 o fp16 unos 0,3 GB.
- VRAM estimada con cuantizacion a 8 bits: unos 0,15 GB; a 4 bits: unos 0,075 GB (cuantizacion no documentada por el autor, pero aplicable via herramientas externas).
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo; incluso CPU es viable para fill-mask y linear probing.
- GPU recomendadas para fine-tuning: A100, H100 o L40S para lotes grandes y secuencias de 8.192 tokens; RTX 4090 (24 GB) permite fine-tuning con seq_len 8.192 y batch moderado con gradient checkpointing.
- Opciones de despliegue: transformers (libreria declarada), ONNX Runtime (pesos ONNX disponibles en el repo), y exportacion a llama.cpp u Ollama mediante conversion no oficial; vLLM y TGI estan orientados a generacion y no son el camino natural para un encoder fill-mask.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 149,4 M de parametros y contexto de 8.192, se espera una latencia por secuencia en GPU modernas del orden de decenas de milisegundos, pero no hay medidas publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-TR (este) | 149,4 M | 8.192 tokens | 1.º en encoder congelado; 2.º en TabiBench y TrGLUE | Apache 2.0 | Hugging Face (espejo y original) |
| TabiBERT | no disponible | no disponible | Por delante de ModernBERT-TR en TabiBench y TrGLUE | no disponible | no disponible |
| BERTurk | no disponible | no disponible | Por detras en la evaluacion con encoder congelado | no disponible | no disponible |
| mmBERT | no disponible | no disponible | Por detras en la evaluacion con encoder congelado | no disponible | no disponible |

La comparativa publicada por el autor agrupa ModernBERT-TR con TabiBERT, BERTurk y mmBERT en 47 tareas; los datos concretos de parametros, contexto y licencia de los tres competidores no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de masked language modelling, no un modelo generativo ni de chat: no debe usarse para generacion libre de texto ni para instrucciones conversacionales.
- El entrenamiento esta volcado en turco (81,4 % del mix de 1k); el rendimiento en otros idiomas no esta garantizado, y el ingles solo supone el 8,5 % de los datos.
- Es un espejo comunitario de `ytu-ce-cosmos/modernbert-tr-base`: los pesos no se modificaron, pero el autor real es ytu-ce-cosmos y debe citarse al trabajo original.
- Aunque la licencia Apache 2.0 permite uso comercial, hay que cumplir las condiciones de atribucion y conservar el aviso de licencia.
- Riesgo de alucinacion: en tareas de fill-mask las predicciones son distribucionales y no deben presentarse como hechos verificados sin control posterior.
- El modelo puede reproducir sesgos presentes en los datos de entrenamiento turcos; no hay evaluaciones de sesgo documentadas en la informacion disponible.
- Los resultados de benchmarks publicados son ranking y graficos comparativos, sin valores numericos por metrica, lo que dificulta una validacion cuantitativa independiente.
- La inferencia con `fill-mask` via pipeline de transformers requiere especificar `model="ytu-ce-cosmos/modernbert-tr-base"` o el espejo `turkishai/modernbert-tr-base`; el autor marca `inference: false` a nivel de Hub, por lo que no hay endpoint gestionado para pruebas directas.
- El tamano del repo (2,2 GB) es desproporcionado frente a los pesos efimeros (~0,3 GB en BF16), probablemente por la inclusion de pesos ONNX y artefactos auxiliares; conviene revisar los archivos descargados antes de integrarlo en un pipeline de CI.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/turkishai/modernbert-tr-base
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Revision original referenciada: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base/tree/d16b9da8f7dc0eadf8946255ee5f38042bdf59c2
- Blog de lanzamiento: https://cosmos-ytu.github.io/modernbert-tr/
- Coleccion de modelos: https://huggingface.co/collections/ytu-ce-cosmos/modernbert-tr
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper de TabiBench: https://arxiv.org/abs/2512.23065
- Paper de TrGLUE: https://arxiv.org/abs/2512.22100
- Repositorio encoder-fast-eval: https://github.com/mrbesher/encoder-fast-eval
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
