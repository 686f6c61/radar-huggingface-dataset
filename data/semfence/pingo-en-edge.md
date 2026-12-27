# semfence/pingo-en-edge

## Resumen

Pingo English edge es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario semfence, diseñado específicamente para ejecutarse en microcontroladores y dispositivos de borde. Con tan solo 203.014 parámetros y unos 150 KiB de pesos, el modelo convierte texto en audio a 24 kHz en streaming, con fragmentos de 10 ms, utilizando código C sin dependencias externas.

Su relevancia radica en que demuestra que es posible entrenar desde cero un sistema TTS funcional con un presupuesto de cómputo mínimo (unas dos horas en una RTX 4070) y desplegarlo en hardware muy limitado: un ESP32 clásico a 240 MHz sin PSRAM lo ejecuta entre 1,73 y 3,96 veces más rápido que el tiempo real, y un núcleo de CPU de escritorio (Ryzen 5 5600GT) alcanza entre 821 y 862 veces el tiempo real, con un primer sonido en 0,3 ms.

El modelo emplea una arquitectura en dos etapas —un lector de fonemas y un vocodificador— con pesos cuantizados a 4 y 8 bits, y ofrece dos voces (femenina y masculina). Está entrenado sobre el conjunto de datos n4ze3m/tiny-voca y publicado bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: lector de fonemas (convoluciones separables + predictor de duración + dos capas de atención causal) y vocodificador; salida de 24 características y 24 señales de puente cada 10 ms |
| Parámetros totales | 203.014 (lector: 121.025; vocodificador: 81.989) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (atención causal con ventana de 64 tramas en el lector) |
| Tipos de cuantización | Lector en 4 bits; vocodificador en 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors; pesos embebidos en la librería Python/C (149,7 KiB) |

## Arquitectura y entrenamiento

El flujo de procesamiento consta de tres fases: en primer lugar, un conversor de texto a fonemas basado en reglas y diccionario (los números, fechas, horas, importes, unidades y abreviaturas se expanden a palabras; las palabras se convierten a fonemas mediante reglas letra-sonido, y un diccionario almacenado con hashing y codificación Huffman corrige las 58.514 palabras en las que las reglas fallan). En segundo lugar, el lector (121.025 parámetros, 4 bits) procesa los fonemas mediante seis convoluciones separables, un pequeño predictor de duración y dos capas de atención causal con ventana de 64 tramas, generando 24 características y 24 señales de puente cada 10 ms. Por último, el vocodificador (81.989 parámetros, 8 bits) convierte esas características en audio mono a 24 kHz.

El modelo fue entrenado desde cero en aproximadamente dos horas sobre una única RTX 4070, utilizando el conjunto de datos n4ze3m/tiny-voca. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de RLHF o DPO. El diccionario y las reglas de lectura ocupan 296 KiB, o 111 KiB con el diccionario reducido.

## Capacidades

- Síntesis de voz en inglés a 24 kHz, mono, con streaming en fragmentos de 10 ms.
- Dos voces seleccionables: femenina (por defecto) y masculina.
- Lectura correcta de números, fechas, horas, importes monetarios, unidades y abreviaturas.
- Conversión de texto a fonemas mediante reglas letra-sonido y diccionario con correcciones para 58.514 palabras.
- Diccionario personalizable: permite añadir nombres propios y marcas en formato ARPAbet antes de compilarlo con `dictionary/make_dictionary.py`.
- Ejecución en C puro sin bibliotecas, con API síncrona (`pingo_say`) y por petición (`pingo_start`/`pingo_next`).
- Integración con ESP-IDF 5.5 para ESP32, con opciones de configuración: pesos en flash o RAM, diccionario completo, reducido (7.000 palabras) o sin diccionario, diccionario en fichero externo, y modo de uno o dos núcleos.
- No dispone de capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad.

## Casos de uso

