# viswamaicoe/vachik-anu-hindi-26K-binary

## Resumen

Vachik Anu Hindi 26K-binary es un modelo de síntesis de voz (text-to-speech) en hindi desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Su rasgo definitorio es el tamaño: el modelo acústico y el vocoder completos ocupan 25.880 bytes en disco, con pesos binarios de 1 bit en el modelo acústico y de 4 bits en el vocoder. Genera audio a 16 kHz y, según el autor, se ejecuta aproximadamente 28 veces más rápido que el tiempo real en un solo hilo de CPU.

El modelo emplea una arquitectura derivada de PiVo (Empero Research, Apache-2.0) y está pensado como artefacto de investigación sobre el límite inferior de tamaño de una voz sintética, no como voz de producción. La voz es un locutor masculino sintético diseñado a partir de una descripción textual con Indic Parler-TTS y locutado por IndicF5 sobre frases SYSPIN; no corresponde a ninguna persona real. El resultado es inteligible pero claramente sintético y zumbante.

Es relevante ahora porque demuestra que una voz completa puede caber en decenas de kilobytes y ejecutarse en CPU sin GPU, lo que abre escenarios de despliegue en dispositivos con restricciones extremas de memoria, aunque con una calidad de naturalidad muy baja (MOS predicho de 1,55 sobre 5).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de PiVo (modelo acústico + vocoder); pesos binarios de 1 bit y vocoder de 4 bits |
| Parámetros totales | 93.502 (84.197 modelo acústico + 9.305 vocoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 1 bit (pesos binarios) en el modelo acústico; 4 bits en embeddings y capas de salida; escalas fp16 por fila |
| Idiomas soportados | Hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (un tensor uint8 `packed`), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PiVo (Empero Research, Apache-2.0), compuesto por un modelo acústico y un vocoder. Todos los pesos se empaquetan en un único tensor `packed` de tipo uint8: cada peso se codifica con 1 bit en el modelo acústico y con 4 bits en los embeddings y las capas de salida, con escalas fp16 por fila. La disposición interna (ajustes del modelo, anchos de bit, voz y fonemas hablados) se guarda en los metadatos `anu` del archivo safetensors. El tokenizer contiene la tabla de fonemas con la que se entrenó el modelo y qué fonemas se pronuncian o se omiten.

La voz se diseñó a partir de una descripción textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y fue locutada por IndicF5 (AI4Bharat, MIT) leyendo frases SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). El autor no detalla el volumen de datos de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible en la model card.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura nativa con puntuación normal, con salida de audio float32 a 16 kHz.
- Generación de voz masculina sintética de estilo locutor anunciador, con una única voz y un único estilo de habla.
- Ejecución en CPU: aproximadamente 28 veces más rápida que el tiempo real en un solo hilo (RTF de 0,037).
- Empaquetado extremo: el modelo completo ocupa 25.880 bytes en disco.
- Lectura de números, fechas y cantidades siempre que se escriban como palabras; los dígitos y las letras latinas se rechazan en lugar de intentar adivinarlos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de control de emoción, énfasis ni normalización de números, ni admite mezcla de código (code-mixing).

## Casos de uso

- Investigación sobre límites de compresión de modelos TTS: sirve como referencia de cuánto puede reducirse una voz completa (25,9 KB) manteniendo inteligibilidad, para estudios de cuantización extrema y pesos binarios.
- Despliegue en dispositivos con memoria mínima: al caber en decenas de kilobytes y ejecutarse en CPU, puede integrarse en microcontroladores o sistemas embebidos con restricciones severas de almacenamiento y sin GPU.
- Pruebas de pipeline y CI: su RTF de 0,037 en un hilo permite generar audio de prueba en pipelines automatizados de forma rápida y con un coste computacional mínimo.
- Avisos pregrabados de baja fidelidad en hindi: mensajes cortos de atención al cliente o avisos internos donde prima la inteligibilidad sobre la naturalidad, aceptando el timbre zumbante.
- Docencia y demostraciones sobre TTS: ejemplo didáctico de arquitectura acústica más vocoder con cuantización binaria y escalas por fila, fácil de inspeccionar por su tamaño reducido.
- Evaluación comparativa de voces en hindi: como línea base de bajo coste en estudios que comparen CER y MOS entre modelos TTS de distintos tamaños.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo sobre 30 frases de call-centre en hindi no vistas durante el entrenamiento:

