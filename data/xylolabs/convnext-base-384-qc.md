# Xylolabs/convnext-base-384-QC

## Resumen

`Xylolabs/convnext-base-384-QC` es una compilación cuantizada de `facebook/convnext-base-384` (clasificación de imágenes ImageNet-1K, entrada `1x3x384x384`) empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm Incorporated, y se distribuye bajo licencia Apache-2.0 heredada del modelo original de Meta.

El objetivo es ejecutar un ConvNeXt-Base de 384x384 de forma eficiente en hardware Qualcomm (HTP v68, por ejemplo el SoC QCS6490 DragonWing) mediante ONNX Runtime con el execution provider `onnxruntime-qnn`. El artefacto se compila como un build estático `W8A16` (pesos en 8 bits, activaciones en 16 bits), con un binario de 123,66 MB y un repositorio de 0,2 GB.

Su relevancia es práctica: permite desplegar un clasificador de imágenes de gama alta en dispositivos edge con NPU, sin depender de GPU dedicada, con una fidelidad numérica muy alta frente al modelo FP32 (cosine de 0,998802) y un throughput medido de 10,27 FPS a 97,401 ms de latencia mediana en el hardware de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base (red convolucional pura con bloques ConvNeXt, entrada `1x3x384x384`) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base `facebook/convnext-base-384` de ConvNeXt-Base ronda los 88-89 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | W8A16 estatico (pesos int8, activaciones int16), compilado para Hexagon HTP v68 |
| Idiomas soportados | No disponible (modelo de vision; las etiquetas de ImageNet-1K estan en ingles) |
| Licencia | Apache-2.0 (heredada de `facebook/convnext-base-384`) |
| Formato de pesos | ONNX / binarios de contexto QNN (`*_ctx.onnx`), libreria `onnxruntime` |
| Tamano del repo | 0,2 GB |
| Tamano del binario | 123,66 MB (W8A16) |
| Entrada | Tensor `1x3x384x384` (RGB) |
| Tarea | Clasificacion de imagenes (ImageNet-1K, 1000 clases) |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, modo `burst`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ConvNeXt-Base en su variante de resolucion 384, una red convolucional moderna que adopta decisiones de diseno propias de los transformers (convoluciones depthwise de kernel grande, normalizacion LayerNorm, activaciones GELU y estructura de bloques tipo inverted bottleneck). El modelo original fue entrenado por Meta en ImageNet-1K para clasificacion de imagenes; esta publicacion no reentrena el modelo, sino que lo convierte y cuantiza.

