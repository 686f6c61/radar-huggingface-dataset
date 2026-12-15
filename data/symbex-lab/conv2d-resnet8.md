# symbex-lab/conv2d-resnet8

## Resumen

SYMBEX-1 conv2d-resnet8 es una red neuronal binaria (BNN) para clasificación de imágenes CIFAR-10, desarrollada por symbex-lab y publicada bajo el identificador `symbex-lab/conv2d-resnet8`. Implementa la arquitectura ResNet-8 del benchmark MLPerf Tiny (16-32-64 canales, convoluciones 3×3 y atajos 1×1) adaptada a cómputo binario: tras una primera capa convolucional en int8, todas las capas posteriores operan con pesos y activaciones de 1 bit, calculadas mediante conteo de bits sin multiplicaciones.

El modelo se distribuye compilado como cabecera C (`model_symbex.h`) para microcontroladores ESP32 y ESP32-S3, con un peso total en flash de 29,0 KB. La propuesta resuelve la inferencia de visión por computador en dispositivos con recursos muy limitados, manteniendo una exactitud de 76,68 ± 0,34 % en el conjunto de test de CIFAR-10 (media de tres semillas) y garantizando que la ejecución en chip es idéntica, imagen a imagen, a la simulación entera en PC.

Su relevancia radica en combinar una precisión competitiva para el régimen TinyML con latencias de 6,12 ms por imagen en ESP32-S3 y 48,61 ms en ESP32 clásico, además de una licencia AGPL-3.0 que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-8 (MLPerf Tiny): 16-32-64 canales, convoluciones 3×3, atajos 1×1, clasificador lineal; red binaria con tallo int8 y clasificador int8 con pooling |
| Parametros totales | no disponible (peso en flash: 29,0 KB para pesos y umbrales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes de 32×32 píxeles) |
| Tipos de cuantizacion | Pesos y activaciones de 1 bit en todas las capas salvo la primera convolución (int8) y el clasificador final (int8); umbrales por capa |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Cabecera C (`model_symbex.h`) para lib_symbex; checkpoint PyTorch (`model_binarized.pth`); configuración y métricas en JSON/TOML |

## Arquitectura y entrenamiento

La red sigue la forma del ResNet-8 de MLPerf Tiny con tres modificaciones para el régimen binario: un tallo int8 que lee los píxeles de 8 bits con pesos int8, capas posteriores completamente binarias (pesos y activaciones de 1 bit, evaluadas mediante conteo de bits sin multiplicación) y un clasificador int8 con pooling "pool2" que reduce el mapa final de 8×8 a 4×4 contando unos en ventanas de 2×2 antes de la capa lineal de 10 clases.

El entrenamiento emplea el método `boolean` del compilador CDT de SYMBEX-1 durante 150 épocas, con optimizador Bop para los pesos binarios (invierte el signo de un peso cuando el gradiente empuja de forma consistente en la misma dirección), solo con etiquetas y sin destilación. Se entrenaron tres semillas (42, 43 y 44) y todas las decisiones de diseño se tomaron sobre el conjunto de validación. Los datos son CIFAR-10 (32×32, 10 clases): 45.000 imágenes de entrenamiento, 5.000 de validación extraídas del conjunto de entrenamiento y las 10.000 oficiales de test usadas una única vez al final.

La innovación destacable es la verificación de equivalencia exacta: la cabecera C exportada se contrastó con la simulación entera en PC para todos los motores y en placa con 1.000 imágenes de test por ejecución, con un 100 % de coincidencia.

## Capacidades

