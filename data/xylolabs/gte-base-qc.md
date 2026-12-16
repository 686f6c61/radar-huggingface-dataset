# Xylolabs/gte-base-QC

## Resumen

gte-base-QC es una version cuantizada y empaquetada de thenlper/gte-base, un encoder denso de texto en ingles de 12 capas orientado a extraccion de caracteristicas (embeddings). Lo publica Xylolabs como proyecto comunitario independiente y su aportacion principal no es un modelo nuevo, sino la conversion del modelo base a binarios de contexto QNN para la NPU Hexagon de Qualcomm, ejecutables mediante onnxruntime-qnn.

El modelo conserva la arquitectura del original (hidden=768, 12 capas, secuencia de 256 tokens, mean pooling) y aplica cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits). El resultado ocupa 126,6 MB en disco y alcanza 69,5 ms por lote de 256 tokens (14,39 embeddings por segundo) en un QCS6490 DragonWing con Hexagon HTP v68 en modo burst, con una similitud coseno de 0,9883 frente a la version FP32.

Su relevancia es practica: permite llevar un encoder de recuperacion y busqueda semantica a dispositivos edge con NPU Qualcomm sin depender de GPU ni de la nube, manteniendo un coste de memoria muy bajo y una fidelidad numerica alta respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (BERT-like), 12 capas, hidden=768 |
| Parametros totales | no disponible en la informacion proporcionada (modelo base thenlper/gte-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon; empaquetado para onnxruntime-qnn |
| Tamano del repositorio | 0,2 GB (binario del encoder: 126,6 MB) |
| Pooling | Mean pooling |
| Libreria | onnxruntime / onnxruntime-qnn |

## Arquitectura y entrenamiento

La arquitectura es la de thenlper/gte-base: un encoder transformer denso de 12 capas con dimension oculta de 768, disenado para producir representaciones de frases y documentos mediante mean pooling sobre la secuencia de entrada, con una ventana maxima de 256 tokens. No es un modelo generativo ni MoE; su salida es un vector de embedding.

Xylolabs no ha reentrenado el modelo. Su trabajo consiste en cuantizar el modelo base a W8A16 y compilarlo a binarios de contexto QNN para la NPU Hexagon de Qualcomm (HTP v68 en el caso medido), de modo que la inferencia se ejecute en el acelerador neural del SoC en lugar de en CPU o GPU. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de ajuste adicionales; esos datos corresponden al modelo base thenlper/gte-base y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto en ingles para frases y documentos de hasta 256 tokens.
- Extraccion de caracteristicas (pipeline feature-extraction) con mean pooling.
- Recuperacion semantica y busqueda por similitud vectorial (dense retrieval).
- Clasificacion de texto y clustering mediante embeddings.
- Ejecucion en NPU Qualcomm Hexagon a traves de onnxruntime-qnn, con backend QNN.
- Inferencia offline en dispositivos edge sin GPU dedicada.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es un encoder, no un modelo de chat.

## Casos de uso

- Busqueda semantica en dispositivos edge: indexar y consultar documentacion local en un SoC Qualcomm, generando embeddings en la NPU con 69,5 ms por lote de 256 tokens y sin conexion a la nube.
- RAG embebido en aplicaciones moviles o industriales: usar el encoder para recuperar fragmentos relevantes de una base documental pequena antes de enviar el contexto a un LLM remoto, reduciendo el trafico de red.
- Deduplicacion y clustering de textos en el dispositivo: agrupar tickets, incidencias o registros por similitud coseno aprovechando la fidelidad de 0,9883 respecto a FP32, suficiente para umbrales de similitud habituales.
- Clasificacion de documentos en pipelines de captura: generar embeddings de formularios o correos y alimentar un clasificador ligero entrenado sobre esas representaciones.
- Filtrado de contenido y moderacion previa: comparar embeddings de mensajes contra prototipos de categorias para descartar o marcar contenido antes de procesarlo con modelos mayores.
- Sistemas de recomendacion basados en texto: calcular similitud entre descripciones de productos o articulos en el propio dispositivo, con latencia de decenas de milisegundos por lote.
- Enrutamiento de consultas en asistentes: decidir a que indice o coleccion pertenece una pregunta comparando su embedding con centroides precalculados.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 126,6 MB | 69,5 ms (14,39 emb/s) | 0,9883 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, MTEB, etc.) en la informacion disponible. La unica metrica reportada es la latencia y la paridad coseno frente a FP32 en el hardware indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso previsto; el modelo esta pensado para ejecutarse en NPU Hexagon. El binario del encoder ocupa 126,6 MB, por lo que el requisito de memoria es del orden de unos pocos cientos de MB incluyendo runtime y buffers.
- GPU recomendadas: no disponible; el artefacto esta compilado para QNN/Hexagon y no para CUDA.
- Cabida en GPU de consumo: no procede para este artefacto concreto; para ejecutar el modelo base en GPU habria que usar la version original thenlper/gte-base, no estos binarios QNN.
- Plataformas objetivo: SoCs Qualcomm con Hexagon NPU (medido en QCS6490 DragonWing, HTP v68).
- Opciones de despliegue: onnxruntime con el proveedor de ejecucion onnxruntime-qnn; el repositorio incluye el script run_gte_qc.py con modo --bench.
- Latencia y throughput estimados: 69,5 ms por lote de 256 tokens y 14,39 embeddings por segundo en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gte-base-QC | no disponible (base thenlper/gte-base) | 256 tokens | Binarios QNN para Hexagon (W8A16) | MIT | Hugging Face, 0 descargas, 0 likes |
| thenlper/gte-base | no disponible en la informacion proporcionada | 256 tokens | Pesos originales (safetensors/PyTorch) | MIT | Hugging Face, modelo base de referencia |
| Otros encoders de retrieval en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente al modelo base: gte-base-QC reduce el peso a 126,6 MB y habilita ejecucion en NPU Qualcomm, a cambio de una ventana de 256 tokens y de una paridad coseno de 0,9883 frente a FP32. No se dispone de datos de otros encoders comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto limitada a 256 tokens: los documentos largos deben trocearse antes de generar embeddings.
- Al ser un encoder, no genera texto ni admite instrucciones, tool calling ni razonamiento multi-paso.
- La cuantizacion W8A16 introduce una desviacion de 0,9883 en similitud coseno frente a FP32; conviene recalibrar umbrales de similitud si se migra desde el modelo original.
- El artefacto esta compilado para NPU Qualcomm Hexagon (QNN); no es portable a CUDA, ROCm ni CPU generica sin volver al modelo base.
- El rendimiento reportado corresponde a un unico SoC (QCS6490 DragonWing, HTP v68, modo burst); en otros chips Qualcomm la latencia puede variar.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los sistemas de recuperacion construidos sobre el pueden devolver fragmentos poco relevantes si los umbrales no se ajustan.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.
- Licencia MIT heredada de thenlper/gte-base; revisar el archivo NOTICE del repositorio para detalles de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gte-base-QC
- Modelo base: https://huggingface.co/thenlper/gte-base
- Revision concreta del modelo base citada en la model card: https://huggingface.co/thenlper/gte-base/tree/c078288308d8dee004ab72c6191778064285ec0c
- Repositorio de assets de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo
- Aviso de licencia y atribucion: NOTICE dentro del repositorio del modelo
