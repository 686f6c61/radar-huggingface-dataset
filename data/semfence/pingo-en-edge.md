# semfence/pingo-en-edge

## Resumen

Pingo English edge es un modelo de síntesis de voz (text-to-speech) en inglés de 203.014 parámetros, desarrollado por SemFence y entrenado desde cero. Su propuesta es radicalmente distinta a la de los TTS neuronales convencionales: el modelo completo ocupa 149,7 KiB de pesos y se ejecuta en C sin dependencias externas, lo que permite síntesis en tiempo real en un ESP32 clásico a 240 MHz y sin PSRAM.

El modelo convierte texto en audio de 24 kHz mono, emitido en bloques de 10 ms (240 muestras), con dos voces disponibles (`female` por defecto y `male`). En una CPU de escritorio (Ryzen 5 5600GT, un núcleo) alcanza entre 821 y 862 veces el tiempo real, con 0,3 ms hasta el primer sonido; en el ESP32 rinde 1,73× con los pesos en flash y 3,96× con los pesos en RAM. Es relevante para desarrolladores de sistemas embebidos y aplicaciones de bajo consumo que necesitan voz sintética local sin GPU ni nube.

El entrenamiento requirió aproximadamente dos horas en una única RTX 4070, y la licencia es CC BY-NC 4.0: uso no comercial gratuito, con permiso escrito de SemFence para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de dos etapas: "reader" (texto/fonemas a características) + vocoder; detalles de la arquitectura interna no disponibles |
| Parametros totales | 203.014 (reader: 121.025 en 4 bits; vocoder: 81.989 en 8 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa texto por frases y emite audio en bloques de 10 ms) |
| Tipos de cuantizacion | Pesos ya cuantizados: reader en 4 bits y vocoder en 8 bits (149,7 KiB totales) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-NC 4.0 (no comercial; uso comercial requiere permiso escrito de SemFence) |
| Formato de pesos | safetensors en el repositorio; compilados en código C para ESP32 y en librería con pesos embebidos para Python (distribución `.tar.gz`) |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos componentes: un "reader" de 121.025 parámetros cuantizados a 4 bits que transforma fonemas en 24 características más 24 señales de puente cada 10 ms, y un vocoder de 81.989 parámetros a 8 bits que genera las muestras de audio a 24 kHz a partir de esas características. La conversión de texto a fonemas se realiza mediante reglas y un diccionario (296 KiB con el diccionario completo; 111 KiB con el diccionario pequeño de 7.000 palabras; opción de solo reglas sin diccionario). Los detalles concretos de las capas (transformer, convolucional, etc.) no están disponibles en la información proporcionada.

Fue entrenado desde cero (trained-from-scratch) con el dataset `n4ze3m/tiny-voca`, en aproximadamente dos horas sobre una sola RTX 4070. No se menciona uso de RLHF ni DPO. La innovación principal es la eficiencia extrema: el motor en C puro integra los pesos y no descarga nada en tiempo de ejecución, con opciones de compilación para decidir si los pesos residen en flash o en RAM en el ESP32 (178 KB o 99 KB de RAM libres), diccionario completo, pequeño o inexistente, y ejecución en uno o dos núcleos.

## Capacidades

- Síntesis de voz en inglés: texto entra, audio de 24 kHz mono sale, en streaming de bloques de 10 ms.
- Dos voces seleccionables: `female` (por defecto) y `male`.
- Normalización de texto: lee números, fechas, horas, dinero, unidades y abreviaturas.
- Pronunciación personalizable: permite añadir nombres y marcas propias en ARPAbet mediante un archivo de palabras que se compila a diccionario y se consulta antes del diccionario integrado.
- Ejecución en C sin librerías: API síncrona (`pingo_say`) y por sondeo (`pingo_start`/`pingo_next`).
- Integración en Python mediante paquete con compilador C (NumPy opcional), con salida a WAV y método `stream()`.
- Despliegue en WebAssembly para navegador y en ESP32 con ESP-IDF 5.5.
- No dispone de visión, audio de entrada, tool calling, razonamiento ni capacidades multilingües más allá del inglés.

## Casos de uso

