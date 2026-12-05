# viswamaicoe/vachik-anu-telugu-53K

## Resumen

Vachik Anu Telugu 53K es un modelo de síntesis de voz (text-to-speech) para telugu desarrollado por el autor viswamaicoe dentro de la serie Vachik. Su rasgo distintivo es el tamaño: la voz completa, compuesta por un modelo acústico y un vocoder, ocupa 53.456 bytes en disco (unos 53 KB) y suma 93.502 parámetros según la model card, aunque el recuento real de safetensors reportado por Hugging Face es de 52.384. Produce audio a 16 kHz y, según el autor, se ejecuta unas 28 veces más rápido que el tiempo real en un solo hilo de CPU.

El modelo resuelve un problema muy concreto: explorar el límite inferior de tamaño para una voz inteligible en telugu, con cuantización de 4 bits tanto en el modelo acústico como en el vocoder. No está pensado como voz de producción, sino como artefacto de investigación sobre cuán pequeña puede ser una voz funcional. La inteligibilidad es alta (CER del 0,37 % en frases de call-centre no vistas), pero la naturalidad es baja (MOS predicho de 1,88 sobre 5).

Es relevante ahora por su encaje en despliegues extremos: dispositivos embebidos, entornos sin GPU y escenarios donde el coste de almacenamiento y cómputo es crítico. La licencia CC-BY-4.0 permite uso comercial con atribución, lo que facilita su experimentación frente a alternativas más pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico y vocoder en 4 bits (familia Vachik Anu, tipo `vachik-anu`) |
| Parametros totales | 93.502 según model card (84.197 acústico + 9.305 vocoder); 52.384 reportados por safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (embeddings y capas de salida en 4 bits, escalas fp16 por fila); variantes binarias en otros modelos de la serie |
| Idiomas soportados | Telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (tensor `packed` uint8), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo se compone de un modelo acústico y un vocoder, ambos cuantizados a 4 bits y empaquetados en un único tensor `packed` dentro de `model.safetensors`, con escalas fp16 por fila. Los metadatos del archivo (`anu`) contienen la configuración del modelo, los anchos de bits, la voz y los fonemas hablados; el `tokenizer.json` define la tabla de fonemas y cuáles se pronuncian o se omiten. La arquitectura concreta no se detalla en la información disponible más allá de la etiqueta `vachik-anu` y la referencia a PiVo (Apache-2.0) en las licencias.

La voz es sintética y masculina, de estilo locutor. Se generó a partir de una descripción textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y fue interpretada por IndicF5 (AI4Bharat, MIT) leyendo frases SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0); no corresponde a ninguna persona real. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en telugu a partir de texto en escritura nativa con puntuación normal.
- Salida de audio a 16 kHz en formato float32 (numpy), guardable como WAV.
- Inferencia en CPU: aproximadamente 28 veces más rápida que el tiempo real en un solo hilo (RTF de 0,035).
- Manejo de frases de call-centre: saludos, avisos de reembolso y lectura de números de incidencia cuando se escriben como palabras.
- Rechazo explícito de dígitos y letras latinas en la entrada, en lugar de adivinar su pronunciación.
- No dispone de control de emoción, énfasis ni cambios de estilo.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sistemas de respuesta vocal interactiva (IVR) en telugu: el modelo puede leer menús, avisos y confirmaciones en tiempo real sobre CPU, gracias a su RTF de 0,035 y a su tamaño de 53 KB, sin necesidad de GPU ni de servicios externos.
- Dispositivos embebidos y de bajo consumo: al ocupar 53 KB y ejecutarse en un hilo de CPU, cabe en microcontroladores o routers con recursos muy limitados para anuncios locales en telugu.
- Pruebas de integración en pipelines de voz: sirve como voz de referencia barata para validar reconocedores ASR en telugu (por ejemplo, IndicConformer) antes de pasar a una voz de producción.
- Atención al cliente automatizada de bajo coste: para leer respuestas predefinidas en telugu en entornos donde la naturalidad no es prioritaria y el coste por inferencia debe ser mínimo.
- Investigación sobre compresión de modelos TTS: permite estudiar el límite de tamaño para mantener inteligibilidad, comparando con las variantes de 17K, 26K, 53K y 105K de la misma serie.
- Generación de avisos y notificaciones en aplicaciones móviles sin conexión: el modelo se puede empaquetar en la app y sintetizar mensajes en telugu localmente, sin enviar texto a un servidor.
- Accesibilidad: lectura de contenido en telugu en dispositivos de asistencia con hardware muy restringido, donde otras voces de mayor tamaño no caben.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 30 frases de call-centre en telugu no vistas, con una voz femenina por modelo y ajustes de cada model card. CER calculado con transcripciones de IndicConformer-600M; MOS predicho con UTMOS22 sobre audio a 16 kHz igualado en sonoridad (-23 LUFS).

