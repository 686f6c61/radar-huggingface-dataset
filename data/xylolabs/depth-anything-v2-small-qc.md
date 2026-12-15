# Xylolabs/Depth-Anything-V2-Small-QC

## Resumen

Depth-Anything-V2-Small-QC es una version cuantizada del modelo de estimacion de profundidad monoculo Depth-Anything-V2-Small, publicada por Xylolabs. El modelo original, desarrollado por Depth Anything, emplea un backbone ViT-S/14 con una cabeza DPT para predecir mapas de profundidad a partir de imagenes RGB de 518x518 pixeles. Esta variante ha sido convertida a binarios de contexto QNN y cuantizada en formato W8A16 para su ejecucion en la NPU Hexagon de Qualcomm.

El modelo es relevante porque permite desplegar estimacion de profundidad en dispositivos con NPU Hexagon (como el QCS6490 DragonWing) con una latencia de 301,2 ms (3,32 FPS) y una paridad numerica de 0,9999 en similitud coseno respecto al modelo original. Con un binario de 70,2 MB y licencia Apache-2.0, resulta adecuado para aplicaciones de vision por computador en el borde con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 + cabeza DPT (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 518x518 RGB) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Depth-Anything-V2-Small: un backbone Vision Transformer pequeno (ViT-S/14) que extrae caracteristicas de la imagen de entrada y una cabeza DPT (Dense Prediction Transformer) que reconstruye el mapa de profundidad a resolucion completa. La entrada es una imagen RGB de 518x518 pixeles y la salida es un mapa de profundidad monoculo.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint `depth-anything/Depth-Anything-V2-Small-hf` (revision `5426e4f0f365`). La cuantizacion W8A16 se ha compilado a binarios de contexto QNN para la NPU Hexagon HTP v68 de Qualcomm. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de calibracion de la cuantizacion en la informacion proporcionada.

## Capacidades

- Estimacion de profundidad monoculo a partir de una imagen RGB de 518x518 pixeles.
- Generacion de mapas de profundidad densos mediante cabeza DPT.
- Ejecucion acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Inferencia en modo `burst` sobre HTP v68.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Robotica de bajo consumo en el borde: el modelo puede ejecutarse en la NPU Hexagon de un SoC QCS6490 para estimar distancias a obstaculos a 3,32 FPS, suficiente para navegacion reactiva en robots moviles con presupuesto termico y de potencia reducido.
- Realidad aumentada en dispositivos moviles: la estimacion de profundidad a 301 ms por fotograma permite insertar objetos virtuales con oclusion correcta en aplicaciones de AR que corren sobre hardware Qualcomm sin depender de la GPU.
- Vision asistida para personas con discapacidad visual: el mapa de profundidad puede convertirse en avisos de proximidad en un dispositivo portatil con NPU Hexagon, con un binario de solo 70,2 MB.
- Segmentacion y deteccion como etapa previa: el mapa de profundidad sirve como entrada auxiliar para pipelines de deteccion de objetos o segmentacion en camaras inteligentes que ya incorporan un SoC Qualcomm.
- Medicion de distancias en interior: aplicaciones de escaneo de espacios o inventario que necesitan estimar profundidad relativa en tiempo casi real sobre dispositivos empotrados.
- Prototipado de conduccion asistida en plataformas de bajo coste: el modelo permite validar algoritmos de percepcion de profundidad en bancos de pruebas con QCS6490 antes de escalar a hardware mas potente.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Depth-V2-Small (518x518) | QCS6490 DragonWing | W8A16 | 70,2 MB | 301,2 ms (3,32 FPS) | 0,9999 cos / 0,9995 r |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de vision) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en NPU Hexagon, no en GPU.
- GPU recomendadas: no aplica; el binario QNN esta compilado para la NPU Hexagon HTP v68 de Qualcomm.
- Cabe en consumer GPU: no disponible; no se proporcionan pesos ONNX genericos para GPU en esta ficha.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn sobre SoC Qualcomm con NPU Hexagon (probado en QCS6490 DragonWing).
- Latencia y throughput estimados: 301,2 ms por inferencia (3,32 FPS) en QCS6490 DragonWing con modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything-V2-Small-QC (este) | no disponible | 518x518 RGB | 301,2 ms en QCS6490 (W8A16) | Apache-2.0 | Hugging Face, formato QNN |
| depth-anything/Depth-Anything-V2-Small-hf | no disponible | 518x518 RGB | no disponible en esta ficha | Apache-2.0 | Hugging Face, pesos originales |
| Otras variantes cuantizadas de Depth-Anything-V2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta compilado especificamente para la NPU Hexagon HTP v68 de Qualcomm; no es portable a GPU, CPU u otras NPU sin recompilacion.
- La cuantizacion W8A16 puede introducir pequenas diferencias numericas respecto al modelo original, aunque la paridad reportada es alta (0,9999 coseno).
- Es un modelo de vision: no procesa texto ni soporta instrucciones en lenguaje natural.
- La etiqueta de idioma `en` de la model card no implica capacidades linguisticas; el modelo no genera ni comprende texto.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se dispone de informacion sobre sesgos, alucinaciones o limitaciones especificas de dominio en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Depth-Anything-V2-Small-QC
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Revision del modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf/tree/5426e4f0f36572d16453bbda7a8389317b1bef99
- Benchmarks del autor: https://huggingface.co/Xylolabs/Depth-Anything-V2-Small-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/Depth-Anything-V2-Small-QC/blob/main/NOTICE
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
