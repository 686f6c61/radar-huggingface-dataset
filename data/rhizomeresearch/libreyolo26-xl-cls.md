# RhizomeResearch/libreyolo26-xl-cls

## Resumen

`libreyolo26-xl-cls` es una conversion a JAX/Equinox, publicada por RhizomeResearch, de los pesos de clasificacion de imagenes `LibreYOLO26xl-cls` del proyecto LibreYOLO26 (autor original: Xuban Ceccon). El modelo resuelve clasificacion de imagenes a 224 x 224 píxeles en formato RGB normalizado segun ImageNet, y su relevancia radica en que traslada un checkpoint YOLO de PyTorch a un stack puro de JAX que permite ejecucion diferenciable, `jax.vmap` para lotes y carga verificada por SHA-256.

La arquitectura combina un backbone HGNetv2 con una cabeza especifica de tarea; en las tareas densas de la familia se emplea un cuello CSP-PAFPN y NMS por clase, aunque esta variante concreta es de clasificacion y no de deteccion. Los metadatos del Hub registran 35.468.680 parametros en el checkpoint (142,0 MB en `safetensors`, repositorio de 0,1 GB). No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.

La publicacion es reciente (30 de diciembre de 2026) y no acumula descargas ni likes en el Hub, por lo que debe tratarse como un artefacto de conversion tecnica mas que como un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional: backbone HGNetv2 con cabeza de clasificacion (familia LibreYOLO26) |
| Parametros totales | 35.468.680 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 3 x 224 x 224) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `float32`; la carga admite `dtype=` para otra precision) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26, no la del propio proyecto Meristax) |
| Formato de pesos | `safetensors` en el layout de parametros JAX/Equinox |

Otras especificaciones: entrada `3 x 224 x 224`, `float32`, RGB normalizado con estadisticas de ImageNet; ejes `channels, height, width`; biblioteca `meristax`; tamano del archivo de pesos 142,0 MB; tarea declarada en el Hub `image-classification`.

## Arquitectura y entrenamiento

El modelo emplea un backbone HGNetv2 seguido de una cabeza de clasificacion especifica. La familia LibreYOLO26 define tambien tareas densas con cuello CSP-PAFPN y NMS por clase, pero ninguna de esas piezas aplica a esta variante de clasificacion. La conversion a Meristax preserva las estadisticas de lote sin fusionar y las ramas auxiliares entrenables, de modo que el grafo resultante mantiene el comportamiento del modelo original en lugar de plegar las capas de normalizacion.

No se dispone de detalles sobre el dataset de entrenamiento (salvo que la familia incluye preentrenamiento en Objects365 y clasificacion en ImageNet), el numero de tokens o imagenes vistas, ni sobre el uso de tecnicas de alineacion. La validacion de la conversion se documenta en `config.json`: reproduccion de la cabeza en doble precision y comparacion en `float32` frente al checkpoint `LibreYOLO26xl-cls.pt` original (revision `1102c27bb9be3d27a662d5e2a79361763b6e00e5`, SHA-256 `d58ce6b93129f2b4976f5c6cf32e4cc81a22607ebde309cb3808a9a345122f3e`), con un error absoluto maximo de 6,68e-06 y un error absoluto medio de 9,32e-07.

## Capacidades

- Clasificacion de imagenes en 224 x 224 con etiquetas de tipo ImageNet.
- Extraccion de caracteristicas visuales a traves del backbone HGNetv2, reutilizable para transferencia en otras tareas de vision.
- Preprocesado integrado (`model.preprocessing.preprocess`) a partir de un array RGB HWC `uint8`.
- Ejecucion en JAX/Equinox con diferenciacion automatica, util para ajuste fino y experimentacion.
- Procesamiento por lotes mediante `jax.vmap`, al aceptar Meristax una unica muestra sin lote.
- Carga de pesos verificada por SHA-256 y conversion directa a otra precision o dispositivo con `dtype=` y `device=`.
- Sin capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, audio ni video.

## Casos de uso

