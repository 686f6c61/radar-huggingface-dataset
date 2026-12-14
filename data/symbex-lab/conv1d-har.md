# symbex-lab/conv1d-har

## Resumen

SYMBEX-1 es una familia de redes neuronales binarias de convolucion 1D orientadas al reconocimiento de actividad humana (HAR) sobre microcontroladores. La publica el autor symbex-lab dentro del ecosistema SYMBEX-1, un compilador de redes binarias (CDT) y la libreria en C lib_symbex que ejecuta los pesos en el chip. El modelo clasifica 17 clases (9 actividades cotidianas y 8 tipos de caida) a partir de las tres componentes del acelerometro de un telefono movil, con ventanas de 151 muestras y entradas cuantizadas a 8 bits.

El problema que resuelve es el despliegue de clasificadores de actividad en hardware con recursos muy limitados: los cuatro modelos ocupan entre 0,7 KB y 6,5 KB de flash, con pesos de 1 bit en todas las capas salvo la primera, que puede ser binaria o int8. Se basa en las arquitecturas descritas por Daghero et al. en "Ultra-compact Binary Neural Networks for Human Activity Recognition on RISC-V Processors" (Computing Frontiers 2021) y se entrena y evalua sobre el conjunto UniMiB-SHAR de Micucci et al. (2017).

