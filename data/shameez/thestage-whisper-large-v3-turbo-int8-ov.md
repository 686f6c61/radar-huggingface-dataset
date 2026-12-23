# shameez/thestage-whisper-large-v3-turbo-int8-ov

## Resumen

TheStage Whisper large-v3-turbo int8 OpenVINO IR es una conversión no oficial del modelo de reconocimiento automático del habla TheStageAI/thewhisper-large-v3-turbo (fine-tune de Whisper large-v3-turbo de OpenAI) a formato OpenVINO Intermediate Representation con precisión mixta: pesos del encoder en INT8 y decoder en FP16. Lo publica el usuario shameez, no está afiliado ni respaldado por TheStage AI ni por OpenAI, y se distribuye bajo licencia CC-BY-4.0.

El modelo resuelve transcripción de audio multilingüe (38 idiomas, incluido español) con un peso de descarga de 0,99 GB frente a los 1,63 GB de la versión FP16, lo que facilita su despliegue en CPU y GPU Intel mediante OpenVINO y OpenVINO GenAI. Es relevante ahora porque permite ejecutar un Whisper large-v3-turbo con calidad cercana al original en hardware de consumo Intel sin necesidad de GPU dedicada, usando cuantización de pesos sin calibración (data-free).

La arquitectura subyacente es el transformer encoder-decoder de Whisper large-v3-turbo, con 32 bloques en el encoder y un decoder autorregresivo con caché KV. El contexto de audio de Whisper es de 30 segundos por ventana, con detección automática de idioma y soporte de timestamps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), encoder con 32 bloques y 194 tensores de peso cuantizados a INT8 |
| Parametros totales | no disponible (no se indica el recuento exacto; el repo pesa 1,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (estándar de Whisper); no disponible el límite exacto en tokens |
| Tipos de cuantizacion | Pesos del encoder en INT8 simétrico por canal de salida (weight-only, sin calibración); decoder en FP16; activaciones en coma flotante |
| Idiomas soportados | 38 idiomas: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | CC-BY-4.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin): openvino_encoder_model, openvino_decoder_model stateful, openvino_tokenizer, openvino_detokenizer |

## Arquitectura y entrenamiento

El modelo es una conversión a OpenVINO IR del fine-tune TheStageAI/thewhisper-large-v3-turbo, que a su vez parte de Whisper large-v3-turbo de OpenAI. La arquitectura es el transformer encoder-decoder estándar de Whisper: un encoder que procesa espectrogramas de audio en ventanas de 30 segundos y un decoder autorregresivo con caché KV que genera tokens de texto, timestamps y etiquetas de idioma/tarea.

