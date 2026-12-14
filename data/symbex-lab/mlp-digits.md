# symbex-lab/mlp-digits

## Resumen

SYMBEX-1 · MLP Digits es una red neuronal multicapa (MLP) completamente binaria publicada por el laboratorio symbex-lab, pensada para inferencia en microcontroladores. El modelo clasifica los dígitos manuscritos de 8×8 del dataset Digits de scikit-learn (10 clases) usando una topología 64 → 256 → 10 en la que entradas, pesos y activaciones están binarizados a 1 bit. No es un modelo de lenguaje: es un artefacto TinyML compilado por la herramienta SYMBEX-1 CDT a una cabecera C para la librería `lib_symbex`.

Su relevancia es de ingeniería más que de escala: demuestra que la inferencia en chip es bit a bit idéntica a la simulación entera (360 de 360 imágenes de test, en todas las placas y semillas), con una huella de flash de 3,4 KB (cabecera XNOR) o 5,5 KB (cabecera AND) y latencias del orden de 0,1 a 5 ms según el microcontrolador. El repositorio de Hugging Face ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

El modelo se distribuye con tres semillas de entrenamiento (42, 43 y 44), la recomendada es la 42. Está liberado bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP totalmente binaria (1-bit), topología 64 → 256 → 10 |
| Parametros totales | no disponible (pesos de 1 bit; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes de 8×8 píxeles) |
| Tipos de cuantizacion | binaria nativa (1 bit en pesos y activaciones); entrada binarizada con umbral píxel ≥ 8 |
| Idiomas soportados | no aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | cabecera C (`model_symbex_and.h`, `model_symbex_xnor.h`) y checkpoint PyTorch (`model_binarized.pth`) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de dos capas densas (64 entradas, 256 unidades ocultas, 10 salidas) con pesos y activaciones binarizados a 1 bit. La entrada son los 64 píxeles de cada imagen de 8×8, cada uno reducido a un bit mediante el umbral píxel ≥ 8. La inferencia se implementa con dos variantes aritméticas: AND y XNOR, de modo que el usuario elige la más rápida para su chip; por ejemplo, el ESP32-S3 con SIMD PIE rinde mejor con AND (0,109 ms) mientras que el ESP32 clásico rinde mejor con XNOR (0,234 ms).

El entrenamiento se realizó sobre las etiquetas del dataset Digits de scikit-learn, con tres semillas (42, 43, 44) y una configuración CDT registrada en `config_used.toml`. La validación se hizo con 288 imágenes separadas del conjunto de entrenamiento y el test con 360 imágenes usadas una sola vez. La innovación destacable es la cadena de compilación SYMBEX-1 CDT, que genera código C determinista: el resultado en chip coincide exactamente con la simulación entera, lo que elimina la deriva numérica típica de la cuantización en despliegues TinyML.

## Capacidades

- Clasificación de imágenes de 8×8 en 10 clases (dígitos 0-9), con entrada binarizada por umbral.
- Inferencia determinista y verificable: equivalencia bit a bit entre simulación entera y ejecución en chip.
- Ejecución en microcontroladores de 8 bits (ATmega328P a 16 MHz) y de 32 bits (ESP32, ESP32-S3, RP2350 en Cortex-M33 y Hazard3 RISC-V).
- Dos kernels aritméticos seleccionables (AND y XNOR) según la arquitectura del procesador.
- Huella de memoria mínima: 3,4-5,5 KB de flash y entre 0,21 y 2,07 KB de RAM según placa y kernel.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.

## Casos de uso

- Clasificación de dígitos en dispositivos de bajo consumo: el modelo cabe en 3,4 KB de flash y ejecuta en 0,109 ms en un ESP32-S3, lo que permite reconocimiento de dígitos manuscritos en sensores autónomos alimentados por batería.
- Prototipado TinyML en placas de 8 bits: con 0,21 KB de RAM en un Arduino Uno a 16 MHz y 5,345 ms por imagen, sirve para validar pipelines de binarización antes de migrar a hardware mayor.
- Docencia e investigación en redes binarias: los ficheros `train.json`, `export.json` y los JSON por placa permiten reproducir exactamente el entrenamiento y la medición con tres semillas documentadas.
- Verificación de compiladores y toolchains: la garantía de igualdad 360/360 entre simulación y chip convierte al modelo en un test de referencia para validar cadenas de compilación C en microcontroladores.
- Sistemas de lectura de formularios sencillos: con 94,54 % de accuracy en test, puede integrarse en dispositivos de digitalización de casillas numéricas donde el coste por inferencia y el consumo importan más que la precisión máxima.
- Benchmark de kernels SIMD: las diferencias medidas entre AND y XNOR (por ejemplo, 0,109 ms frente a 0,206 ms en ESP32-S3) permiten caracterizar el rendimiento de instrucciones vectoriales en Cortex-M33 y Hazard3.