- Dispositivos IoT con avisos de voz: un ESP32 a 240 MHz sin PSRAM puede generar frases como "Battery at 15%. Temperature is 21.5°C" más rápido que el tiempo real (1,73×–3,96×), sin conectividad ni servidor.
- Sistemas de alarma y domótica: notificaciones locales en inglés con normalización de unidades y porcentajes, usando la API por sondeo (`pingo_start`/`pingo_next`) para encajar la síntesis en el bucle principal de la placa.
- Interfaces de voz en navegador sin backend: la versión WebAssembly permite reproducir texto en una página web sin enviar datos a la nube, útil para privacidad y aplicaciones offline.
- Juguetes, wearables y dispositivos de bajo coste: el modelo cabe en un chip de خمسة dólares segun el autor y con 99–178 KB de RAM libres en el ESP32, lo que lo hace viable en hardware con presupuesto de memoria mínimo.
- Automatización de avisos en escritorio o servidores: en un núcleo de CPU a 821–862× tiempo real, puede generar locuciones de interfaz o alertas en lote con latencia de primer sonido de 0,3 ms.
- Personalización de pronombres en producto: marcas y nombres propios se añaden en ARPAbet mediante `make_dictionary.py`, lo que permite pronunciaciones correctas de nombres comerciales en aplicaciones de cara al usuario.
- Prototipos rápidos de TTS embebido: el build de ESP32 mide velocidad y guarda el audio generado por la placa, útil como banco de pruebas para evaluar latencia y memoria antes de integrarlo en un firmware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad en Ryzen 5 5600GT (1 nucleo) | 821–862× tiempo real |
| Primer sonido en Ryzen 5 5600GT | 0,3 ms |
| Velocidad en ESP32 a 240 MHz, sin PSRAM | 1,73× (pesos en flash) / 3,96× (pesos en RAM) |
| Entrenamiento | ~2 horas en una RTX 4070 |

No se han publicado resultados de benchmarks de calidad de voz (MOS u objetivos) ni comparativas numéricas en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está cuantizado a 4 y 8 bits y se ejecuta en CPU. Los pesos ocupan 149,7 KiB.
- CPU de escritorio: un único núcleo moderno (Ryzen 5 5600GT) obtiene 821–862× tiempo real; latencia de primer sonido de 0,3 ms.
- Microcontrolador: ESP32 clásico a 240 MHz sin PSRAM; corriendo en dos núcleos se obtienen 1,73× con pesos en flash (178 KB de RAM libres) y 3,96× con pesos en RAM (99 KB de RAM libres).
- Opciones de despliegue: motor C propio (`c/make`), paquete Python (`pingo_en`), firmware ESP32 con ESP-IDF 5.5 y compilación WebAssembly para navegador.
- Latencia y throughput en GPUs (A100, H100, RTX 4090): no aplica ni se proporcionan datos, al no ser un modelo pensado para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingo English edge | 203.014 | No aplica | 1,73–3,96× tiempo real en ESP32; 821–862× en CPU | CC BY-NC 4.0 | Hugging Face, repositorio con motor C, WebAssembly y ESP32 |
| pingo-ptbr-edge (SemFence) | 203.014 (misma familia, idioma portugués) | No aplica | Mismas cotas de la familia | CC BY-NC 4.0 | Hugging Face |
| TTS neuronales cloud (p. ej. servicios de la nube) | No disponible en la información | No disponible | No disponible | Comercial | API |
| Otros modelos TTS open source de escritorio | No disponible en la información | No disponible | No disponible | Variable | No disponible |

La comparativa numérica de rendimiento con otros modelos de TTS no está disponible en la información proporcionada. El comparador más próximo documentado es la variante en portugués de la misma familia (`pingo-ptbr-edge`), con idéntico presupuesto de parámetros y licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: el uso comercial está prohibido sin permiso escrito de SemFence; esto afecta a productos y servicios en producción.
- Solo inglés: no hay soporte de otros idiomas ni transliteración multilingüe.
- Calidad de voz no documentada: no se han publicado métricas de MOS ni evaluaciones subjetivas; los modos "solo reglas" o diccionario pequeño degradan previsiblemente la pronunciación.
- Voces limitadas: únicamente dos voces predefinidas (`female` y `male`); no hay clonación ni control de estilo.
- Palabras fuera del diccionario: nombres propios y marcas dependen de añadirlas manualmente en ARPAbet; si no constan, suenan según reglas y pueden pronunciarse mal.
- Compromisos de memoria en ESP32: poner los pesos en RAM duplica la velocidad pero deja solo 99 KB de RAM libres, lo que puede ser inviable según el resto del firmware.
- El modelo está entrenado sobre el dataset `n4ze3m/tiny-voca`; no hay información sobre composición, sesgos ni cobertura de acentos, por lo que pueden aparecer sesgos de pronunciación o léxico no documentados.
- No dispone de manejo de conversaciones, entendimiento de texto ni control prosódico más allá de lo que generen las reglas y el diccionario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semfence/pingo-en-edge
- Variante en portugués: https://huggingface.co/semfence/pingo-ptbr-edge
- Demo en navegador (Space): https://huggingface.co/spaces/semfence/pingo-ptbr-demo?model=en
- Demo en ESP32 por USB: https://semfence.github.io/pingo-edge-ttgo/?lang=en
- Repositorio WebAssembly: https://github.com/SemFence/pingo-ptbr-edge/tree/main/web#in-english
- Licencia y condiciones comerciales: https://huggingface.co/semfence/pingo-en-edge/blob/main/LICENSE-WEIGHTS.md
- Contacto del autor: https://semfence.com
- Documentación de ESP-IDF 5.5: https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/
