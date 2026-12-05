# nxp/nanodet-m-imx

## Resumen

NanoDet-m-imx es una variante optimizada y cuantizada del detector de objetos NanoDet-m-0.5x, publicada por NXP en Hugging Face. Se trata de un modelo de deteccion de objetos anchor-free, muy ligero, disenado para ejecutarse en tiempo real sobre los procesadores de aplicaciones i.MX de NXP (8M Plus, 93, 95, 952) y sobre microcontroladores i.MX RT1170 y RT700. El modelo base fue creado por RangiLyu bajo licencia Apache-2.0 y NXP lo ha modificado para adaptarlo a su ecosistema de inferencia embebida.

La relevancia de esta ficha radica en que no es un modelo de lenguaje ni un transformer generativo, sino un detector convolucional compacto de 204.179 parametros, con un peso de solo 364 KB en int8, que procesa imagenes RGB de 320x320 y detecta las 80 clases de COCO. NXP ha realizado cirugia de grafo para conservar unicamente el nivel de salida de stride 32 y ha extraido el post-procesado (decodificacion de cajas y NMS) fuera del grafo, de modo que la red devuelve tensores crudos que deben decodificarse en NumPy.

El modelo se distribuye compilado para distintos aceleradores: LiteRT sobre CPU en i.MX 8M Plus, Vela/Ethos-U65 en i.MX 93, eIQ Neutron NPU en i.MX 95 e i.MX 952, y como arrays de bytes en C para TensorFlow Lite Micro en los MCU RT1170 y RT700. Es, por tanto, una pieza de referencia para quien necesite vision por computador de baja latencia en el borde, no un modelo para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN anchor-free (NanoDet-m-0.5x), solo nivel de salida stride 32 |
| Parametros totales | 204.179 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | int8 post-training quantization (entrada y salida int8) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT (modelo derivado); modelo base Apache-2.0 |
| Formato de pesos | TFLite (LiteRT), byte arrays en C para TFLite Micro |
| Entrada | imagen RGB (1, 320, 320, 3), int8 |
| Salidas | scores (10, 10, 80) int8 y cajas sin decodificar (10, 10, 32) int8 |
| FLOPS | 158,069 MOPS |
| Tamano en disco (int8) | 364 KB |
| Framework origen | PyTorch |
| Plataformas objetivo | i.MX 8M Plus, i.MX 93, i.MX 95, i.MX 952, i.MX RT1170, i.MX RT700 |

## Arquitectura y entrenamiento

El modelo base NanoDet es un detector anchor-free de una sola etapa pensado para dispositivos moviles. La variante m-0.5x emplea un backbone ligero y una cabeza de deteccion que regresa, para cada ancla, cuatro coordenadas de caja y una puntuacion de confianza por clase. NXP ha aplicado cirugia de grafo mediante un parche (`nanodet.patch`) que conserva unicamente el nivel de salida mas grueso (stride 32), eliminando los niveles de mayor resolucion. Esto reduce drasticamente el coste de inferencia y de decodificacion, pero implica que el modelo solo detecta objetos medianos y grandes, no pequenos.

