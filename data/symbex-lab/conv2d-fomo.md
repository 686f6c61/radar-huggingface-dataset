# symbex-lab/conv2d-fomo

## Resumen

SYMBEX-1 · FOMO person detector es un detector de personas completamente binario (red neuronal binaria, BNN) desarrollado por symbex-lab, orientado a microcontroladores y TinyML. Divide la imagen en una rejilla de 12 × 12 celdas y cada celda responde a la pregunta de si el centro de una persona cae en ella, siguiendo el estilo FOMO (Faster Objects, More Objects) popularizado por Edge Impulse. Se distribuye compilado como cabecera de C para lib_symbex.

El modelo emplea una arquitectura convolucional con todas las capas en 1 bit (pesos y activaciones binarios, calculados mediante conteo de bits sin multiplicaciones), con entrada de 96 × 96 RGB codificada como termómetro de 8 bits por color, un stem 3 × 3 con stride 2 y tres etapas a 48 × 48, 24 × 24 y 12 × 12 con 32-32-128 canales y bloques 1-2-2. Se entrenó sobre la clase *person* de Pascal VOC (16.551 imágenes de trainval y 4.952 de VOC 2007 test). Su relevancia radica en que es lo bastante pequeño (41,2 KB de flash para pesos y umbrales) para caber incluso en un ESP32 clásico sin PSRAM, donde las variantes INT8 de TFLite Micro y ESP-DL no entran.

El rendimiento, no obstante, es modesto: F1 de 31,76 ± 0,82 % en validación y 30,17 ± 0,56 % en test, comparable a las versiones FP32 e INT8 de la misma red, lo que indica que la binarización no añade una penalización medible en este caso. El modelo se publica con licencia Apache 2.0 y fecha de subida del 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN binaria (BNN) estilo FOMO, 1 bit en pesos y activaciones; grid 12 × 12 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 96 × 96 RGB) |
| Tipos de cuantizacion | binaria (1 bit); se menciona comparación con FP32 e INT8 en el benchmark |
| Idiomas soportados | no aplica (visión); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | cabecera C (`model_symbex.h`) para lib_symbex; `model.pth` en PyTorch |

## Arquitectura y entrenamiento

La red es una CNN binaria con entrada de 96 × 96 RGB codificada como termómetro de 8 bits por color. Tiene un stem 3 × 3 con stride 2 y tres etapas a resoluciones 48 × 48, 24 × 24 y 12 × 12, con 32-32-128 canales y bloques 1-2-2, atajos OR y un clasificador entero en cada celda de la rejilla. Todas las capas son binarias: pesos y activaciones de 1 bit computados por conteo de bits, sin multiplicaciones. El umbral de decisión se elige sobre las imágenes de validación y se pliega en el sesgo entero de la cabeza, por lo que en el chip no tiene coste.

Los datos provienen de Pascal VOC, clase *person*: VOC 2007 + 2012 trainval (16.551 imágenes), de las que 1.000 se reservan al azar con semilla fija como validación, y VOC 2007 test (4.952 imágenes, 4.528 personas) evaluado una sola vez. La receta emplea peso de persona 40, 100 épocas, solo etiquetas, y semillas 42, 43 y 44. Se usan las herramientas SYMBEX-1 (compilador CDT) y lib_symbex. La métrica puntúa precisión, recall y F1 de los centros de persona detectados, con coincidencia si el centro está a menos de 1,5 celdas. Se reporta que el modelo en chip es idéntico imagen a imagen a su simulación entera (100 % de igualdad en 1.000 imágenes de test por ejecución).

## Capacidades

- Detección de personas sobre imágenes de 96 × 96 RGB mediante predicción por celda en rejilla 12 × 12.
- Inferencia binaria (1 bit) optimizada para microcontroladores y TinyML.
- Ejecución en ESP32-S3 y ESP32 clásico sin PSRAM con distintos motores (standard, vertical, vertical low RAM).
- Clasificación entera con umbral plegado en el sesgo, sin coste adicional en chip.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modalidades distintas de la imagen.
- Reproducibilidad verificada: exportación a cabecera C con igualdad del 100 % frente a la simulación.

## Casos de uso

- Detección de presencia en dispositivos de bajo consumo: integración en un ESP32 clásico sin PSRAM, donde las variantes INT8 no caben, para activar un sensor o aviso cuando se detecta una persona.
- Contadores de aforo en espacios interiores: despliegue en nodos con cámara fija y rejilla 12 × 12 para estimar ocupación a bajo coste y sin conexión a la nube.
- Sistemas de seguridad en el borde: ejecución a 48-51 ms por imagen en ESP32-S3 (motor vertical) para alertas locales de intrusión en entornos sin infraestructura de servidor.
- Prototipado TinyML académico: uso como referencia reproducible (semillas 42-44, 100 % de igualdad chip-simulación) para estudiar redes binarias en microcontroladores.
- Automatización de bajo consumo en wearables o sensores autónomos: detección de personas con 41,2 KB de flash y 79-247 KB de RAM según motor y placa.
- Validación de pipelines de cuantización binaria: comparación directa con FP32 e INT8 en el mismo benchmark para medir el impacto de la binarización.

