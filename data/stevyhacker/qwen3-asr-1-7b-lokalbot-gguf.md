# stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF

## Resumen

Qwen3-ASR-1.7B-LokalBot-GGUF es un ajuste fino en formato GGUF (cuantización Q8_0) del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B de Qwen, desarrollado por Stevan Bogosavljević para su proyecto LokalBot. Su objetivo es la transcripción de reuniones en local y el dictado por voz mediante llama.cpp (llama-server), con especial énfasis en las siete lenguas eslavas del sur (serbio, croata, bosnio, montenegrino, esloveno, búlgaro y macedonio) y en el cambio de código entre idiomas.

La versión v5 amplía la cobertura a las siete lenguas eslavas del sur y reduce el WER agregado en ese conjunto de 54,72 % (v3) a 15,84 %, manteniendo la precisión en inglés de reuniones, el prompting de vocabulario personalizado y la abstención ante silencio. Se distribuye como par de ficheros GGUF (decodificador ASR y proyector multimodal con audio_tower), ambos en Q8_0, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR multimodal basado en Qwen3-ASR (torre de audio + proyector + decodificador transformer); no disponible el detalle arquitectónico completo |
| Parametros totales | 1,7 B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada) |
| Idiomas soportados | en, sr, hr, bs, cnr (montenegrino), sl, bg, mk, de, fr, es, ru, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (decodificador + mmproj) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento del habla con torre de audio, proyector multimodal y decodificador de lenguaje. El ajuste fino de LokalBot v5 adapta las 12 capas superiores de la torre de audio (`audio_tower`) y el proyector, además del decodificador, por lo que el fichero `mmproj` debe emparejarse siempre con el decodificador v5. La versión v3 adaptaba solo las 4 capas superiores de la torre de audio; la v2 era un LoRA solo de decodificador que se emparejaba con el `mmproj` original.

El entrenamiento se realizó con procedencia de datos Apache-2.0, CC0 y CC-BY, según declara el autor. La evaluación se hizo sobre un conjunto de 5.924 clips (17,42 h) más pruebas específicas de dictado, con intervalos de confianza bootstrap emparejados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción de audio a texto.
- Transcripción de reuniones en local, incluyendo audio de campo lejano (AMI SDM) y micrófono cercano (AMI IHM).
- Dictado por voz con prompting de vocabulario personalizado (recall del 100,0 % en serbio y 95,8 % en inglés).
- Abstención ante silencio: 0,0 % de alucinación en 50/50 clips de estrés de silencio y 24/24 clips de silencio en dictado.
- Cambio de código bilingüe (sr+en con 13,17 % de WER; en+de con 3,83 %).
- Cobertura de siete lenguas eslavas del sur más inglés, alemán, francés, español, ruso, japonés y chino.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp (`llama-server`).
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio de reuniones con micrófono cercano (9,99 % de WER en AMI IHM) o campo lejano (23,96 % en AMI SDM) ejecutándose íntegramente en el dispositivo mediante llama-server, sin enviar audio a la nube.
- Dictado por voz multilingüe en los Balcanes: con prompting de vocabulario personalizado alcanza 1,89 % de WER y 100,0 % de recall en serbio, lo que lo hace adecuado para herramientas de dictado en serbio, croata, bosnio y montenegrino.
- Actas y notas de reuniones con cambio de código: el WER de 13,17 % en sr+en permite transcribir conversaciones mixtas serbio-inglés habituales en entornos técnicos de la región.
- Subtitulado y transcripción de contenido en esloveno, búlgaro y macedonio: el WER de 17,09 % en FLEURS para sl/bg/mk (frente al 94,94 % de v3) habilita pipelines de transcripción para estos idiomas con un modelo de 1,7 B.
- Asistentes de voz con detección de silencio: la tasa de 0,0 % de alucinación en silencio evita transcripciones fantasma en aplicaciones de captura continua de micrófono.
- Procesamiento de audio en el borde (edge): al ser GGUF Q8_0 de 2,165 GB más 355,7 MB de proyector, puede desplegarse en equipos sin GPU dedicada mediante llama.cpp para aplicaciones de privacidad estricta.
- Transcripción de audio en ruso y en las cuatro lenguas EU4 (en/de/fr/es): el guard de EU4 con 3,96 % de WER y el guard de ruso con 6,35 % permiten usarlo como transcriptor multilingüe generalista con degradación controlada fuera de su foco balcánico.

## Benchmarks y rendimiento

Evaluación sobre 5.924 clips (17,42 h) más pruebas de dictado, con checkpoint fusionado en bf16 antes de la exportación a Q8_0:

