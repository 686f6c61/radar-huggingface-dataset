# symbex-lab/conv2d-resnet8

## Resumen

SYMBEX-1 conv2d-resnet8 es una red neuronal binaria (BNN) para clasificación de imágenes CIFAR-10, desarrollada por symbex-lab. Se trata de una ResNet-8 con la arquitectura empleada en el benchmark MLPerf Tiny (16-32-64 canales, convoluciones 3×3 y atajos 1×1), adaptada para ejecutarse en microcontroladores ESP32 y ESP32-S3 mediante un compilador propio (SYMBEX-1 CDT) que exporta la red como un header de C.

La relevancia del modelo reside en el equilibrio entre tamaño y precisión: compila a 29,0 KB de flash, alcanza un 76,68 ± 0,34 % de precisión en el conjunto de test oficial de CIFAR-10 (10.000 imágenes) y se ejecuta en milisegundos por imagen en placas de bajo coste. El entrenamiento emplea una técnica híbrida: la primera capa es int8 ("int8 stem") para leer los píxeles de 8 bits, y todas las capas posteriores operan con pesos y activaciones de 1 bit mediante conteo de bits, sin multiplicaciones.

El modelo se distribuye con tres seeds (42, 43, 44), headers de C listos para compilar con lib_symbex, pesos en formato PyTorch y registros de exportación y benchmark. Su verificabilidad es un punto diferenciador: la model card afirma igualdad exacta del 100 % entre la simulación entera y la ejecución en placa imagen a imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-8 (MLPerf Tiny: canales 16-32-64, conv 3×3, atajos 1×1) con capa int8 inicial y capas binarias |
| Parametros totales | No disponible (tamaño en flash de pesos + umbrales: 29,0 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija 32×32×3) |
| Tipos de cuantizacion | Binaria (1 bit en pesos y activaciones salvo la primera capa, int8); los pesos se exportan como header C |
| Idiomas soportados | No disponible (no aplica; clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | Header C (model_symbex.h para lib_symbex) y PyTorch (model_binarized.pth) |

## Arquitectura y entrenamiento

La red conserva la forma de la ResNet-8 de MLPerf Tiny: tres etapas con 16, 32 y 64 canales, convoluciones 3×3 y convoluciones de atajo 1×1 cuando cambia el número de canales en cada etapa, rematada con un clasificador lineal. Sobre esa base aplica tres cambios para hacerla binaria: la primera convolución es int8 ("int8 stem") con pesos int8 para digerir los píxeles de 8 bits; todas las capas siguientes tienen pesos y activaciones de 1 bit, y su producto se calcula por conteo de bits en lugar de por multiplicación; y el clasificador final es int8 tras agregar el mapa de 8×8 a 4×4 contando los unos de cada ventana 2×2 ("pool2"), lo que da las 10 clases.

El entrenamiento usa el método `boolean` del CDT de SYMBEX-1: 150 épocas, solo etiquetas (sin destilación), seeds 42, 43 y 44, y optimizador Bop para los pesos binarios (invierte el signo de un peso cuando su gradiente empuja de forma consistente en la misma dirección). Todas las decisiones se tomaron sobre un conjunto de validación de 5.000 imágenes separado del conjunto de entrenamiento de 45.000 imágenes; el test oficial (10.000 imágenes) se usó una sola vez al final. El compilador CDT (`tools/cdt.py`) entrena, simula en enteros y exporta; `lib_symbex` es la biblioteca C que ejecuta el header en el chip, y la model card reporta igualdad exacta (100 %) entre simulación y placa en ejecuciones de 1.000 imágenes.

## Capacidades

- Clasificación de imágenes de 32×32 en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia binaria con conteo de bits, sin operaciones de multiplicación en las capas binarias.
- Capa inicial int8 ("int8 stem") que acepta píxeles de 8 bits sin cuantización adicional.
- Exportación a header C (`model_symbex.h`) para ejecución en microcontroladores con lib_symbex.
- Múltiples motores de inferencia seleccionables en compilación: `standard`, `vertical` (bit-sliced, 128 posiciones por registro SIMD), `vertical, low RAM`, `vertical, compact` y `vertical, prepared`.
- Ejecución con pesos en flash o con pesos copiados a RAM interna (`-DSYMBEX_ROM=`).
- Igualdad exacta con la simulación entera en todos los motores (100 % en 1.000 imágenes por ejecución).
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: es un modelo de visión dedicado a clasificación.

## Casos de uso

- Clasificación de imágenes en ESP32-S3 con presupuesto de latencia estricto: con el motor `vertical, prepared` procesa una imagen en 6,12 ± 0,01 ms (215 KB de RAM); útil en aplicaciones que escanean cuadros de vídeo a decenas de FPS.
- Cámaras de bajo coste con ESP32 clásico: con el motor `vertical, compact` tarda 48,61 ± 0,10 ms por imagen (200 KB de RAM), adecuado para clasificación a ~20 imágenes por segundo sin hardware adicional.
- Prototipado TinyML en placas con poca RAM: el motor `standard` ocupa 15 KB de RAM con pesos en flash en ESP32-S3 (32,33 ms por imagen), de modo que cabe junto a otro firmware en un microcontrolador modesto.
- Validación de sistemas de reconocimiento en modulo: el modelo sirve como referencia verificable (100 % igualdad entre simulación y placa) y permite auditar la exactitud del despliegue antes de pasar a una red más grande.
- Aplicaciones de clasificación de objetos de baja resolución (por ejemplo, sensores visuales en industria o agricultura) donde CIFAR-10 como conjunto de partida es representativo por tamaño y número de clases.
- Investigación en redes binarias: los tres seeds (42, 43, 44) con `train.json`, `export.json` y `config_used.toml` permiten reproducir el entrenamiento y medir la varianza (77,30 ± 0,45 % en validación, 76,68 ± 0,34 % en test).
- Integración en pipelines de compilación: el header C generado se añade a un proyecto con lib_symbex y los flags `-DSYMBEX_BOOL_VERTICAL` permiten cambiar de motor sin reentrenar.

## Benchmarks y rendimiento

Precisión reportada en la model card (media ± desviación estándar de muestra, 3 seeds):

| Modelo | Validación (5.000 imágenes) | Test (10.000 imágenes) | Flash (pesos + umbrales) |
|---|---|---|---|
| ResNet-8, int8 stem + Bop + pool2 | 77,30 ± 0,45 % | 76,68 ± 0,34 % | 29,0 KB |

Latencia por imagen en placa (mediana, 240 MHz, 3 seeds, 1.000 imágenes de test por ejecución):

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

La model card indica que las comparativas con TensorFlow Lite Micro INT8 (modelo oficial de MLPerf Tiny) y ESP-DL están en el README del benchmark del repositorio, pero los valores concretos no aparecen en la información disponible.

## Requisitos de hardware

- No requiere GPU: la inferencia se ejecuta en microcontroladores ESP32 (clásico) y ESP32-S3 a 240 MHz.
- RAM estática del programa completo según motor: desde 15 KB (ESP32-S3, standard, pesos en flash) hasta 215 KB (ESP32-S3, vertical prepared). El motor `prepared` no cabe en el ESP32 clásico.
- Memoria de programa: 29,0 KB de flash para pesos y umbrales, sin contar el código de lib_symbex.
- Placas objetivo documentadas: ESP32-S3 y ESP32 clásico. No se documentan requisitos para GPU, Apple Silicon ni x86.
- Despliegue: header C (`model_symbex.h`) compilado con lib_symbex; flags de compilación `-DSYMBEX_BOOL_VERTICAL`, `-DSYMBEX_BOOL_VERTICAL_LOW_RAM`, `-DSYMBEX_BOOL_VERTICAL_PREPARED_COMPACT`, `-DSYMBEX_BOOL_VERTICAL_PREPARED` y `-DSYMBEX_ROM=` para pesos en RAM. También se distribuyen pesos PyTorch (`model_binarized.pth`) para ejecutar en PC.
- Latencia estimada: 6,12 ms por imagen en el mejor caso (ESP32-S3, vertical prepared) y 62,55 ms en el peor (ESP32 clásico, standard, flash). Equivalente a entre ~16 y ~160 imágenes por segundo.
- No se ha medido throughput agregado en lotes ni latencia de extremo a extremo con captura de cámara.

## Comparativa con modelos similares

| Modelo | Arquitectura | Test CIFAR-10 | Tamaño en flash | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SYMBEX-1 conv2d-resnet8 | ResNet-8 binaria (int8 stem) | 76,68 ± 0,34 % | 29,0 KB | Entrada 32×32×3 fija | Apache 2.0 | Hugging Face + GitHub (Eden-sudo/Symbex-1) |
| TFLite Micro INT8 (MLPerf Tiny) | ResNet-8 int8 | No disponible en la información | No disponible | Entrada 32×32×3 fija | No disponible | Referencia oficial de MLPerf Tiny |
| ESP-DL (ResNet-8) | ResNet-8 int8 para ESP32 | No disponible en la información | No disponible | Entrada 32×32×3 fija | No disponible | Repositorio de Espressif |

Los dos comparables mencionados en la model card (TFLite Micro INT8 y ESP-DL) no tienen cifras concretas en la información proporcionada; las comparativas están en el README del benchmark del repositorio. No se conocen otros modelos binarios equivalentes para microcontroladores en la información disponible.

## Limitaciones y advertencias

- Precisión limitada: 76,68 ± 0,34 % en test, alrededor de 23 puntos por debajo de las redes CIFAR-10 de full precision actuales; apto solo para tareas tolerables a este nivel de error.
- Dominio restringido: entrada fija de 32×32×3 y 10 clases; no es un modelo de propósito general ni sirve para detección, segmentación o clasificación de alta resolución sin reentrenamiento.
- Riesgo de alucinación n/a (no genera texto); el riesgo es de clasificación errónea en imágenes fuera de la distribución de CIFAR-10 o con baja resolución efectiva.
- Sesgos: los derivados del conjunto CIFAR-10 y del conjunto de entrenamiento empleado no se documentan en la información disponible.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero la model card exige conservar los créditos de NOTICE al distribuir los modelos (y el fichero LICENSE).
- Dependencia de la biblioteca lib_symbex y del compilador SYMBEX-1: el despliegue requiere integrar código C adicional cuyas condiciones de licencia o soporte no están detalladas.
- Los motores con más RAM (compact, prepared) pueden no caber en ESP32 clásico; elegir el motor exige valorar el presupuesto de RAM del proyecto.
- Los resultados de benchmarks dependen de los tres seeds publicados; se recomienda validar sobre datos propios antes de producción.
- No hay datos de idioma, prompts, tool calling ni agentes porque el modelo no cubre esas modalidades.
- Tamaño de repositorio reportado como 0,0 GB: los datos de pesos y headers ocuparán más que eso al descargar; conviene verificar los ficheros tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/conv2d-resnet8
- Repositorio de código (benchmark `benchmarks/conv2d/cnn_cifar_resnet8`): https://github.com/Eden-sudo/Symbex-1
- Dataset CIFAR-10 (referenciado en las etiquetas del modelo): https://www.cs.toronto.edu/~kriz/cifar.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (paper, blog, demo) en la información disponible.
