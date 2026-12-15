# symbex-lab/conv2d-fomo

## Resumen

SYMBEX-1 · FOMO person detector (Pascal VOC), binary es un detector de personas completamente binario (red neuronal binaria, BNN) desarrollado por symbex-lab. Sigue el enfoque FOMO ("Faster Objects, More Objects", popularizado por Edge Impulse): la imagen se divide en una rejilla de 12 × 12 celdas y cada celda responde a la pregunta de si el centro de una persona cae en ella. El modelo se compila a una cabecera C para microcontroladores, con pesos y activaciones de 1 bit.

El modelo se entrena sobre Pascal VOC (clase *person*): VOC 2007 + 2012 trainval (16.551 imagenes, 1.000 reservadas para validacion) y se evalua sobre VOC 2007 test (4.952 imagenes, 4.528 personas). La red tiene una entrada de 96 × 96 RGB codificada como termometro de 8 bits por color, un stem 3 × 3 con stride 2 y tres etapas a 48 × 48, 24 × 24 y 12 × 12 con 32-32-128 canales y bloques 1-2-2, atajos OR y un clasificador entero en cada celda.

Su relevancia radica en que demuestra que una red completamente binaria, ejecutada mediante conteo de bits sin multiplicaciones, es la unica variante de esta red que cabe en un ESP32 clasico sin PSRAM, y que la inferencia en placa es identica, imagen por imagen, a la simulacion entera en PC. El coste en precision frente a FP32 o INT8 es practicamente nulo en este tamano de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN binaria tipo FOMO (stem 3 × 3 stride 2, 3 etapas a 48/24/12 con 32-32-128 canales y bloques 1-2-2, atajos OR, clasificador entero por celda) |
| Parametros totales | no disponible (pesos de 1 bit; 41,2 KB en flash incluyendo pesos y umbrales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 96 × 96 RGB) |
| Tipos de cuantizacion | binaria (1 bit en pesos y activaciones, inferencia por conteo de bits sin multiplicacion); umbral de decision plegado en el sesgo entero de la cabeza |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | agpl-3.0 |
| Formato de pesos | cabecera C (`model_symbex.h`) para lib_symbex; red entrenada en PyTorch (`model.pth`) |

## Arquitectura y entrenamiento

La red es una CNN completamente binaria con entrada de 96 × 96 RGB representada como un termometro de 8 bits por color. Tras un stem 3 × 3 con stride 2, se apilan tres etapas a resoluciones de 48 × 48, 24 × 24 y 12 × 12 con 32, 32 y 128 canales respectivamente y bloques de 1, 2 y 2 unidades. Cada bloque utiliza atajos OR y todas las capas son binarias: pesos y activaciones de 1 bit, calculados mediante conteo de bits, sin operaciones de multiplicacion. La salida es un clasificador entero por cada una de las 12 × 12 celdas de la rejilla.

El entrenamiento usa Pascal VOC, clase *person*: VOC 2007 + 2012 trainval (16.551 imagenes), de las cuales 1.000 se reservan al azar con semilla fija para validacion. El conjunto de test es VOC 2007 test (4.952 imagenes, 4.528 personas), evaluado una sola vez. La receta emplea peso de clase *person* de 40, 100 epocas, solo etiquetas (sin datos adicionales) y tres semillas (42, 43, 44). El umbral de decision de cada modelo se elige sobre las imagenes de validacion y en el chip no tiene coste porque se pliega en el sesgo entero de la cabeza. Las herramientas son el compilador SYMBEX-1 (CDT) y lib_symbex, la biblioteca C que ejecuta la cabecera en el chip. La exportacion verifica que la simulacion entera y el C exportado coinciden en el 100 % de las imagenes, tanto en PC como en placa.

## Capacidades

- Deteccion de personas por centro en imagenes de 96 × 96 RGB, mediante rejilla de 12 × 12 celdas.
- Inferencia completamente binaria (1 bit) por conteo de bits, sin multiplicaciones.
- Ejecucion en microcontroladores ESP32-S3 y ESP32 clasico (sin PSRAM) mediante cabecera C y lib_symbex.
- Tres motores de ejecucion: standard (menos RAM), vertical (SIMD bit-sliced, 128 posiciones por instruccion, mas rapido en ESP32-S3) y vertical low RAM (procesado por grupos de tiles, ~5 % mas lento).
- Equivalencia exacta entre simulacion entera y ejecucion en placa (100 % de igualdad en 1.000 imagenes de test por ejecucion).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de presencia de personas en dispositivos de bajo consumo: el modelo cabe en un ESP32 clasico sin PSRAM (143 KB de RAM con motor standard y pesos en flash), lo que permite integrarlo en sensores de presencia autonomos alimentados por bateria.
- Conteo aproximado de personas en interiores: la rejilla de 12 × 12 permite estimar cuantas celdas contienen centro de persona, util para aforo en salas o control de ocupacion sin camaras conectadas a la nube.
- Activacion de sistemas de iluminacion o climatizacion: al ejecutarse en 49,45 ms por imagen en ESP32-S3 con motor vertical, puede alimentar logica de control en tiempo casi real a baja frecuencia de muestreo.
- Vigilancia perimetral en el borde: al no requerir conexion a servidor, el detector procesa localmente imagenes de camaras de bajo coste y solo emite eventos cuando detecta persona.
- Prototipado TinyML en investigacion: la red sirve como referencia reproducible de BNN con receta fija (semillas 42, 43, 44) y verificacion de exactitud bit a bit entre simulacion y hardware.
- Evaluacion comparativa de motores de inferencia binaria: los tres motores (standard, vertical, vertical low RAM) permiten medir el compromiso entre RAM y latencia en ESP32-S3 y ESP32 clasico.
- Integracion en sistemas empotrados con requisitos de memoria estrictos: 41,2 KB de flash para pesos y umbrales deja margen para el resto del firmware en microcontroladores con poca memoria.