La innovacion tecnica de esta ficha concreta no esta en el entrenamiento, sino en el pipeline de despliegue: cuantizacion estatica `W8A16` y compilacion a binarios de contexto QNN para la NPU Hexagon (HTP v68). El resultado es un artefacto ejecutable con ONNX Runtime y el execution provider `onnxruntime-qnn`, con una degradacion numerica minima frente a FP32 (cosine de 0,998802 segun la medicion del autor). No se detallan en la informacion disponible los datos de calibracion, el numero de tokens de entrenamiento ni si hubo tecnicas de aumento de datos o regularizacion especificas en el modelo base.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada `1x3x384x384`.
- Inferencia en NPU Hexagon de Qualcomm (HTP v68) mediante ONNX Runtime y `onnxruntime-qnn`.
- Ejecucion en modo `burst` sobre SoC QCS6490 DragonWing, segun los benchmarks del autor.
- Extraccion de caracteristicas visuales de alta resolucion (384x384) para tareas downstream de vision.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con NPU Qualcomm: el modelo se ejecuta como binario de contexto QNN sobre Hexagon HTP v68, con 10,27 FPS y 97,401 ms de latencia mediana en QCS6490 DragonWing, adecuado para camaras industriales o IoT que clasifican frames en local sin GPU.
- Control de calidad visual en linea de produccion: con entrada 384x384 y un throughput de ~10 FPS, puede inspeccionar piezas o defectos en cintas transportadoras a velocidad moderada, desplegado en un SoC Qualcomm embebido.
- Clasificacion de imagenes en robots moviles o drones: el bajo consumo de la NPU Hexagon y el tamano de 123,66 MB del binario permiten integrar el clasificador en plataformas con restricciones termicas y de bateria.
- Filtrado y etiquetado previo en pipelines de datos: usar el modelo como clasificador rapido en edge para descartar o etiquetar imagenes antes de enviarlas a un servidor, reduciendo ancho de banda.
- Prototipado de aplicaciones de vision en ONNX Runtime: al distribuirse como ONNX/QNN, se integra en flujos existentes de `onnxruntime` con el execution provider `onnxruntime-qnn` y scripts de evaluacion incluidos (`run_edge_vision_qc.py`).
- Evaluacion comparativa de cuantizacion en hardware Qualcomm: el repositorio incluye `BENCHMARKS.md` y un fichero `convnext-base-384_eval.npz`, util para medir fidelidad numerica (cosine 0,998802 frente a FP32) en nuevos SoC o versiones de runtime.
- Base para fine-tuning o destilacion en tareas de vision especificas: al heredar la licencia Apache-2.0 del modelo original, puede servir como backbone congelado o inicial para clasificadores personalizados en dominios concretos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x384x384`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Cosine vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 123,66 MB | 10,27 FPS | 97,401 ms | 0,998802 |

No se han publicado en la informacion disponible resultados de benchmarks de precision (top-1/top-5 en ImageNet-1K) para este artefacto cuantizado. El autor remite a `BENCHMARKS.md` para el desglose completo de precisiones y detalles.

## Requisitos de hardware

- VRAM/espacio de inferencia: el binario W8A16 ocupa 123,66 MB; el repositorio completo, 0,2 GB. No se especifica el consumo de memoria en runtime de la NPU.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU Qualcomm Hexagon (HTP v68), no para GPU NVIDIA/AMD.
- Hardware de referencia validado: SoC QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Cabe en hardware consumer: si, en dispositivos con NPU Qualcomm compatible (telefonos, tablets, SoC embebidos); no esta pensado para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` (dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `huggingface-hub`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision en QNN).
- Latencia y throughput: 97,401 ms de latencia mediana y 10,27 FPS en QCS6490 DragonWing, segun el autor.
- Script de ejecucion incluido: `run_edge_vision_qc.py --ctx-onnx ... --eval-npz ... --iters 50`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Formato / despliegue | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/convnext-base-384-QC | No disponible (base ConvNeXt-Base) | 1x3x384x384 | No aplica | Apache-2.0 | ONNX/QNN para Hexagon HTP v68 | 10,27 FPS, 97,401 ms, cosine 0,998802 en QCS6490 |
| facebook/convnext-base-384 | No disponible en la informacion | 1x3x384x384 | No aplica | Apache-2.0 | PyTorch / safetensors (modelo base) | No disponible |
| ConvNeXt-Base 224 (variante estandar) | No disponible en la informacion | 1x3x224x224 | No aplica | Apache-2.0 | PyTorch / ONNX | No disponible |
| Otros clasificadores edge para Qualcomm | No disponible | Variable | No aplica | Variable | QNN / TFLite | No disponible |

La comparativa se limita al modelo base del que deriva y a variantes de la misma familia; no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- El artefacto esta compilado especificamente para Hexagon HTP v68; no es portable a otras NPU o GPU sin recompilacion.
- La cuantizacion W8A16 introduce una pequena perdida de fidelidad frente a FP32 (cosine 0,998802); no se publican metricas top-1/top-5 del modelo cuantizado.
- Las etiquetas de salida corresponden a las 1000 clases de ImageNet-1K en ingles; no hay soporte multilingue.
- Sesgos conocidos: no se documentan en la informacion disponible; al heredar el entrenamiento de ImageNet-1K, es esperable el sesgo de dominio y de clases del dataset original, aunque no se cuantifica.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en clasificaciones erroneas fuera de la distribucion de ImageNet-1K.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de la licencia; debe revisarse el fichero `NOTICE` incluido.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.
- No se detallan requisitos minimos de version de `onnxruntime-qnn`, firmware de la NPU ni del SDK de Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnext-base-384-QC
- Modelo base: https://huggingface.co/facebook/convnext-base-384/tree/cce36a3ef598
- Repositorio del autor (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencia: `NOTICE` dentro del repositorio de Hugging Face
- Script de ejecucion: `run_edge_vision_qc.py` dentro del repositorio de Hugging Face
