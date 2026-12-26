# symbex-lab/conv1d-har

## Resumen

SYMBEX-1 conv1d-har es una coleccion de redes neuronales binarias (BNN) de convolucion 1D para el reconocimiento de actividad humana (HAR) y deteccion de caidas a partir del acelerometro de un telefono movil, desarrollada por symbex-lab. El modelo se distribuye no como pesos convencionales, sino como cabeceras C (`model_symbex.h`) listas para compilar y ejecutar en microcontroladores como ESP32, ESP32-S3 y Raspberry Pi Pico 2, junto con los pesos entrenados en PyTorch (`.pth`) y los historicos de entrenamiento.

La familia consta de cuatro variantes de red (`min`/xs, `max10`/s, `max5`/m y `max`/l), disenadas segun la busqueda de arquitecturas de Daghero et al. (Computing Frontiers 2021), con dos opciones para la primera capa (pesos binarios o int8) y tres semillas cada una, lo que da un total de 24 modelos. Todas las capas posteriores a la primera son totalmente binarias (pesos y activaciones de 1 bit). El modelo clasifica 17 clases (9 actividades cotidianas y 8 tipos de caida) sobre ventanas de 151 muestras x 3 ejes procedentes del dataset UniMiB-SHAR.

Es relevante porque ocupa entre 0,7 KB y 6,5 KB de Flash y garantiza una ejecucion bit a bit identica a la simulacion entera, lo que lo hace adecuado para TinyML en dispositivos con recursos muy limitados, aunque su precision en test (entre 32,7 % y 58,8 %) es modesta y queda por debajo de una implementacion TFLite Micro INT8 equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D binaria (3 convoluciones sin padding + 2 max pools de 4 + 1 capa lineal) |
| Parametros totales | No disponible en numero exacto; 24 modelos en 4 variantes de tamano (peso en Flash: 0,7 KB a 6,5 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de ventana 151 x 3 (muestras de acelerometro) |
| Tipos de cuantizacion | Binaria (1 bit) en todas las capas posteriores a la primera; primera capa en binario o int8 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabecera C (`model_symbex.h`), PyTorch (`.pth`) |
| Clases | 17 (9 actividades diarias + 8 tipos de caida) |
| Dataset | UniMiB-SHAR (11.771 ventanas, 30 sujetos) |
| Libreria | symbex (compilador CDT en `tools/cdt.py`, runtime `lib_symbex`) |

## Arquitectura y entrenamiento

Cada red sigue el esquema de Daghero et al. (2021): tres capas convolucionales 1D sin padding, una agrupacion max pool de tamano 4 tras la segunda y la tercera convolucion, y una capa lineal final de 17 clases. La primera capa procesa la entrada de 8 bits con pesos binarios (+1/-1) o int8; el resto de las capas son completamente binarias, con pesos y activaciones de 1 bit, y las operaciones de pool se implementan como un OR logico (1 si cualquiera de los 4 pasos es 1). Las cuatro variantes se diferencian en canales y kernels: `min` (4,7 / 4,7 / 4,7), `max10` (8,15 / 32,7 / 32,7), `max5` (32,7 / 32,15 / 32,15) y `max` (32,15 / 32,15 / 32,15).

El entrenamiento usa el dataset UniMiB-SHAR con una particion fija por sujetos: 20 sujetos para entrenamiento (7.514 ventanas), 4 para validacion (1.923) y 6 para test (2.334), de modo que ningun sujeto de test aparece en entrenamiento. Se ejecutaron tres semillas (42, 43, 44). La precision reportada corresponde a la simulacion entera (lo que ejecuta el chip); el modelo PyTorch coincide con la simulacion en al menos el 99,8 % de las ventanas. El benchmark del autor indica que probaron optimizador Bop, redes mas anchas, Random Forest como referencia, clipping de pesos, seleccion de checkpoint, destilacion, activaciones de 2 bits/ternarias y aumento de datos, sin superar de forma consistente la variacion entre semillas.

## Capacidades

- Clasificacion de 17 clases de actividad humana a partir de un acelerometro de 3 ejes.
- Deteccion de 8 tipos de caida dentro de la misma tarea de clasificacion.
- Inferencia embebida en microcontroladores con motor entero bit a bit identico a la simulacion.
- Motor vertical opcional (`-DSYMBEX_BOOL_VERTICAL`) que calcula 128 pasos temporales a la vez, con el mismo resultado y mayor velocidad en ESP32-S3.
- Exportacion directa a cabecera C mediante el compilador CDT (`tools/cdt.py`).
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de caidas en pulseras o relojes de bajo coste: el modelo `max` (6,5 KB en Flash) puede ejecutarse en un RP2350 o ESP32 para clasificar una ventana de 151 muestras y disparar una alerta, con inferencia entera determinista y consumo minimo.
- Investigacion TinyML comparativa: sirve como referencia reproducible (semillas fijas, particion por sujetos, licencia Apache 2.0) para contrastar redes binarias frente a redes INT8 en microcontroladores.
- Prototipado rapido en ESP32 / ESP32-S3: al incluir `model_symbex.h` y el ejemplo `Symbex1_PIO/src/main.cpp`, se puede medir en placa con `tools/chip_test.py` sin entrenar ni exportar nada.
- Validacion de pipelines de compilacion BNN: el campo `export.json` documenta capas, Flash y exactitud de la C frente a la simulacion (100 %), util para auditar el flujo de herramientas.
- Dispositivos wearables alimentados por bateria de larga duracion: gracias a los 0,7-6,5 KB de Flash y a las operaciones logicas, es viable en MCUs sin acelerador neural.
- Ensamblaje de un sistema de monitorizacion domestica en RISC-V (por ejemplo, Pico 2): clasificar actividad diaria y caida con el mismo firmware y el motor vertical para reducir latencia.

## Benchmarks y rendimiento

Precision reportada en test (6 sujetos de test, 2.334 ventanas; media ± desviacion tipica muestral de 3 semillas):

| Red | Primera capa | Validacion | Test | Flash |
|---|---|---|---|---|
| min (xs) | binary | 44,9 ± 2,2 % | 32,7 ± 3,3 % | 0,7 KB |
| min (xs) | int8 | 46,1 ± 2,2 % | 37,5 ± 1,9 % | 0,8 KB |
| max10 (s) | binary | 62,8 ± 1,3 % | 53,4 ± 2,4 % | 2,9 KB |
| max10 (s) | int8 | 63,6 ± 1,7 % | 57,9 ± 0,4 % | 3,1 KB |
| max5 (m) | binary | 69,2 ± 0,6 % | 56,8 ± 0,9 % | 5,6 KB |
| max5 (m) | int8 | 67,9 ± 1,4 % | 57,0 ± 1,5 % | 5,7 KB |
| max (l) | binary | 68,6 ± 0,9 % | 58,8 ± 1,1 % | 5,6 KB |
| max (l) | int8 | 69,3 ± 0,9 % | 58,5 ± 3,2 % | 6,5 KB |

Referencia TFLite Micro INT8 con las mismas redes: 56,1 / 62,4 / 66,2 / 67,9 % en test (variantes xs, s, m y l). Las redes binarias son mas rapidas en placa. Los tiempos por placa (ESP32, ESP32-S3, Raspberry Pi Pico 2) se mencionan en el README del benchmark, pero no se incluyen cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores, no en GPU, con un uso de Flash de entre 0,7 KB y 6,5 KB.
- Placas objetivo mencionadas: ESP32, ESP32-S3 y Raspberry Pi Pico 2 (ambos nucleos en el caso del Pico 2).
- Despliegue sobre MCU: copiar `model_symbex.h` junto a `lib_symbex` y compilar (el ejemplo minimo es `Symbex1_PIO/src/main.cpp`).
- Motor vertical (`-DSYMBEX_BOOL_VERTICAL`) recomendado en ESP32-S3 para procesar 128 pasos temporales a la vez.
- Evaluacion en placa: `python tools/chip_test.py <run folder> --board esp32 --port /dev/ttyUSB0 --weights flash`.
- Latencia y throughput: cifras concretas no disponibles en la informacion proporcionada (se remiten al README del benchmark).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / ventana | Precision test | Tamano | Licencia |
|---|---|---|---|---|---|
| SYMBEX-1 max (l) binario | CNN 1D binaria | 151 x 3 | 58,8 ± 1,1 % | 5,6 KB Flash | Apache 2.0 |
| SYMBEX-1 max (l) int8 1ª capa | CNN 1D binaria + int8 en entrada | 151 x 3 | 58,5 ± 3,2 % | 6,5 KB Flash | Apache 2.0 |
| TFLite Micro INT8 (mismas redes) | CNN 1D INT8 | 151 x 3 | 67,9 % | no disponible | no disponible |
| Random Forest (referencia del benchmark) | Arboles de decision | 151 x 3 | no disponible en la informacion | no disponible | no disponible |
| Daghero et al. (2021) | BNN sobre RISC-V | UniMiB-SHAR | no disponible en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Precision baja en test: el mejor resultado es 58,8 % (binario) y 58,5 % (int8), con una brecha de varios puntos frente a validacion, atribuida a la variabilidad entre los sujetos de test.
- Las variantes `min` (xs) son practicamente inutilizables en produccion (32,7-37,5 % en test).
- TFLite Micro INT8 con las mismas redes alcanza precisiones mayores (56,1-67,9 %), a costa de mayor latencia; la eleccion del binario prioriza velocidad y tamano.
- El dataset es de un solo dominio (acelerometro de telefono) y con 30 sujetos; la generalizacion a otros dispositivos o poblaciones no esta documentada.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling ni capacidades multilingues.
- La ejecucion en chip es determinista e identica a la simulacion, pero la salida PyTorch puede diferir en hasta un 0,2 % de las ventanas (99,8 % de coincidencia minima).
- Licencia Apache 2.0 permite uso comercial, pero al distribuir los modelos debe conservarse el credito en el fichero `NOTICE`.
- Las cifras de latencia por placa no estan en la informacion disponible en esta ficha; deben consultarse en el README del benchmark del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/conv1d-har
- Repositorio de codigo: https://github.com/Eden-sudo/Symbex-1 (directorio `benchmarks/conv1d/har_ultracompact`)
- Dataset UniMiB-SHAR (Micucci et al., 2017): referenciado en la model card, sin URL en la informacion proporcionada
- Paper de la arquitectura: Daghero et al., "Ultra-compact Binary Neural Networks for Human Activity Recognition on RISC-V Processors", Computing Frontiers 2021 (sin URL en la informacion proporcionada)