| Modelo | Tamaño en disco | CER % hindi | MOS hindi (UTMOS22) | RTF en CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| Vachik Anu Hindi 26K binary | 25,9 KB | 0,84 | 1,55 | 0,037 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | Solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | Solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Metodología declarada: las mismas 30 frases en hindi y 30 en telugu para todos los modelos, una voz femenina por modelo y ajustes de cada model card. La pronunciación se mide como CER de las transcripciones de IndicConformer-600M, ignorando espacios, puntuación y nukta. La naturalidad es el MOS predicho por UTMOS22 sobre audio de 16 kHz igualado en sonoridad (-23 LUFS); es una predicción automática, no una prueba de escucha humana, y UTMOS22 está entrenado en inglés. La velocidad es el RTF en una CPU NVIDIA GB10 (aarch64); las cifras de GPU se tomaron mientras otro trabajo compartía la GPU. Medición del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU y ocupa 25,9 KB en disco, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no son necesarias; el autor reporta ejecución en CPU a RTF de 0,037 en un solo hilo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; no hay requisito de VRAM relevante.
- Opciones de despliegue: biblioteca Python `vachik` (`pip install "vachik[anu]"`, con numpy, torch y safetensors), carga mediante `vachik.from_pretrained` y guardado con `vachik.save_wav`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 28 veces más rápido que el tiempo real en un hilo de CPU (RTF 0,037), según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER % hindi | MOS hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Anu Hindi 26K binary | 93.502 | No disponible | 0,84 | 1,55 | CC-BY-4.0 | Hugging Face |
| Vachik Bhava Indic 82M | 82M (según nombre) | No disponible | 1,37 | 3,66 | CC-BY-SA-4.0 | Hugging Face |
| Kokoro-82M (stock, hindi) | 82M | No disponible | 0,64 | 4,35 | Apache-2.0 | Hugging Face |
| IndicF5 | No disponible | No disponible | 1,02 | 3,81 | MIT | Hugging Face |

Frente a Kokoro-82M e IndicF5, el modelo de este análisis es varios órdenes de magnitud más pequeño y mucho más rápido en CPU, pero su MOS predicho (1,55) queda muy por debajo (3,81-4,35). El CER es competitivo (0,84), lo que confirma que la inteligibilidad se mantiene pese al timbre sintético.

## Limitaciones y advertencias

- Timbre zumbante y robótico: el MOS predicho es de aproximadamente 1,6 sobre 5; la inteligibilidad es el objetivo, no la naturalidad.
- Una única voz masculina y un único estilo de habla; sin control de emoción ni de énfasis.
- Salida limitada a 16 kHz.
- Sin normalización de números ni soporte de mezcla de código; los dígitos y las letras latinas se rechazan.
- Riesgo de alucinación o pronunciación incorrecta en texto fuera del dominio de entrenamiento (frases de call-centre); el autor no documenta sesgos específicos más allá del timbre.
- El MOS se obtuvo con UTMOS22, entrenado en inglés y solo orientativo para lenguas indias; no sustituye a una prueba de escucha humana.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el modelo acústico sigue PiVo (Apache-2.0), cuyos términos se incluyen en `LICENSES/`.
- No apto para producción como voz principal: el propio autor recomienda vachik-spanda-hindi-callcentre-5M o vachik-bhava-indic-82M para habla natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary
- Otras voces Anu: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K y https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K
- Voz recomendada para habla natural: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Voz recomendada alternativa: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Muestras de audio y benchmarks: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Biblioteca Python: https://pypi.org/project/vachik/
