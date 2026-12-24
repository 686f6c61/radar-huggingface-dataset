# UGREENDEV/RK182X-CNN-YOLOv6s

## Resumen

CNN-YOLOv6s-T20 es un modelo de deteccion de objetos basado en la arquitectura CNN YOLOv6s, publicado por UGREENDEV como derivado convertido a formato RKNN del modelo original meituan/YOLOv6. El repositorio proporciona artefactos listos para ejecutarse en los aceleradores NPU Rockchip RK1820 y RK1828, con una unica configuracion disponible: resolucion 640x640, cuantizacion w8a8 y un nucleo NPU.

El modelo resuelve la necesidad de desplegar deteccion de objetos en dispositivo (edge) sobre hardware Rockchip RK182X sin tener que realizar la conversion a RKNN por cuenta propia. Requiere RKNN Runtime v1.1.0 y los drivers correspondientes, y se distribuye con checksums SHA-256 para verificar la integridad de los ficheros antes del despliegue.

Es relevante ahora porque la familia RK182X es reciente en el ecosistema Rockchip y la disponibilidad de modelos convertidos y verificados para estas NPU es escasa. El repositorio no incluye pesos en safetensors ni GGUF: solo artefactos RKNN empaquetados por directorio de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOv6s, derivado de meituan/YOLOv6) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | w8a8 (8 bits de pesos y 8 bits de activaciones) |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin componente de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | RKNN (runtime v1.1.0); no se distribuyen safetensors ni GGUF |

| Parametro adicional | Valor |
|---|---|
| Resolucion de entrada | 640x640 |
| Chips soportados | RK1820, RK1828 |
| Nucleos NPU utilizados | 1 |
| Version de runtime RKNN | v1.1.0 |
| Directorio de configuracion | YOLOv6s-640x640-w8a8-1 |
| Verificacion de integridad | SHA256SUMS en el directorio de configuracion |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional (CNN) de la familia YOLOv6s, orientada a deteccion de objetos en una sola etapa. La model card no documenta la arquitectura interna del backbone ni la cabeza de deteccion; unicamente indica que el origen es el repositorio meituan/YOLOv6 y que el artefacto se ha convertido a RKNN para los chips RK1820 y RK1828.

No se proporcionan datos sobre el conjunto de entrenamiento, numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos ni si se aplico refinamiento o destilacion. Tampoco se documenta si la cuantizacion w8a8 se realizo con calibracion post-entrenamiento o con quantizacion consciente del entrenamiento. La conversion a RKNN se realizo con RKNN Runtime v1.1.0 y el resultado se empaqueta con manifiesto `config.json`, checksums SHA-256 y ficheros de atribucion (`NOTICE`).

## Capacidades

- Deteccion de objetos en imagenes a resolucion 640x640 mediante una CNN YOLOv6s.
- Inferencia en NPU Rockchip RK1820 y RK1828 con cuantizacion w8a8 en un unico nucleo NPU.
- Salida de cajas delimitadoras y clases segun el formato estandar de YOLOv6; la model card no detalla el numero de clases ni el vocabulario del dataset de origen.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues (no hay componente de lenguaje).
- No se documentan capacidades de vision adicionales como segmentacion, pose o profundidad.

## Casos de uso

- Deteccion de objetos en camaras IP con SoC Rockchip RK1820/RK1828: el modelo se carga directamente en la NPU del dispositivo mediante RKNN Runtime v1.1.0, sin conversion adicional, y procesa fotogramas de 640x640 en un unico nucleo NPU.
- Sistemas de videovigilancia perimetral en aplicaciones industriales: al ejecutarse integramente en la NPU, libera la CPU del dispositivo para tareas de codificacion de video y transmision.
- Conteo de objetos en cintas transportadoras o lineas de produccion: la entrada fija de 640x640 y la cuantizacion w8a8 permiten un pipeline determinista y de baja latencia sobre hardware empotrado.
- Robotica movil de bajo consumo: la deteccion a bordo con un solo nucleo NPU reduce el consumo energetico frente a soluciones en GPU o CPU.
- Deteccion en dispositivos de borde para ciudades inteligentes (trafico, aforo, ocupacion de plazas) donde el hardware disponible es una placa Rockchip RK1828.
- Validacion de pipelines de despliegue RKNN en entornos de desarrollo: el repositorio incluye `config.json`, `SHA256SUMS` y `NOTICE`, lo que permite verificar integridad y reproducibilidad antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de mAP, precision, recall, latencia ni throughput para el modelo convertido ni para el modelo original.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1820 o RK1828, con 1 nucleo NPU asignado a la configuracion `YOLOv6s-640x640-w8a8-1`.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; la version en el dispositivo se comprueba con `rknn-smi -v` antes de ejecutar.
- VRAM/RAM: no disponible. No se documenta el consumo de memoria del artefacto RKNN.
- GPU recomendadas: no aplica; el modelo esta convertido exclusivamente para NPU Rockchip y no se distribuyen pesos en formatos ejecutables en GPU (safetensors, GGUF, ONNX).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UGREENDEV/RK182X-CNN-YOLOv6s | CNN YOLOv6s | 640x640 | w8a8 | RK1820, RK1828 | GPL-3.0 | Hugging Face (RKNN) |
| meituan/YOLOv6 (modelo origen) | CNN YOLOv6 | configurable | pesos en precision completa | GPU/CPU generica | GPL-3.0 | GitHub, PyTorch |
| Otros modelos RKNN para RK182X | no disponible | no disponible | no disponible | RK182X | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre el modelo convertido y el original, ni de otros artefactos RKNN publicados para la misma familia de chips.

## Limitaciones y advertencias

- Restriccion de hardware: solo funciona en RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU, CPU ni a otros aceleradores sin reconversion.
- Licencia GPL-3.0: los artefactos son derivados del modelo original y quedan sujetos a dicha licencia. El uso comercial exige cumplir las obligaciones de copyleft de la GPL-3.0, lo que puede afectar a productos propietarios que integren el modelo.
- Licencias adicionales: se aplican tambien las licencias de RKNN Toolkit y RKNN Runtime; las librerias de runtime no se incluyen en el repositorio.
- Integridad: es obligatorio verificar las sumas SHA-256 con `sha256sum -c SHA256SUMS` antes del despliegue y utilizar conjuntamente los ficheros del directorio de configuracion seleccionado.
- Sesgos: no se documenta la composicion del dataset de entrenamiento, por lo que se desconocen sesgos de clase, dominio o condiciones de iluminacion.
- Alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos propios de la deteccion con cuantizacion w8a8.
- Clases y dominio: la model card no indica el numero de clases ni el dataset; debe consultarse el `config.json` del directorio de configuracion antes de asumir compatibilidad con un dominio concreto.
- Rendimiento: no hay datos publicados de mAP ni latencia, por lo que no es posible garantizar umbrales de precision en produccion sin una evaluacion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLOv6s
- Repositorio del modelo origen: https://github.com/meituan/YOLOv6
- Documentacion de configuracion (ingles): YOLOv6s-640x640-w8a8-1/README.md (dentro del repositorio)
- Documentacion de configuracion (chino): YOLOv6s-640x640-w8a8-1/README_CN.md (dentro del repositorio)
- Licencia: LICENSE (GPL-3.0, dentro del repositorio)
- Atribucion y detalles de conversion: NOTICE (dentro del repositorio)
