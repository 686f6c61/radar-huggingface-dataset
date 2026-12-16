# Xylolabs/siglip2-base-patch16-384-QC

## Resumen

Xylolabs/siglip2-base-patch16-384-QC es una cuantizacion en formato de binarios de contexto QNN (Qualcomm Neural Network) del modelo google/siglip2-base-patch16-384, un encoder dual de vision y texto orientado a recuperacion y clasificacion zero-shot de imagenes. Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y esta pensado para ejecutarse sobre la NPU Hexagon de los SoC Qualcomm mediante onnxruntime-qnn.

El modelo mantiene la arquitectura SigLIP2 de Google: un encoder de vision que procesa imagenes de 384x384 con parches de 16 y un encoder de texto con ventana de 64 tokens y dimension de embedding D=768. La version QC aplica cuantizacion W8A16 (pesos en 8 bits, activaciones en 16 bits) y exporta los dos componentes como binarios QNN separados: el encoder de vision ocupa 145,1 MB y el de texto 97,0 MB.

Su relevancia radica en que permite desplegar clasificacion zero-shot de imagenes y busqueda imagen-texto en dispositivos edge con NPU Hexagon, con latencias medidas de 194,2 ms por imagen (5,1 FPS) y 18,4 ms por consulta de texto (54,3 QPS) en un QCS6490 DragonWing, manteniendo una paridad de coseno de 0,9932 y 0,9991 frente a FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 dual-encoder (vision transformer con parches de 16 + encoder de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en el encoder de texto; imagenes de 384x384 en el encoder de vision |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | binarios de contexto QNN para onnxruntime-qnn (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo base google/siglip2-base-patch16-384 es un encoder dual de tipo SigLIP2: un transformer de vision que divide la imagen de 384x384 en parches de 16x16 y un transformer de texto con ventana de 64 tokens y dimension de embedding de 768. Ambos encoders proyectan a un espacio comun para calcular similitud imagen-texto, lo que habilita clasificacion zero-shot y recuperacion multimodal.

La version QC no reentrena el modelo: parte del checkpoint google/siglip2-base-patch16-384 (commit f775b65a7976) y lo convierte a binarios de contexto QNN con cuantizacion W8A16 para la NPU Hexagon. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion imagen-texto y texto-imagen (retrieval) en espacio de embeddings compartido.
- Procesamiento de imagenes a resolucion 384x384 con parches de 16.
- Codificacion de texto hasta 64 tokens.
- Soporte multilingue segun los metadatos del modelo (en, multilingual).
- Inferencia acelerada en NPU Qualcomm Hexagon via onnxruntime-qnn.
- Ejecucion en dispositivos edge con SoC Qualcomm (medido en QCS6490 DragonWing, HTP v68).
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo de razonamiento: es un modelo de embeddings, no un LLM.

## Casos de uso

- Clasificacion de imagenes en el edge: el encoder de vision procesa imagenes de 384x384 en 194,2 ms (5,1 FPS) sobre QCS6490, adecuado para inspeccion visual en camaras o dispositivos industriales sin conexion a la nube.
- Busqueda visual en dispositivos moviles: el encoder de texto responde en 18,4 ms (54,3 QPS), lo que permite consultas de busqueda por texto sobre un indice de embeddings de imagenes almacenado localmente.
- Moderacion de contenido en camaras inteligentes: clasificacion zero-shot de escenas o objetos definiendo categorias por texto, sin reentrenamiento, ejecutandose en la NPU del dispositivo.
- Etiquetado automatico de bibliotecas de imagenes: generacion de embeddings de vision por lotes para agrupar y etiquetar fotos por similitud semantica con descripciones textuales.
- Sistemas de recomendacion visual: comparacion de embeddings de imagen y texto para sugerir productos o contenidos similares en aplicaciones con restricciones de privacidad (procesamiento local).
- Deteccion de productos en retail o logistica: verificacion zero-shot de articulos en lineas de montaje o estanterias usando prompts de texto y el encoder de vision a 5 FPS.
- Filtrado de imagenes en pipelines de datos: descarte o clasificacion rapida de imagenes por categoria antes de entrenar otros modelos, aprovechando el throughput de 54,3 QPS del encoder de texto para consultas.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder de vision (384x384) | QCS6490 DragonWing | W8A16 | 145,1 MB | 194,2 ms (5,1 FPS) | 0,9932 cos vs FP32 |
| Encoder de texto (64 tok) | QCS6490 DragonWing | W8A16 | 97,0 MB | 18,4 ms (54,3 QPS) | 0,9991 cos vs FP32 |

No se han publicado resultados de benchmarks de tareas (por ejemplo, ImageNet zero-shot o COCO retrieval) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing; otros SoC Qualcomm con soporte QNN no verificados en la informacion disponible).
- VRAM/RAM estimada: los binarios suman aproximadamente 242,1 MB (145,1 MB vision + 97,0 MB texto); el repo completo ocupa 0,7 GB.
- No esta pensado para GPU NVIDIA ni consumer GPU: los binarios QNN son especificos de la NPU Hexagon.
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn; dependencias indicadas: onnxruntime, onnxruntime-qnn, numpy, pillow, tokenizers y huggingface-hub.
- Ejecucion de referencia: script run_siglip2_qc.py incluido en el repo, con opcion --iters.
- Latencia y throughput medidos: 194,2 ms por imagen (5,1 FPS) y 18,4 ms por texto (54,3 QPS) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/siglip2-base-patch16-384-QC | no disponible | 64 tokens texto / 384x384 imagen | Binarios QNN (W8A16) | apache-2.0 | Hugging Face, 0 descargas |
| google/siglip2-base-patch16-384 | no disponible | 64 tokens texto / 384x384 imagen | Pesos originales (no especificado) | apache-2.0 | Hugging Face (modelo base) |
| Otras variantes SigLIP2 cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La diferencia principal frente al modelo base es el formato y la cuantizacion: la version QC esta optimizada para NPU Hexagon con W8A16, mientras que el modelo base de Google no incluye binarios QNN. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings para clasificacion y retrieval, no un modelo generativo: no produce texto ni responde preguntas.
- La ventana del encoder de texto es de solo 64 tokens, lo que limita la longitud de las consultas y descripciones.
- La cuantizacion W8A16 introduce una pequena perdida de fidelidad frente a FP32 (coseno 0,9932 en vision y 0,9991 en texto).
- Los binarios QNN solo funcionan en hardware Qualcomm Hexagon con onnxruntime-qnn; no son portables a GPU NVIDIA, CPU generica ni otros aceleradores.
- Los benchmarks publicados corresponden unicamente a un QCS6490 DragonWing; el rendimiento en otros SoC Qualcomm no esta verificado en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar el archivo NOTICE del repositorio para obligaciones adicionales.
- No se han publicado evaluaciones de sesgos ni de robustez para esta version cuantizada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-base-patch16-384-QC
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Commit del modelo base referenciado: https://huggingface.co/google/siglip2-base-patch16-384/tree/f775b65a79762255128c981547af89addcfe0f88
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (incluido en el repositorio de Hugging Face)
