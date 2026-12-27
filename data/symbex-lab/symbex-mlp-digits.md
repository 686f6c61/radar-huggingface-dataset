# symbex-lab/symbex-mlp-digits

## Resumen

SYMBEX-1 MLP Digits es una red neuronal multicapa (MLP) completamente binaria, desarrollada por symbex-lab y compilada mediante el compilador SYMBEX-1 CDT a una cabecera en C para la librería `lib_symbex`. El modelo resuelve la clasificación de dígitos manuscritos del conjunto `scikit-learn-digits` (imágenes de 8×8 píxeles), con una arquitectura de 64 → 256 → 10 neuronas donde entradas, pesos y activaciones son de 1 bit.

Su relevancia radica en la exactitud bit a bit entre la simulación entera y la ejecución en microcontroladores: las 360 imágenes de test producen resultados idénticos en todas las placas probadas (Arduino Uno, ESP32, ESP32-S3, Raspberry Pi Pico 2), con un consumo de flash de entre 3,4 KB y 5,5 KB y latencias de inferencia de entre 0,109 ms y 5,345 ms según la placa. Es un ejemplo de TinyML extremo orientado a dispositivos con recursos muy limitados.

El repositorio ocupa 0,0 GB, se publicó el 9 de diciembre de 2026 y se actualizó el 23 de diciembre de 2026, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP completamente binaria (64 → 256 → 10) |
| Parametros totales | No disponible de forma explícita; la topología 64→256→10 implica 16.640 pesos y 266 sesgos en el caso denso, pero el modelo almacena 1 bit por peso |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imágenes de 8×8 píxeles) |
| Tipos de cuantizacion | Binarización de 1 bit (entradas, pesos y activaciones); umbral de entrada: píxel ≥ 8 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabeceras C (`model_symbex_and.h`, `model_symbex_xnor.h`) para `lib_symbex` y `model_binarized.pth` de PyTorch |
| Tamano en flash | 3,4 KB (cabecera XNOR) / 5,5 KB (cabecera AND) |
| Libreria | symbex |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa de tres capas (64 entradas, 256 neuronas ocultas y 10 salidas) con operaciones lógicas AND o XNOR en lugar de multiplicaciones y sumas en coma flotante. La entrada se binariza aplicando un umbral de píxel ≥ 8 sobre las imágenes de 8×8 del conjunto `scikit-learn-digits`. El compilador SYMBEX-1 CDT transforma la red entrenada en código C para `lib_symbex`, y el resultado se exporta en dos variantes aritméticas (AND y XNOR) porque la más rápida depende del microcontrolador destino.

El entrenamiento se realizó con tres semillas (42, 43 y 44) usando únicamente las etiquetas del conjunto de datos; la model card no detalla el número de tokens ni el algoritmo de optimización, y no se menciona RLHF ni DPO. La innovación técnica destacable es la equivalencia exacta entre simulación entera y ejecución en silicio: 360 de 360 imágenes coinciden en todas las placas y semillas. La configuración exacta de cada ejecución se conserva en `seed_<n>/config_used.toml`, y el historial de entrenamiento en `train.json`.

## Capacidades

- Clasificación de dígitos manuscritos en imágenes de 8×8 píxeles (10 clases) con precisión de test del 94,54 ± 1,31 %.
- Inferencia completamente binaria con operaciones AND o XNOR, seleccionable según la placa.
- Ejecución en microcontroladores de 8, 32 y RISC-V (ATmega328P a 16 MHz, ESP32 y ESP32-S3 a 240 MHz, Cortex-M33 y Hazard3 a 150 MHz).
- Consumo de RAM entre 0,21 KB y 2,07 KB según placa y variante aritmética.
- Reproducibilidad determinista: misma salida imagen a imagen que la simulación, verificado en todas las placas.
- Soporte de instrucciones SIMD PIE en ESP32-S3, que reduce la latencia hasta 0,109 ms con AND.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni visión más allá de la clasificación de la imagen de 8×8.
- Herramientas auxiliares: `tools/chip_test.py` para medir la latencia directamente en placa y `SHA256SUMS` para verificar la integridad de los ficheros.

## Casos de uso