Es relevante para quien necesite inferencia en el dispositivo (TinyML) en placas como ESP32, ESP32-S3 o Raspberry Pi Pico 2 (RP2350, RISC-V), donde la red se compila a una cabecera C y produce resultados identicos, ventana a ventana, a su simulacion entera en el PC y en cada placa. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D binaria: 3 convoluciones sin padding, max pool de 4 tras la segunda y la tercera, una capa lineal de 17 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 151 muestras × 3 ejes (x, y, z) |
| Tipos de cuantizacion | Pesos de 1 bit en todas las capas posteriores a la primera; primera capa en binario (+1/-1) o int8; entrada en 8 bits; pools implementados como OR |
| Idiomas soportados | no disponible (tarea de clasificacion de sensores, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Cabecera C (`model_symbex.h`) para lib_symbex y checkpoint PyTorch (`model.pth`) |

Variantes publicadas (segun la busqueda de Daghero et al.):

| Carpeta | Nombre en el benchmark | conv 1 (canales, kernel) | conv 2 | conv 3 | Flash (binario / int8) |
|---|---|---|---|---|---|
| `min` | xs | 4, 7 | 4, 7 | 4, 7 | 0,7 KB / 0,8 KB |
| `max10` | s | 8, 15 | 32, 7 | 32, 7 | 2,9 KB / 3,1 KB |
| `max5` | m | 32, 7 | 32, 15 | 32, 15 | 5,6 KB / 5,7 KB |
| `max` | l | 32, 15 | 32, 15 | 32, 15 | 5,6 KB / 6,5 KB |

## Arquitectura y entrenamiento

La red es una CNN 1D de tres capas convolucionales sin padding, con max pooling de tamano 4 tras la segunda y la tercera convolucion y una capa lineal final de 17 salidas. Todas las capas posteriores a la primera usan pesos y activaciones de 1 bit; los pools se implementan como una operacion OR (un 1 si cualquiera de los 4 pasos es 1). La primera capa admite pesos binarios o int8, lo que da lugar a ocho combinaciones red/primer capa por cada semilla.

Los datos de entrenamiento son UniMiB-SHAR: 11.771 ventanas de 151 muestras × 3 ejes, cada valor como numero de 8 bits. El split es entre personas, fijo para todas las semillas: 30 sujetos en total, 20 para entrenamiento (7.514 ventanas), 4 para validacion (1.923) y 6 para test (2.334), de modo que ningun sujeto de test aparece en entrenamiento. Se publican tres semillas (42, 43, 44). La model card menciona estudios adicionales en el README del benchmark (optimizador Bop, redes mas anchas, Random Forest como referencia, weight clipping, seleccion de checkpoint y destilacion, activaciones de dos bits/ternarias y aumento de datos) que no se subieron porque ninguno sustituyo a estas redes. La innovacion tecnica destacable es la compilacion a cabecera C con equivalencia exacta frente a la simulacion entera (el modelo PyTorch coincide en al menos el 99,8 % de las ventanas, y el 100 % en la mayoria de ejecuciones).

## Capacidades

- Clasificacion de 17 clases de actividad a partir de acelerometro triaxial: 9 actividades cotidianas (caminar, sentarse, etc.) y 8 tipos de caida.
- Inferencia en el dispositivo con pesos binarios de 1 bit y presupuesto de flash de entre 0,7 KB y 6,5 KB.
- Primera capa configurable en binario o int8 para ajustar precision y coste.
- Ejecucion con dos motores de lib_symbex: el estandar y el vertical (`-DSYMBEX_BOOL_VERTICAL`), que calcula 128 pasos temporales a la vez con el mismo resultado y mas velocidad en ESP32-S3.
- Equivalencia bit a bit entre la simulacion entera y el codigo C exportado, verificada en PC y en cada placa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un clasificador de sensores, no un modelo de lenguaje.

## Casos de uso

- Deteccion de caidas en wearables: el modelo clasifica ventanas de acelerometro en una de las 8 clases de caida y puede ejecutarse en un ESP32 o RP2350 alimentado por bateria, con solo unos kilobytes de flash y sin conexion a la nube.
- Monitorizacion de actividad en telefono movil: integrado en la app o en un coprocesador de bajo consumo, clasifica caminar, sentarse y otras actividades cotidianas sin enviar datos brutos del sensor fuera del dispositivo.
- Investigacion en TinyML: sirve como referencia reproducible para comparar tecnicas de binarizacion, dado que publica tres semillas, split fijo por sujeto y ficheros de historial de entrenamiento.
- Prototipado en placas RISC-V: al estar pensado para procesadores RISC-V y validado en Raspberry Pi Pico 2 (ambos nucleos), permite evaluar cargas de HAR en hardware abierto de bajo coste.
- Sistemas de alerta en el hogar para personas mayores: un nodo con microcontrolador puede detectar caidas localmente y emitir una alerta, reduciendo la dependencia de servicios cloud y los problemas de privacidad.
- Benchmarking de compiladores de redes binarias: los ficheros `export.json` y `SHA256SUMS` permiten verificar la fidelidad de un compilador propio frente a la simulacion entera del modelo.

## Benchmarks y rendimiento

Precision sobre el conjunto de test (6 sujetos, 2.334 ventanas; media ± desviacion tipica muestral de 3 semillas: 42, 43, 44):

| Red | Primera capa | Validacion | Test | Flash |
|---|---|---|---|---|
| min (xs) | binaria | 44,9 ± 2,2 % | 32,7 ± 3,3 % | 0,7 KB |
| min (xs) | int8 | 46,1 ± 2,2 % | 37,5 ± 1,9 % | 0,8 KB |
| max10 (s) | binaria | 62,8 ± 1,3 % | 53,4 ± 2,4 % | 2,9 KB |
| max10 (s) | int8 | 63,6 ± 1,7 % | 57,9 ± 0,4 % | 3,1 KB |
| max5 (m) | binaria | 69,2 ± 0,6 % | 56,8 ± 0,9 % | 5,6 KB |
| max5 (m) | int8 | 67,9 ± 1,4 % | 57,0 ± 1,5 % | 5,7 KB |
| max (l) | binaria | 68,6 ± 0,9 % | 58,8 ± 1,1 % | 5,6 KB |
| max (l) | int8 | 69,3 ± 0,9 % | 58,5 ± 3,2 % | 6,5 KB |

Comparacion con TFLite Micro INT8 sobre las mismas redes (test): 56,1 / 62,4 / 66,2 / 67,9 % para xs / s / m / l. Las redes binarias son varias veces mas rapidas en las placas. Los tiempos por placa (ESP32, ESP32-S3, Raspberry Pi Pico 2 en ambos nucleos) estan en el README del benchmark, pero los JSON por placa aun no se han subido al repositorio.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para microcontroladores y ocupa entre 0,7 KB y 6,5 KB de flash.
- Placas validadas: ESP32, ESP32-S3 y Raspberry Pi Pico 2 (RP2350, RISC-V, ambos nucleos).
- No requiere GPU para inferencia; el entrenamiento y la simulacion entera se ejecutan en PC con PyTorch.
- Despliegue: lib_symbex con la cabecera `model_symbex.h` (ejemplo minimo en `Symbex1_PIO/src/main.cpp`); motor vertical opcional con `-DSYMBEX_BOOL_VERTICAL` para ESP32-S3.
- Prueba en placa: `python tools/chip_test.py <run folder> --board esp32 --port /dev/ttyUSB0 --weights flash`.
- Latencia y throughput: no disponibles en la informacion proporcionada (los tiempos por placa estan en el README del benchmark pero no se incluyen aqui).

## Comparativa con modelos similares

| Modelo | Tipo | Precision en test (UniMiB-SHAR) | Tamano | Licencia |
|---|---|---|---|---|
| SYMBEX-1 max (l), primera capa int8 | CNN 1D binaria | 58,5 % | 6,5 KB flash | AGPL-3.0 |
| SYMBEX-1 max10 (s), primera capa int8 | CNN 1D binaria | 57,9 % | 3,1 KB flash | AGPL-3.0 |
| Mismas redes en TFLite Micro INT8 | CNN 1D int8 | 67,9 % (l) / 62,4 % (s) | no disponible | no disponible |
| Random Forest (referencia del benchmark) | Clasificador clasico | no disponible en esta ficha | no disponible | no disponible |

Las redes binarias sacrifican entre 6 y 9 puntos de precision frente a TFLite Micro INT8 a cambio de ser varias veces mas rapidas en las placas. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision en test moderada: el mejor modelo alcanza 58,8 % (binario) y 58,5 % (int8) en el split por sujeto; la variante minima baja a 32,7 %. No es adecuado para aplicaciones criticas sin validacion adicional.
- La validacion supera al test en varios puntos porque los sujetos de test difieren mucho entre si; la generalizacion a usuarios nuevos es limitada.
- Entrenado exclusivamente con UniMiB-SHAR; puede degradarse con otros sensores, escalas de acelerometro o poblaciones distintas.
- Riesgo de falsos negativos en deteccion de caidas: dado el nivel de precision, no debe usarse como unico mecanismo de alerta medica.
- Licencia AGPL-3.0: el uso comercial o la integracion en productos propietarios exige cumplir las obligaciones de copyleft de la AGPL.
- No es un modelo de lenguaje: no soporta texto, vision, tool calling ni agentes.
- Los ficheros de tiempos por placa aun no estan en el repositorio; las cifras de latencia y throughput no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/conv1d-har
- Codigo: https://github.com/Eden-sudo/Symbex-1 (carpeta `benchmarks/conv1d/har_ultracompact`)
- Paper de referencia: Daghero et al., "Ultra-compact Binary Neural Networks for Human Activity Recognition on RISC-V Processors", Computing Frontiers 2021
- Dataset: UniMiB-SHAR, Micucci et al. 2017