La conversion de formato sigue una cadena PyTorch a ONNX, luego a OpenVINO, despues a TensorFlow SavedModel y finalmente a TensorFlow Lite. La cuantizacion es post-training int8 completa, calibrada con 100 imagenes del conjunto de validacion de COCO 2017. Para i.MX 93 se compila con Vela (tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`, configuracion `ethos-u65-256` y `--optimise Performance`); para i.MX 95 e i.MX 952 se usa el eIQ Neutron SDK en versiones 3.1.3, 3.2.1 y 3.2.3; y para los MCU se exporta en layout NHWC sin el permute de salida y se empaqueta como cabeceras C para MCUXpresso SDK 26.09.00. No se documenta en la informacion disponible el numero de tokens ni el esquema de entrenamiento original mas alla de que el modelo base fue entrenado sobre COCO.

## Capacidades

- Deteccion de objetos en imagenes RGB de 320x320 con 80 clases COCO.
- Inferencia en tiempo real en hardware embebido de NXP (MPU y MCU).
- Modelo totalmente cuantizado int8, adecuado para aceleradores NPU (Ethos-U65, eIQ Neutron).
- Salida de tensores crudos que permite implementar decodificacion de cajas (Generalized Focal Loss) y NMS en el host.
- Despliegue en LiteRT para MPU y en TensorFlow Lite Micro para MCU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No incluye modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Deteccion de peatones y vehiculos en camaras de vigilancia urbana: el modelo procesa fotogramas de 320x320 en la NPU del i.MX 95, liberando la CPU para otras tareas del sistema.
- Control de calidad en lineas de produccion industrial: con el i.MX 8M Plus se puede inspeccionar la presencia y posicion de piezas medianas o grandes en la banda transportadora a baja latencia.
- Robotica de bajo consumo: el i.MX RT1170 con TFLite Micro permite ejecutar deteccion a bordo de un microcontrolador sin sistema operativo, ideal para drones o robots de pequeno tamano.
- Sistemas de conteo de aforo en comercios: el modelo detecta personas en imagenes de camaras fijas y el conteo se realiza en el host tras el NMS, sin enviar video a la nube.
- Automatizacion agricola: deteccion de frutos o animales de tamano medio en imagenes capturadas por camaras montadas en maquinaria, usando el i.MX 93 con Ethos-U65.
- Domotica y electronica de consumo: sensores de presencia basados en camara que ejecutan el detector en el i.MX 8M Plus para activar luces o alarmas localmente.
- Prototipado rapido en MCU: gracias a los byte arrays en C y al SDK de MCUXpresso, se puede integrar la deteccion en firmware de RT700 sin toolchain de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona datos de complejidad (158,069 MOPS) y tamano (364 KB int8, 204.179 parametros), pero no reporta mAP, latencia ni throughput medidos en cada plataforma.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para memoria unificada o SRAM de sistemas embebidos, no para GPU de servidor.
- Huella de memoria: 364 KB de pesos int8 mas los buffers de activacion del grafo, muy por debajo de los recursos tipicos de un MPU i.MX.
- GPU recomendadas: no aplica. El despliegue se realiza en CPU (i.MX 8M Plus), NPU Ethos-U65 (i.MX 93) o NPU eIQ Neutron (i.MX 95, i.MX 952).
- Cabe en consumer GPU: no es su objetivo, aunque podria ejecutarse en cualquier GPU via TFLite si se necesitara, sin aprovechar sus aceleradores.
- Opciones de despliegue: LiteRT (TFLite) en MPU, TensorFlow Lite Micro en MCU, con artefactos precompilados por plataforma y version de BSP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Enfoque |
|---|---|---|---|---|---|
| NanoDet-m-imx (este) | 204.179 | 320x320 | 80 COCO | MIT (base Apache-2.0) | Deteccion embebida int8, solo stride 32 |
| NanoDet-m-0.5x original | no disponible en la informacion | 320x320 | 80 COCO | Apache-2.0 | Deteccion movil multiescala |
| MobileNet-SSD | no disponible en la informacion | 300x300 | 80 COCO | Apache-2.0 | Deteccion movil con backbone MobileNet |
| YOLOv5n | no disponible en la informacion | 640x640 | 80 COCO | GPL-3.0 | Deteccion movil de proposito general |

La comparativa se limita a caracteristicas cualitativas porque la informacion proporcionada no incluye cifras de precision ni latencia de los modelos alternativos. La diferencia clave de esta variante frente al NanoDet original es la eliminacion de los niveles finos, lo que la hace mas rapida pero incapaz de detectar objetos pequenos.

## Limitaciones y advertencias

- No detecta objetos pequenos: al conservar solo el nivel de stride 32, la resolucion efectiva de deteccion es muy baja (10x10 celdas).
- El post-procesado (decodificacion GFL y NMS) no esta en el grafo; el integrador debe implementarlo en NumPy o C, como muestra `example.py`.
- La cuantizacion int8 puede degradar la precision respecto al modelo en punto flotante; no se reportan metricas de esa perdida.
- El modelo esta especializado en las 80 clases de COCO; no cubre clases personalizadas sin reentrenamiento.
- La licencia del derivado es MIT, pero el modelo base es Apache-2.0; conviene revisar ambas para uso comercial.
- Los artefactos estan atados a versiones concretas de BSP, Vela y eIQ Neutron SDK; actualizar el BSP puede requerir recompilar.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si de falsos positivos en deteccion, especialmente con objetos de tamano pequeno o condiciones de iluminacion adversas.

## Enlaces

- Hugging Face: https://huggingface.co/nxp/nanodet-m-imx
- Modelo base NanoDet (GitHub): https://github.com/RangiLyu/nanodet
- Vela (Ethos-U): https://github.com/nxp-imx/ethos-u-vela
- Imagen de ejemplo (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Moscow_bus_151872_2022-05.jpg
- Assets del repositorio: https://huggingface.co/nxp/nanodet-m-imx/tree/main/assets
