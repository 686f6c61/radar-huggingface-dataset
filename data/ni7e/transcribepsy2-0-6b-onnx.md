# NI7E/transcribepsy2-0.6b-onnx

## Resumen

TranscribePsy2-0.6B ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) TranscribePsy2-0.6B, desarrollado por Tether bajo licencia Apache-2.0, y publicada por el usuario NI7E. El modelo original es un fine-tune de NVIDIA NeMo Parakeet-TDT 0.6B v3 (licencia CC-BY-4.0) y está diseñado para transcripción de voz en dispositivo (on-device) en Android mediante `onnxruntime-android`.

La exportación se centra en un caso de uso muy concreto: el motor de dictado local de la aplicación Android NotifyMe (Intend). El encoder se ha cuantizado a int8 per-channel para reducir el peso total a aproximadamente 740 MB repartidos en siete ficheros, lo que permite ejecutar ASR sin conexión en teléfonos. Soporta 25 idiomas europeos y emplea una arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer).

Su relevancia radica en que demuestra un flujo reproducible de exportación de un modelo NeMo a ONNX para despliegue móvil, con verificación de integridad mediante `SHA256SUMS`, lo que resulta útil para desarrolladores que quieran integrar ASR local en aplicaciones Android sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 per-channel en el encoder |
| Idiomas soportados | 25 idiomas europeos (etiqueta `multilingual`) |
| Licencia | Apache-2.0 (modelo base Parakeet-TDT 0.6B v3 bajo CC-BY-4.0) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joint.onnx`, `frontend.onnx`) + `mel_filters.npy`, `tokenizer.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer con cabecera TDT (Token-and-Duration Transducer), la misma familia que NVIDIA NeMo Parakeet-TDT 0.6B v3. En esta arquitectura, el encoder FastConformer procesa características log-mel mediante un frontend convolucional con subsampling por chunks (`frontend.onnx`), y las cabezas `decoder.onnx` y `joint.onnx` predicen de forma conjunta el token y su duración, lo que permite emitir varios tokens por paso y reducir la latencia de decodificación en comparación con CTC o transducers clásicos.

La exportación se realizó con NeMo 2.7.2 y torch 2.8.0 mediante un script reproducible incluido en el repositorio de la aplicación (`packages/android-app/scripts/export_transcribepsy2_onnx.py`). El encoder se cuantizó a int8 per-channel; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste supervisado o preferencias. El modelo base es un fine-tune de Parakeet-TDT 0.6B v3, por lo que hereda su pipeline de entrenamiento ASR.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 25 idiomas europeos.
- Decodificación TDT con predicción conjunta de token y duración, adecuada para streaming y dictado en tiempo real.
- Ejecución on-device en Android mediante `onnxruntime-android`, sin necesidad de conexión a red.
- Frontend convolucional con subsampling por chunks, pensado para procesar audio en fragmentos.
- Cuantización int8 del encoder para reducir huella de memoria y tamaño en disco (~740 MB totales).
- Verificación de integridad de los ficheros mediante `SHA256SUMS`.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación o timestamps a nivel de palabra en la información disponible.

## Casos de uso

- Dictado local en Android: la aplicación NotifyMe (Intend) utiliza este modelo como motor de dictado on-device; el tamaño de ~740 MB y la cuantización int8 permiten ejecutarlo en teléfonos sin enviar audio a la nube.
- Transcripción de notas de voz sin conexión: integrable en apps de notas o mensajería que necesiten convertir grabaciones a texto en dispositivos sin conectividad.
- Subtitulado offline de grabaciones cortas: el decoder TDT con predicción de duración facilita la generación de transcripciones alineadas temporalmente en audio de duración moderada.
- Procesamiento de audio en el borde (edge computing): útil en escenarios de privacidad donde el audio no puede salir del dispositivo, como entornos sanitarios o corporativos.
- Integración en pipelines ONNX multiplataforma: al estar exportado a ONNX, puede ejecutarse con onnxruntime en otros entornos además de Android (servidores ligeros, escritorio) para tareas de ASR por lotes.
- Evaluación y fine-tuning posterior: el `tokenizer.json`, `config.json` y los pesos ONNX permiten inspeccionar el modelo o reutilizar componentes en experimentos de ASR multilingüe europeo.
- Prototipado de asistentes de voz locales: combinado con un modelo de lenguaje pequeño, puede formar la capa de entrada de un asistente por voz totalmente offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa ~0,7 GB; con el encoder en int8, la huella en memoria debería situarse en torno a 0,7-1 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; el caso de uso principal es CPU en Android mediante `onnxruntime-android`.
- Compatibilidad con GPU de consumo: no disponible; el diseño está orientado a ejecución en CPU móvil.
- Opciones de despliegue: `onnxruntime-android` (principal), `onnxruntime` en otras plataformas; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TranscribePsy2-0.6B ONNX (este) | 0,6B | no disponible | 25 europeos | Apache-2.0 (base CC-BY-4.0) | ONNX int8 |
| NVIDIA Parakeet-TDT 0.6B v3 | 0,6B | no disponible | multilingue europeo | CC-BY-4.0 | NeMo / .nemo |
| Whisper large-v3 | ~1,55B | 30 s de audio | ~99 idiomas | MIT | safetensors / GGUF / ONNX (comunidad) |
| Whisper small | ~244M | 30 s de audio | ~99 idiomas | MIT | safetensors / GGUF / ONNX |

La comparativa se basa en datos públicos generales de cada modelo; no se dispone de benchmarks comparativos específicos para TranscribePsy2-0.6B ONNX en la información proporcionada.

## Limitaciones y advertencias

- Es un fine-tune de Parakeet-TDT 0.6B v3 (CC-BY-4.0): aunque la exportación se publica como Apache-2.0, la atribución al modelo base es obligatoria y debe revisarse `ATTRIBUTIONS.md` antes de uso comercial.
- El modelo está orientado a 25 idiomas europeos; no cubre otros idiomas y puede degradarse fuera de ese conjunto.
- No se han publicado métricas de WER, latencia ni throughput, por lo que el rendimiento real en producción no está verificado.
- El pipeline de Hugging Face no está definido (`pipeline: no disponible`), lo que puede complicar el uso directo con `transformers`.
- La cuantización int8 del encoder puede introducir una pérdida de precisión frente al modelo original en float; no se documenta el impacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.
- No se documentan mecanismos de puntuación, diarización ni marcas de tiempo a nivel de palabra, lo que limita su uso en aplicaciones que requieran transcripciones enriquecidas.
- Al ser un modelo ASR, no genera texto libre ni razonamiento; no debe compararse con modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/NI7E/transcribepsy2-0.6b-onnx
- Modelo base: https://huggingface.co/qvac/TranscribePsy2-0.6B
- onnxruntime-android: https://github.com/microsoft/onnxruntime
- NVIDIA NeMo Parakeet-TDT 0.6B v3: no disponible en la información proporcionada (referenciado en la model card como base del fine-tune)
