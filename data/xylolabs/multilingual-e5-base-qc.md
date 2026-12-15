# Xylolabs/multilingual-e5-base-QC

## Resumen

multilingual-e5-base-QC es una version cuantizada del modelo de embeddings de texto intfloat/multilingual-e5-base, publicada por Xylolabs. Se distribuye como binarios de contexto QNN para la NPU Hexagon de Qualcomm, con el objetivo de ejecutar el encoder de embeddings en hardware acelerado de bajo consumo en lugar de CPU o GPU. El modelo original es un encoder XLM-RoBERTa de 12 capas entrenado para generar representaciones vectoriales multilingues.

La cuantizacion emplea precision W8A16 (pesos en 8 bits, activaciones en 16 bits) y una longitud de secuencia fija de 256 tokens con mean pooling. El binario del encoder ocupa 126,6 MB. La licencia es MIT, heredada del modelo base.

Es relevante para desarrolladores que despliegan busqueda semantica, RAG o clasificacion de texto en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing) y necesitan inferencia local sin depender de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa encoder, 12 capas (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija en el binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del encoder intfloat/multilingual-e5-base, un transformer tipo XLM-RoBERTa de 12 capas orientado a feature-extraction (generacion de embeddings). La inferencia se realiza mediante onnxruntime con el execution provider QNN sobre la NPU Hexagon (HTP v68 en el caso medido). El pipeline aplica mean pooling sobre la salida del encoder para producir un unico vector por secuencia.

No se dispone de informacion sobre el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion principal de esta publicacion es el empaquetado como binarios de contexto QNN con cuantizacion W8A16 para ejecucion en NPU Hexagon, con una paridad de coseno de 0,9880 frente a FP32.

## Capacidades

- Generacion de embeddings de texto multilingues (en, ko, zh, ja y multilingue) mediante mean pooling.
- Extraccion de caracteristicas (feature-extraction) para busqueda semantica, similitud y recuperacion.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Procesamiento de secuencias de hasta 256 tokens por inferencia.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo de embeddings, no un LLM.
- No dispone de tool calling, soporte de agentes ni modo thinking.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings de consultas y documentos en la NPU Hexagon con 71,1 ms por secuencia (14,07 emb/s), adecuado para busqueda local sin conexion en SoC Qualcomm.
- RAG en movilidad: indexar y recuperar fragmentos de hasta 256 tokens en local para alimentar un LLM remoto o local, reduciendo el envio de datos a la nube.
- Clasificacion y agrupacion de textos multilingues: usar los embeddings para clustering o clasificacion por similitud en entornos con contenido en ingles, coreano, chino y japones.
- Deduplicacion de documentos: comparar embeddings de fragmentos para detectar contenido duplicado o casi duplicado en pipelines de ingesta.
- Filtrado de contenido en tiempo real: calcular similitud entre entradas de usuario y listas de referencia en el propio dispositivo, con latencia de decenas de milisegundos.
- Sistemas de recomendacion basados en texto: representar descripciones o titulos como vectores y calcular similitud para recuperar elementos relacionados en aplicaciones locales.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 126,6 MB | 71,1 ms (14,07 emb/s) | 0,9880 cos vs FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el objetivo principal; el binario QNN (126,6 MB) se ejecuta en NPU Hexagon. En CPU/GPU via ONNX el consumo depende del runtime y no esta documentado.
- GPU recomendadas: no disponible; el modelo esta orientado a NPU Qualcomm Hexagon (HTP v68 medido en QCS6490 DragonWing).
- Cabe en consumer GPU: no hay datos de ejecucion en GPU consumer en la informacion proporcionada.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn (NPU Hexagon); el modelo base puede ejecutarse con otros runtimes ONNX, aunque esta publicacion esta empaquetada para QNN.
- Latencia y throughput estimados: 71,1 ms por secuencia de 256 tokens y 14,07 embeddings/s en QCS6490 DragonWing con W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-e5-base-QC | no disponible | 256 tokens | 14,07 emb/s en QCS6490 (W8A16) | MIT | Hugging Face |
| intfloat/multilingual-e5-base | no disponible | 512 tokens (modelo base) | no disponible en esta ficha | MIT | Hugging Face |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto, codigo ni respuestas.
- La longitud de contexto del binario QNN esta fijada en 256 tokens; textos mas largos deben truncarse o dividirse.
- La paridad frente a FP32 es de 0,9880 en similitud coseno, por lo que existe una perdida pequena pero no nula de calidad respecto al modelo original.
- El rendimiento medido corresponde a un SoC concreto (QCS6490 DragonWing); en otros chips Hexagon la latencia puede variar.
- Los idiomas declarados son en, ko, zh, ja y multilingue; no hay datos especificos de rendimiento por idioma.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un encoder, el riesgo de alucinacion se traslada a los sistemas que consumen los embeddings.
- Licencia MIT: permite uso comercial con atribucion; debe revisarse el archivo NOTICE incluido.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/multilingual-e5-base-QC
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
- Licencia y avisos: NOTICE (referenciado en la model card, sin URL directa en la informacion disponible)
