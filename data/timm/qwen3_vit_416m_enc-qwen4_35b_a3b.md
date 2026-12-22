# timm/qwen3_vit_416m_enc.qwen4_35b_a3b

## Resumen

`timm/qwen3_vit_416m_enc.qwen4_35b_a3b` es un codificador de imagenes (image encoder) extraido del modelo multimodal Qwen4-35B-A3B y convertido al formato de la libreria `timm` por Ross Wightman. No es un modelo generativo: su unica funcion es transformar imagenes en representaciones vectoriales (features) y mapas de caracteristicas espaciales, conservando el merger espacial 2x2 nativo y la proyeccion al ancho del modelo de lenguaje original.

El checkpoint contiene unicamente los pesos de vision (445,7 millones de parametros, 1,8 GB en safetensors) y excluye el modelo de lenguaje y cualquier cabeza de clasificacion entrenada. La conversion a `timm` se realizo sin entrenamiento adicional, por lo que el modelo mantiene el comportamiento del encoder original de Qwen4.

Su relevancia practica es doble: permite reutilizar el encoder de un VLM de 35B en tareas de vision por computador (recuperacion de imagenes, segmentacion, deteccion de duplicados, pipelines de embeddings) sin cargar el modelo completo, y ofrece una via de integracion inmediata con el ecosistema `timm`/`transformers` bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (vision transformer) con merger espacial 2x2 y proyeccion a 2048 dimensiones |
| Parametros totales | 445.686.512 (445,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (encoder de imagenes; entrada 768 x 768 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `timm`, cargable via `hf-hub`) |

Datos adicionales de la model card: GMACs 1297,8; activaciones 2997,4 M; ancho del backbone 1152; ancho de la proyeccion 2048; tamano de imagen de referencia 768 x 768; salida de `forward()` de 576 tokens espaciales de 2048 dimensiones; `forward_features()` devuelve parches en formato NHWC de 48 x 48 x 1152.

## Arquitectura y entrenamiento

El modelo es un ViT pre-norm con MLP de activacion GELU-tanh, posiciones absolutas interpoladas y RoPE axial 2D. Incluye un kernel Conv3d temporal que, para imagenes fijas, puede sumarse en un Conv2d equivalente que reproduce la operacion original sobre dos fotogramas identicos. Tras el backbone de ancho 1152 se aplica el merger espacial 2x2 nativo y una proyeccion lineal hasta 2048 dimensiones, que es el ancho del modelo de lenguaje de Qwen4-35B-A3B.

No hubo entrenamiento adicional durante la conversion: los pesos proceden de la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen4-35B-A3B y se transformaron al formato `timm`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible; el autor remite al modelo base para esos detalles. La normalizacion de entrada usa media y desviacion tipica de 0,5 por canal RGB, y admite entradas rectangulares si ambas dimensiones son multiplos de 32.

## Capacidades

- Extraccion de caracteristicas globales de imagen: `forward()` produce 576 tokens espaciales proyectados a 2048 dimensiones para una entrada de 768 x 768.
- Extraccion de mapas de caracteristicas intermedias: `forward_intermediates()` devuelve mapas NCHW (por ejemplo, 1 x 1152 x 48 x 48) para tareas densas.
- Parches crudos en formato NHWC mediante `forward_features()`.
- Soporte de entradas rectangulares con dimensiones multiplos de 32.
- Integracion nativa con `timm` (`timm.create_model('hf-hub:...')`) y con el pipeline `image-feature-extraction` de `transformers`.
- No dispone de cabeza de clasificacion entrenada ni de capacidades de generacion de texto, tool calling, agentes o razonamiento multi-paso.
- Capacidades multilingues: no aplica.

## Casos de uso

- Recuperacion de imagenes (image retrieval): usar los 576 tokens de 2048 dimensiones como embedding de imagen para indexar un catalogo y buscar por similitud coseno; el encoder esta preentrenado a gran escala como parte de un VLM, lo que aporta representaciones ricas sin entrenamiento adicional.
- Deduplicacion y deteccion de casi-duplicados: comparar embeddings globales de imagenes en un corpus para eliminar copias o variantes; la salida compacta de 576 x 2048 facilita el pooling y el almacenamiento en bases vectoriales.
- Segmentacion y tareas densas: los mapas intermedios de 48 x 48 x 1152 obtenidos con `forward_intermediates()` sirven como backbone congelado para cabezas de segmentacion semantica o deteccion, aprovechando la resolucion espacial del ViT.
- Clasificacion con transferencia de aprendizaje: congelar el encoder y entrenar una cabeza lineal o un MLP sobre los tokens proyectados para clasificacion de imagenes en dominios especificos (medico, industrial, satelital) con coste de entrenamiento reducido.
- Busqueda visual en comercio electronico: generar embeddings de productos para busqueda "imagen-a-imagen" y recomendacion visual; el modelo cabe en una GPU de consumo y puede servir en linea con baja latencia.
- Filtrado de contenido y moderacion: usar los embeddings como entrada a clasificadores ligeros para detectar contenido no deseado o categorizar imagenes en pipelines de moderacion a escala.
- Preprocesamiento para pipelines multimodales: sustituir el encoder de vision de un VLM propio o experimentar con el encoder de Qwen4 sin cargar los 35B de parametros del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de coste computacional (445,7 M de parametros, 1297,8 GMACs, 2997,4 M de activaciones para 768 x 768), no precision en tareas como ImageNet, retrieval o segmentacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB de pesos mas activaciones (del orden de 3 GB adicionales para un lote de 1 a 768 x 768, segun los 2997,4 M de activaciones reportados); en fp16/bf16 los pesos bajan a unos 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 en lote pequeno; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores, siempre que se use fp16/bf16 y lotes moderados.
- Opciones de despliegue: `timm` con PyTorch (via `hf-hub`), `transformers` con pipeline `image-feature-extraction`, exportacion a ONNX o TensorRT para produccion; no se documenta soporte especifico en vLLM, llama.cpp u Ollama (no aplica a un encoder de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timm/qwen3_vit_416m_enc.qwen4_35b_a3b | 445,7 M | Imagen 768 x 768 (multiplos de 32) | Image feature extraction | Apache 2.0 | Hugging Face (timm) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (MoE, A3B activos) | Multimodal | Vision-language, razonamiento, codigo | Apache 2.0 (segun la model card) | Hugging Face, NVIDIA NIM |
| Encoders ViT de timm (familia qwen3-vit) | Variable (segun variante) | Imagen | Image feature extraction | Apache 2.0 | Hugging Face (timm) |

La comparativa con otros encoders ViT de proposito general (por ejemplo, variantes de CLIP o SigLIP) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento de esos modelos ni del presente checkpoint.

## Limitaciones y advertencias

- No incluye cabeza de clasificacion ni modelo de lenguaje: no puede generar texto ni responder preguntas; solo produce features.
- No se han publicado evaluaciones de calidad de las representaciones (retrieval, clasificacion lineal, segmentacion), por lo que el rendimiento real en tareas downstream no esta verificado en la informacion disponible.
- Sesgos conocidos: no documentados; al heredar los pesos de Qwen4-35B-A3B, puede arrastrar los sesgos del dataset de entrenamiento del modelo base, no detallado.
- Riesgo de alucinacion: no aplica a la generacion de texto, pero si a interpretaciones erroneas de los embeddings si se usan sin validacion en tareas sensibles.
- Limitaciones de entrada: solo imagenes RGB normalizadas con media y desviacion 0,5; las dimensiones deben ser multiplos de 32; el modelo esta ajustado a 768 x 768 y el comportamiento con resoluciones muy distintas depende de la interpolacion de posiciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B en la revision citada por si hubiera condiciones adicionales.
- Caveat de produccion: al ser una conversion sin entrenamiento adicional, no se garantiza que el encoder se comporte igual fuera del pipeline multimodal original; conviene validar con datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/timm/qwen3_vit_416m_enc.qwen4_35b_a3b
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de pesos de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Documentacion de Qwen3 ViT en timm: https://huggingface.co/docs/timm/en/models/qwen3-vit
- Repositorio PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Qwen4-35B-A3B en NVIDIA NIM: https://build.nvidia.com/qwen/qwen4-35b-a3b
- Estadisticas del modelo en OpenModelStats: https://openmodelstats.com/models/timm/qwen3_vit_416m_enc.qwen4_35b_a3b
