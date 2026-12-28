# Xylolabs/rtdetr_v2_r18vd-CoreML

## Resumen

rtdetr_v2_r18vd-CoreML es una conversion a Core ML del detector de objetos RT-DETRv2 de PekingU (variante ResNet-18 vd), distribuida por Xylolabs. El paquete emplea pesos cuantizados a int8 (21 MB) y esta compilado para ejecutarse en el Neural Engine de los chips Apple Silicon, resolviendo el problema de desplegar deteccion de objetos en tiempo casi real directamente en dispositivos macOS sin depender de frameworks como PyTorch en produccion.

El modelo original es un detector basado en DETR (transformer end-to-end) que predice hasta 300 cajas por imagen para las 80 clases de COCO, sin necesidad de non-maximum suppression. La version Core ML mantiene practicamente la misma precision (47,8 Box AP frente a 47,9 del original en FP32) con un consumo de energia de 137 mJ por imagen en Neural Engine, un 39% de la energia que consume la GPU en la misma tarea.

Es relevante para desarrolladores que necesitan inferencia local en Mac con bajo consumo energetico, ya que requiere unicamente coremltools y el paquete descargado de Hugging Face, y se ejecuta sobre el hardware neuronal de Apple de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (detector transformer end-to-end, backbone ResNet-18 vd) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: vision por computador) |
| Tipos de cuantizacion | int8 (pesos); se menciona tambien Core ML FP16 para comparativa |
| Idiomas soportados | no disponible (no aplica: deteccion de objetos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML package (int8) |
| Entrada | `image`, tensor 1 x 3 x 640 x 640, RGB normalizado [0, 1] |
| Salidas | `logits` (1 x 300 x 80, scores antes de sigmoid) y `boxes` (1 x 300 x 4, centro x, centro y, ancho y alto relativos) |
| Tarea | object-detection (80 clases COCO) |
| Tamano del paquete | 21 MB |

## Arquitectura y entrenamiento

El modelo base es RT-DETRv2 (`PekingU/rtdetr_v2_r18vd`), un detector de objetos end-to-end basado en arquitectura transformer que evita la necesidad de etapas post-procesado como NMS. La variante `r18vd` utiliza un backbone ResNet-18 con la modificacion "vd" del articulo RT-DETRv2, pensada para mejorar la representacion de caracteristicas en deteccion.

Xylolabs convierte el original PyTorch a un Core ML package con cuantizacion int8, optimizado para el Neural Engine. No se detalla en la informacion disponible el dataset de entrenamiento mas alla de COCO (80 clases) ni si hubo tecnicas de destilacion, RLHF o similar. La evaluacion se realiza sobre COCO val2017 completo (5.000 imagenes) a 640 x 640.

La innovacion practica de esta publicacion es la eficiencia: la inferencia en Neural Engine consume 137 mJ por imagen frente a 350 mJ en GPU FP16 y 372 mJ en CPU FP16, con una latencia de 25,4 ms por imagen en un Mac mini M4 con macOS 27.3. La precision practicamente no se degrada (47,8 frente a 47,9 Box AP en el original FP32).

## Capacidades

- Deteccion de objetos para las 80 clases de COCO en imagenes RGB de 640 x 640.
- Prediccion end-to-end de hasta 300 cajas por imagen sin non-maximum suppression.
- Salida de cajas relativas a la imagen (centro x, centro y, ancho, alto) y logits por clase antes de sigmoid.
- Ejecucion en Neural Engine de Apple Silicon con bajo consumo energetico.
- Inferencia en CPU y GPU de Apple mediante Core ML (`computeUnits` configurable).
- Script `detect.py` incluido para descargar el paquete, ejecutar deteccion y dibujar resultados.
- No dispone de tool calling, agentes, capacidades multilingues, vision generativa ni modo de razonamiento: es exclusivamente un detector de objetos.

## Casos de uso

- **Deteccion de objetos en aplicaciones macOS nativas**: integrar el paquete en una app Swift con `computeUnits = .cpuAndNeuralEngine` para procesar fotogramas o imagenes del usuario con 25,4 ms por imagen y bajo consumo energetico, adecuado para apps de analisis de fotos o catalogacion.
- **Procesamiento por lotes en Mac mini o Mac Studio**: usar el paquete como servidor local de deteccion para pipelines de etiquetado de imagenes, aprovechando los 137 mJ por imagen frente a alternativas en GPU.
- **Automatizacion de control de calidad en manufactura**: analizar imagenes fijas capturadas por camaras y detectar los 80 tipos de objetos COCO (personas, herramientas, vehiculos) en estaciones Mac sin GPU dedicada.
- **Prototipado rapido con Core ML**: emplear el paquete como punto de partida para proyectos que quieran convertirse a Core ML sin redactar el pipeline de conversion desde PyTorch.
- **Aplicaciones de accesibilidad**: detectar objetos relevantes en imagenes para asistir a usuarios con descripcion contextual en tiempo real en dispositivos Apple Silicon.
- **Deteccion en aplicaciones de vigilancia o analisis de video local**: procesar fotogramas individuales en Mac, donde la ausencia de NMS y el uso de Neural Engine simplifican el despliegue y reducen el consumo.
- **Investigacion comparativa de eficiencia energetica**: usar los datos publicados de AP, latencia y energia para evaluar modelos de deteccion en hardware Apple frente a alternativas PyTorch/ONNX.

## Benchmarks y rendimiento

Evaluacion sobre COCO val2017 completo (5.000 imagenes), 640 x 640, mejores 100 detecciones por imagen. Velocidad y energia medidas en un Mac mini con Apple M4 y macOS 27.3, una imagen cada vez.

| Build | Ejecuta en | Box AP | Tiempo por imagen | Energia por imagen |
|---|---|---:|---:|---:|
| Original, PyTorch FP32 | Servidor CPU | 47,9 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 47,8 | 25,4 ms | 137 mJ |
| Core ML FP16 | GPU | no disponible | 23,5 ms | 350 mJ |
| Core ML FP16 | CPU | no disponible | 38,9 ms | 372 mJ |

La medicion de energia es la estimacion del propio chip para CPU, GPU, Neural Engine y memoria, incluyendo consumo en reposo; la carga y redimensionado de la imagen no cuentan. Los intervalos y condiciones completas estan en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- **Equipo**: Apple Silicon con macOS 15 o posterior (el ejemplo usa Mac mini con Apple M4 y macOS 27.3).
- **VRAM**: no aplica en el sentido tradicional; el paquete pesa 21 MB en int8 y se ejecuta en memoria unificada del chip Apple.
- **Unidad de ejecucion**: Neural Engine (recomendado por eficiencia), GPU o CPU mediante Core ML; en Swift se recomienda `computeUnits = .cpuAndNeuralEngine`.
- **GPU dedicada**: no soportada; requiere hardware Apple Silicon o, en su defecto, CPU (no documentado para Intel Mac).
- **Despliegue**: Core ML (`coremltools`), script `detect.py` incluido; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision Core ML).
- **Latencia**: 25,4 ms por imagen en Neural Engine, 23,5 ms en GPU y 38,9 ms en CPU (Core ML FP16) en Mac mini M4.
- **Consumo**: 137 mJ por imagen en Neural Engine (int8) frente a 350 mJ en GPU FP16 y 372 mJ en CPU FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP COCO val2017 | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| **rtdetr_v2_r18vd-CoreML (este)** | no disponible (int8, 21 MB) | 640 x 640 | 47,8 | Apache-2.0 | Core ML, Neural Engine |
| PekingU/rtdetr_v2_r18vd (original PyTorch) | no disponible | 640 x 640 | 47,9 | Apache-2.0 | PyTorch |
| Core ML FP16 (mismo modelo) | no disponible | 640 x 640 | no disponible | Apache-2.0 | Core ML, GPU/CPU |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros detectores (YOLO, DETR, DINO) en igualdad de condiciones; solo se documenta la comparativa interna entre builds del mismo modelo.

