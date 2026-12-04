# viswamaicoe/vachik-anu-hindi-17K

## Resumen

Vachik Anu Hindi 17K es un modelo de síntesis de voz (text-to-speech) en hindi extremadamente compacto, desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Su rasgo distintivo es el tamaño: el modelo acústico y el vocoder completos ocupan 17.608 bytes en disco, una cifra que lo sitúa en el terreno de los artefactos de investigación sobre compresión de modelos más que en el de las voces de producción. El nombre "Anu" (अणु, átomo) hace referencia precisamente a esa escala mínima.

El modelo produce audio a 16 kHz y, según su autor, funciona aproximadamente 28 veces más rápido que el tiempo real en un solo hilo de CPU, con un factor de tiempo real (RTF) de 0,035. Está pensado para escenarios donde el coste computacional y el espacio de almacenamiento son críticos, y demuestra que una voz sintética inteligible puede caber en decenas de kilobytes.

La voz es un locutor masculino sintético de estilo anunciador, generado a partir de una descripción textual con Indic Parler-TTS y locutado por IndicF5 sobre frases SYSPIN; no corresponde a ninguna persona real. La inteligibilidad es alta (CER del 1,39 %), pero la calidad perceptual es claramente sintética y zumbante (MOS predicho de 1,61 sobre 5). El autor lo presenta explícitamente como un artefacto de investigación, no como una voz de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico basado en PiVo (Empero Research) más vocoder source-filter propio; pesos empaquetados en 4 bits |
| Parámetros totales | 27.606 (18.301 en el modelo acústico + 9.305 en el vocoder); el dato de safetensors indica 16.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en embeddings y capas de salida, con escalas fp16 por fila; variante binaria disponible en otro modelo de la familia |
| Idiomas soportados | Hindi (hi), únicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (un único tensor uint8 `packed` con códigos de 4 bits), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas: un modelo acústico que sigue la arquitectura PiVo (Empero Research, Apache-2.0) y un vocoder source-filter aprendido de desarrollo propio. Ambos se almacenan cuantizados a 4 bits y se empaquetan en un solo tensor `packed` dentro de `model.safetensors`, con escalas fp16 por fila y metadatos `anu` que describen la configuración del modelo, los anchos de bits, la voz y los fonemas pronunciados. El tokenizer es una tabla de fonemas que indica qué fonemas se pronuncian y cuáles se omiten.

La voz se diseñó a partir de una descripción textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y se locutó con IndicF5 (AI4Bharat, MIT) leyendo frases del corpus SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la compresión extrema: la totalidad de la voz, acústica y vocoder, cabe en 17.608 bytes manteniendo una inteligibilidad alta.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura nativa con puntuación normal, con salida de audio float32 a 16 kHz.
- Pronunciación de números, fechas y cantidades siempre que se escriban como palabras; los dígitos y las letras latinas se rechazan en lugar de adivinarse.
- Inferencia en CPU muy rápida: RTF de 0,035 en un solo hilo, unas 28 veces más rápido que el tiempo real.
- Una única voz masculina de estilo anunciador, sin control de emoción ni de énfasis.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente; es un modelo puramente de TTS.
- No soporta mezcla de códigos (code-mixing) ni normalización automática de números.

## Casos de uso

- Sistemas de respuesta de voz interactiva (IVR) en hindi con recursos mínimos: el modelo cabe en cualquier dispositivo y responde en tiempo real en CPU, lo que permite desplegarlo en centralitas o hardware embebido sin GPU.
- Avisos y notificaciones automatizadas en hindi: mensajes de estado de pedidos, recordatorios o confirmaciones donde prima la inteligibilidad sobre la naturalidad, con un coste de almacenamiento de kilobytes.
- Pruebas y prototipado de pipelines de TTS: al ocupar 17 KB, se puede versionar y distribuir junto al código para tests de integración sin depender de descargas pesadas.
- Educación e investigación sobre compresión de modelos: sirve como referencia reproducible para estudiar cuánto se puede reducir una voz sintética manteniendo un CER bajo.
- Lectura de textos cortos en aplicaciones de bajo consumo: dispositivos IoT, terminales de punto de venta o asistentes sin conexión que necesitan una voz en hindi sin acceso a red.
- Generación de pistas de audio para doblaje de bajo coste en contenidos internos donde la calidad perceptual no es el criterio principal.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 frases de call-centre en hindi no vistas durante el entrenamiento:

| Modelo | Tamaño en disco | CER hindi % | MOS (UTMOS22) | RTF en CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Anu Hindi 17K** | 17,6 KB | 1,39 | 1,61 | 0,035 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | Solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | Solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Las métricas de pronunciación son el CER de transcripciones con IndicConformer-600M, ignorando espacios, puntuación y nukta; el MOS es la predicción de UTMOS22 sobre audio a 16 kHz igualado en sonoridad (-23 LUFS), no una prueba de escucha humana. Las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medición del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo completo ocupa 17,6 KB en disco y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU sirve. El autor reporta RTF de 0,035 en un solo hilo de una CPU NVIDIA GB10 (aarch64).
- Cabe en cualquier GPU de consumo, pero no la necesita; también cabe en microcontroladores y dispositivos embebidos.
- Opciones de despliegue: librería Python `vachik` (extra `anu`), que depende de numpy, torch y safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de TTS.
- Latencia y throughput: unas 28 veces más rápido que el tiempo real en un hilo de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER hindi % | MOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Anu Hindi 17K | 27.606 | No disponible | 1,39 | 1,61 | CC-BY-4.0 | Hugging Face |
| Vachik Bhava Indic 82M | 82 M (aprox.) | No disponible | 1,37 | 3,66 | CC-BY-SA-4.0 | Hugging Face |
| indic-tiny-tts | No disponible | No disponible | 1,10 | 3,47 | CC-BY-4.0 | No disponible |
| Kokoro-82M (hindi) | 82 M | No disponible | 0,64 | 4,35 | Apache-2.0 | No disponible |

La comparación relevante es con las otras voces de la propia serie Vachik: Bhava Indic 82M ofrece una naturalidad mucho mayor (MOS 3,66) a cambio de 42 MB, mientras que Anu prioriza el tamaño mínimo. Frente a Kokoro-82M, la diferencia de naturalidad es notable (1,61 frente a 4,35), aunque Anu es tres órdenes de magnitud más pequeño.

## Limitaciones y advertencias

- Timbro zumbante y robótico: el MOS predicho es de aproximadamente 1,6 sobre 5; la inteligibilidad es el objetivo, no la naturalidad.
- Una sola voz masculina y un solo estilo de habla; no hay control de emoción ni de énfasis.
- Salida limitada a 16 kHz.
- Sin normalización de números ni soporte de mezcla de códigos; los dígitos y las letras latinas se rechazan.
- El MOS es una predicción de UTMOS22, un modelo entrenado en inglés y solo orientativo para lenguas indias; no sustituye a una prueba de escucha humana.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el autor lo describe como artefacto de investigación y recomienda otras voces de la serie para producción.
- El dato de parámetros totales de safetensors (16.536) no coincide con el de la model card (27.606); conviene verificar la configuración antes de integrarlo.
- Riesgo de alucinación no aplica en el sentido habitual, pero la pronunciación puede degradarse con texto fuera del dominio de entrenamiento (frases de call-centre).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K
- Voz de referencia de la serie: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Voz de mayor calidad de la serie: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Variante en telugu: https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K
- Variante binaria en hindi: https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary
- Resultados completos y frases de test: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Librería `vachik` en PyPI: https://pypi.org/project/vachik/
