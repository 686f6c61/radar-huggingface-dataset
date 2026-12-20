# sivasub987/paradee-voice

## Resumen

Paradee Voice es un paquete ONNX de síntesis de voz (text-to-speech) con clonación de voz zero-shot y orientado a ejecución en dispositivo, publicado por el usuario sivasub987 y derivado del modelo base kyutai/pocket-tts. Se distribuye bajo licencia CC-BY-4.0 y está etiquetado como research preview en desarrollo (WIP). El repositorio ocupa 0,2 GB y la librería asociada es pocket-tts.

El propio autor advierte de que el paquete ONNX de 8M no es un clonador de voz real zero-shot funcional. La ruta que sí funciona se encontró en los modelos pequeños externos de Kyutai Pocket TTS, sobre los que se entrenó un checkpoint propio fine-tuned de 7m-LCV con 628 voces de entrenamiento de LCV. Ese checkpoint clona hablantes reales y la voz privada de test, con menor WER y UTMOS que el modelo base, aunque con un margen de identidad menor que un clonador ideal.

La relevancia actual del proyecto radica en su enfoque de inferencia local sin red (HF_HUB_OFFLINE=1), con estados de voz de 1,0–1,6 MB y métricas de calidad medidas (UTMOS, ECAPA, WavLM) frente a alternativas de mayor tamaño como Pocket TTS 100M o Supertonic 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (backbone causal + cabeza flow + códec Mimi); sin cuello de botella de speaker-encoder |
| Parametros totales | 16,6M en el checkpoint 7m-LCV (incluye Mimi 12,37M); 8M en el paquete ONNX; 6,9M en flow-LM + decoder |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio recomendada de 10–20 s; ventana automática de 15,0 s para grabaciones largas) |
| Tipos de cuantizacion | ONNX int8 (2m int8 ~12 MB, en desarrollo); fp32 (64 MB en checkpoint 7m) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX; checkpoint fp32; latentes a 12,5 Hz |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai: la referencia de audio se convierte en latentes a 12,5 Hz que alimentan un estado KV, que pasa por un backbone causal y una cabeza flow hasta el códec Mimi (12,37M parámetros, CC-BY). No existe un cuello de botella de speaker-encoder, lo que explica que la clonación se realice en contexto (in-context) en lugar de mediante un vector de estilo. El checkpoint 7m-LCV se entrenó con 628 voces de entrenamiento de LCV (fases 6–7) y, en adaptación posterior, con 657 filas (628 LCV + 29 de Breeze target/direction) durante 1000 pasos, con mejor paso de validación en 250 (1,1175). Se está ejecutando un entrenamiento adicional con LCV + LibriTTS-R (7,1 h, 2000 pasos).

Las innovaciones destacables incluyen la puerta de eco (gate) para prevención de eco en referencias de 8–30 s (recomendado 10–20 s) con criterios de habla ≥0,40, clipping ≤0,5%, flatness ≤0,30 y eco ≤0,85, sin DSP; la ventana automática para grabaciones largas (una referencia de 65 s se reduce a 15,0 s); y la separación entre referencia de voz neutra y referencia de estilo o controlador. El autor documenta resultados negativos: el paquete ONNX de 8M falló en clonación continua (LCV norm 0,015; real 0,002) por el límite arquitectónico de vectores de estilo de 32+16 dimensiones, y fastdec-7m (decoder de 2,05M) es compatible pero degrada identidad y UTMOS.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con pipeline text-to-speech.
- Clonación de voz zero-shot en contexto mediante referencia de audio (checkpoint 7m-LCV).
- Codificación de voz en dispositivo: herramienta `scripts/ondevice_voice.py` con subcomandos gate, encode, speak, list y remove; modo offline con HF_HUB_OFFLINE=1, sin red ni subida.
- Prevención de eco mediante puerta de calidad de referencia (gate) con umbrales medibles.
- Transferencia parcial de estilo (serious, excited, whisper, sad, playful, fast) mediante clips de referencia estilizados, con caída de identidad bajo estilo intenso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés.
- Capacidad especial: adaptación por voz (per-voice fine-tuning/LoRA) con 5–30 min de habla limpia en GPU de escritorio como ruta de coincidencia exacta.

## Casos de uso

- Clonación de voz local en dispositivo: la herramienta `ondevice_voice.py` codifica una referencia de 15,15 s en 5,7 s y sintetiza 4,24 s de audio en 0,50 s (RTF 0,12 en CPU), con estados de voz de 1,0–1,6 MB, adecuada para aplicaciones de privacidad que no pueden subir audio a la nube.
- Asistentes de voz embebidos: el paquete ONNX de 8M y el checkpoint de 64 MB permiten integrar TTS en dispositivos con recursos limitados, con inferencia offline verificada (HF_HUB_OFFLINE=1).
- Generación de audiolibros y narración: la voz de noticias limpia de 9,84 s produce salida con UTMOS 4,40/3,64, ECAPA 0,567 y WavLM 0,985, con ASR limpio y sin eco; adecuada para narración de contenido en inglés.
- Adaptación a una voz de marca concreta: con 5–30 min de habla limpia de la voz objetivo y fine-tuning completo o LoRA en GPU de escritorio se obtiene la ruta de coincidencia exacta, frente a la clonación zero-shot que no iguala al hablante.
- Control de estilo en locución: usando una referencia neutra de la voz más un clip de estilo (serious, excited, whisper, sad, playful, fast) se controla la entrega manteniendo parcialmente la identidad; útil para doblaje y publicidad.
- Validación de calidad de referencias en pipelines de datos: la puerta de eco rechaza referencias cortas o con dirección (Breeze short/direction, referencia de usuario de 7,45 s) y acepta referencias limpias largas, lo que sirve para filtrar corpus de audio antes de entrenar o clonar.
- Evaluación comparativa de modelos TTS: el arnés de benchmark del proyecto compara Pocket TTS 100M, Supertonic 2 y el checkpoint 7m-LCV con métricas ECAPA y UTMOS, útil para seleccionar modelo en un proyecto de voz.

