# UGREENDEV/RK182X-CNN-YOLO11s

## Resumen

CNN-YOLO11s-T20 es un modelo de deteccion de objetos por CNN publicado por UGREENDEV en Hugging Face, convertido a formato RKNN a partir del modelo Ultralytics YOLO11s en ONNX para ejecutarse sobre los aceleradores NPU Rockchip RK1820 y RK1828. El repositorio ofrece una configuracion unica optimizada para inferencia en dispositivos embebidos: entrada de 640x640, cuantizacion w8a8 y uso de un unico nucleo NPU.

El modelo resuelve el problema de desplegar deteccion de objetos en hardware Rockchip con runtime RKNN v1.1.0, permitiendo ejecutar una red YOLO11s de forma eficiente en placas integradas sin necesidad de GPU dedicada. Es relevante para desarrolladores que trabajan en sistemas de vision por computador en el borde (edge AI), donde el consumo, el espacio y la compatibilidad con la NPU del SoC son factores criticos.

Se trata de un modelo de vision puro, sin capacidades de lenguaje natural ni generacion de texto. Su valor esta en la portabilidad del modelo original de Ultralytics al ecosistema RKNN, con verificacion de integridad mediante SHA-256 y documentacion de compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLO11s, red convolucional de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | other (modelo fuente bajo AGPL v3.0; se aplican ademas las licencias de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); modelo fuente en ONNX |

## Arquitectura y entrenamiento

CNN-YOLO11s-T20 deriva de Ultralytics YOLO11s, una red neuronal convolucional de tipo single-stage para deteccion de objetos. El repositorio proporciona la version convertida al formato RKNN, que compila el grafo ONNX original para ejecutarlo sobre la NPU de los chips RK1820 y RK1828 con cuantizacion w8a8 y resolucion de entrada de 640x640.

No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset) ni si el proceso de conversion incluyo ajuste fino o calibracion de cuantizacion especifica. La configuracion incluida usa un unico nucleo NPU (RKNN Runtime v1.1.0) y requiere el driver y runtime RKNN correspondientes, verificables en el dispositivo mediante `rknn-smi -v`.

## Capacidades

- Deteccion de objetos en imagenes con resolucion de entrada de 640x640, heredada de YOLO11s.
- Inferencia sobre NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Cuantizacion w8a8 que reduce el consumo de memoria y acelera la inferencia en hardware embebido.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades conversacionales.
- No dispone de soporte de tool calling ni de agentes.
- No dispone de capacidades multilingues (modelo puramente de vision).
- Verificacion de integridad de los ficheros mediante SHA-256.

## Casos de uso

- Vigilancia en el borde: desplegar el modelo en una placa con RK1820 o RK1828 para detectar personas y objetos en video en tiempo real, sin depender de la nube, gracias al formato RKNN optimizado para NPU.
- Automatizacion industrial: inspeccion visual de productos en cinta transportadora, detectando defectos o piezas en imagenes de 640x640 en un dispositivo embebido de bajo consumo.
- Domotica y seguridad: camaras IP basadas en Rockchip que ejecutan deteccion local de intrusiones o presencia, reduciendo el ancho de banda al enviar solo alertas.
- Robotica de bajo consumo: percepcion basica para robots moviles o drones equipados con SoC Rockchip, usando la NPU para detectar obstaculos u objetos.
- Agricultura de precision: deteccion de plagas, frutos o vegetacion en dispositivos de campo con energia limitada, aprovechando la cuantizacion w8a8.
- Prototipado en borde: validar rapidamente modelos YOLO11s en placas RK182x antes de escalar a produccion, con verificacion de integridad de ficheros y versionado del runtime RKNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chips soportados: RK1820 y RK1828 (NPU Rockchip).
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar la version en el dispositivo con `rknn-smi -v`.
- VRAM: no aplica; el modelo se ejecuta sobre NPU embebida con cuantizacion w8a8. No se informa del consumo exacto de memoria.
- GPU recomendadas: no disponible; el despliegue esta orientado a NPU Rockchip, no a GPU.
- Cabe en consumer GPU: no aplica (formato RKNN especifico para NPU Rockchip).
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828; descarga completa o por configuracion via `hf download` o `snapshot_download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CNN-YOLO11s-T20 (este modelo) | no disponible | 640x640 | other (fuente AGPL v3.0) | Hugging Face, formato RKNN para RK1820/RK1828 |
| Ultralytics YOLO11s | no disponible | 640x640 | AGPL v3.0 | Ultralytics / GitHub, formato ONNX/PyTorch |
| no disponible | - | - | - | - |

No se dispone de informacion sobre otros modelos comparables en la fuente proporcionada mas alla del modelo fuente Ultralytics YOLO11s.

## Limitaciones y advertencias

- Licencia: el modelo fuente es AGPL v3.0, lo que impone obligaciones de copyleft para uso en red; ademas se aplican las licencias de RKNN Toolkit y RKNN Runtime. Revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Compatibilidad restringida: solo funciona en RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatible.
- Riesgo de alucinacion: no aplica como tal, pero la deteccion puede producir falsos positivos y falsos negativos propios de YOLO11s, agravados por la cuantizacion w8a8.
- Sin capacidades de lenguaje ni contexto textual.
- No se proporcionan datos de entrenamiento ni metricas de precision (mAP) en la informacion disponible.
- Debe usarse conjuntamente con los ficheros de la configuracion seleccionada y verificar su integridad con SHA-256 antes del despliegue.
- El repositorio indica un tamano de 0.0 GB y cero descargas; la disponibilidad y mantenimiento del artefacto pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO11s
- Repositorio Ultralytics (modelo fuente): https://github.com/ultralytics/ultralytics
- Documentacion de configuracion incluida en el repo: `YOLO11s-640x640-w8a8-1/README.md` y `README_CN.md` (dentro del repositorio de Hugging Face)
- Ficheros de licencia y atribucion: `LICENSE` y `NOTICE` (dentro del repositorio de Hugging Face)
