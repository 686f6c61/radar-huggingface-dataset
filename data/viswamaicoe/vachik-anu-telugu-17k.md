# viswamaicoe/vachik-anu-telugu-17K

## Resumen

Vachik Anu Telugu 17K es un modelo de síntesis de voz (text-to-speech) para telugu desarrollado por viswamaicoe dentro de la serie Vachik. Su propuesta es radical: la voz completa, modelo acústico y vocoder incluidos, ocupa 17.608 bytes en disco gracias a una cuantización de 4 bits de todos los pesos, con escalas fp16 por fila. El modelo acústico tiene 18.301 parámetros y el vocoder 9.305, lo que da un total declarado de 27.606 parámetros (la cifra de 16.536 que aparece en los safetensors corresponde al tensor empaquetado en uint8, no al recuento real de pesos).

El objetivo no es la naturalidad, sino explorar el límite inferior de tamaño para una voz inteligible. Genera audio a 16 kHz y corre aproximadamente 28 veces más rápido que tiempo real en un solo hilo de CPU (RTF 0,035). La voz es un locutor masculino sintético, diseñado a partir de una descripción textual con Indic Parler-TTS y locutado por IndicF5 leyendo frases SYSPIN; no corresponde a ninguna persona real.

Es relevante por su nicho: despliegue de TTS en dispositivos sin GPU, sistemas embebidos o entornos con restricciones extremas de almacenamiento, donde modelos de megabytes o gigabytes no caben. A cambio, la calidad percibida es baja (MOS predicho 1,56), por lo que el autor lo describe explícitamente como artefacto de investigación y no como voz de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico basado en PiVo (Empero Research) + vocoder propio de tipo source-filter aprendido |
| Parametros totales | 27.606 (18.301 modelo acústico + 9.305 vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en todos los pesos (embeddings y capas de salida incluidos), escalas fp16 por fila |
| Idiomas soportados | Telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (un tensor uint8 `packed` con metadatos `anu`), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas: un modelo acústico que sigue la arquitectura PiVo (Empero Research, Apache-2.0) y un vocoder propio de tipo source-filter aprendido. Ambos están cuantizados a 4 bits, con escalas fp16 por fila, y se empaquetan en un único tensor uint8 cuyo orden sigue la definición de la arquitectura; la configuración (ajustes del modelo, anchos de bit, voz y fonemas hablados) se guarda en los metadatos `anu` del archivo safetensors.

La voz se generó de forma sintética: primero se diseñó con Indic Parler-TTS (AI4Bharat, Apache-2.0) a partir de una descripción textual, y después IndicF5 (AI4Bharat, MIT) la locutó leyendo frases SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). No hubo entrenamiento sobre voz humana real, lo que explica el timbre sintético. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en telugu a partir de texto en escritura nativa con puntuación normal, a 16 kHz.
- Entrada restringida a caracteres telugu: los dígitos y letras latinas se rechazan en lugar de intentar adivinarlos; los números, fechas y cantidades deben escribirse como palabras.
- Una única voz masculina de locutor anunciador y un único estilo de habla.
- Inferencia en CPU muy rápida: RTF de 0,035 en un hilo, unas 28 veces más rápido que tiempo real.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.
- No dispone de control de emoción, énfasis ni prosodia.
- No soporta normalización de números ni mezcla de idiomas (code-mixing).

## Casos de uso

- Avisos telefónicos automatizados en telugu: el modelo puede leer mensajes cortos y guiones de atención al cliente con una inteligibilidad suficiente (CER 0,31 % en frases de call-centre no vistas) y un coste de almacenamiento mínimo.
- Sistemas embebidos y dispositivos IoT: con 17,6 KB de pesos y ejecución en un solo hilo de CPU, cabe en microcontroladores o routers donde no hay espacio ni GPU para un TTS convencional.
- Pruebas y prototipado de pipelines de voz: sirve como voz de relleno rápida en tests de integración de asistentes telefónicos antes de sustituirla por un modelo de producción.
- Lectura de textos largos en telugu en entornos con recursos limitados: al correr 28 veces más rápido que tiempo real, puede generar horas de audio en minutos sin acelerador.
- Investigación sobre compresión extrema de modelos: es una referencia reproducible para estudiar cuánto se puede reducir un TTS manteniendo inteligibilidad.
- Accesibilidad de bajo coste: lectura de notificaciones o mensajes en telugu en dispositivos de gama muy baja, aceptando la calidad sintética del timbre.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 frases de call-centre en telugu no vistas, no presentes en el texto de entrenamiento (verificadas contra 177.000 frases, incluidas coincidencias de seis palabras). Una voz femenina por modelo, ajustes según cada model card. CER calculado con transcripciones de IndicConformer-600M ignorando espacios, puntuación y nukta; MOS predicho con UTMOS22 sobre audio a 16 kHz igualado en sonoridad (-23 LUFS). Medido el 29 de noviembre de 2026.