## Benchmarks y rendimiento

| | F1 validación (1.000 imágenes) | F1 test (4.952 imágenes) | Flash (pesos + umbrales) |
|---|---|---|---|
| FOMO 32-32-128 / 1-2-2, binaria | 31,76 ± 0,82 % | 30,17 ± 0,56 % | 41,2 KB |

| Placa | Pesos | Motor | Tiempo por imagen | RAM |
|---|---|---|---|---|
| ESP32-S3 | flash | standard | 126,35 ± 0,00 ms | 79 KB |
| ESP32-S3 | flash | vertical | 49,45 ± 0,09 ms | 206 KB |
| ESP32-S3 | flash | vertical, low RAM | 51,91 ± 0,13 ms | 165 KB |
| ESP32-S3 | RAM | standard | 123,89 ± 0,00 ms | 120 KB |
| ESP32-S3 | RAM | vertical | 48,40 ± 0,09 ms | 247 KB |
| ESP32-S3 | RAM | vertical, low RAM | 50,86 ± 0,13 ms | 206 KB |
| ESP32 (clásico, sin PSRAM) | flash | standard | 226,32 ± 0,02 ms | 143 KB |
| ESP32 (clásico, sin PSRAM) | RAM | standard | 210,74 ± 0,02 ms | 184 KB |

Mediciones a 240 MHz, mediana de 3 semillas y 1.000 imágenes de test por ejecución, con igualdad del 100 % frente a la simulación. La misma red en FP32 e INT8 (TFLite Micro, ESP-DL) obtiene 30,1-30,3 % de F1, sin diferencias medibles respecto a la versión binaria.

## Requisitos de hardware

- VRAM no aplica: el modelo está pensado para microcontroladores, no para GPU.
- RAM estática del programa de test: 79 KB (ESP32-S3, flash, standard) hasta 247 KB (ESP32-S3, RAM, vertical).
- Flash: 41,2 KB para pesos y umbrales.
- Placas validadas: ESP32-S3 (240 MHz) y ESP32 clásico sin PSRAM.
- El motor vertical no cabe en la RAM del ESP32 clásico; en ESP32-S3 reduce el tiempo a 48-51 ms por imagen.
- Despliegue mediante la cabecera C `model_symbex.h` con lib_symbex y las macros `-DSYMBEX_BOOL_VERTICAL`, `-DSYMBEX_BOOL_VERTICAL_LOW_RAM` y `-DSYMBEX_ROM=`.
- No se reportan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI, ni latencias o throughput fuera de las placas medidas.

## Comparativa con modelos similares

| Modelo | Formato | F1 test | Flash | Placa | Licencia |
|---|---|---|---|---|---|
| FOMO binaria (SYMBEX-1) | 1 bit | 30,17 ± 0,56 % | 41,2 KB | ESP32 y ESP32-S3 | Apache 2.0 |
| Misma red FP32 | FP32 | ~30,1-30,3 % | no disponible | no disponible | no disponible |
| Misma red INT8 (TFLite Micro / ESP-DL) | INT8 | ~30,1-30,3 % | no disponible | no entra en ESP32 clásico | no disponible |

La ventaja diferencial de la versión binaria es el tamaño (41,2 KB) y la capacidad de ejecutarse en un ESP32 clásico sin PSRAM, donde las variantes INT8 no caben. El rendimiento es equivalente a FP32 e INT8 dentro del margen reportado.

## Limitaciones y advertencias

- Rendimiento bajo: F1 en torno al 30 % en test; la detección de personas a 96 × 96 es difícil para redes de este tamaño.
- Solo detecta la clase *person* de Pascal VOC; no hay otras clases ni idiomas.
- La entrada está fija a 96 × 96 RGB; no se indica soporte para otras resoluciones.
- Riesgo de falsos positivos y negativos elevado por el F1 reportado; no apta para aplicaciones críticas de seguridad sin validación adicional.
- El motor vertical no cabe en la RAM del ESP32 clásico; esa placa requiere el motor standard.
- La licencia Apache 2.0 exige mantener los créditos del archivo NOTICE al redistribuir los modelos.
- La fecha de subida es del 15 de diciembre de 2026; no consta validación independiente ni tracción de la comunidad (0 descargas, 0 likes en el momento de la consulta).
- No se han publicado datos de sesgos más allá del conjunto Pascal VOC empleado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/conv2d-fomo
- Código y benchmark: https://github.com/Eden-sudo/Symbex-1 (`benchmarks/conv2d/fomo_voc_person`)
- Licencia: https://huggingface.co/symbex-lab/conv2d-fomo/blob/main/LICENSE
- Créditos: https://huggingface.co/symbex-lab/conv2d-fomo/blob/main/NOTICE
