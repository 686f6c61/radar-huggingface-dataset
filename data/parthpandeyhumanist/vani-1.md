# parthpandeyhumanist/vani-1

## Resumen

VANI-1 es un modelo de conversión de texto a voz (TTS) multilingüe desarrollado por parthpandeyhumanist, orientado a lenguas indias y distribuido con licencia Apache 2.0 sin restricciones de acceso. Está construido como un ajuste fino del modelo base Zyphra ZONOS3-Mini, un modelo de 0,8 mil millones de parámetros con arquitectura MoE dispersa (unos 100 millones de parámetros activos por token) y códec ZAC-1 a 15 Hz con salida de audio a 44,1 kHz.

El modelo cubre 11 lenguas indias de forma nativa (hindi, bengalí, urdu, maratí, telugu, tamil, guyaratí, canarés, oriya, punyabí y malayalam) y enruta hasta 43 idiomas en total, incluyendo inglés, principales lenguas europeas, árabe, hebreo, georgiano, chino, japonés, coreano, vietnamita, indonesio, malayo, tailandés y tagalo. Su propuesta diferencial es ofrecer clonación de voz gratuita, control de emoción y estilo de entrega, y despliegue offline en una sola GPU de consumo o incluso CPU, con una API compatible con OpenAI.

Su relevancia radica en que compite directamente con servicios cerrados de pago como Sarvam Bulbul V4 Flash en lenguas indias, pero con pesos abiertos y ejecución local. El autor reporta métricas competitivas en su propio banco de pruebas (CER medio de 1,60 % frente a 1,73 % del competidor, con UTMOS de 3,961 frente a 3,841), aunque con un tamaño de muestra reducido (n=55) y metodología a favor de VANI-1.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa sobre ZONOS3-Mini (backbone de 0,8B con códec de audio ZAC-1 a 15 Hz) |
| Parametros totales | 0,8B |
| Parametros activos | ~100M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4 en las mediciones reportadas; backbone-ptq.gguf de 632 MB) |
| Idiomas soportados | 43 (11 indios nativos: hi, bn, ur, mr, te, ta, gu, kn, or, pa, ml; más en, fr, de, es, it, pt, nl, pl, ru, uk, cs, da, fi, el, hu, no, ro, sk, bg, sv, tr, ar, he, ka, zh, ja, ko, vi, id, ms, th, tl) |
| Licencia | Apache 2.0 (pesos); código de ejecución MIT (Zyphra); fonemizador opcional espeak-ng GPL-3.0 |
| Formato de pesos | GGUF (backbone-ptq.gguf, zac-keep2.gguf, spk-encoder.gguf, steer.gguf) |

## Arquitectura y entrenamiento

VANI-1 se construye sobre Zyphra ZONOS3-Mini, un modelo de texto a voz con backbone de 0,8 mil millones de parámetros en arquitectura de mezcla de expertos dispersa, con aproximadamente 100 millones de parámetros activos por token. La generación de audio utiliza el códec ZAC-1 a 15 Hz con salida a 44,1 kHz, y el sistema completo incluye un codificador de hablante (spk-encoder.gguf) para clonación de voz y módulos de control de estilo (steer.gguf) que permiten modular emociones, modo de entrega y tempo.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El ajuste fino se orienta específicamente a cobertura de lenguas indias y a la integración de controles expresivos. El runtime de ejecución es `servers/ggml` de Zyphra, bajo licencia MIT, con un servidor `zonos3-server` que expone endpoints compatibles con la API de audio de OpenAI (`/v1/audio/speech`) y un endpoint extendido `/v2/generate` para control avanzado (controles de emoción, `speaker_cfg_scale`, valores de condición de sonoridad, frecuencia máxima y velocidad de habla, y clonación mediante `POST /v2/speakers`).

## Capacidades

