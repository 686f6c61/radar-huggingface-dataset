# Xylolabs/MobileNetV3-Small-QC

## Resumen

MobileNetV3-Small-QC es una version cuantizada y compilada del modelo de clasificacion de imagenes MobileNetV3-Small de torchvision, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. Lo publica el usuario Xylolabs bajo licencia BSD-3-Clause y se distribuye en formato ONNX ejecutable mediante el proveedor de ejecucion onnxruntime-qnn.

El modelo resuelve la inferencia de clasificacion de imagenes (ImageNet-1K, entrada 1x3x224x224) en hardware de borde con aceleracion NPU, no en GPU ni CPU convencionales. El build es estatico con cuantizacion W8A16 (pesos en 8 bits, activaciones en 16 bits) y esta compilado especificamente para Hexagon HTP v68.

Su relevancia radica en que permite ejecutar un clasificador de vision compacto a 745,70 FPS con una latencia mediana de 1,341 ms en un QCS6490 DragonWing, con un binario de solo 4,48 MB y una similitud coseno de 0,991260 frente al modelo FP32 de referencia. Es un ejemplo de despliegue de vision por computador en NPU de bajo consumo para dispositivos empotrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN con bloques depthwise separable y SE) |
| Parametros totales | no disponible (no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estatico (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (binarios de contexto QNN para Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo subyacente es MobileNetV3-Small de torchvision, una red neuronal convolucional disenada para eficiencia computacional en dispositivos moviles. Emplea bloques depthwise separable, conexiones residuales y modulos de excitacion (squeeze-and-excitation), con una cabeza de clasificacion para 1000 clases de ImageNet-1K. La entrada esperada es una imagen RGB de 224x224.

El proceso de publicacion no entrena el modelo desde cero: parte de los pesos de torchvision MobileNetV3-Small y los cuantiza en modo estatico W8A16, compilando despues el grafo a un binario de contexto QNN dirigido a la NPU Hexagon HTP v68. No se detalla en la model card el numero de tokens, la composicion del dataset de calibracion ni si se aplico alguna tecnica de ajuste fino posterior a la cuantizacion. La fidelidad numerica reportada frente al modelo FP32 es una similitud coseno de 0,991260.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K con entrada 1x3x224x224.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Ejecucion en modo `burst` sobre Hexagon HTP v68.
- Build estatico W8A16 con binario de 4,48 MB.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o video.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos empotrados: con 745,70 FPS y 1,341 ms de latencia mediana en QCS6490, el modelo puede procesar flujos de camara a alta cadencia para tareas de deteccion de objetos por clasificacion de recortes o reconocimiento de escenas.
- Vision en robots y drones de bajo consumo: al ejecutarse en la NPU Hexagon en lugar de CPU o GPU, libera el procesador principal y reduce el consumo energetico en plataformas con restricciones termicas.
- Control de calidad industrial en linea de produccion: el binario de 4,48 MB cabe en memoria de dispositivo y permite clasificar piezas o defectos a velocidad de cadena de montaje.
- Clasificacion de productos en retail o logistica: integrado en terminales con SoC Qualcomm para reconocimiento de articulos a partir de imagenes de camara.
- Filtrado y organizacion de imagenes en camaras inteligentes: el modelo puede etiquetar capturas localmente antes de decidir si se almacenan o se envian a la nube.
- Prototipado de pipelines de vision en borde: sirve como referencia para validar el flujo onnxruntime-qnn y el empaquetado de modelos QNN antes de portar arquitecturas mayores.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 4,48 MB | 745,70 FPS | 1,341 ms | 0,991260 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de ImageNet (top-1, top-5) ni comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (plataforma QCS6490 DragonWing validada).
- VRAM estimada: no aplica; el modelo se ejecuta en NPU, no en GPU. El binario ocupa 4,48 MB.
- GPU recomendadas: no aplica; el build esta compilado para Hexagon y no para GPU convencional.
- No cabe en GPU de consumo en el sentido habitual porque el artefacto es un contexto QNN especifico de Hexagon; para ejecucion en GPU o CPU habria que usar el modelo torchvision original o una exportacion ONNX generica, no incluida en este repositorio.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn (`pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`), ejecutando el script `run_edge_vision_qc.py` incluido en el repositorio.
- Latencia y throughput: 1,341 ms de latencia mediana y 745,70 FPS en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MobileNetV3-Small-QC | no disponible (MobileNetV3-Small) | 1x3x224x224 | no aplica | 745,70 FPS en QCS6490, coseno 0,991260 vs FP32 | BSD-3-Clause | Hugging Face, ONNX QNN |
| MobileNetV3-Small (torchvision) | no disponible | 1x3x224x224 | no aplica | FP32 de referencia, sin cuantizar | BSD-3-Clause | torchvision |
| Otras variantes cuantizadas de MobileNetV3 | no disponible | 1x3x224x224 | no aplica | no disponible | segun autoria | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El binario esta compilado especificamente para Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin recompilacion.
- La cuantizacion W8A16 introduce una perdida de fidelidad respecto al modelo FP32 (coseno 0,991260), que puede afectar a clases dificiles o imagenes fuera de distribucion.
- No se han publicado metricas de precision top-1/top-5 en ImageNet en la informacion disponible, por lo que el impacto real de la cuantizacion en exactitud no esta cuantificado.
- El modelo solo realiza clasificacion de imagenes; no soporta texto, audio, deteccion de objetos ni segmentacion.
- El repositorio muestra 0 descargas y 0 likes, y no se indica validacion externa ni soporte activo.
- La licencia BSD-3-Clause permite uso comercial, pero se debe conservar el aviso de copyright y la clausula de no endoso; consultar el archivo NOTICE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio figura con tamano de 0,0 GB en los metadatos, lo que puede indicar que los artefactos no estan subidos o que el dato no esta actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MobileNetV3-Small-QC
- MobileNetV3-Small de torchvision: https://pytorch.org/vision/stable/models/mobilenetv3.html
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repositorio)
- NOTICE (referenciado en la model card, ruta relativa del repositorio)
- Repositorio de assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