## Benchmarks y rendimiento

Precisión sobre el dataset Digits de scikit-learn (media ± desviación estándar muestral, 3 semillas):

| Split | Imágenes | Accuracy |
|---|---|---|
| Validación (separada del entrenamiento) | 288 | 92,25 ± 0,20 % |
| Test (usado una vez) | 360 | 94,54 ± 1,31 % (95,56 / 95,00 / 93,06 por semilla) |

Latencia mediana por imagen sobre las 360 imágenes de test (3 semillas):

| Placa | AND (ms) | XNOR (ms) | Más rápido | RAM (más rápido) |
|---|---|---|---|---|
| Arduino Uno (ATmega328P, 16 MHz) | -- | 5,345 ± 0,011 | XNOR | 0,21 KB |
| ESP32 (240 MHz) | 0,382 ± 0,000 | 0,234 ± 0,000 | XNOR | 0,68 KB |
| ESP32-S3 (240 MHz, PIE SIMD) | 0,109 ± 0,000 | 0,206 ± 0,000 | AND | 2,07 KB |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | 0,396 ± 0,001 | 0,475 ± 0,002 | AND | 2,05 KB |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | 0,475 ± 0,003 | 0,378 ± 0,001 | XNOR | 1,13 KB |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; el modelo no se ejecuta en GPU para inferencia de producción, sino en microcontroladores.
- Flash: 3,4 KB con la cabecera XNOR y 5,5 KB con la cabecera AND.
- RAM: entre 0,21 KB (Arduino Uno, XNOR) y 2,07 KB (ESP32-S3, AND).
- Placas validadas: Arduino Uno (ATmega328P, 16 MHz), ESP32 (240 MHz), ESP32-S3 (240 MHz con SIMD PIE), Raspberry Pi Pico 2 en Cortex-M33 (150 MHz) y en Hazard3 RISC-V (150 MHz).
- Cabe en cualquier GPU consumer, pero no tiene sentido desplegarlo ahí: el entrenamiento y la exportación se hacen en PC con PyTorch y la herramienta SYMBEX-1 CDT.
- Despliegue: `lib_symbex` con la cabecera C generada; el ejemplo mínimo está en `Symbex1_PIO/src/main.cpp`. Medición en placa con `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0`.
- Throughput estimado: entre 187 y 9.174 imágenes por segundo según placa y kernel (inverso de las latencias medidas).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Precisión Digits | Licencia |
|---|---|---|---|---|---|
| SYMBEX-1 · MLP Digits | MLP binaria 64-256-10 | no disponible (1 bit/peso) | no aplica | 94,54 % (test) | AGPL-3.0 |
| MLP float equivalente (referencia habitual) | MLP densa | ~19.000 | no aplica | no disponible | variable |
| Redes TinyML cuantizadas a 8 bits | CNN/MLP int8 | variable | no aplica | no disponible | variable |

No se dispone de datos publicados de modelos comparables en la información proporcionada; la comparación con alternativas float o int8 requeriría mediciones propias sobre el mismo split.

## Limitaciones y advertencias

- Ámbito muy restringido: solo clasifica imágenes de 8×8 píxeles en 10 clases; no genera texto ni admite otras modalidades.
- La binarización de entrada con umbral fijo (píxel ≥ 8) descarta información de intensidad y puede degradar la precisión con imágenes fuera de la distribución de Digits.
- Precisión de test del 94,54 % con desviación de ±1,31 % entre semillas: la variabilidad entre entrenamientos es apreciable y conviene fijar la semilla 42, la recomendada por el autor.
- No hay información publicada sobre sesgos del dataset ni sobre el equilibrio de clases; Digits es un conjunto pequeño y controlado.
- Riesgo de sobreajuste al dominio: el modelo no está validado en dígitos reales capturados por cámara, solo en el dataset de scikit-learn.
- Licencia AGPL-3.0: el uso en productos propietarios exige cumplir las obligaciones de copyleft del software combinado; revisar antes de integrar en firmware cerrado.
- El repositorio no registra descargas ni likes y tiene un tamaño de 0,0 GB, lo que sugiere que los artefactos binarios pueden no estar alojados íntegramente en Hugging Face; verificar los checksums de `SHA256SUMS`.
- Fechas de creación y actualización del repositorio (2026-12-09) posteriores a la fecha habitual de consulta: comprobar la integridad y procedencia de los ficheros antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/mlp-digits
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (ruta `benchmarks/mlp/mlp_digits`, commit `4953550`)
- Ejemplo mínimo de integración: `Symbex1_PIO/src/main.cpp` dentro del repositorio anterior
- Dataset: scikit-learn Digits (incluido en scikit-learn)