- Clasificación de dígitos en dispositivos de bajo consumo: el modelo cabe en 3,4 KB de flash y clasifica una imagen de 8×8 en 0,234 ms en un ESP32, por lo que resulta adecuado para sensores IoT que necesiten reconocer dígitos sin salida a la nube.
- Sistemas de reconocimiento embebido en Arduino Uno: la variante XNOR consume 0,21 KB de RAM y but 5,345 ms por imagen, compatible con placas de 16 MHz y 32 KB de flash.
- Evaluación de compiladores y librerías de TinyML: el proyecto proporciona un banco de pruebas (`benchmarks/mlp/mlp_digits`) con tres semillas, métricas por capa en JSON y comparación entre AND y XNOR, útil para validar cadenas de compilación de redes binarias.
- Prototipado de aplicaciones de formularios manuscritos en placas RP2040/RP2350: el modelo corre en Cortex-M33 y Hazard3 con latencias inferiores a 0,5 ms, sirviendo como componente de un pipeline de digitalización local.
- Investigación en redes neuronales binarias: las cabeceras C y los ficheros `train.json` y `export.json` permiten estudiar cómo varía la precisión entre semillas (95,56 %, 95,00 % y 93,06 % en test) y cómo impacta la elección de AND o XNOR en el rendimiento.
- Integración en firmware de control: al ser una cabecera C sin dependencias pesadas, el modelo se enlaza directamente con `lib_symbex` en proyectos C/C++ de microcontrolador y se valida en placa con `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0`.
- Selección de aritmética por plataforma: el proyecto recomienda XNOR para Arduino Uno, ESP32 y Hazard3, y AND para ESP32-S3 (por PIE SIMD) y Cortex-M33, lo que permite optimizar la latencia sin reentrenar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en validacion (288 imagenes, 3 semillas) | 92,25 ± 0,20 % |
| Precision en test (360 imagenes, 3 semillas) | 94,54 ± 1,31 % |
| Precision en test por semilla | 95,56 % (42), 95,00 % (43), 93,06 % (44) |

| Placa | AND (ms) | XNOR (ms) | Mas rapida | RAM (mas rapida) |
|---|---|---|---|---|
| Arduino Uno (ATmega328P, 16 MHz) | -- | 5,345 ± 0,011 | XNOR | 0,21 KB |
| ESP32 (240 MHz) | 0,382 ± 0,000 | 0,234 ± 0,000 | XNOR | 0,68 KB |
| ESP32-S3 (240 MHz, PIE SIMD) | 0,109 ± 0,000 | 0,206 ± 0,000 | AND | 2,07 KB |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | 0,396 ± 0,001 | 0,475 ± 0,002 | AND | 2,05 KB |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | 0,475 ± 0,003 | 0,378 ± 0,001 | XNOR | 1,13 KB |

Las latencias son la mediana sobre las 360 imágenes de test y tres semillas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las únicas reportadas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores con 0,21 KB a 2,07 KB de RAM y 3,4 KB a 5,5 KB de flash.
- Placas probadas: Arduino Uno (ATmega328P, 16 MHz), ESP32 (240 MHz), ESP32-S3 (240 MHz con PIE SIMD), Raspberry Pi Pico 2 con Cortex-M33 (150 MHz) y con Hazard3 RISC-V (150 MHz).
- Cabe en placas consumer de gama mínima; no requiere GPU ni memoria externa.
- Despliegue: se incluye como cabecera C (`model_symbex_and.h` o `model_symbex_xnor.h`) en un proyecto que enlace `lib_symbex`; el ejemplo mínimo está en `Symbex1_PIO/src/main.cpp`.
- Latencia estimada: de 0,109 ms (ESP32-S3 con AND) a 5,345 ms (Arduino Uno con XNOR) por imagen.
- Throughput estimado: entre unas 917.400 y 187 imágenes por segundo según la placa y la variante aritmética, calculado a partir de la latencia mediana; no se proporciona throughput medido.
- Verificación en placa: `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0`.
- No se dispone de soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La model card no cita alternativas de redes binarias para microcontroladores ni comparativas con otros clasificadores de `scikit-learn-digits`.

| Modelo | Parametros | Contexto | Precision test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| symbex-lab/symbex-mlp-digits | 64→256→10 binaria (3,4–5,5 KB en flash) | No aplica | 94,54 ± 1,31 % | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance muy restringido: solo clasifica dígitos de 8×8 píxeles; no admite otras tareas, entradas de mayor resolución ni generación de texto.
- La precisión depende de la semilla: en test varía entre 93,06 % y 95,56 %, por lo que conviene fijar y documentar la semilla elegida (se recomienda la 42).
- La binarización de entrada con umbral píxel ≥ 8 descarta información de intensidad y puede degradar el rendimiento con imágenes de contraste bajo o trazos finos.
- La variante aritmética (AND o XNOR) afecta a la latencia y al consumo de flash: usar la opción no óptima para la placa puede duplicar el tiempo de inferencia.
- No hay información sobre sesgos del conjunto de datos ni sobre el idioma; el modelo no es multilingüe.
- Riesgo de sobreajuste al conjunto `scikit-learn-digits`, que es reducido (288 imágenes de validación y 360 de test); los resultados no son extrapolables a otros dominios de escritura.
- En producción, la licencia Apache 2.0 exige conservar los créditos en el fichero `NOTICE` si se redistribuyen los modelos.
- La RAM necesaria varía entre 0,21 KB y 2,07 KB según placa y variante, por lo que debe comprobarse el margen disponible antes de integrarlo en firmware.
- El proyecto está en desarrollo temprano (0 descargas, 0 likes, primera publicación en diciembre de 2026), sin evidencia de uso en producción.
- No se detallan el número de épocas, el optimizador ni el dataset de entrenamiento completo más allá de `scikit-learn-digits`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/symbex-mlp-digits
- Repositorio del proyecto SYMBEX-1: https://github.com/Eden-sudo/Symbex-1
- Directorio de benchmarks: `benchmarks/mlp/mlp_digits` (commit `4953550`)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
