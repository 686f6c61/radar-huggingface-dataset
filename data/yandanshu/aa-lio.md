# yandanshu/AA-LIO

## Resumen

AA-LIO es un conjunto de dos checkpoints ONNX preentrenados que acompanan al trabajo "AA-LIO: Axis-Aware LiDAR-Inertial Odometry for Dynamic and Geometrically Degenerate Road Tunnels" (arXiv:2612.26110), desarrollado por Danshu Yan y Zhiguo Zhao. No es un modelo de lenguaje, sino un par de redes neuronales ligeras orientadas a robotica y conduccion autonoma: un clasificador CNN de 4 capas que determina en linea si el vehiculo circula por un tunel, y un segmentador de seccion transversal basado en YOLO26 que separa trafico dinamico en una sola trama LiDAR.

Su relevancia radica en que ambos modelos estan disenados para inferencia en tiempo real sobre CPU mediante ONNX Runtime C++, integrandose dentro del repositorio ROS de AA-LIO. El clasificador ocupa 185 KB y tarda 0,53-0,54 ms por inferencia; el segmentador ocupa 6,0 MB y tarda 3,48-5,89 ms. Son, por tanto, componentes auxiliares de un sistema de odometria LiDAR-inercial mas amplio, no modelos autonomos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador CNN de 4 capas (tunnel_classifier) y YOLO26 (cross_section_seg) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen ya en ONNX (float32 para entrada, uint8 para salida del segmentador) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio incluye dos modelos diferenciados. `tunnel_classifier.onnx` es una CNN de 4 capas que recibe un tensor `float32 [1, 2, 32, 256]` (mapa de ocupacion esferica y log-range) y produce `float32 [1, 1]` con la probabilidad de encontrarse en un tunel. `cross_section_seg.onnx` es un modelo YOLO26 de segmentacion que recibe `float32 [1, 3, 128, 256]` (rejilla de seccion transversal curvada) y devuelve una mascara `uint8 [1, 128, 256]` de trafico dinamico por trama.

No se dispone de informacion sobre el numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, dado que no se trata de un modelo de lenguaje. La innovacion tecnica principal descrita en el articulo es el enfoque "axis-aware" para odometria LiDAR-inercial en tuneles con degeneracion geometrica y trafico dinamico; los dos modelos ONNX son componentes auxiliares de ese pipeline, no el sistema completo.

## Capacidades

- Clasificacion binaria en linea de presencia de tunel a partir de ocupacion esferica y log-range.
- Segmentacion de trafico dinamico por trama LiDAR en seccion transversal curvada.
- Inferencia en tiempo real sobre CPU mediante ONNX Runtime C++ (0,53-0,54 ms para el clasificador; 3,48-5,89 ms para el segmentador).
- Integracion con el repositorio ROS de AA-LIO para odometria LiDAR-inercial.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.

## Casos de uso

- Odometria LiDAR-inercial en tuneles de carretera: el clasificador `tunnel_classifier` detecta en linea la entrada y permanencia en tuneles (0,53 ms por inferencia) para activar el modo axis-aware del pipeline AA-LIO, que mitiga la degeneracion geometrica caracteristica de estas estructuras.
- Segmentacion de trafico dinamico en trama LiDAR: `cross_section_seg` genera una mascara `uint8 [1, 128, 256]` que permite descartar objetos moviles antes de la estimacion de odometria, reduciendo el error en escenarios con trafico denso.
- Despliegue en vehiculos con computo limitado: ambos modelos suman 6,2 MB y se ejecutan integramente en CPU (3,48-5,89 ms el segmentador), lo que permite su uso en plataformas embebidas sin GPU dedicada.
- Integracion en stacks ROS para robotica movil: los checkpoints se invocan desde el repositorio ROS de AA-LIO y pueden reutilizarse en cualquier pipeline que consuma ocupacion esferica o rejillas de seccion transversal.
- Investigacion en SLAM y odometria: los modelos sirven como componentes de referencia para reproducir los resultados del articulo arXiv:2612.26110 en entornos de tuneles con degeneracion geometrica.
- Validacion y prototipado rapido: la descarga via `huggingface_hub` y el formato ONNX permiten integrar los modelos en scripts Python o C++ sin necesidad de reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tiempos de inferencia en CPU: 0,53-0,54 ms para `tunnel_classifier.onnx` y 3,48-5,89 ms para `cross_section_seg.onnx`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; ambos modelos estan disenados para ejecucion en CPU mediante ONNX Runtime C++.
- GPU recomendadas: no disponible; el diseno apunta explicitamente a CPU.
- Cabe en consumer GPU: si, aunque el caso de uso previsto es CPU; el clasificador ocupa 185 KB y el segmentador 6,0 MB.
- Opciones de despliegue: ONNX Runtime C++ dentro del repositorio ROS de AA-LIO; tambien descarga via `huggingface_hub` para uso en Python.
- Latencia y throughput estimados: 0,53-0,54 ms por inferencia para el clasificador y 3,48-5,89 ms para el segmentador en CPU (datos del autor).

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (clasificacion de tunel y segmentacion de trafico LiDAR en ONNX) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Los modelos estan especializados en el dominio de tuneles de carretera y trafico dinamico LiDAR; su rendimiento fuera de ese dominio no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo linguistico.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; conviene revisar los terminos exactos del repositorio antes de integrarlo en producto.
- El tamano del repositorio figura como 0.0 GB en Hugging Face, lo que sugiere que los pesos pueden no estar completamente cargados o que la metrica no se ha actualizado; verificar la disponibilidad real de los ficheros antes de depender de ellos en produccion.
- El articulo asociado (arXiv:2612.26110) tiene fecha 2026, por lo que conviene confirmar su publicacion definitiva y la disponibilidad del codigo en GitHub antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yandanshu/AA-LIO
- Paper (arXiv): https://arxiv.org/abs/2612.26110
- Codigo (GitHub): https://github.com/yandanshu/AA-LIO
- Demo video (YouTube): https://youtu.be/FY-o6wYpUGE
