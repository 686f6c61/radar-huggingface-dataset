# Qdrant/polaris-embed-base-en-v1

## Resumen

Polaris (`Qdrant/polaris-embed-base-en-v1`) es un modelo de embeddings de texto en ingles desarrollado por Qdrant, la empresa detras del motor de busqueda vectorial homonimo. Se presenta como una "research preview" pensada para ser el modelo por defecto de busqueda semantica y generacion aumentada por recuperacion (RAG) dentro del ecosistema Qdrant y FastEmbed.

El modelo es un fine-tuning de `Alibaba-NLP/gte-modernbert-base`, un transformer ModernBERT de 22 capas y aproximadamente 149 millones de parametros, con una dimension de embedding de 768 y una ventana maxima de 512 tokens. El repositorio distribuido contiene unicamente la exportacion ONNX en FP32 para inferencia en CPU con ONNX Runtime, lo que facilita su despliegue en entornos sin GPU.

Su relevancia radica en que Qdrant lo posiciona como pieza de infraestructura propia para pipelines de recuperacion, con entrenamiento Matryoshka que permite truncar el vector a 512 o 256 dimensiones y reducir costes de almacenamiento e indice. No obstante, el propio autor advierte de que los pesos, puntuaciones y ajustes recomendados pueden cambiar antes de la version estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), 22 capas |
| Parametros totales | Aproximadamente 149 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`model_max_length`) |
| Tipos de cuantizacion | Exportacion FP32 en ONNX; no se documentan otras variantes |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, FP32); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

Polaris se construye sobre ModernBERT, una arquitectura de encoder tipo transformer disenada para reemplazar a BERT con mejoras de eficiencia: atencion con rotacion posicional (RoPE), atencion alterna local/global y mayor longitud de contexto en el modelo original. La variante `gte-modernbert-base` de Alibaba-NLP aporta 22 capas y unos 149 millones de parametros, y Polaris la adapta mediante fine-tuning para tareas de recuperacion y busqueda semantica.

El pipeline de inferencia es el habitual en modelos de embeddings de recuperacion: se procesan `input_ids` y `attention_mask`, se extrae el token CLS (`token_embeddings[:, 0]`) como representacion de la frase y se aplica normalizacion L2 para comparar mediante similitud coseno. No se utilizan prefijos distintos para consultas y documentos, de modo que ambos se codifican de la misma forma. El modelo esta entrenado con Matryoshka Representation Learning, lo que permite conservar las primeras 512 o 256 dimensiones del vector y renormalizar sin reentrenar. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion se pospone a la model card completa.

## Capacidades

- Generacion de embeddings de texto en ingles para busqueda semantica y recuperacion.
- Representaciones de 768 dimensiones con truncado Matryoshka a 512 y 256 dimensiones.
- Similitud coseno tras normalizacion L2 del token CLS.
- Codificacion simetrica de consultas y documentos sin prefijos diferenciados.
- Inferencia en CPU mediante ONNX Runtime con el proveedor `CPUExecutionProvider`.
- Integracion prevista con FastEmbed (en progreso segun la model card).
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda semantica en Qdrant: el modelo genera vectores de 768 dimensiones que se indexan en colecciones de Qdrant y se consultan por similitud coseno, aprovechando que es el modelo por defecto del ecosistema.
- RAG sobre documentacion tecnica en ingles: con 512 tokens de contexto por fragmento, es adecuado para trocear manuales, articulos y FAQs y recuperar los pasajes mas relevantes antes de pasarlos a un LLM.
- Indice de bajo coste en CPU: al distribuirse como ONNX FP32 y ejecutarse con ONNX Runtime en CPU, permite montar servicios de embeddings sin GPU en entornos de desarrollo o despliegues pequenos.
- Reduccion de huella de almacenamiento: gracias al entrenamiento Matryoshka, se pueden guardar vectores de 512 o 256 dimensiones renormalizados, reduciendo el espacio en disco y el coste de busqueda a cambio de algo de precision.
- Deduplicacion y agrupacion de textos: la similitud coseno entre embeddings permite detectar documentos casi duplicados o agrupar tickets y consultas por tematica.
- Filtrado previo en pipelines de datos: clasificar o recuperar candidatos por similitud antes de aplicar etapas mas costosas de reranking o generacion.
- Prototipado de asistentes de soporte: construir la capa de recuperacion de un chatbot de atencion al cliente sobre una base de conocimiento en ingles mientras se evalua el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la version completa, con resultados de evaluacion, se publicara mas adelante, y que el modelo sigue en fase de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo de 149 millones de parametros en FP32, el peso ronda los 0,6 GB, coherente con el tamano del repositorio.
- GPU recomendadas: no se especifican; el repositorio se distribuye como exportacion ONNX para CPU.
- Compatibilidad con GPU de consumo: previsiblemente cabe en cualquier GPU con al menos 1-2 GB de memoria libre, aunque el autor no lo confirma.
- Opciones de despliegue: ONNX Runtime (proveedor CPU documentado), FastEmbed (soporte en progreso) y Text Embeddings Inference (etiqueta `text-embeddings-inference`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Estado |
|---|---|---|---|---|---|
| Qdrant/polaris-embed-base-en-v1 | ~149 M | 512 tokens | 768 (Matryoshka 512/256) | Apache 2.0 | Research preview |
| Alibaba-NLP/gte-modernbert-base | ~149 M | 8192 tokens (modelo base) | 768 | Apache 2.0 | Estable |
| BERT-base / sentence-transformers clasicos | ~110 M | 512 tokens | 768 | Apache 2.0 (segun variante) | Estable |

La comparacion con `gte-modernbert-base` es la mas directa, ya que Polaris deriva de el: comparten arquitectura y numero de parametros, pero Polaris reduce la ventana a 512 tokens y anade entrenamiento Matryoshka y ajuste para recuperacion. Frente a encoders BERT clasicos de 110 millones de parametros, Polaris ofrece una arquitectura ModernBERT mas moderna, aunque su estado de research preview limita la comparacion en rendimiento, que no esta publicado. No se dispone de datos de benchmarks para comparar con alternativas como E5, BGE o GTE en su version estandar.

## Limitaciones y advertencias

- Estado de research preview: el autor advierte de que los pesos, las puntuaciones y los ajustes recomendados pueden cambiar, y que el repositorio puede actualizarse sin aviso. No debe usarse en produccion todavia.
- Solo ingles: el modelo no soporta otros idiomas, lo que lo descarta para corpus multilingues.
- Ventana de 512 tokens: fragmentos mas largos deben trocearse, con el riesgo de perder contexto en documentos extensos.
- Sin prefijos diferenciados: consultas y documentos se codifican igual, lo que puede no ser optimo para todos los dominios de recuperacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperaciones irrelevantes por sesgos del corpus de entrenamiento, cuya composicion no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de `gte-modernbert-base` conviene conservar la atribucion y revisar los terminos del modelo base.
- Exportacion limitada a ONNX FP32: no se documentan versiones cuantizadas ni pesos en safetensors para este repositorio.
- Ausencia de benchmarks publicados: no es posible justificar la eleccion del modelo frente a alternativas con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qdrant/polaris-embed-base-en-v1
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Web de Qdrant: https://qdrant.tech/
- Repositorio de Qdrant en GitHub: https://github.com/qdrant/qdrant
- Documentacion de Qdrant: https://qdrant.tech/documentation/
- Qdrant Cloud: https://cloud.qdrant.io/
- Releases de Qdrant: https://github.com/qdrant/qdrant/releases
