# symbex-lab/symbex-mlp-digits

## Resumen

SYMBEX-1 · MLP Digits es una red neuronal multicapa (MLP) completamente binaria (1-bit) para clasificar los dígitos manuscritos de 8x8 del dataset Digits de scikit-learn. La desarrolla el proyecto symbex-lab y la compila el toolchain SYMBEX-1 CDT en una cabecera C lista para la librería lib_symbex, con el objetivo de ejecutar inferencia en microcontroladores de 8, 32 bits y RISC-V. Con 64 entradas, una capa oculta de 256 neuronas y 10 salidas, el modelo ocupa entre 3,4 y 5,5 KB de flash y entre 0,21 y 2,07 KB de RAM, según la aritmética binaria empleada.

El interés del modelo no está en su capacidad generalista, sino en la reproducibilidad bit a bit entre la simulación entera en PC y la ejecución en el chip: según la model card, las 360 imágenes de test producen resultados idénticos en todas las placas y semillas. Esto lo convierte en una referencia útil para TinyML, para validar toolchains de BNN y para medir latencia real en hardware muy limitado.

La precisión reportada es de 92,25 ± 0,20 % en validación y 94,54 ± 1,31 % en test (tres semillas: 42, 43 y 44). La licencia es AGPL-3.0 y la fecha de publicación en Hugging Face es el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP totalmente binaria (BNN), 64 → 256 → 10 |
| Parametros totales | no disponible (pesos de 1 bit; capa oculta de 256 neuronas y 10 de salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes de 8x8 píxeles) |
| Tipos de cuantizacion | binaria de 1 bit (entrada, pesos y activaciones); dos variantes de cabecera: AND y XNOR |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | cabecera C (`model_symbex_and.h`, `model_symbex_xnor.h`) y PyTorch (`model_binarized.pth`) |

## Arquitectura y entrenamiento

Se trata de un perceptrón multicapa con una capa oculta de 256 unidades y 10 salidas, en el que la entrada se binariza con el umbral píxel ≥ 8, y tanto pesos como activaciones son de 1 bit. El entrenamiento se realizó sobre el dataset Digits de scikit-learn (imágenes de 8x8), con tres semillas (42, 43 y 44) y usando únicamente las etiquetas. El modelo se compila mediante el toolchain SYMBEX-1 CDT, que genera código C para lib_symbex con dos variantes de aritmética binaria: AND y XNOR, de modo que cada placa puede elegir la más rápida.

La innovación principal es la equivalencia exacta entre la simulación entera y la ejecución en hardware: la model card afirma que los resultados son idénticos imagen por imagen en las 360 imágenes de test, en todas las placas y semillas. El export documenta el uso de flash y RAM y la exactitud del 100 %. No se detallan en la información disponible el número de épocas, la composición exacta del conjunto de entrenamiento ni si se aplicaron técnicas de regularización o aumento de datos.

## Capacidades

- Clasificación de dígitos manuscritos de 8x8 en 10 clases (0-9).
- Inferencia totalmente binaria con pesos de 1 bit y activaciones de 1 bit.
- Ejecución en microcontroladores de 8 bits (ATmega328P), 32 bits (ESP32, ESP32-S3) y RISC-V (Hazard3 en Raspberry Pi Pico 2).
- Dos rutas aritméticas seleccionables (AND y XNOR) para optimizar latencia según la placa.
- Reproducibilidad bit a bit entre simulación y chip.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Clasificación de dígitos en dispositivos de bajo consumo: el modelo cabe en 3,4-5,5 KB de flash y 0,21-2,07 KB de RAM, por lo que puede ejecutarse en un Arduino Uno sin sistema operativo para reconocer dígitos en sensores o displays.
- Validación de toolchains de redes binarias: sirve como referencia para comprobar que un compilador de BNN produce resultados idénticos a la simulación entera en distintas arquitecturas.
- Benchmark de latencia en microcontroladores: permite comparar la ruta AND frente a XNOR en ESP32-S3 (0,109 ms frente a 0,206 ms) y en otras placas con el mismo modelo y datos.
- Docencia de TinyML: ejemplo mínimo y reproducible para explicar binarización, cuantización de 1 bit y despliegue en hardware real.
- Prototipado de reconocimiento de caracteres en dispositivos embebidos: integrable en pipelines de captura de imágenes de 8x8 con umbralización simple.
- Investigación en eficiencia energética: al reducir la inferencia a operaciones binarias, permite estudiar el coste por imagen en placas de 16 a 240 MHz con métricas de RAM y flash documentadas.

