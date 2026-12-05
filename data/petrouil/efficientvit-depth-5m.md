# Petrouil/EfficientViT-Depth-5M

## Resumen

EfficientViT-Depth-5M es un modelo de estimacion de profundidad relativa (monocular depth estimation) desarrollado por el usuario independiente Petrouil y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de muy reducido tamano, con 4.904.699 parametros totales, disenado especificamente para inferencia en CPU con baja latencia. Combina un encoder EfficientViT-M2 preentrenado en ImageNet (3,96 M de parametros) con un decoder ligero de estilo DPT (Lite-DPT), y se distribuye principalmente en formato ONNX.

El modelo resuelve el problema de estimar un mapa de profundidad relativa (inverse depth, donde valores mayores indican mayor cercania) a partir de una imagen RGB de entrada. Su relevancia radica en que ofrece un compromiso extremo entre tamano y calidad: con un 80,4 % menos de parametros que Depth Anything V2 Small, retiene un 92,8 % de su rendimiento en el benchmark NYUv2 Eigen-654 (delta1 de 0,8546 frente a 0,9213). Esta pensado para escenarios donde el despliegue en dispositivos con recursos limitados o la latencia en CPU son criticos.

La arquitectura es deliberadamente distinta de la de Depth Anything V2: no es un fine-tune, derivado ni version podada de este. Depth Anything V2 Small se emplea unicamente como profesor para generar objetivos de destilacion de conocimiento. El modelo se entrena sobre datos derivados de NYUv2 y se distribuye con un grafo ONNX estatico a 336x448 y otro de resolucion dinamica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT-M2 (encoder CNN) + Lite-DPT (decoder) |
| Parametros totales | 4.904.699 (4,85 M en inferencia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (9,84 MB ONNX), INT8 (3,48 MB, repo hermano), 4-bit experimental (2,31 MB, no publicado) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (estatico 336x448 y dinamico), safetensors, PyTorch (.pt) |
| Entrada | RGB 336x448, normalizacion ImageNet |
| Salida | Profundidad inversa afin-invariante (mayor = mas cercano) |
| Canales del decoder | 80 / 112 / 144 / 176 |
| ASPP oculto | 64 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseno encoder-decoder. El encoder es EfficientViT-M2, una red convolucional eficiente preentrenada en ImageNet con 3,96 M de parametros. El decoder, denominado Lite-DPT, emplea laterales 1x1, un modulo ASPP a stride 32, fusion top-down y bloques residuales depthwise-separable (dos por nivel) con canales de 80, 112, 144 y 176. La salida es profundidad inversa afin-invariante. Durante el entrenamiento se aplica supervision profunda a stride 8 y 16, pero el checkpoint publicado y el grafo ONNX son el modelo limpio de inferencia sin cabezas auxiliares. La red rellena internamente la entrada hasta un multiplo de 32 y redimensiona bilinealmente el mapa de profundidad al tamano original.

El entrenamiento se basa en destilacion de conocimiento usando Depth Anything V2 Small (24,79 M de parametros) como profesor para generar objetivos de profundidad. No se heredan pesos, capas ni arquitectura del profesor. El protocolo de evaluacion es en espacio de profundidad inversa con alineamiento afin por imagen (escala y desplazamiento). El modelo se evalua sobre el split de test NYUv2 Eigen de 654 imagenes y sobre conjuntos de validacion de 700 y 2.200 imagenes para medir la fidelidad al profesor.

## Capacidades

- Estimacion de profundidad relativa monocular a partir de una unica imagen RGB.
- Salida en profundidad inversa afin-invariante (valores mayores indican mayor cercania), adecuada para tareas de ordenacion y segmentacion por profundidad.
- Inferencia en CPU con latencia muy baja: 12,1 ms por imagen (82,5 FPS) con ONNX Runtime y 8 hilos a 336x448.
- Soporte de resolucion dinamica mediante el grafo ONNX incluido, aunque el punto optimo es 336x448.
- Cuantizacion INT8 disponible en repo separado con perdida de calidad moderada (delta1 0,8319 frente a 0,8546 en FP32).
- No soporta tool calling, agentes, texto, vision general ni audio: es exclusivamente un modelo de profundidad.
- Capacidades multilingues: no aplica.

## Casos de uso

- Robotica movil y navegacion autonoma en dispositivos embebidos: el modelo cabe en 9,84 MB en FP32 y 3,48 MB en INT8, por lo que puede ejecutarse en placas como Raspberry Pi o Jetson Nano para estimar obstaculos y distancias relativas en tiempo real a 82,5 FPS en CPU.
- Realidad aumentada en movil: la baja latencia y el reducido consumo de memoria permiten integrar la estimacion de profundidad en pipelines de AR para oclusion y colocacion de objetos virtuales sin recurrir a GPU dedicada.
- Preprocesado para segmentacion y deteccion: el mapa de profundidad inversa sirve como canal adicional en modelos de segmentacion semantica o deteccion de objetos, mejorando la separacion de instancias en escenas interiores.
- Vision por computador de bajo coste en drones ligeros: el modelo permite dotar de percepcion de profundidad a UAVs con computo limitado, usando la salida para evitacion basica de obstaculos o mantenimiento de altura relativa.
- Prototipado rapido y educacion: al ser Apache 2.0 y distribuirse en ONNX con un ejemplo minimo de codigo, es adecuado para ensenar tecnicas de destilacion y despliegue eficiente en cursos de vision artificial.
- Analisis de escenas interiores (inmobiliaria, domotica): estimacion de layout y profundidad en imagenes de habitaciones para generar mapas de relieve o metricas aproximadas de distribucion espacial, aceptando la perdida de detalle fino frente a modelos mayores.
- Control de calidad en tiempo real en lineas de produccion: inspeccion de profundidad relativa de piezas o superficies con camaras industriales y CPU, donde el coste de una GPU no esta justificado.

## Benchmarks y rendimiento

Resultados en NYUv2 Eigen-654 a 336x448 (protocolo de profundidad inversa con alineamiento afin):

| Modelo | Parametros | Disco | NYU-654 delta1 | Fidelidad al profesor delta1 |
|---|---:|---:|---:|---:|
| Depth Anything V2 Small | 24,79 M | 99,06 MB | 0,9213 | 1,000 |
| Depth Anything V2 Tiny (8 capas) | 16,50 M | 66,04 MB | 0,8936 | 0,8976 |
| EfficientViT-Depth-5M (FP32) | 4,85 M | 9,84 MB | 0,8546 | 0,7242 |
| EfficientViT-Depth-5M (INT8) | 4,85 M | 3,48 MB | 0,8319 | 0,6729 |
| EfficientViT-Depth-5M (4-bit, experimental) | 4,85 M | 2,31 MB | 0,6456 | 0,4260 |

Metricas detalladas NYUv2 Eigen-654 a 336x448:

| Metrica | Valor |
|---|---:|
| delta1 | 0,854563 |
| AbsRel | 0,126748 |
| RMSE | 0,079416 |

Barrido de resolucion (PyTorch, NYU-654):

| Resolucion | delta1 | AbsRel | RMSE |
|---|---:|---:|---:|
| 224x294 | 0,632913 | 0,238141 | 0,129551 |
| 252x336 | 0,805205 | 0,153038 | 0,092275 |
| 336x448 | 0,853374 | 0,127079 | 0,079458 |
| 448x602 | 0,812116 | 0,147902 | 0,089518 |
| 518x686 | 0,730083 | 0,193571 | 0,115353 |

Fidelidad al profesor (Depth Anything V2 Small FP32, alineamiento escala-desplazamiento):

| Conjunto | delta1 | AbsRel | Pearson | Correlacion de gradientes |
|---|---:|---:|---:|---:|
| 700 imagenes reservadas | 0,724169 | 0,313551 | 0,914005 | 0,379217 |
| 2.200 imagenes reservadas | 0,681209 | 0,395252 | 0,896204 | 0,344748 |

La brecha frente al profesor se concentra en estructura fina y detalle de alta frecuencia, no en la disposicion global de la escena.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 y alrededor de 50 MB en INT8 para el grafo ONNX; el modelo esta pensado para CPU y no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo con holgura, pero el diseno prioriza CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada; el repo completo ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime (principal, con CPUExecutionProvider), PyTorch nativo mediante la funcion `load_compact`, y conversion a otros runtimes ONNX (TensorRT, OpenVINO) no documentada pero tecnicamente viable.
- Latencia y throughput: 12,1 ms por imagen y 82,5 FPS en CPU con ONNX Runtime y 8 hilos a 336x448 (dato del autor).
- Memoria: el modelo completo en FP32 pesa 9,84 MB; en INT8, 3,48 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | NYU-654 delta1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| EfficientViT-Depth-5M | 4,85 M | 336x448 | 0,8546 | Apache 2.0 | Hugging Face (ONNX, safetensors, PyTorch) |
| Depth Anything V2 Small | 24,79 M | resolucion variable | 0,9213 | Apache 2.0 (Small) | Hugging Face |
| Depth Anything V2 Tiny (8 capas) | 16,50 M | resolucion variable | 0,8936 | Apache 2.0 | Hugging Face |
| MiDaS Small | no disponible en la informacion | resolucion variable | no disponible | MIT | Hugging Face / torch.hub |

Frente a Depth Anything V2 Small, EfficientViT-Depth-5M usa un 80,4 % menos de parametros y es un 90,1 % mas pequeno en FP32 ONNX, reteniendo el 92,8 % del delta1. Frente al Tiny de 8 capas, usa un 70,6 % menos de parametros y es un 85,1 % mas pequeno, reteniendo el 95,6 % del delta1. La fidelidad al profesor es inferior a la de ambos, por lo que es un modelo orientado a tamano y latencia, no un sustituto directo en detalle fino.

## Limitaciones y advertencias

- La fidelidad al profesor es notablemente inferior a la de los modelos mayores (delta1 de 0,7242 frente a 1,000 del profesor en el conjunto de 700 imagenes); la brecha se concentra en estructura fina y alta frecuencia.
- El rendimiento cae drasticamente fuera de 336x448: a 224x294 el delta1 baja a 0,6329 y a 518x686 a 0,7301. No es recomendable usar resoluciones muy distintas del punto optimo.
- La cuantizacion a 4-bit colapsa la calidad (delta1 0,6456) y no se distribuye; solo FP32 e INT8 son viables.
- Riesgo de alucinacion en regiones sin textura o con patrones repetitivos, comun en modelos de profundidad monocular; no hay validacion especifica en la informacion disponible.
- Es un modelo de profundidad relativa, no metrica: requiere alineamiento escala-desplazamiento para obtener distancias absolutas.
- No procesa texto ni lenguaje; no dispone de capacidades multilingues ni de agentes.
- Modelo comunitario independiente, no oficial de Depth Anything; el soporte y mantenimiento dependen del autor.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos especificos del dataset de entrenamiento (NYUv2 es predominantemente interiores).
- El autor advierte que no es un fine-tune ni derivado de Depth Anything V2; la comparacion con este debe hacerse solo a efectos de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Petrouil/EfficientViT-Depth-5M
- Repo INT8: https://huggingface.co/Petrouil/EfficientViT-Depth-5M-int8
- Depth Anything V2 (profesor): https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- EfficientViT (encoder): https://github.com/mit-han-lab/efficientvit
- Dataset NYUv2: https://cs.nyu.edu/~silberman/datasets/nyu_depth_v2.html
- ONNX Runtime: https://onnxruntime.ai/