- Clasificación de imágenes RGB de 32×32 en 10 clases (CIFAR-10: avión, automóvil, ave, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia en microcontroladores con pesos en flash o en RAM interna.
- Selección de motor de ejecución en tiempo de compilación: `standard` (bit counting posición a posición, mínimo consumo de RAM), `vertical` (bit-sliced, 128 posiciones por registro SIMD), `vertical, low RAM`, `compact` y `prepared`.
- Equivalencia bit a bit entre la ejecución en chip y la simulación entera en PC.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión de alta resolución, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de imágenes en placas ESP32-S3: el modelo cabe en 29,0 KB de flash y ejecuta una inferencia en 6,12 ms con el motor `vertical, prepared` (215 KB de RAM), adecuado para aplicaciones de borde con presupuesto de memoria reducido.
- Detección de objetos en dos etapas sobre microcontroladores: usar el clasificador como cabeza sobre recortes producidos por un detector ligero, aprovechando la latencia inferior a 10 ms en ESP32-S3 para mantener tasas de fotogramas interactivas.
- Monitorización industrial con cámaras de baja resolución: clasificar piezas o estados de una línea de producción en un ESP32 clásico (48,61 ms por imagen con el motor `vertical, compact`), sin necesidad de un SoC con acelerador NPU.
- Investigación en redes binarias y TinyML: el repositorio incluye checkpoints PyTorch, historial de entrenamiento, configuración CDT y JSON de exportación, lo que permite reproducir el pipeline completo y comparar motores de ejecución.
- Validación de despliegue determinista: la garantía de igualdad 100 % entre simulación y chip permite auditar el modelo en PC antes de flashearlo, útil en entornos con requisitos de trazabilidad.
- Prototipado educativo de visión embebida: la cabecera C autocontenida y la librería lib_symbex permiten integrar el clasificador en proyectos de firmware sin dependencias de frameworks de inferencia completos.
- Benchmarking de motores de cómputo binario: los datos de tiempo y RAM por motor y placa sirven para evaluar el compromiso entre memoria y velocidad en arquitecturas ESP32.

## Benchmarks y rendimiento

Exactitud en CIFAR-10 (media ± desviación estándar muestral de 3 semillas: 42, 43, 44):

| Conjunto | Exactitud | Flash (pesos + umbrales) |
|---|---|---|
| Validación (5.000 imágenes) | 77,30 ± 0,45 % | 29,0 KB |
| Test (10.000 imágenes) | 76,68 ± 0,34 % | 29,0 KB |

Tiempo mediano por imagen a 240 MHz (1.000 imágenes de test por ejecución, 100 % igual a la simulación):

| Placa | Pesos | Motor | Tiempo por imagen | RAM |
|---|---|---|---|---|
| ESP32-S3 | flash | standard | 32,33 ± 0,00 ms | 15 KB |
| ESP32-S3 | flash | vertical | 9,80 ± 0,02 ms | 53 KB |
| ESP32-S3 | flash | vertical, low RAM | 10,46 ± 0,02 ms | 46 KB |
| ESP32-S3 | flash | vertical, compact | 7,21 ± 0,02 ms | 136 KB |
| ESP32-S3 | flash | vertical, prepared | 6,12 ± 0,01 ms | 215 KB |
| ESP32-S3 | RAM | standard | 32,32 ± 0,00 ms | 44 KB |
| ESP32 (clásico) | flash | standard | 62,55 ± 0,00 ms | 79 KB |
| ESP32 (clásico) | flash | vertical | 54,55 ± 0,09 ms | 116 KB |
| ESP32 (clásico) | flash | vertical, compact | 48,61 ± 0,10 ms | 200 KB |
| ESP32 (clásico) | RAM | standard | 58,25 ± 0,00 ms | 108 KB |

La model card indica que las comparativas con TensorFlow Lite Micro INT8 (modelo oficial de MLPerf Tiny) y ESP-DL están en el README de benchmarks del repositorio, pero no se incluyen cifras en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en GPU: no aplica; el destino es microcontrolador.
- Placas soportadas: ESP32-S3 (hasta 215 KB de RAM estática con el motor `vertical, prepared`) y ESP32 clásico (hasta 200 KB con `vertical, compact`; el motor `prepared` no cabe en el ESP32 clásico).
- Huella en flash: 29,0 KB para pesos y umbrales.
- Opciones de despliegue: cabecera C `model_symbex.h` con la librería lib_symbex; compilación con flags `-DSYMBEX_BOOL_VERTICAL`, `-DSYMBEX_BOOL_VERTICAL_LOW_RAM`, `-DSYMBEX_BOOL_VERTICAL_PREPARED_COMPACT`, `-DSYMBEX_BOOL_VERTICAL_PREPARED` y `-DSYMBEX_ROM=` para cargar pesos en RAM.
- Latencia: 6,12 ms por imagen (ESP32-S3, `vertical, prepared`) a 48,61 ms (ESP32 clásico, `vertical, compact`) a 240 MHz.
- No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Exactitud CIFAR-10 | Huella | Placa objetivo | Licencia |
|---|---|---|---|---|---|
| SYMBEX-1 conv2d-resnet8 | BNN ResNet-8 (1 bit) | 76,68 ± 0,34 % (test) | 29,0 KB flash | ESP32 / ESP32-S3 | AGPL-3.0 |
| MLPerf Tiny ResNet-8 INT8 (TFLite Micro) | CNN int8 | no disponible en la información | no disponible | microcontroladores | no disponible |
| ESP-DL ResNet-8 | CNN cuantizado | no disponible en la información | no disponible | ESP32-S3 | no disponible |

La model card menciona comparativas con TensorFlow Lite Micro INT8 y ESP-DL en el README de benchmarks, pero los valores concretos no están en la información proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft: el uso en productos o servicios en red puede obligar a liberar el código fuente derivado; conviene revisar la compatibilidad antes de un despliegue comercial.
- Exactitud limitada a CIFAR-10 (76,68 % en test): no es adecuada para tareas de clasificación fuera de ese dominio ni para imágenes de mayor resolución sin reentrenamiento.
- La cuantización binaria introduce una pérdida de precisión inherente frente a modelos int8 o de punto flotante; el margen de error de ±0,34 % refleja la variabilidad entre semillas.
- El modelo no tiene capacidades de lenguaje, tool calling ni razonamiento; no debe considerarse un modelo de propósito general.
- El motor `vertical, prepared` no cabe en el ESP32 clásico (215 KB de RAM), lo que obliga a usar variantes más lentas o con menos memoria en esa placa.
- La información proporcionada no incluye análisis de sesgos, robustez ante perturbaciones ni riesgos de alucinación (no aplica a un clasificador, pero sí la sensibilidad a distribuciones fuera de CIFAR-10).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/conv2d-resnet8
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (directorio `benchmarks/conv2d/cnn_cifar_resnet8`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