## Limitaciones y advertencias

- Limita su salida a las 80 clases de COCO; no detecta clases fuera de ese conjunto.
- La imagen debe redimensionarse a 640 x 640 sin mantener la relacion de aspecto, lo que puede deformar objetos en imagenes con proporciones extremas.
- No necesita NMS, pero igual que el original puede devolver el mismo objeto dos veces en aproximadamente el 1,5% de las detecciones con score superior a 0,5.
- Requiere macOS 15 o posterior y Apple Silicon; no hay ruta documentada para Linux, Windows o GPU NVIDIA.
- El primer arranque tarda unos segundos porque macOS compila el paquete para el Neural Engine.
- Los logits se proporcionan antes de sigmoid; el consumidor debe aplicar la activacion para obtener probabilidades.
- Los nombres de clase estan en `config.json`; es necesario leerlos para interpretar la salida.
- No se documentan sesgos especificos del modelo ni evaluaciones fuera de COCO val2017.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse los terminos de `NOTICE` del repositorio.
- El paquete tiene 0,0 GB de tamano de repo reportado, incompatible con los 21 MB indicados para los pesos; conviene verificar los archivos reales antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/rtdetr_v2_r18vd-CoreML
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Revision concreta del modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd/tree/5650961749fa93567c0d46fc7f43ea4f9e914107
- Guia del model zoo: https://modelzoo.xylolabs.com/m/rtdetr_v2_r18vd-coreml/
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo `BENCHMARKS.md` del repositorio: referenciado en la model card, no se dispone de URL directa en la informacion disponible.