- Síntesis de voz multilingüe en 43 idiomas, con 11 lenguas indias nativas y el resto enrutadas.
- Clonación de voz gratuita mediante embedding de hablante extraído de un clip de audio.
- Control de emoción y estilo de entrega: parámetros como `emotions.happy`, `delivery.whisper`, `expressive.expressive` y `delivery.tempo`.
- Ajuste fino de la entrega mediante `speaker_cfg_scale` y valores de condición (sonoridad, fmax, velocidad de habla).
- API compatible con OpenAI (`/v1/audio/speech`) con soporte de formatos como WAV.
- Ejecución offline en GPU de consumo o CPU, incluyendo dispositivos móviles y entornos on-premise.
- Flujo de re-ranking con generación best-of-N (el autor reporta resultados con best-of-4 y scripts `rerank*.py`).
- No se documentan capacidades de visión, audio de entrada ni tool calling; el modelo es estrictamente de texto a voz.

## Casos de uso

- Atención al cliente en lenguas indias: el modelo sintetiza respuestas en hindi, bengalí, tamil o telugu de forma nativa, lo que permite desplegar agentes de voz bilingües en centros de llamadas sin depender de APIs cerradas de pago.
- Audiolibros y locución de contenido editorial: el control de tempo y emoción permite narrar con distintos registros (susurro, expresivo, ritmo ajustado) en un único modelo y con licencia permisiva.
- Clonación de voz para accesibilidad: generar voces personalizadas a partir de un clip para usuarios con discapacidad del habla, sin costes por carácter y con ejecución local que evita enviar datos a terceros.
- Notificaciones y avisos automáticos en producción: con una API compatible con OpenAI y ejecución en una sola GPU de consumo, se puede integrar en pipelines de alertas, IVR o sistemas de megafonía con latencia baja (el autor reporta 5,33 s de audio en ~0,5 s en una RTX 5060 Ti con GGUF Q4).
- Evaluación comparativa y benchmarking de TTS: los scripts `sarvam_bench.py` y `sarvam_stt_eval.py` permiten reproducir mediciones de CER y UTMOS frente a otros sistemas, útil para investigadores.
- Despliegue on-premise con requisitos de soberanía de datos: al ejecutarse offline con pesos Apache 2.0, encaja en administraciones o empresas que no pueden enviar texto a servicios en la nube.
- Prototipado en portátil o teléfono: el modo CPU (RTF de generación 0,51 en un Ryzen 5 5500GT) permite demos locales sin GPU dedicada.
- Localización de aplicaciones y videojuegos: cobertura de 43 idiomas con un mismo checkpoint reduce el número de modelos a mantener.

## Benchmarks y rendimiento

El autor publica una comparativa frente a Sarvam Bulbul V4 Flash sobre n=55 frases de FLEURS (5 por cada una de las 11 lenguas indias), con CER juzgado por el STT `saarika:v2.5` de Sarvam y MOS mediante UTMOS-22.

| Métrica | Bulbul V4 Flash | VANI-1 (best-of-4) |
|---|---:|---:|
| CER medio | 1,73 % | 1,60 % |
| UTMOS medio | 3,841 | 3,961 |
| Victorias CER / empates / derrotas | — | 6 / 4 / 45 |
| Victorias UTMOS | — | 29 / 55 |

Desglose por lengua (CER, VANI-1 frente a Bulbul): hi 1,54 % vs 2,27 %; bn 2,43 vs 2,43; ta 1,22 vs 1,22; te 0,00 vs 0,31; mr 4,45 vs 4,45; gu 1,12 vs 1,41; kn 0,00 vs 0,86; or 1,63 vs 0,87; ml 1,07 vs 1,35; pa 1,96 vs 1,99; en 2,12 vs 1,86.

Rendimiento medido: en RTX 5060 Ti con Vulkan y GGUF Q4, RTF de generación de 0,043 (346 frames/s) y RTF de decodificación de 0,067, lo que supone ~5,33 s de audio en ~0,5 s de extremo a extremo con la API en caliente. En CPU (Ryzen 5 5500GT), RTF de generación de 0,51 y de decodificación de 0,24, aproximadamente 5-6 s por frase.

Advertencia del propio autor: n=55, una sola voz (Ananya), VANI-1 con best-of-4 frente a Bulbul en un solo disparo, y UTMOS como proxy con votaciones ciegas humanas pendientes. Una sonda previa de 1 frase por lengua dio 2,22 % frente a 8,25 % de CER, pero es anecdótica por tamaño de muestra.