## Benchmarks y rendimiento

| Metrica | 7m-LCV (propio) | Pocket TTS 100M (base) | Supertonic 2 (115M) |
|---|---|---|---|
| ECAPA LCV | 0,457 | 0,552 | no disponible |
| ECAPA real | 0,547 | 0,660 | 0,288 |
| UTMOS22 real | 4,30 | 4,37 | 4,47 / 3,55 |

| Metrica de clonación (objetivos Breeze) | 7m-LCV (ECAPA/WavLM) | Baseline Pocket mayor |
|---|---|---|
| Old storyteller | 0,51 / 0,97 | 0,62 / 0,48 |
| Newsreader | 0,46 / 0,94 | 0,25 / 0,26 |
| Warm | 0,23 / 0,84 | 0,25 / 0,13 |
| Haughty | 0,19 / 0,97 | no disponible |
| SG | 0,16 / 0,85 | no disponible |

| Metrica de inferencia en dispositivo | Valor |
|---|---|
| Encode de referencia de 15,15 s | 5,7 s |
| Encode de noticias limpias de 9,84 s | 1,8 s |
| Speak de 4,24 s de audio | 0,50 s (RTF 0,12, CPU) |
| UTMOS salida noticias limpias | 4,40 / 3,64 |
| ECAPA / WavLM noticias limpias | 0,567 / 0,985 |
| UTMOS salida usuario privado 15 s | 3,99 / 3,42 |
| ECAPA / WavLM usuario privado | 0,336 / 0,956 |

## Requisitos de hardware

- VRAM estimada: el paquete ONNX de 8M y el checkpoint 7m-LCV (64 MB fp32) caben en memoria de cualquier equipo; la variante int8 de 2m ocupa ~12 MB.
- GPU recomendadas: no se especifican GPU concretas; la inferencia medida se realizó en CPU (RTF 0,12). El fine-tuning por voz requiere GPU de escritorio.
- Cabe en GPU consumer: sí, por tamaño (64 MB fp32); no se detallan modelos concretos de RTX.
- Opciones de despliegue: librería pocket-tts, paquete ONNX, herramienta `scripts/ondevice_voice.py` con modo offline (HF_HUB_OFFLINE=1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: encode de 15,15 s en 5,7 s; speak de 4,24 s en 0,50 s (RTF 0,12 en CPU); encode de 9,84 s en 1,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / referencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paradee Voice 7m-LCV | 16,6M total (6,9M flow-LM+decoder) | Referencia 10–20 s, ventana 15,0 s | ECAPA real 0,547; UTMOS22 real 4,30 | CC-BY-4.0 | Público en Hugging Face |
| Pocket TTS 100M (base) | 100M | no disponible | ECAPA real 0,660; UTMOS22 real 4,37 | no disponible | Externo (Kyutai) |
| Supertonic 2 | 115M | no disponible | ECAPA real 0,288; UTMOS 4,47/3,55 | OpenRAIL | Externo |
| fastdec-7m | 2,05M decoder | no disponible | Degrada identidad y UTMOS (no por defecto) | no disponible | Derivado del proyecto |

Códecs evaluados en el proyecto: Mimi (12,37M, CC-BY), MOSS Nano (22M, Apache), WideCodec (3,7 GB, Apache), BiCodec (NC-SA, 0,5B) y Supertonic (115M, OpenRAIL).

## Limitaciones y advertencias

- El paquete ONNX de 8M no es un clonador de voz real zero-shot funcional; la clonación real requiere el checkpoint 7m-LCV.
- Estado WIP / research preview: los pesos externos o derivados no se redistribuyen y la grabación privada completa no se publica.
- La clonación zero-shot no iguala al hablante; la ruta de coincidencia exacta exige 5–30 min de habla limpia por voz y fine-tuning completo o LoRA en GPU de escritorio.
- Los números de adaptación a objetivo están contaminados y serán reemplazados por resultados de un run limpio (LCV 628 + 5 referencias largas filtradas por calidad).
- La identidad cae bajo estilo intenso; las referencias de dirección de Breeze ya presentan deriva de 0,28–0,72.
- La deriva de identidad con referencias largas empeora en algunos objetivos (haughty 0,19→0,14 con deriva de 0,49).
- 29 clips cortos resultan insuficientes para adaptación; se necesitan corpus de 200 h+ y una recompensa de identidad.
- Solo inglés; no hay soporte multilingüe documentado.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el estado de research preview y la no redistribución de pesos derivados deben verificarse antes de producción.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- El modelo base es kyutai/pocket-tts; la calidad depende críticamente de la calidad y duración de la referencia de audio (la puerta de eco rechaza referencias cortas o con dirección).

## Enlaces

- Hugging Face: https://huggingface.co/sivasub987/paradee-voice
- Checkpoint 7m-LCV: https://huggingface.co/sivasub987/paradee-voice-pocket-7m
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Benchmark 100M: docs/BENCHMARK_100M.md
- Opciones de códec: docs/CODEC_OPTIONS.md
- Voz en dispositivo: docs/ONDEVICE_VOICE.md
- Regresión de eco y calidad de referencia: docs/ECHO_REGRESSION_AND_REFERENCE_QUALITY.md
- Muestras de voz en dispositivo: samples/ondevice_voice/
- Muestras de clonación compacta: samples/compact_clone/
- Muestras de clonación compacta limpia: samples/compact_clone_clean/
- Muestras de voz de usuario: samples/user_voice/
