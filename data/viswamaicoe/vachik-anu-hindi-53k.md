# viswamaicoe/vachik-anu-hindi-53K

## Resumen

Vachik Anu Hindi 53K es un modelo de texto a voz (TTS) en hindi desarrollado por viswamaicoe dentro de la serie Vachik. Su particularidad es extrema: el modelo acústico y el vocoder completos ocupan 53.456 bytes en disco, lo que lo convierte en uno de los sistemas TTS funcionales más pequeños publicados. El objetivo declarado del autor es explorar el límite inferior de tamano de una voz sintética inteligible, no producir audio natural.

El modelo se presenta como un artefacto de investigación sobre compresión extrema: pesos empaquetados a 4 bits con escalas fp16 por fila, inferencia en CPU a 16 kHz y un factor de tiempo real (RTF) de 0,035 en un solo hilo, es decir, unas 28 veces más rápido que el tiempo real. La voz es un locutor masculino sintético, diseñado a partir de una descripción textual con Indic Parler-TTS y locutado por IndicF5 sobre frases SYSPIN; no corresponde a ninguna persona real.

Es relevante ahora como referencia técnica para quienes trabajan en TTS embebido, sistemas con restricciones severas de memoria o pipelines de voz en dispositivos sin GPU. Sus métricas lo sitúan como un caso de estudio: buena inteligibilidad (CER del 0,43 % según IndicConformer-600M) pero naturalidad claramente sintética (MOS predicho de 2,14 con UTMOS22). El autor lo desaconseja explícitamente para producción y remite a otros modelos de la misma familia para ese fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico y vocoder empaquetados a 4 bits (model_type: vachik-anu) |
| Parametros totales | 93.502 (84.197 modelo acústico + 9.305 vocoder); el campo safetensors declara 52.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin contexto conversacional) |
| Tipos de cuantizacion | 4 bits con escalas fp16 por fila; embeddings y capas de salida a 4 bits; empaquetado uint8 |
| Idiomas soportados | hindi (hi), escritura nativa |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (un tensor uint8 `packed`), config.json, tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura combina un modelo acústico y un vocoder, ambos cuantizados a 4 bits y almacenados como un único tensor uint8 con escalas fp16 por fila. El layout completo (ajustes del modelo, anchos de bits, voz y fonemas hablados) se guarda en los metadatos `anu` del archivo safetensors. El tokenizador define la tabla de fonemas y qué fonemas se pronuncian o se omiten. La inferencia produce audio float32 a 16 kHz mediante la librería `vachik`.

El entrenamiento parte de una voz sintética generada con Indic Parler-TTS (AI4Bharat, Apache-2.0) a partir de una descripción textual, y locutada por IndicF5 (AI4Bharat, MIT) leyendo frases del corpus SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). No se detalla el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al tratarse de un TTS, el ajuste relevante es acústico, no de preferencias. La innovación principal es la compresión extrema: empaquetado a 4 bits de todos los pesos con escalas por fila, lo que permite que la voz completa quepa en 53 KB.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura nativa con puntuación normal.
- Producción de audio a 16 kHz en formato float32 (guardable como WAV con `vachik.save_wav`).
- Inferencia en CPU a unas 28 veces el tiempo real en un solo hilo (RTF 0,035).
- Voz masculina sintética de estilo locutor, única y sin control de emoción ni énfasis.
- Lectura de números, fechas e importes siempre que se escriban como palabras; los dígitos y letras latinas se rechazan en lugar de adivinarse.
- No soporta tool calling, agentes, razonamiento multi-turno ni otras modalidades (visión, audio de entrada).

## Casos de uso