## Requisitos de hardware

- VRAM estimada: con GGUF Q4, el backbone ocupa 632 MB, el códec ZAC-1 431 MB y el codificador de hablante 43 MB, más el módulo de control; en total por debajo de 2 GB de pesos.
- GPU recomendadas: el autor mide en una RTX 5060 Ti; por el tamaño, cabe en cualquier GPU de consumo con más de 2-4 GB de VRAM (RTX 3060, 4060, 4090, etc.). No hay datos publicados para A100 o H100.
- CPU: funciona en CPU (medido en Ryzen 5 5500GT, ~5-6 s por frase), por lo que también cabe en portátiles y dispositivos móviles.
- Opciones de despliegue: servidor `zonos3-server` del runtime `servers/ggml` de Zyphra con backend GGUF (Vulkan/GPU o CPU); expone una API compatible con OpenAI. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 5060 Ti (Vulkan, GGUF Q4), 5,33 s de audio en ~0,5 s end-to-end con API en caliente (RTF de generación 0,043); en CPU, RTF de generación 0,51.

## Comparativa con modelos similares

| Aspecto | Sarvam Bulbul V4 Flash | VANI-1 |
|---|---|---|
| Disponibilidad | API cerrada | Pesos Apache 2.0 sin gate |
| Precio (1.000 caracteres) | ₹2,00 (₹1,60 Business) | ₹0 en autoalojamiento (objetivo alojado ₹0,02) |
| Idiomas | 11 | 11 indios nativos + 20 enrutados (34 de la lista top-34 del sur de Asia) |
| Clonación de voz | ₹2,00 por 1.000 caracteres | Gratuita (embedding desde un clip) |
| Despliegue | Solo API | Portátil, teléfono, on-premise y API |
| CER medio (n=55) | 1,73 % | 1,60 % (best-of-4) |
| UTMOS medio | 3,841 | 3,961 |

Frente a modelos frontera alojados como ElevenLabs o Fish S3 Pro, el propio autor reconoce que un modelo de 0,8B no está a su nivel. No se dispone de comparativas con otros modelos TTS abiertos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Tamaño de 0,8B: el autor indica explícitamente que no alcanza el nivel de TTS frontera alojados (ElevenLabs, Fish S3 Pro).
- Pérdidas de CER conocidas en n=55: oriya (2), punyabí (1) e inglés (1); el 4,9 % en bengalí se atribuye a una variante ortográfica (ভাণী/ভানি).
- Sin soporte para pastún, darí ni cingalés (no hay voz adyacente en el checkpoint de 43 idiomas).
- Caveat de memoria en Windows: el servidor necesita reinicio tras unas 8 peticiones cuando la RAM del sistema está ajustada.
- Metodología del benchmark favorable a VANI-1 (best-of-4 frente a single-shot, n=55, una sola voz); UTMOS es una métrica proxy y faltan votaciones ciegas humanas.
- Licencias: los pesos son Apache 2.0; el código de ejecución de Zyphra es MIT; el fonemizador opcional espeak-ng es GPL-3.0, lo que puede afectar a la distribución de binarios que lo incluyan.
- Riesgo de alucinación y calidad variable en lenguas no indias enrutadas: no se publican métricas por lengua para las 32 lenguas no indias.
- No se documentan sesgos específicos, pero al ser un ajuste fino centrado en lenguas indias, la calidad en lenguas europeas o asiáticas no nativas puede ser inferior.

## Enlaces

- [Hugging Face: parthpandeyhumanist/vani-1](https://huggingface.co/parthpandeyhumanist/vani-1)
- [Modelo base: Zyphra/ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini)
- Repositorio y artefactos citados en la model card: `RECEIPTS.md`, `RESULTS_ARENA50.md`, `space/` (arena ciega), scripts `vani_client.py`, `rerank*.py`, `arena50.py`, `sarvam_bench.py`, `sarvam_stt_eval.py` (en el propio repositorio de Hugging Face)