| Modelo | En disco | CER telugu % | MOS telugu (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 0,49 | 3,59 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Anu Telugu 17K** | 17,6 KB | 0,31 | 1,56 | 0,035 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 0,61 | 2,71 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 3,39 | 3,50 | 0,25 | CC-BY-NC-4.0 |
| SYSPIN VITS | 333 MB | 1,75 | 3,52 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 0,25 | 4,03 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,98 | 3,28 | 21 (GPU 7,4) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 2,63 | 3,47 | Solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Nota del autor: UTMOS22 está entrenado en inglés y solo es una guía aproximada para lenguas indias; es una predicción automática, no una prueba de escucha humana.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo completo ocupa 17,6 KB en disco y se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna sirve; el autor mide RTF 0,035 en un solo hilo de una CPU aarch64 (NVIDIA GB10).
- Cabe en cualquier GPU de consumo, pero no aporta ventaja: está pensado para CPU.
- Despliegue: biblioteca Python `vachik` (`pip install "vachik[anu]"`, con numpy, torch y safetensors), carga con `vachik.from_pretrained("viswamaicoe/vachik-anu-telugu-17K")` e inferencia con `tts(texto)` devolviendo float32 a 16 kHz. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,035 en un hilo de CPU, aproximadamente 28 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / idioma | CER telugu | MOS | Licencia |
|---|---|---|---|---|---|
| Vachik Anu Telugu 17K | 27.606 / 17,6 KB | Telugu | 0,31 % | 1,56 | CC-BY-4.0 |
| indic-tiny-tts | No disponible / 90 MB | Indio (incluye telugu) | 0,61 % | 2,71 | CC-BY-4.0 |
| Vachik Bhava Indic 82M | No disponible / 42 MB | Indio | 0,49 % | 3,59 | CC-BY-SA-4.0 |
| MMS-TTS | No disponible / 145 MB | Multilingüe | 3,39 % | 3,50 | CC-BY-NC-4.0 |

Frente a alternativas de tamaño similar, Vachik Anu gana en inteligibilidad medida (CER más bajo) y en velocidad en CPU, pero pierde claramente en naturalidad percibida. Para producción conviene un modelo de mayor tamaño; para restricciones extremas de espacio, este es el más pequeño de la comparativa.

## Limitaciones y advertencias

- Timbre zumbante y robótico (MOS predicho en torno a 1,6): la inteligibilidad es el objetivo, no la naturalidad.
- Una sola voz masculina y un solo estilo; sin control de emoción ni énfasis. Salida fija a 16 kHz.
- Sin normalización de números ni mezcla de idiomas: los dígitos y letras latinas se rechazan.
- Riesgo de alucinación acústica: al ser un modelo generativo, puede producir pronunciaciones incorrectas en palabras fuera de distribución; el CER del 0,31 % corresponde a un conjunto limitado de 30 frases.
- Sesgos: la voz procede de una descripción textual y de un locutor sintético, no de hablantes reales, por lo que no representa la diversidad de acentos del telugu.
- Licencia CC-BY-4.0: permite uso comercial con atribución. Es necesario atribuir a Indic Parler-TTS (Apache-2.0) e IndicF5 (MIT) de AI4Bharat, y a SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0); el modelo acústico sigue PiVo (Empero Research, Apache-2.0, texto en `LICENSES/`).
- No apto para producción como voz principal por su baja calidad percibida; el propio autor lo califica de artefacto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K
- Resultados completos y frases de test: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Biblioteca `vachik` en PyPI: https://pypi.org/project/vachik/
- Voz hermana en hindi: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K
- Voz hermana en hindi (binaria): https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary
- Voz de mayor calidad (hindi, call-centre): https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Voz de mayor calidad (indio, 82M): https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