- Etiquetado automatico de catalogos de producto: el modelo clasifica imagenes de 224 x 224 en categorias ImageNet o en clases de un ajuste fino, y su grafo JAX permite procesar lotes con `jax.vmap` para preetiquetar miles de imagenes antes de la revision humana.
- Filtrado y moderacion en pipelines de datos: se puede usar como clasificador previo de coste bajo (142 MB, 35,5 M de parametros) para descartar imagenes irrelevantes o no aptas antes de pasar a un modelo mayor o a un VLM.
- Transferencia a tareas verticales: el backbone HGNetv2 sirve como inicializacion para clasificacion de defectos en inspeccion industrial, especies de fauna o tipos de celula, sustituyendo la cabeza por una nueva y aprovechando el entrenamiento previo en ImageNet/Objects365.
- Investigacion en JAX: al estar en formato Equinox, el modelo se integra en entrenamientos diferenciables, busquedas de hiperparametros o tecnicas de interpretabilidad sin necesidad de puentes hacia PyTorch.
- Servicio de inferencia ligero en CPU o acelerador: con 142 MB de pesos y entrada fija de 224 x 224, cabe en contenedores pequenos y se puede desplegar en edge para clasificacion en tiempo casi real de flujos de camara.
- Validacion de equivalencia numerica: el registro de diferencias frente a PyTorch (maximo 6,68e-06) permite usar este checkpoint como referencia en pruebas de regresion de implementaciones propias de YOLO26 o de pipelines de conversion.
- Seleccion y deduplicacion de datasets: clasificar imagenes de un corpus para equilibrar clases o detectar duplicados semánticos antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad de la conversion (error absoluto maximo de 6,68e-06 y error absoluto medio de 9,32e-07 frente a la implementacion upstream), no metricas como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `float32` ocupa 142,0 MB, por lo que la huella en memoria es de unos cientos de MB incluyendo estados intermedios; en `float16` o `bfloat16` se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con soporte JAX (CUDA en NVIDIA, ROCm en AMD); para lotes grandes convienen A100, H100 o L40S, y para uso individual una RTX 4090 o similar resulta sobrada.
- Cabe en GPU de consumo: si; el modelo es pequeno y cabe tambien en iGPU de portatiles y en CPU.
- Opciones de despliegue: la via documentada es la libreria Meristax sobre JAX/Equinox, con `meristax.from_pretrained(...)` o `libreyolo26_xl_cls(pretrained=True)`. No hay formatos GGUF, ONNX o paquetes para vLLM, llama.cpp, Ollama o TGI, dado que el modelo no es de lenguaje.
- Latencia y throughput estimados: no disponibles; no se proporcionan mediciones y dependen de la GPU, el tamano de lote y el uso de `jax.jit`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Stack |
|---|---|---|---|---|---|
| `RhizomeResearch/libreyolo26-xl-cls` | 35,47 M | 3 x 224 x 224 | No aplica | Apache 2.0 | JAX/Equinox (`meristax`) |
| `LibreYOLO/LibreYOLO26xl-cls` (upstream) | No disponible en la informacion | 3 x 224 x 224 | No aplica | Apache 2.0 | PyTorch |
| Otras variantes LibreYOLO26 de clasificacion | No disponible | 3 x 224 x 224 | No aplica | Apache 2.0 | JAX/Equinox o PyTorch |

La unica diferencia documentada frente al upstream es la plataforma de ejecucion (JAX/Equinox en lugar de PyTorch) y la verificacion numerica de la conversion; el rendimiento en tareas de clasificacion no se publica para ninguna de las dos versiones en la informacion disponible. No se han indicado modelos comparables adicionales.

## Limitaciones y advertencias

- Sesgos: no hay documentacion sobre sesgos; al ser un clasificador entrenado presumiblemente con ImageNet y Objects365, hereda los desequilibrios y sesgos de esas distribuciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza fuera de la distribucion de entrenamiento.
- Limitaciones de entrada: tamano fijo de 224 x 224 y normalizacion ImageNet obligatoria; objetos pequenos o imagenes de alta resolucion requieren redimensionado que puede degradar la precision.
- Idiomas: no disponible; el modelo no procesa texto, y la model card no especifica el conjunto de etiquetas ni su idioma.
- Licencia: Apache 2.0 heredada de LibreYOLO26, no las licencias MIT y Apache-2.0 de Meristax; los terminos pueden cambiar upstream y debe consultarse la version vigente. El archivo `NOTICE` recoge la atribucion exigida.
- Estado del artefacto: es una conversion independiente, no un lanzamiento oficial de los autores de LibreYOLO26, y no implica aval por su parte; la ficha cita expresamente la ausencia de descargas y likes como indicio de escasa validacion externa.
- Soporte de ecosistema: requiere Meristax con soporte para LibreYOLO26; no existen equivalents en GGUF, ONNX ni vLLM, lo que limita su integracion en infraestructuras de despliegue habituales.
- Precision: la conversion preserva estadisticas de lote sin fusionar; el comportamiento puede diferir ligeramente tras el plegado de normalizaciones en otras herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-xl-cls
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26xl-cls
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream Apache 2.0: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