## Benchmarks y rendimiento

Precisión reportada (media ± desviación estándar muestral, 3 semillas):

| Split | Accuracy |
|---|---|
| Validación (288 imágenes) | 92,25 ± 0,20 % |
| Test (360 imágenes) | 94,54 ± 1,31 % (95,56 / 95,00 / 93,06) |

Latencia por imagen (mediana sobre 360 imágenes de test, 3 semillas):

| Placa | AND (ms) | XNOR (ms) | Más rápida | RAM |
|---|---|---|---|---|
| Arduino Uno (ATmega328P, 16 MHz) | -- | 5,345 ± 0,011 | XNOR | 0,21 KB |
| ESP32 (240 MHz) | 0,382 ± 0,000 | 0,234 ± 0,000 | XNOR | 0,68 KB |
| ESP32-S3 (240 MHz, PIE SIMD) | 0,109 ± 0,000 | 0,206 ± 0,000 | AND | 2,07 KB |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | 0,396 ± 0,001 | 0,475 ± 0,002 | AND | 2,05 KB |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | 0,475 ± 0,003 | 0,378 ± 0,001 | XNOR | 1,13 KB |

Flash: 3,4 KB (cabecera XNOR) y 5,5 KB (cabecera AND). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores, no en GPU.
- RAM en dispositivo: entre 0,21 KB (Arduino Uno, XNOR) y 2,07 KB (ESP32-S3, AND).
- Flash: 3,4 KB con cabecera XNOR y 5,5 KB con cabecera AND.
- Placas validadas: Arduino Uno (ATmega328P, 16 MHz), ESP32 (240 MHz), ESP32-S3 (240 MHz con PIE SIMD), Raspberry Pi Pico 2 con Cortex-M33 (150 MHz) y con Hazard3 RISC-V (150 MHz).
- Despliegue: librería lib_symbex con la cabecera C generada; ejemplo mínimo en `Symbex1_PIO/src/main.cpp`. Medición en placa con `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0`.
- Latencia: de 0,109 ms (ESP32-S3, AND) a 5,345 ms (Arduino Uno, XNOR) por imagen.
- No requiere GPU, vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otras BNN o clasificadores de dígitos en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores TinyML de 1 bit para Digits de 8x8, pero no hay cifras publicadas de alternativas comparables en esta ficha.

| Modelo | Parámetros | Contexto | Precisión test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| symbex-mlp-digits | MLP 64-256-10 binaria | no aplica | 94,54 ± 1,31 % | AGPL-3.0 | Hugging Face |
| Alternativas BNN para Digits | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador de dígitos de 8x8, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- El dominio es muy estrecho (dígitos manuscritos de scikit-learn); no se ha validado en otras distribuciones de imágenes.
- La binarización de entrada con umbral píxel ≥ 8 puede degradar el rendimiento con imágenes de distinta escala o contraste.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de clasificación errónea fuera de la distribución de entrenamiento.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribución; conviene revisar su compatibilidad con el producto.
- Los resultados de exactitud y latencia provienen de la model card del autor y no han sido verificados de forma independiente en esta ficha.
- No hay información sobre sesgos, idiomas ni comportamiento en producción más allá de las placas medidas.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/symbex-mlp-digits
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (ruta `benchmarks/mlp/mlp_digits`, commit `4953550`)
- Dataset: scikit-learn Digits (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
