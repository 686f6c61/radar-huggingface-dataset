# Xylolabs/dinov2-large-QC

## Resumen

dinov2-large-QC es una version cuantizada del backbone de vision auto-supervisado facebook/dinov2-large, distribuida como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo mantiene la arquitectura ViT-L/14 de 24 capas del original, con entrada RGB de 224x224, y se publica en precision W8A16 (pesos en 8 bits, activaciones en 16 bits) para ejecucion en aceleradores Hexagon HTP.

El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliacion con Qualcomm, y se orienta a la extraccion de caracteristicas de imagen en dispositivos con NPU Qualcomm, como la plataforma QCS6490 DragonWing. Su relevancia actual radica en que permite desplegar un backbone de vision de gran tamano en hardware de borde con latencias medidas (281 ms por imagen a 3,56 img/s en QCS6490, modo burst) y una paridad coseno de 0,9909 en el token CLS frente al modelo original.

La licencia es Apache-2.0, heredada de facebook/dinov2-large, y el repositorio ocupa aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (Vision Transformer, 24 capas), auto-supervisado |
| Parametros totales | no disponible (el modelo base facebook/dinov2-large tiene ~304 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 RGB) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (etiqueta declarada; el modelo es de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del backbone facebook/dinov2-large, un Vision Transformer de 24 capas con parches de 14x14 (ViT-L/14) entrenado de forma auto-supervisada por Meta. La version QC conserva la arquitectura y los pesos del original, pero los transforma a un grafo ONNX ejecutable mediante el proveedor QNN de onnxruntime sobre la NPU Hexagon de Qualcomm. La cuantizacion es W8A16: pesos en 8 bits y activaciones en 16 bits, lo que reduce el tamano del binario a 473,2 MB.

No se proporcionan en la informacion disponible datos sobre el proceso de cuantizacion (calibracion, dataset, metodo exacto), ni sobre el entrenamiento original mas alla de que se trata del modelo facebook/dinov2-large en el commit 47b73eefe95e. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no aplican a este tipo de backbone.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings por token y un token CLS a partir de imagenes RGB de 224x224.
- Vision por computador: sirve como backbone para clasificacion, recuperacion de imagenes, segmentacion y deteccion aguas abajo.
- Ejecucion en NPU Qualcomm: soporte nativo via onnxruntime-qnn y binarios de contexto QNN para Hexagon HTP.
- Inferencia en dispositivo de borde: disenado para plataformas como QCS6490 DragonWing.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Extraccion de embeddings en camaras y dispositivos IoT con NPU Qualcomm: el modelo procesa imagenes de 224x224 a 3,56 img/s en QCS6490, suficiente para tareas de indexacion o deteccion en el borde sin enviar datos a la nube.
- Recuperacion de imagenes por similitud: los embeddings CLS y por token permiten construir indices vectoriales en dispositivos de borde para busqueda visual.
- Control de calidad industrial en linea de produccion: con 281 ms por imagen en QCS6490, el modelo puede clasificar defectos en tiempo casi real sobre hardware embebido.
- Clasificacion de imagenes con cabezas ligeras: el backbone congelado se combina con un clasificador lineal entrenado para dominios especificos (agricultura, retail, seguridad).
- Segmentacion y deteccion aguas abajo: los mapas de caracteristicas por token sirven de entrada a cabezas de segmentacion o deteccion en pipelines de vision embebida.
- Prototipado de vision en dispositivos Qualcomm: permite validar cargas de trabajo de IA en NPU Hexagon antes de pasar a modelos mayores o a produccion.
- Privacidad por diseno: al ejecutarse localmente en la NPU, evita el envio de imagenes a servidores externos, util en entornos sanitarios o industriales con requisitos de confidencialidad.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| ViT-L/14 (224x224) | QCS6490 DragonWing | W8A16 | 473,2 MB | 281,0 ms (3,56 img/s) | 0,9909 CLS / 0,9897 tok cos |

La paridad se expresa como similitud coseno frente al modelo original: 0,9909 para el token CLS y 0,9897 para los tokens. No se han publicado en la informacion disponible resultados de benchmarks estandar (ImageNet, MMLU, etc.) para esta version cuantizada.

## Requisitos de hardware

- VRAM/RAM: el binario QNN ocupa 473,2 MB en W8A16; el requisito de memoria en dispositivo es del orden de ese tamano mas los buffers de ejecucion (no se detalla cifra exacta).
- Hardware objetivo: NPU Qualcomm Hexagon HTP (probado en QCS6490 DragonWing, HTP v68).
- GPU consumer: no aplica; el modelo esta empaquetado para NPU Qualcomm, no para GPU NVIDIA/AMD.
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye el script run_dinov2_qc.py.
- Latencia y throughput: 281,0 ms por imagen y 3,56 img/s en QCS6490 en modo burst.
- Dependencias: onnxruntime, onnxruntime-qnn, numpy, pillow, huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dinov2-large-QC | no disponible (base ~304 M) | 224x224 RGB | W8A16 | Apache-2.0 | Hugging Face (ONNX/QNN) |
| facebook/dinov2-large | ~304 M (dato no confirmado en la informacion) | 224x224 RGB | FP32/FP16 | Apache-2.0 | Hugging Face (PyTorch) |
| Otros backbones ViT-L cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base sin cuantizar: misma arquitectura y licencia, pero este ultimo no esta empaquetado para NPU Hexagon. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto ni soporta tareas de lenguaje, tool calling o agentes.
- Dependencia de hardware Qualcomm: los binarios QNN estan orientados a NPU Hexagon; no son directamente ejecutables en GPU o CPU genericas sin conversion.
- Cuantizacion W8A16: introduce una perdida de paridad frente al original (coseno 0,9909 en CLS), que puede afectar a tareas sensibles a pequenas diferencias en embeddings.
- Entrada fija de 224x224 RGB: no se documenta soporte para resoluciones superiores en esta version.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar los pesos de facebook/dinov2-large, arrastra los sesgos del dataset de entrenamiento original.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir recuperaciones erroneas en dominios fuera de distribucion.
- Licencia Apache-2.0: permite uso comercial con atribucion; se recomienda revisar el archivo NOTICE incluido.
- Proyecto comunitario independiente: no cuenta con respaldo ni soporte oficial de Qualcomm.
- Descargas y likes registrados: 0 en el momento de la consulta, lo que indica adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/dinov2-large-QC
- Modelo base: https://huggingface.co/facebook/dinov2-large
- Commit del modelo base: https://huggingface.co/facebook/dinov2-large/tree/47b73eefe95e8d44ec3623f8890bd894b6ea2d6c
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
