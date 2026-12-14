# symbex-lab/conv1d-ecg

## Resumen

SYMBEX-1 conv1d-ecg es una familia de redes convolucionales 1D binarias (BNN) para la clasificación de latidos cardíacos según las clases AAMI (N normal, S supraventricular ectópico, V ventricular ectópico, F fusión), entrenadas sobre la base de datos MIT-BIH Arrhythmia. Lo desarrolla symbex-lab y se distribuye como cabeceras C compiladas para microcontroladores, con la librería lib_symbex como runtime. No es un modelo de lenguaje: es un clasificador TinyML orientado a inferencia en chip con pesos de 1 bit.

El interés técnico reside en su extremo bajo consumo de memoria: entre 1,3 KB y 10,7 KB de flash para pesos y umbrales, lo que permite ejecutar la inferencia en placas como ESP32, ESP32-S3 o Raspberry Pi Pico 2 (RP2350). La entrada es una ventana de 256 muestras alrededor del latido más 3 canales de intervalos RR cuantizados a 8 bits, y la primera capa puede usar pesos binarios o int8; el resto de capas son completamente binarias con pesos y activaciones de 1 bit, fusionando pasos temporales vecinos con una OR.

El modelo se ofrece en tres tamaños (s, m, l con 8-16-16, 16-32-32 y 32-64-64 canales) y dos recetas de entrenamiento (`base` orientada a sensibilidad de clases raras y `f1` orientada a macro F1 y menos falsas alarmas). El autor lo posiciona explícitamente como benchmark clínico, no como dispositivo médico, y publica métricas con tres semillas sobre un conjunto de test separado por pacientes (DS2, 49.668 latidos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN 1D binaria (BNN), 3 convoluciones con kernel 9, primera capa binaria o int8, capas posteriores 1-bit con fusión temporal por OR |
| Parámetros totales | no disponible (tamaños s, m, l definidos por canales 8-16-16 / 16-32-32 / 32-64-64) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (ventana de entrada fija de 256 muestras + 3 canales RR) |
| Tipos de cuantización | binaria (+1/-1) e int8 en primera capa; 1-bit en capas posteriores; exportación a cabecera C |
| Idiomas soportados | no disponible (modelo de señales, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `model_symbex.h` (cabecera C para lib_symbex) y `model.pth` (PyTorch) |

## Arquitectura y entrenamiento

La red es una CNN 1D con tres capas convolucionales de kernel 9 y canales crecientes según el tamaño (s: 8-16-16; m: 16-32-32; l: 32-64-64). La primera capa procesa la entrada de 8 bits con pesos binarios o int8; todas las capas siguientes son totalmente binarias (pesos y activaciones de 1 bit) y combinan pasos temporales vecinos mediante una OR. El compilador SYMBEX-1 (CDT, `tools/cdt.py`) entrena, simula en enteros y exporta, y lib_symbex ejecuta la cabecera en el chip. El autor afirma que la inferencia en chip es idéntica, latido a latido, a la simulación entera, verificada en PC y en cada placa.

El entrenamiento usa la base MIT-BIH Arrhythmia con separación por pacientes: se entrena con registros del grupo DS1 y se evalúa con pacientes distintos (DS2), de modo que ningún paciente de test aparece en entrenamiento. La validación (12.250 latidos) se extrae de DS1 y es más difícil que DS2. Hay dos recetas: `base`, con pesos de clase 1/frecuencia y selección de época por balanced accuracy de validación, y `f1`, con pesos 1/raíz(frecuencia) y selección por macro F1 elegido por validación cruzada. Se reportan tres semillas (42, 43, 44). No se documenta en la información disponible el número de tokens ni un pipeline de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Clasificación de latidos ECG en cuatro clases AAMI: N, S, V y F.
- Entrada multimodal ligera: ventana de 256 muestras de la señal más 3 canales de intervalos RR cuantizados a 8 bits.
- Inferencia en microcontroladores con huella de flash de 1,3 KB a 10,7 KB según tamaño y primera capa.
- Exportación a cabecera C ejecutable con lib_symbex (motor estándar o motor vertical `-DSYMBEX_BOOL_VERTICAL`, que calcula 128 pasos temporales a la vez).
- Simulación entera fiel al hardware (coincidencia declarada del 100 % en la mayoría de ejecuciones, mínimo 99,4 % frente a PyTorch).
- Dos puntos de operación configurables (`base` y `f1`) según el compromiso entre sensibilidad a clases raras y falsas alarmas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Monitorización cardíaca wearable: el modelo cabe en 1,3 KB (s binario) y puede ejecutarse en un ESP32 o RP2350 alimentado por batería para clasificar latidos en el propio dispositivo, sin enviar la señal en bruto a la nube.
- Detección temprana de arritmias en dispositivos de registro Holter: con la variante `base` y tamaño l se maximiza la balanced accuracy de test (75,0 ± 6,7 %), adecuada para marcar latidos sospechosos y priorizar revisión médica.
- Filtrado previo en pipelines de telemedicina: la variante `f1` reduce falsas alarmas (accuracy de test 90,5-90,7 % en m y l), útil para no saturar a los clínicos con eventos benignos.
- Investigación en TinyML y BNN: sirve como referencia reproducible para comparar motores de inferencia binaria en ESP32-S3, Pico 2 y otras placas, con tiempos por placa publicados en el README del benchmark.
- Docencia y prototipado en ingeniería biomédica: el par `model.pth` + `model_symbex.h` permite reproducir el entrenamiento en PyTorch y validar la exportación en hardware real con `tools/chip_test.py`.
- Validación de compiladores de redes binarias: el proyecto verifica la equivalencia bit a bit entre simulación entera y chip, lo que lo hace útil como caso de prueba para toolchains de compilación de BNN.
- Sistemas de alerta en entornos con conectividad intermitente: al ejecutarse localmente, el dispositivo puede emitir alertas sin depender de un enlace de red.

## Benchmarks y rendimiento

Resultados publicados por el autor (media ± desviación estándar de muestra, 3 semillas; test = DS2, 49.668 latidos):

| Punto | Red | Primera capa | Balanced validación | Balanced test | Macro F1 test | Accuracy test | Flash |
|---|---|---|---|---|---|---|---|
| base | s | binaria | 61,4 ± 2,5 % | 67,0 ± 5,7 % | – | 71,1 ± 3,1 % | 1,3 KB |
| base | s | int8 | 57,1 ± 0,8 % | 67,9 ± 8,9 % | – | 78,7 ± 1,6 % | 1,5 KB |
| base | m | binaria | 58,1 ± 2,7 % | 71,1 ± 4,0 % | – | 76,3 ± 3,6 % | 3,6 KB |
| base | m | int8 | 54,6 ± 2,1 % | 65,4 ± 4,1 % | – | 78,4 ± 6,8 % | 3,9 KB |
| base | l | binaria | 53,9 ± 2,1 % | 75,0 ± 6,7 % | – | 81,0 ± 2,3 % | 10,1 KB |
| base | l | int8 | 51,6 ± 3,6 % | 68,8 ± 4,8 % | – | 81,3 ± 9,7 % | 10,7 KB |
| f1 | s | binaria | 52,0 ± 2,3 % | 64,3 ± 6,3 % | 52,2 ± 3,5 % | 84,8 ± 2,4 % | 1,3 KB |
| f1 | m | binaria | 47,2 ± 3,3 % | 62,6 ± 4,8 % | 57,4 ± 3,9 % | 90,5 ± 1,2 % | 3,6 KB |
| f1 | l | binaria | 43,4 ± 2,4 % | 60,1 ± 9,8 % | 56,3 ± 8,8 % | 90,7 ± 1,3 % | 10,1 KB |

La balanced accuracy procede de la simulación entera (lo que computa el chip); macro F1 y accuracy provienen del modelo PyTorch, que coincide con la simulación en al menos el 99,4 % de los latidos (100 % en la mayoría de ejecuciones). El autor no publica comparación con otros modelos en la información disponible. Los tiempos por placa (ESP32, ESP32-S3, Pico 2 en ambos núcleos) están en el README del benchmark, pero no se incluyen aquí.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo ocupa entre 1,3 KB y 10,7 KB de flash y no requiere GPU para inferencia.
- GPU recomendadas: no necesarias para inferencia; para reentrenar, cualquier GPU consumer reciente es suficiente dado el tamaño del modelo (no se especifica en la información disponible).
- Cabe en microcontroladores: ESP32, ESP32-S3 y Raspberry Pi Pico 2 (RP2350, ambos núcleos), según el README del benchmark.
- Opciones de despliegue: lib_symbex con la cabecera `model_symbex.h` (motor estándar o vertical con `-DSYMBEX_BOOL_VERTICAL`); ejemplo mínimo en `Symbex1_PIO/src/main.cpp`; medición en placa con `tools/chip_test.py`.
- Latencia y throughput: no disponibles en la información proporcionada (remiten al README del benchmark).

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con otros modelos de clasificación de ECG en microcontroladores. Como referencia cualitativa de categoría, este modelo se sitúa en el segmento TinyML de BNN para ECG, donde las alternativas habituales son CNN 1D en punto flotante o cuantizadas a int8; no obstante, no se dispone de datos concretos de esos modelos en la información proporcionada para construir una tabla comparativa fiable.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYMBEX-1 conv1d-ecg | no disponible (flash 1,3-10,7 KB) | ventana fija 256 muestras | balanced test 60,1-75,0 % | AGPL-3.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo describe como benchmark clínico; el valor predictivo positivo de las clases S y F es bajo, por lo que no debe usarse para diagnóstico sin validación clínica.
- La balanced accuracy de test es moderada (60,1-75,0 % según configuración), insuficiente para uso clínico autónomo.
- Sesgos conocidos: el desbalance de clases de MIT-BIH condiciona el rendimiento en clases raras; la receta `base` prioriza sensibilidad a costa de más falsas alarmas, y `f1` lo contrario.
- Riesgo de alucinación: no aplica (modelo discriminativo), pero sí riesgo de falsos positivos y negativos en la clasificación.
- Limitaciones de contexto e idioma: la entrada es una ventana fija de 256 muestras más 3 canales RR; no procesa texto ni señales fuera de ese formato.
- Restricción de licencia: AGPL-3.0 impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere revisión legal y, en su caso, cumplir con la obligación de liberar el código derivado.
- Caveat de producción: el modelo se distribuye como cabecera C para lib_symbex; la integración requiere el runtime y la toolchain correspondientes, y la equivalencia bit a bit se ha verificado en las placas soportadas, no en otras.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los ficheros JSON por placa aún no estaban subidos según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/conv1d-ecg
- Código y benchmark: https://github.com/Eden-sudo/Symbex-1 (carpeta `benchmarks/conv1d/ecg_mitbih`)
- Ejemplo mínimo de integración: `Symbex1_PIO/src/main.cpp` (en el repositorio de GitHub)
- Herramienta de medición en placa: `tools/chip_test.py` (en el repositorio de GitHub)
- Paper, blog o demo: no disponible en la información proporcionada.