## Benchmarks y rendimiento

Precision (3 semillas: 42, 43, 44; media ± desviacion estandar muestral):

| Metrica | Validacion (1.000 imagenes) | Test (4.952 imagenes) | Flash (pesos + umbrales) |
|---|---|---|---|
| F1, FOMO 32-32-128 / 1-2-2 binario | 31,76 ± 0,82 % | 30,17 ± 0,56 % | 41,2 KB |

La misma red en FP32 y en INT8 (TFLite Micro, ESP-DL) detecta de forma similar (30,1-30,3 % F1 segun el README del benchmark): la deteccion de personas a 96 × 96 es dificil para redes de este tamano y la binarizacion no tiene coste medible en este caso.

Velocidad en placa (3 semillas, 1.000 imagenes de test cada una, 240 MHz; mediana de tiempo por imagen; RAM estatica del programa de test completo, incluida la imagen de entrada de 27 KB):

| Placa | Pesos | Motor | Tiempo por imagen | RAM |
|---|---|---|---|---|
| ESP32-S3 | flash | standard | 126,35 ± 0,00 ms | 79 KB |
| ESP32-S3 | flash | vertical | 49,45 ± 0,09 ms | 206 KB |
| ESP32-S3 | flash | vertical, low RAM | 51,91 ± 0,13 ms | 165 KB |
| ESP32-S3 | RAM | standard | 123,89 ± 0,00 ms | 120 KB |
| ESP32-S3 | RAM | vertical | 48,40 ± 0,09 ms | 247 KB |
| ESP32-S3 | RAM | vertical, low RAM | 50,86 ± 0,13 ms | 206 KB |
| ESP32 (clasico, sin PSRAM) | flash | standard | 226,32 ± 0,02 ms | 143 KB |
| ESP32 (clasico, sin PSRAM) | RAM | standard | 210,74 ± 0,02 ms | 184 KB |

En el ESP32 clasico esta variante binaria es la unica que cabe: TFLite Micro INT8 y ESP-DL no caben en esa placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYMBEX-1 FOMO binario (este) | no disponible (41,2 KB en flash) | 96 × 96 RGB | F1 30,17 % en VOC 2007 test | agpl-3.0 | Hugging Face + GitHub |
| Misma red en FP32 | no disponible | 96 × 96 RGB | F1 30,1-30,3 % | no disponible | benchmark del proyecto |
| Misma red en INT8 (TFLite Micro) | no disponible | 96 × 96 RGB | F1 30,1-30,3 % | no disponible | benchmark del proyecto |
| Misma red en INT8 (ESP-DL) | no disponible | 96 × 96 RGB | F1 30,1-30,3 % | no disponible | benchmark del proyecto |

Las tres alternativas son la misma arquitectura en distintas precisiones; la ventaja del modelo binario es que es la unica version que cabe en el ESP32 clasico sin PSRAM. No se dispone de datos de otros detectores FOMO de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Precision baja: F1 de 30,17 % en test; la deteccion de personas a 96 × 96 es dificil para redes de este tamano, por lo que no es adecuada para aplicaciones que exijan alta exactitud.
- Entrada fija de 96 × 96 RGB: no admite resoluciones mayores ni otras modalidades.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red; para uso comercial propietario conviene revisar el cumplimiento o contactar con el autor.
- Modelo de vision sin capacidades linguisticas, de razonamiento ni de tool calling.
- La evaluacion se realizo una sola vez sobre VOC 2007 test; no hay datos de robustez frente a condiciones de camara reales (iluminacion, oclusion, angulos).
- El motor vertical no cabe en la RAM del ESP32 clasico; en esa placa solo esta disponible el motor standard.
- El umbral de decision se calibra sobre validacion y se pliega en el sesgo entero; cambios de dominio pueden degradar la precision sin posibilidad de recalibrar en el chip.
- No se han publicado datos de sesgos demograficos ni de rendimiento por subgrupos.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/conv2d-fomo
- Codigo (benchmarks/conv2d/fomo_voc_person): https://github.com/Eden-sudo/Symbex-1