- TTS embebido en dispositivos con memoria ultralimitada: el modelo completo ocupa 53 KB, por lo que puede incluirse en firmware de microcontroladores o sistemas con pocos kilobytes de almacenamiento disponible para dar avisos hablados en hindi.
- Pruebas de humo y CI de pipelines de voz: su RTF de 0,035 en un hilo permite generar audio de validación en tests automatizados sin depender de GPU ni de modelos grandes.
- Prototipado rápido de interfaces de voz en hindi: sirve para validar flujos de texto a audio antes de invertir en un modelo de producción como vachik-bhava-indic-82M.
- Investigación sobre compresión de modelos: referencia reproducible para estudiar el límite de tamano de una voz inteligible y comparar técnicas de cuantización a 4 bits.
- Avisos y mensajes cortos en sistemas de atención telefónica con recursos mínimos: frases de bienvenida o confirmación donde la inteligibilidad prima sobre la naturalidad.
- Docencia y demostraciones: ejemplo práctico de empaquetado de pesos, escalas por fila y despliegue en CPU para cursos de sistemas de voz.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 30 frases de call-centre en hindi no vistas durante el entrenamiento:

| Modelo | Tamano en disco | CER hindi % | MOS hindi (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Anu Hindi 53K** | 53,5 KB | 0,43 | 2,14 | 0,035 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Metodología: CER calculado con transcripciones de IndicConformer-600M ignorando espacios, puntuación y nukta; MOS predicho por UTMOS22 sobre audio a 16 kHz igualado a -23 LUFS; RTF medido en CPU NVIDIA GB10 (aarch64). Medición del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo completo ocupa 53 KB en disco y se ejecuta en CPU.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna sirve; el autor reporta RTF 0,035 en un solo hilo de un NVIDIA GB10 (aarch64).
- Cabe en cualquier GPU de consumo, pero no se aprovecha de ella; el despliegue natural es CPU.
- Opciones de despliegue: librería `vachik` (`pip install "vachik[anu]"`, dependencias numpy, torch y safetensors). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 28 veces más rápido que el tiempo real en un hilo de CPU; el rendimiento escala con núcleos disponibles según el propio runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER hindi % | MOS predicho | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Anu Hindi 53K | 93.502 | no aplica | 0,43 | 2,14 | CC-BY-4.0 | Hugging Face |
| Vachik Bhava Indic 82M | 82 M (aprox.) | no aplica | 1,37 | 3,66 | CC-BY-SA-4.0 | Hugging Face |
| indic-tiny-tts | no disponible | no aplica | 1,10 | 3,47 | CC-BY-4.0 | no disponible |
| Kokoro-82M (stock, hindi) | 82 M | no aplica | 0,64 | 4,35 | Apache-2.0 | no disponible |

La comparación relevante es de tamano y naturalidad: Anu Hindi 53K gana en inteligibilidad medida (CER más bajo) y en velocidad, pero pierde claramente en MOS predicho frente a alternativas de decenas o cientos de megabytes. Para producción, el autor recomienda vachik-spanda-hindi-callcentre-5M o vachik-bhava-indic-82M.

## Limitaciones y advertencias

- Timbralidad zumbante y robótica (MOS predicho 2,1): la inteligibilidad es el objetivo, no la naturalidad.
- Un único locutor masculino y un único estilo de habla; sin control de emoción ni énfasis.
- Rechaza dígitos y letras latinas; es necesario escribir números, fechas e importes como palabras.
- El MOS es una predicción de UTMOS22, entrenado en inglés, y solo orientativo para lenguas indias; no sustituye a una prueba de escucha humana.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Solo hindi; no hay soporte multilingüe en esta variante.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor desaconseja explícitamente su uso en producción por la calidad del audio.
- El campo de parámetros de safetensors (52.384) no coincide con el recuento de la model card (93.502); conviene tratarlo con cautela.
- Riesgo de alucinación acústica: pronunciación incorrecta de palabras fuera del dominio de entrenamiento (frases de call-centre).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-anu-hindi-53K
- Librería vachik en PyPI: https://pypi.org/project/vachik/
- Resultados completos y frases de test: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Variante vachik-anu-hindi-17K: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K
- Variante vachik-anu-telugu-17K: https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K
- Variante vachik-anu-hindi-26K-binary: https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary
- Variante vachik-anu-telugu-53K: https://huggingface.co/viswamaicoe/vachik-anu-telugu-53K
- Variante vachik-anu-hindi-105K-binary: https://huggingface.co/viswamaicoe/vachik-anu-hindi-105K-binary
- Alternativa recomendada vachik-spanda-hindi-callcentre-5M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Alternativa recomendada vachik-bhava-indic-82M: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