La cuantización se realizó con `nncf.compress_weights` en modo `INT8_SYM`, sin datos de calibración (data-free), simétrica y con una escala FP16 por canal de salida. Se cuantizaron 194 tensores de peso: las 192 capas lineales de los 32 bloques del transformer (q_proj, k_proj, v_proj, out_proj, fc1, fc2) y las 2 capas convolucionales del stem de entrada. Sesgos, layer norms y el embedding posicional permanecen en FP16. Las activaciones no se cuantizaron ni calibraron: los pesos INT8 se convierten a coma flotante dentro del grafo en tiempo de ejecución. El decoder es byte-idéntico al de la versión FP16 del mismo autor. Se usaron NNCF 3.5.0 y OpenVINO 2026.4.1. No se dispone de información sobre el dataset de entrenamiento del fine-tune original ni sobre si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 38 idiomas, incluido español.
- Detección automática de idioma (si no se especifica `language`).
- Transcripción con timestamps por fragmento (`return_timestamps=True`).
- Modo traducción (`task="transcribe"` o `task="translate"` según la API de WhisperPipeline).
- Procesamiento de audio mono a 16 kHz en rango [-1, 1].
- Ejecución en CPU y GPU Intel mediante OpenVINO y OpenVINO GenAI (`WhisperPipeline`).
- Soporte de cuantización dinámica configurable en tiempo de ejecución (`DYNAMIC_QUANTIZATION_GROUP_SIZE`).
- No soporta tool calling, agentes, visión ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo procesa audio en ventanas de 30 segundos con timestamps, adecuado para generar actas con marcas temporales en entornos corporativos con hardware Intel.
- Subtitulado automático multilingüe: con 38 idiomas y detección automática, puede generar subtítulos SRT/VTT para vídeo en español, inglés, francés, alemán, etc., ejecutándose en CPU sin GPU dedicada.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones telefónicas para extraer texto indexable y alimentar sistemas de búsqueda o análisis de calidad.
- Accesibilidad y dictado en aplicaciones de escritorio: al caber en 0,99 GB y ejecutarse en CPU Intel, es viable integrarlo en aplicaciones locales de dictado o lectura de notas de voz.
- Pipeline de transcripción en servidores sin GPU: el formato OpenVINO IR con encoder INT8 reduce el peso a la mitad, permitiendo desplegar en servidores Intel Xeon con menor huella de memoria.
- Investigación en ASR multilingüe: base cuantizada para experimentar con fine-tuning ligero o comparar impacto de la cuantización INT8 en el encoder frente al modelo FP16.
- Procesamiento por lotes de archivos de audio: integrable en scripts con `openvino_genai.WhisperPipeline` para transcribir carpetas completas de audio en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,0 GB en disco (0,64 GB encoder INT8 + 0,34 GB decoder FP16 + 8,4 MB tokenizers y configs). En ejecución, el consumo de memoria es del orden de 1-2 GB, aunque no se publican cifras exactas.
- GPU recomendadas: GPU Intel integradas o dedicadas (Arc) mediante OpenVINO; también CPU Intel. No se mencionan GPU NVIDIA en la documentación.
- Cabe en hardware de consumo: sí, en CPU Intel y GPU Intel Arc; no requiere GPU dedicada de gama alta.
- Opciones de despliegue: OpenVINO y OpenVINO GenAI (`WhisperPipeline`), verificado con OpenVINO GenAI 2026.5.1 en GPU y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son para LLM, no aplican a Whisper).
- Latencia y throughput: no disponibles; no se publican mediciones.
- Ajuste importante: para reproducir el comportamiento medido por el autor, hay que compilar con `DYNAMIC_QUANTIZATION_GROUP_SIZE="0"` para desactivar la cuantización dinámica de activaciones. Los resultados con cuantización dinámica activada no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| shameez/thestage-whisper-large-v3-turbo-int8-ov | no disponible (repo 1,0 GB) | 30 s | 38 | CC-BY-4.0 | OpenVINO IR (INT8 encoder + FP16 decoder) |
| shameez/thestage-whisper-large-v3-turbo-ov | no disponible (repo 1,63 GB) | 30 s | 38 | CC-BY-4.0 | OpenVINO IR (FP16) |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | 30 s | 38 | no disponible en la información | safetensors (modelo base) |
| openai/whisper-large-v3-turbo | 809 M (dato público de OpenAI, no en la información) | 30 s | ~99 | MIT (dato público, no en la información) | safetensors |

La ventaja principal frente a la versión FP16 del mismo autor es el tamaño (0,99 GB frente a 1,63 GB) manteniendo el decoder idéntico. Frente al modelo base de TheStage AI, esta versión está lista para inferencia en OpenVINO sin conversión adicional. No hay datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por TheStage AI ni por OpenAI.
- Precisión mixta, no completamente 8-bit: solo el encoder está en INT8; el decoder sigue en FP16. El nombre "int8" puede inducir a error.
- Cuantización data-free sin calibración: no se ha verificado el impacto exacto en la precisión de transcripción frente al modelo FP16.
- La cuantización dinámica de activaciones está activada por defecto en OpenVINO en CPU y GPU Intel; si no se desactiva con `DYNAMIC_QUANTIZATION_GROUP_SIZE="0"`, el comportamiento difiere del medido y no está documentado.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o idiomas poco representados.
- Ventana de audio limitada a 30 segundos por fragmento; audios más largos requieren segmentación.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución.
- Solo ASR: no genera texto libre, no soporta tool calling ni razonamiento.
- Soporte de hardware limitado a OpenVINO (Intel CPU/GPU); no hay pesos GGUF ni safetensors en este repositorio.
- El autor no publica mediciones de latencia, throughput ni benchmarks de precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shameez/thestage-whisper-large-v3-turbo-int8-ov
- Versión FP16 del mismo autor: https://huggingface.co/shameez/thestage-whisper-large-v3-turbo-ov
- Modelo base (TheStage AI): https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- OpenVINO GenAI (documentación de la librería usada): no disponible en la información proporcionada
- Paper de Whisper (OpenAI): no disponible en la información proporcionada