| Suite | LokalBot-v3 | LokalBot-v5 | Stock Qwen3-ASR-1.7B |
|---|---:|---:|---:|
| Eslavo del sur sr/hr/bs (2.538 clips) | 18,39 % | 14,33 % | no disponible |
| Montenegrino cnr OOD (250 clips) | 24,85 % | 17,35 % | no disponible |
| sl/bg/mk FLEURS (2.459 clips) | 94,94 % | 17,09 % | no disponible |
| Las 7 lenguas balcánicas (5.247 clips) | 54,72 % | 15,84 % | no disponible |
| Code-switch sr+en (12 clips) | 20,58 % | 13,17 % | no disponible |
| Code-switch en+de | no disponible | 3,83 % | no disponible |
| AMI SDM campo lejano (225 clips) | 24,10 % | 23,96 % | no disponible |
| AMI IHM micrófono cercano (225 clips) | 9,73 % | 9,99 % (8,46 % sin muletillas) | no disponible |
| AMI-200 SDM | no disponible | 23,84 % | 26,08 % |
| Holdout AMI IHM | no disponible | 6,96 % | 7,91 % |
| EU4 en/de/fr/es (160 clips) | 3,72 % | 3,96 % | 4,01 % |
| Guard ruso | no disponible | 6,35 % | no disponible |
| VoxPopuli croata OOD | no disponible | 13,36 % | no disponible |
| Silencio (50 + 24 clips) | 0,0 % | 0,0 % | no disponible |
| Dictado con vocabulario sr (7 clips) | 7,55 % | 1,89 % (100,0 % recall) | no disponible |

Desglose por idioma en v5: sr 12,90 %, hr 13,48 %, bs 16,19 %, sl 23,20 %, bg 17,79 %, mk 11,76 %. En dictado inglés: 2,06 % de WER con 95,8 % de recall de vocabulario. Las diferencias de v5 frente a v3 en inglés y EU4 no son estadísticamente significativas.

## Requisitos de hardware

- Tamaño en disco de los pesos Q8_0: 2,165 GB (decodificador) + 355,7 MB (mmproj) ≈ 2,52 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos Q8_0 cabe holgadamente en GPUs consumer con 4 GB o más de VRAM.
- GPU recomendadas: no disponibles en la información; el modelo está pensado para ejecución en dispositivo vía llama.cpp, por lo que funciona en CPU y en GPUs consumer (por ejemplo, RTX 3060 o superiores) sin requisitos de datacenter.
- Despliegue: llama.cpp (`llama-server`), con soporte de endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (stock) | 1,7 B | no disponible | no disponible | Hugging Face (Qwen) | AMI-200 SDM 26,08 %; Holdout AMI IHM 7,91 %; EU4 4,01 % |
| LokalBot v5 (este modelo) | 1,7 B | no disponible | Apache-2.0 | GGUF Q8_0 | AMI-200 SDM 23,84 %; Holdout AMI IHM 6,96 %; balcánico 15,84 % |
| LokalBot v3 | 1,7 B | no disponible | Apache-2.0 | GGUF Q8_0 | Balcánico 54,72 %; AMI IHM 9,73 % |
| Whisper (variantes) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en lenguas fuera de su foco (EU4, ruso) se mantiene pero no mejora; el guard de ruso es 6,35 % de WER.
- El WER en campo lejano (AMI SDM, 23,96 %) es notablemente peor que en micrófono cercano, lo que limita su uso en salas grandes sin micrófono dedicado.
- El esloveno tiene el WER más alto del grupo balcánico (23,20 % frente a 11,76 % en macedonio).
- El recuento de parámetros (1,7 B) no está verificado y procede del nombre del modelo base.
- El fichero `mmproj` de v5 debe emparejarse obligatoriamente con el decodificador v5; mezclar versiones produce resultados incorrectos.
- Solo se publica cuantización Q8_0; no hay versiones Q4 o Q5 para entornos con menos memoria.
- Riesgo de alucinación en silencio mitigado (0,0 % en las pruebas del autor), pero no se dispone de evaluación independiente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero la procedencia de datos de entrenamiento (Apache-2.0, CC0, CC-BY) debe verificarse para casos de uso sensibles.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio LokalBot: https://github.com/stevyhacker/LokalBot
- Web del autor: https://stevan.bogosavljevic.me/
- X del autor: https://x.com/stevyhacker
- LinkedIn del autor: https://www.linkedin.com/in/stevan-bogosavljevic/
