# symbex-lab/mlp-digits

## Resumen

SYMBEX-1 · MLP Digits es una red neuronal multicapa completamente binaria (BNN) desarrollada por symbex-lab para clasificar los dígitos manuscritos de 8×8 del conjunto scikit-learn Digits. La red tiene una arquitectura 64 → 256 → 10 con entradas, pesos y activaciones de 1 bit, y se compila mediante el compilador SYMBEX-1 CDT a cabeceras C (.h) para la biblioteca lib_symbex, pensadas para microcontroladores como ESP32, ESP32-S3, Raspberry Pi Pico 2 (Cortex-M33 y Hazard3 RISC-V) y Arduino Uno.

Su relevancia radica en la eficiencia extrema: el modelo ocupa entre 3,4 KB y 5,5 KB de flash y entre 0,21 KB y 2,07 KB de RAM, y garantiza que la inferencia en chip es idéntica, imagen por imagen, a la simulación entera (360 de 360 imágenes en todas las placas y semillas). Con 360 parámetros de entrada y una capa oculta de 256 neuronas binarias, ofrece una precisión en test del 94,54 ± 1,31 % y latencias de entre 0,109 ms y 5,345 ms por imagen según la placa y la aritmética binaria elegida (AND o XNOR), lo que lo hace apto para TinyML en microcontroladores sin acelerador de IA.

Se publica bajo licencia Apache 2.0 con tres semillas (42, 43 y 44), pesos en PyTorch binario (`.pth`) y cabeceras C con checksums SHA-256, lo que permite reproducibilidad y despliegue directo en sistemas embebidos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP completamente binaria (BNN), 64 → 256 → 10 |
| Parametros totales | no disponible (64×256 + 256×10 = 18.944 en la capa binaria, no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes de 8×8; sin contexto de texto) |
| Tipos de cuantizacion | Binarización total a 1 bit (entrada pixel ≥ 8, pesos y activaciones binarios); aritmética AND o XNOR |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabeceras C (`.h`) para lib_symbex y pesos PyTorch binarios (`.pth`) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa de tres capas (64 entradas, 256 neuronas ocultas y 10 salidas) donde todos los tensores son binarios: la entrada es un bit por píxel (activo si el valor del píxel es ≥ 8), los pesos son ±1 y las activaciones intermedias también se binarizan. Se entrenó sobre el conjunto `scikit-learn-digits` (8×8, 10 clases) con tres semillas (42, 43 y 44) y una validación de 288 imágenes separada del conjunto de entrenamiento; el test de 360 imágenes se evaluó una sola vez.

La innovación principal es el flujo SYMBEX-1 CDT, que traduce la red binaria entrenada en PyTorch a una cabecera C optimizada para lib_symbex, con dos variantes de aritmética (AND y XNOR) para adaptarse al mejor rendimiento de cada microcontrolador. El autor reporta exactitud 100 % entre la simulación entera y la ejecución en chip (360/360 imágenes en todas las placas y semillas), y el proceso de exportación registra precisión, flash, RAM y latencias por capa en ficheros JSON.

## Capacidades

- Clasificación de imágenes de dígitos manuscritos de 8×8 en 10 clases (0–9).
- Inferencia determinista en microcontroladores: la salida en chip coincide bit a bit con la simulación entera.
- Binarización de entrada configurable (umbral de píxel ≥ 8).
- Dos modos aritméticos (AND y XNOR) seleccionables según la placa para maximizar la velocidad.
- Despliegue mediante cabeceras C integrables en proyectos Arduino y lib_symbex.
- No dispone de generación de texto, razonamiento, código, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de otras capacidades especiales más allá de la clasificación binaria.

## Casos de uso

- Reconocimiento de dígitos en dispositivos de bajo consumo: el modelo ocupa entre 3,4 KB y 5,5 KB de flash y menos de 2,1 KB de RAM, por lo que cabe en microcontroladores como el ATmega328P o el ESP32 para clasificar dígitos dibujados o capturados por sensores.
- Sistemas de entrada táctil o de lápiz en pantallas pequeñas: clasificar trazos de 8×8 en tiempo real con latencias de 0,109 ms (ESP32-S3 con SIMD y aritmética AND) o 0,234 ms (ESP32 con XNOR).
- Etiquetado automático de formularios o códigos postales en dispositivos aislados: el modelo puede ejecutarse íntegramente en placa sin conexión a la nube, con precisión de test del 94,54 ± 1,31 %.
- Prototipos TinyML docentes o de investigación: la exactitud 100 % entre simulación y chip y los ficheros de configuración (`config_used.toml`, `train.json`, `export.json`) permiten reproducir el entrenamiento y auditar la inferencia.
- Validación de compiladores o herramientas de despliegue: los ficheros `chip/<board>_<arith>.json` registran latencia por capa, RAM y coincidencia con la simulación, útiles para comparar placas como ESP32-S3 frente a Pico 2 en Cortex-M33 o RISC-V.
- Sistemas de visión embebida con presupuesto energético mínimo: al no requerir acelerador de IA y emplear aritmética binaria (AND o XNOR), es adecuado para nodos de sensores que clasifican dígitos en flujo continuo.
- Integración en proyectos Arduino mediante lib_symbex: basta copiar `model_symbex_*.h` como `model_symbex.h` y usar el ejemplo mínimo `Symbex1_PIO/src/main.cpp`.