- **Asistentes de voz embebidos en dispositivos IoT**: el modelo cabe en un ESP32 sin PSRAM y sintetiza voz más rápido que el tiempo real (1,73× en flash, 3,96× en RAM), lo que permite integrar respuestas habladas en altavoces inteligentes de bajo coste, termostatos o electrodomésticos conectados.
- **Avisos de estado en dispositivos domésticos**: gracias a la lectura de porcentajes, temperaturas y unidades ("Battery at 15%", "Temperature is 21.5°C"), puede generar alertas verbales en tiempo real sobre el estado de sensores y actuadores.
- **Guías audibles para interacción con el usuario en coche o electrodomésticos**: las frases de preguntas y avisos ("Did you lock the back door?") se producen en streaming con una latencia de 0,3 ms hasta el primer sonido, adecuada para respuestas inmediatas en interfaces de manos libres.
- **Lectura de datos estructurados en kioscos o puntos de información**: la expansión automática de fechas, horas y precios ("The flight leaves on June 3rd at 6:45 a.m., gate 12, and the ticket costs $249.90") facilita la locución de información de vuelos, horarios o tarifas sin preprocesado adicional.
- **Síntesis de voz en aplicaciones de escritorio con presupuesto de CPU mínimo**: con un rendimiento de 821–862× el tiempo real en un solo núcleo de Ryzen 5 5600GT, puede atender peticiones TTS concurrentes en un servidor doméstico o en utilidades de línea de comandos sin GPU.
- **Prototipado y educación en TinyML**: al entrenarse desde cero en dos horas y contener 203.014 parámetros, sirve como caso de estudio reproducible para aprender arquitecturas de TTS en dos etapas y despliegue en microcontroladores.
- **Personalización de pronunciación de marcas y nombres propios**: la creación de diccionarios externos en ARPAbet permite adaptar el modelo a jerga de empresa o nombres de producto sin reentrenar.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Parámetros | 203.014 (lector 121.025 4-bit; vocodificador 81.989 8-bit) |
| Tamaño de pesos | 149,7 KiB |
| Muestreo | 24 kHz, mono, bloques de 10 ms |
| Primer sonido (Ryzen 5 5600GT, un núcleo) | 0,3 ms |
| Velocidad (Ryzen 5 5600GT, un núcleo) | 821–862× tiempo real |
| Velocidad en ESP32 (240 MHz, sin PSRAM, pesos en flash) | 1,73× tiempo real |
| Velocidad en ESP32 (240 MHz, sin PSRAM, pesos en RAM) | 3,96× tiempo real |
| Tiempo de entrenamiento | ~2 horas en una RTX 4070 |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas numéricas con otros modelos TTS en la información disponible.

## Requisitos de hardware

- **Inferencia en microcontrolador**: ESP32 clásico a 240 MHz sin PSRAM, con 178 KB de RAM libre (pesos en flash, 1,73×) o 99 KB (vocoder en RAM, 3,96×).
- **Inferencia en CPU de escritorio**: funciona en un solo núcleo de CPU x86 (Ryzen 5 5600GT), a 821–862× tiempo real; requiere compilador C y, opcionalmente, NumPy.
- **GPU**: no requiere GPU para inferencia. El entrenamiento se realizó en una RTX 4070 en unas dos horas.
- **Cabe en consumer GPU**: no aplica; el modelo está orientado a CPU y microcontroladores.
- **Despliegue**: librería Python instalable desde el tarball del repositorio (`pip install https://huggingface.co/semfence/pingo-en-edge/resolve/main/dist/pingo_en-1.0.0.tar.gz`), motor C nativo (`c/make`), firmware ESP-IDF 5.5 (`esp32/build.sh`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: primer sonido en 0,3 ms y 821–862× tiempo real en CPU de escritorio; 1,73–3,96× tiempo real en ESP32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / muestreo | Rendimiento en hardware de borde | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingo English edge | 203.014 | 24 kHz, streaming 10 ms | 1,73–3,96× en ESP32; 821–862× en CPU | CC-BY-4.0 | Hugging Face (repo propio) |
| pingo-ptbr-edge | No disponible | No disponible | No disponible | No disponible | Hugging Face (versión en portugués de Brasil del mismo autor) |
| Otras alternativas TTS de código abierto comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos TTS con presupuesto de parámetros y hardware comparable que permita una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay versión multilingüe dentro de este repositorio (existe una versión en portugués de Brasil publicada por separado, pingo-ptbr-edge).
- Solo dos voces (femenina y masculina); no se documenta capacidad de clonación de voz ni control de estilo o emoción.
- La calidad percibida (naturalidad, prosodia) no está cuantificada con métricas objetivas como MOS en la información disponible.
- El diccionario de correcciones cubre 58.514 palabras; las palabras fuera de él y no cubiertas por las reglas letra-sonido pueden pronunciarse de forma incorrecta, por lo que conviene usar diccionarios personalizados en dominios con jerga.
- Los parámetros activos del lector y vocodificador están cuantizados a 4 y 8 bits, lo que puede introducir artefactos de audio no detallados en la documentación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se detallan condiciones adicionales de redistribución de los binarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de la calidad ni de la estabilidad en producción.
- No se documentan sesgos lingüísticos ni demográficos conocidos del dataset n4ze3m/tiny-voca.
- El riesgo de alucinación en el sentido tradicional no aplica a un TTS, pero sí el riesgo de errores de pronunciación en texto ambiguo o no inglés.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/semfence/pingo-en-edge)
- [Versión en portugués de Brasil (pingo-ptbr-edge)](https://huggingface.co/semfence/pingo-ptbr-edge)
- [Muestras de audio del repositorio](https://huggingface.co/semfence/pingo-en-edge/resolve/main/samples/hello_female.wav)
- [Paquete Python pingo_en 1.0.0](https://huggingface.co/semfence/pingo-en-edge/resolve/main/dist/pingo_en-1.0.0.tar.gz)
- [Guía de instalación de ESP-IDF 5.5](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/)
