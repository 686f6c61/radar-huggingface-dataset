# Xylolabs/bge-small-zh-v1.5-QC

## Resumen

`Xylolabs/bge-small-zh-v1.5-QC` es una version cuantizada del encoder de embeddings densos en chino `BAAI/bge-small-zh-v1.5`, publicada por Xylolabs como binarios de contexto QNN para la NPU Qualcomm Hexagon. El modelo original es un transformer denso de 4 capas con dimension oculta de 512 y pooling CLS, orientado a tareas de recuperacion y similitud semantica en chino.

La variante QC aplica cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits) y se distribuye en formato ONNX/ONNX Runtime con el execution provider `onnxruntime-qnn`, permitiendo ejecutar el encoder en hardware Qualcomm con aceleracion Hexagon HTP. Segun la model card, el binario ocupa 22,0 MB y alcanza 22,8 ms por inferencia con `seq_len=256` en un QCS6490 DragonWing (HTP v68, modo `burst`), lo que equivale a 43,80 embeddings por segundo.

Su relevancia radica en que demuestra el despliegue de un encoder de embeddings pequeno en NPUs de borde Qualcomm con una paridad de 0,9609 de similitud coseno frente a FP32, un dato util para quienes necesitan busqueda semantica o RAG en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (encoder), 4 capas, `hidden=512`, pooling CLS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | ONNX / binarios de contexto QNN para Qualcomm Hexagon |
| Libreria | `onnxruntime` con `onnxruntime-qnn` |
| Tamano del binario del encoder | 22,0 MB |
| Modelo base | `BAAI/bge-small-zh-v1.5` (commit `7999e1d33597`) |
| Pipeline | `feature-extraction` |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-small-zh-v1.5` es un encoder transformer denso de 4 capas con dimension oculta de 512, disenado para generar embeddings de texto en chino mediante pooling CLS. La variante QC conserva esa arquitectura y aplica cuantizacion W8A16 para adaptarla a la ejecucion en la NPU Hexagon de Qualcomm a traves de `onnxruntime-qnn`.

La model card no detalla el corpus de entrenamiento, el numero de tokens, ni si el modelo base empleo tecnicas de ajuste como RLHF o DPO. Tampoco se documenta el procedimiento exacto de cuantizacion ni el calibrado utilizado para pasar de FP32 a W8A16. La innovacion tecnica destacable es la exportacion a binarios de contexto QNN que permiten ejecutar el encoder en hardware Qualcomm con una paridad de 0,9609 de similitud coseno frente a la version FP32.

## Capacidades

- Generacion de embeddings densos de texto en chino para similitud semantica y recuperacion.
- Pooling CLS sobre secuencias de hasta 256 tokens.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Integracion en pipelines de busqueda semantica y RAG en dispositivos de borde.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es un modelo exclusivamente de extraccion de caracteristicas.
- No dispone de modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el encoder genera embeddings de consultas y documentos en chino con 256 tokens de contexto, ejecutandose en la NPU Hexagon de un QCS6490 a 43,80 embeddings por segundo, lo que permite indexar y consultar localmente sin conexion a la nube.
- RAG embebido en terminales Qualcomm: se usa para vectorizar fragmentos de documentos en chino y recuperar los mas relevantes antes de pasarlos a un LLM, aprovechando el bajo consumo de la NPU.
- Clasificacion y agrupamiento de textos en chino: los embeddings CLS permiten alimentar clasificadores ligeros o algoritmos de clustering para organizar tickets, resenas o incidencias en el propio dispositivo.
- Deduplicacion de contenido: se calcula la similitud coseno entre embeddings para detectar documentos o mensajes duplicados en flujos de datos en chino.
- Filtrado de spam o moderacion: el encoder sirve como primera etapa de recuperacion de ejemplos similares a patrones conocidos, con latencia de 22,8 ms por inferencia.
- Sistemas de recomendacion basados en contenido: se vectorizan descripciones de productos o articulos en chino para calcular vecinos mas cercanos y sugerir items relacionados.
- Enrutamiento de consultas en asistentes: se mapea la consulta del usuario a un embedding y se compara con prototipos de intenciones para dirigirla al modulo adecuado.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 22,0 MB | 22,8 ms (43,80 emb/s) | 0,9609 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el binario del encoder ocupa 22,0 MB en W8A16.
- GPU recomendadas: no aplica; el modelo esta orientado a la NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Cabe en hardware de borde Qualcomm con soporte QNN; no se documenta ejecucion en GPU de consumo.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn`, junto con `numpy`, `tokenizers` y `huggingface-hub` para la descarga y ejecucion.
- Latencia y throughput estimados: 22,8 ms por inferencia y 43,80 embeddings por segundo con `seq_len=256` en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/bge-small-zh-v1.5-QC` | no disponible | 256 tokens | ONNX/QNN W8A16 | MIT | Encoder chino para NPU Qualcomm Hexagon |
| `BAAI/bge-small-zh-v1.5` | no disponible | no disponible | safetensors (modelo base) | MIT | Modelo original en FP32, sin cuantizar |
| `BAAI/bge-base-zh-v1.5` | no disponible | no disponible | safetensors | MIT | Variante de mayor tamano de la familia BGE en chino |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no se garantiza un rendimiento adecuado en otros idiomas.
- La longitud de contexto esta limitada a 256 tokens, insuficiente para documentos largos sin fragmentacion previa.
- La cuantizacion W8A16 introduce una perdida de paridad de 0,9609 de similitud coseno frente a FP32, que puede afectar a tareas de recuperacion de alta precision.
- El modelo es exclusivamente de extraccion de caracteristicas; no genera texto ni razona, por lo que no debe usarse como LLM.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un encoder no genera contenido; los riesgos se limitan a sesgos en los embeddings.
- La licencia MIT proviene del modelo base `BAAI/bge-small-zh-v1.5`; se debe consultar el fichero NOTICE del repositorio para detalles adicionales.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- La ejecucion depende de hardware Qualcomm con soporte QNN; en otras plataformas no se documenta el funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/bge-small-zh-v1.5-QC
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Commit del modelo base referenciado: https://huggingface.co/BAAI/bge-small-zh-v1.5/tree/7999e1d3359715c523056ef9478215996d62a620
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card del repositorio)