## Benchmarks y rendimiento

Precisión sobre el conjunto Digits (media ± desviación estándar sobre 3 semillas: 42, 43 y 44):

| Split | Precisión |
|---|---|
| Validación (288 imágenes, separadas del entrenamiento) | 92,25 ± 0,20 % |
| Test (360 imágenes, evaluado una vez) | 94,54 ± 1,31 % (por semilla: 95,56 %, 95,00 %, 93,06 %) |

Latencia por imagen (pesos en flash, mediana sobre las 360 imágenes de test, 3 semillas):

| Placa | AND (ms) | XNOR (ms) | Más rápido | RAM (más rápido) |
|---|---|---|---|---|
| Arduino Uno (ATmega328P, 16 MHz) | -- | 5,345 ± 0,011 | XNOR | 0,21 KB |
| ESP32 (240 MHz) | 0,382 ± 0,000 | 0,234 ± 0,000 | XNOR | 0,68 KB |
| ESP32-S3 (240 MHz, PIE SIMD) | 0,109 ± 0,000 | 0,206 ± 0,000 | AND | 2,07 KB |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | 0,396 ± 0,001 | 0,475 ± 0,002 | AND | 2,05 KB |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | 0,475 ± 0,003 | 0,378 ± 0,001 | XNOR | 1,13 KB |

Flash: 3,4 KB (cabecera XNOR) / 5,5 KB (cabecera AND). Exactitud en chip frente a simulación: 360/360 imágenes en todas las placas y semillas.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU para inferencia, sino flash y RAM del microcontrolador (3,4–5,5 KB de flash y 0,21–2,07 KB de RAM según placa y aritmética).
- GPU recomendadas: no aplica; el entrenamiento se realizó en PC (hardware no especificado).
- Cabe en placas consumer y microcontroladores: Arduino Uno (ATmega328P), ESP32, ESP32-S3, Raspberry Pi Pico 2 (Cortex-M33 y Hazard3 RISC-V).
- Opciones de despliegue: lib_symbex con cabeceras C, proyectos Arduino/PlatformIO y el script `tools/chip_test.py` para medir en placa.
- Latencia y throughput: 0,109–0,234 ms en ESP32-S3 y ESP32; 0,396–0,475 ms en Pico 2; 5,345 ms en Arduino Uno. El throughput aproximado es de hasta ~9.174 imágenes/s en ESP32-S3 (AND) y ~4.274 imágenes/s en ESP32 (XNOR), calculado a partir de la latencia por imagen.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos BNN en la información disponible. A modo de referencia interna, la comparación natural es entre las propias variantes de despliegue:

| Variante/placa | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYMBEX-1 MLP Digits (XOR/XNOR, seed 42) | 64→256→10 binaria | no aplica | 94,54 ± 1,31 % test | Apache 2.0 | Hugging Face + GitHub |
| Alternativas BNN de tipo MLP para Digits | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico para dígitos de 8×8 del conjunto scikit-learn Digits; no generaliza a otras tareas de visión ni a imágenes de mayor resolución.
- Precisión limitada por la binarización: el error del 94,54 % en test deja un ~5,5 % de errores y la desviación entre semillas (93,06–95,56 %) indica variabilidad dependiente de la semilla; la semilla recomendada es 42.
- La entrada se bina con un umbral fijo (píxel ≥ 8), por lo que la precisión puede degradarse con distribuciones de píxeles distintas a las del dataset original.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes, razonamiento multietapa ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existen errores de clasificación sin medida de confianza calibrada publicada.
- Licencia Apache 2.0 permite uso comercial y modificación, pero obliga a mantener los créditos en el fichero NOTICE si se redistribuye.
- En Arduino Uno el modo AND no está disponible (solo XNOR) y la latencia es de 5,345 ms por imagen.
- Los pesos PyTorch (`.pth`) son binarios y requieren el flujo SYMBEX-1 CDT para regenerar las cabeceras C; no se han publicado métricas de calibración ni de resistencia a ruido más allá de los datos citados.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/mlp-digits
- Código fuente y benchmarks: https://github.com/Eden-sudo/Symbex-1 (ruta `benchmarks/mlp/mlp_digits`, commit `4953550`)
- Ejemplo mínimo de uso: `Symbex1_PIO/src/main.cpp` en el repositorio de GitHub
- Script de medición en placa: `tools/chip_test.py` en el repositorio de GitHub
- Otros enlaces (paper, blog, demo): no disponibles