| Modelo | En disco | CER % telugu | MOS (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 0,49 | 3,59 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Anu Telugu 53K** | 53,5 KB | 0,37 | 1,88 | 0,035 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 0,61 | 2,71 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 3,39 | 3,50 | 0,25 | CC-BY-NC-4.0 |
| SYSPIN VITS | 333 MB | 1,75 | 3,52 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 0,25 | 4,03 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,98 | 3,28 | 21 (GPU 7,4) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 2,63 | 3,47 | Solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

El autor advierte que UTMOS22 está entrenado en inglés y solo es una guía aproximada para lenguas indias, y que las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medición del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa 53 KB en disco y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y en CPU de un solo núcleo; el autor reporta RTF de 0,035 en un hilo.
- Opciones de despliegue: librería `vachik` (PyPI, extra `anu`), con numpy, torch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 28 veces más rápido que el tiempo real en un hilo de CPU (medido en un NVIDIA GB10 aarch64).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | CER % telugu | MOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Anu Telugu 53K | 93.502 / 53,5 KB | No disponible | 0,37 | 1,88 | CC-BY-4.0 | Hugging Face |
| indic-tiny-tts | No disponible / 90 MB | No disponible | 0,61 | 2,71 | CC-BY-4.0 | Hugging Face |
| MMS-TTS | No disponible / 145 MB | No disponible | 3,39 | 3,50 | CC-BY-NC-4.0 | Hugging Face |
| IndicF5 | No disponible / 1,4 GB | No disponible | 0,25 | 4,03 | MIT | Hugging Face |

La ventaja del modelo es el tamaño y la velocidad en CPU; la desventaja es la naturalidad, claramente inferior a indic-tiny-tts, MMS-TTS e IndicF5. Para producción conviene usar las alternativas de mayor tamaño.

## Limitaciones y advertencias

- Tono metálico y robótico (MOS predicho de 1,9): la inteligibilidad es el objetivo, no la naturalidad.
- Un único hablante masculino y un único estilo; sin control de emoción ni de énfasis.
- Salida limitada a 16 kHz.
- Sin normalización de números ni mezcla de códigos; los dígitos y letras latinas se rechazan en lugar de interpretarse.
- El recuento de parámetros de safetensors (52.384) no coincide con el de la model card (93.502); conviene verificar antes de integrar.
- Los benchmarks son declarados por el autor y no están verificados; el MOS proviene de un modelo predictor entrenado en inglés, no de una prueba con oyentes humanos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige conservar los créditos.
- No apto como voz de producción por su baja naturalidad; el propio autor recomienda otras voces de la serie para ese fin.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-anu-telugu-53K
- Librería `vachik` en PyPI: https://pypi.org/project/vachik/
- Muestras y benchmarks: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Voz recomendada para producción (hindi call-centre): https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Voz recomendada para producción (indio, 82M): https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Otras voces Anu: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K, https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K, https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary, https://huggingface.co/viswamaicoe/vachik-anu-hindi-53K, https://huggingface.co/viswamaicoe/vachik-anu-hindi-105K-binary
