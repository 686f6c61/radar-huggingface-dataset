# symbex-lab/conv1d-ecg

## Resumen

SYMBEX-1 es una familia de redes convolucionales 1D binarias (BNN) desarrolladas por symbex-lab para clasificar latidos cardiacos de la base de datos MIT-BIH Arrhythmia según las clases del estándar AAMI: N (normal), S (supraventricular ectópico), V (ventricular ectópico) y F (fusión). El modelo no es un LLM: es un clasificador de señales ECG pensado para ejecutarse en microcontroladores (ESP32, ESP32-S3, Raspberry Pi Pico 2) mediante la librería en C `lib_symbex` y cabeceras `model_symbex.h` exportadas por el compilador SYMBEX-1 (CDT).

La entrada es una ventana de 256 muestras alrededor del latido más tres canales con intervalos RR, todo en enteros de 8 bits. La primera capa admite pesos binarios (+1/-1) o int8, y todas las capas posteriores son totalmente binarias (pesos y activaciones de 1 bit), con fusión temporal mediante OR. Existen tres tamaños (s, m, l) y dos recetas de entrenamiento (`base/`, orientada a sensibilidad en clases raras, y `f1/`, orientada a reducir falsos positivos).

Su relevancia actual está en el nicho TinyML: los modelos ocupan entre 1,3 KB y 10,7 KB de flash, garantizan equivalencia bit a bit entre la simulación entera en PC y la ejecución en chip, y se publican con licencia Apache 2.0. Es un benchmark de investigación reproducible más que un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D binaria (BNN), 3 capas convolucionales con kernel 9; primera capa con pesos binarios (+1/-1) o int8, capas posteriores con pesos y activaciones de 1 bit |
| Parametros totales | No disponible en número de parámetros; tamaños s, m, l con 8-16-16, 16-32-32 y 32-64-64 canales; flash ocupada de 1,3 KB a 10,7 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 256 muestras por latido más 3 canales de intervalos RR en int8 |
| Tipos de cuantizacion | Binaria (1 bit) en pesos y activaciones; primera capa binaria o int8; entrada en 8 bits |
| Idiomas soportados | No disponible (modelo de señales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabecera C (`model_symbex.h`) para `lib_symbex` y pesos PyTorch (`model.pth`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La red es una CNN 1D de tres convoluciones con kernel 9. La primera capa procesa la entrada de 256 muestras y tres canales RR codificados en enteros de 8 bits, con pesos binarios o int8 según la variante. Las capas siguientes operan con pesos y activaciones de 1 bit, y los pasos temporales vecinos se fusionan con un OR (salida 1 si alguno es 1). El tamaño viene dado por el número de canales de cada convolución: s = 8-16-16, m = 16-32-32, l = 32-64-64.

El entrenamiento usa la partición por pacientes estándar del MIT-BIH: los modelos se entrenan con los registros de DS1 y se evalúan en DS2 (49.668 latidos de test); la validación (12.250 latidos) se extrae de los pacientes de DS1, de modo que ningún paciente de test aparece en entrenamiento. Hay dos recetas: `base/` pondera las clases raras con 1/frecuencia y selecciona la época por balanced accuracy de validación; `f1/` usa pesos más suaves (1/raíz de la frecuencia) y selecciona por macro F1 de validación, elegida mediante validación cruzada sobre los pacientes de entrenamiento. Todo el proceso lo realiza el compilador CDT (`tools/cdt.py`), que además simula en enteros y exporta la cabecera C; la ejecución en chip coincide latido a latido con la simulación entera.

## Capacidades

- Clasificación de latidos ECG en cuatro clases AAMI: N (normal), S (supraventricular ectópico), V (ventricular ectópico) y F (fusión).
- Procesamiento de ventanas de 256 muestras más tres canales de intervalos RR en int8.
- Inferencia en microcontroladores sin sistema operativo mediante `lib_symbex` y cabeceras C.
- Motor vertical opcional (`-DSYMBEX_BOOL_VERTICAL`) que calcula 128 pasos temporales a la vez con el mismo resultado y más velocidad en ESP32-S3.
- Equivalencia bit a bit verificada entre simulación entera en PC y ejecución en placa.
- No soporta texto, generación, tool calling, agentes ni capacidades multimodales: es un clasificador de señales.

## Casos de uso

- Clasificación de arritmias en wearables: integrar `model_symbex.h` en un dispositivo con ESP32 o RP2350 para etiquetar latidos en local con 1,3-10,7 KB de flash y sin conexión a la nube.
- Monitorización Holter de bajo consumo: procesar flujos continuos de ECG en el propio chip, reduciendo el envío por radio a solo eventos anómalos.
- Validación de pipelines de adquisición: usar la salida del modelo como referencia reproducible en banco para comprobar que la cadena de filtrado y muestreo del ECG no degrada la señal.
- Investigación en TinyML: punto de partida y benchmark para comparar técnicas de cuantización binaria, fusión OR y motores de inferencia en microcontroladores.
- Detección temprana de latidos ventriculares ectópicos en parches cardíacos: emplear la variante `base/` orientada a sensibilidad en clases raras, con umbrales ajustables en campo.
- Sistemas de alerta en dispositivos médicos portátiles con batería: ejecutar la inferencia local y activar alertas solo ante eventos, con latencia determinista.
- Educación y prototipado: demostrar el flujo completo entrenamiento PyTorch -> compilador CDT -> cabecera C -> placa usando `Symbex1_PIO/src/main.cpp` como ejemplo mínimo.

## Benchmarks y rendimiento

Resultados sobre DS2 (49.668 latidos), media ± desviación estándar de muestras sobre 3 semillas (42, 43, 44). Balanced accuracy procede de la simulación entera; macro F1 y accuracy, del modelo PyTorch (coincide con la simulación en al menos el 99,4 % de los latidos).

| Punto | Red | Primera capa | Balanced val. | Balanced test | Macro F1 test | Accuracy test | Flash |
|---|---|---|---|---|---|---|---|
| base | s | binary | 61,4 ± 2,5 % | 67,0 ± 5,7 % | – | 71,1 ± 3,1 % | 1,3 KB |
| base | s | int8 | 57,1 ± 0,8 % | 67,9 ± 8,9 % | – | 78,7 ± 1,6 % | 1,5 KB |
| base | m | binary | 58,1 ± 2,7 % | 71,1 ± 4,0 % | – | 76,3 ± 3,6 % | 3,6 KB |
| base | m | int8 | 54,6 ± 2,1 % | 65,4 ± 4,1 % | – | 78,4 ± 6,8 % | 3,9 KB |
| base | l | binary | 53,9 ± 2,1 % | 75,0 ± 6,7 % | – | 81,0 ± 2,3 % | 10,1 KB |
| base | l | int8 | 51,6 ± 3,6 % | 68,8 ± 4,8 % | – | 81,3 ± 9,7 % | 10,7 KB |
| f1 | s | binary | 52,0 ± 2,3 % | 64,3 ± 6,3 % | 52,2 ± 3,5 % | 84,8 ± 2,4 % | 1,3 KB |
| f1 | m | binary | 47,2 ± 3,3 % | 62,6 ± 4,8 % | 57,4 ± 3,9 % | 90,5 ± 1,2 % | 3,6 KB |
| f1 | l | binary | 43,4 ± 2,4 % | 60,1 ± 9,8 % | 56,3 ± 8,8 % | 90,7 ± 1,3 % | 10,1 KB |

La validación (extraída de DS1) resulta más difícil que DS2 y todas las decisiones de entrenamiento se tomaron sobre ella, nunca sobre test.

## Requisitos de hardware

- Huella de memoria: 1,3 KB (s binaria) a 10,7 KB (l int8) de flash para pesos y umbrales.
- Microcontroladores objetivo: ESP32, ESP32-S3 (con motor vertical para 128 pasos temporales por operación) y Raspberry Pi Pico 2 (ambos núcleos), según la documentación del repositorio.
- No requiere GPU para inferencia: la ejecución es entera y determinista en el propio microcontrolador.
- Despliegue: cabecera C `model_symbex.h` con `lib_symbex`; compilación con `-DSYMBEX_BOOL_VERTICAL` para el motor vertical; ejemplo mínimo en `Symbex1_PIO/src/main.cpp`.
- herramientas en PC: compilador CDT (`tools/cdt.py`) y `tools/chip_test.py` para medir en placa real (`--board esp32 --weights flash`).
- Latencia y throughput: los tiempos por placa están en el README del repositorio `benchmarks/conv1d/ecg_mitbih`; los JSON por placa se añadirán al repositorio. No disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / huella | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SYMBEX-1 conv1d-ecg | CNN 1D binaria (BNN) | 1,3-10,7 KB de flash | Ventana de 256 muestras + 3 canales RR | Balanced test hasta 75,0 % (l binaria); accuracy hasta 90,7 % (f1 l) | Apache 2.0 | Hugging Face + GitHub |
| Alternativas TinyML para ECG | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: es un benchmark clínico; el valor predictivo positivo de las clases S y F sigue siendo bajo, según advierte el propio autor.
- El balanced accuracy es modesto (60-75 % en test); la accuracy global (hasta 90,7 %) está inflada por el predominio de la clase N.
- La validación por pacientes es más dura que el conjunto de test; los resultados en pacientes nuevos pueden variar apreciablemente (desviaciones estándar de hasta ± 9,8 %).
- La inferencia en chip es bit a bit idéntica a la simulación entera, pero los valores de macro F1 y accuracy proceden del modelo PyTorch (coincidencia ≥ 99,4 %, no siempre 100 %).
- Licencia Apache 2.0: permite uso comercial, pero si se distribuyen los modelos hay que mantener los créditos de `NOTICE`.
- No dispone de soporte lingüístico ni de texto; cualquier uso fuera de clasificación de latidos ECG no está contemplado.
- No hay resultados de benchmarks publicados en la información disponible fuera de los incluidos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/conv1d-ecg
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (subcarpeta `benchmarks/conv1d/ecg_mitbih`)
- Licencia: Apache 2.0, fichero `LICENSE` del repositorio
- Créditos: fichero `NOTICE` del repositorio
