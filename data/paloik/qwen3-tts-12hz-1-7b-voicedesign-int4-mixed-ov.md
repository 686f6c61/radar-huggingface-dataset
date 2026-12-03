# paloik/Qwen3-TTS-12Hz-1.7B-VoiceDesign-int4-mixed-ov

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-int4-mixed-ov es una conversion a OpenVINO Intermediate Representation (IR) del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La conversion la firma el usuario paloik y aplica una compresion de pesos en precision mixta mediante NNCF, combinando INT4 asimetrico, INT8 asimetrico y FP16 segun la sensibilidad de cada submodelo. El objetivo es ejecutar TTS de calidad en hardware Intel (CPU, GPU Arc integrada y discreta, y procesadores Core Ultra) sin sacrificar la fidelidad acustica.

El modelo base pertenece a la familia Qwen3-TTS y su variante VoiceDesign genera voces y estilos de habla personalizados a partir de descripciones en lenguaje natural (edad, tono, velocidad, emocion). El tokenizador acustico integrado es Qwen3-TTS-Tokenizer-12Hz, que opera a 12 Hz. El repositorio ocupa unos 3,0 GB y los submodelos OpenVINO suman aproximadamente 2,76 GB.

La relevancia de esta ficha esta en que demuestra una estrategia de cuantizacion selectiva para TTS: en lugar de aplicar INT4 uniforme (que introduce artefactos metalicos por perdida de fase y altas frecuencias en el vocoder), mantiene el vocoder, el encoder de hablante y las embeddings en FP16, cuantiza el backbone Talker a INT4 y el predictor de codigos acusticos a INT8. El resultado es un modelo desplegable en hardware de consumo Intel con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en LLM (Talker backbone + Code Predictor + codec encoder/decoder); tokenizador acustico Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 1,7B (modelo base); no se detalla el desglose por submodelo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (group_size=128, ratio=0.9, backup INT8), INT8_ASYM per-channel, FP16 sin cuantizar |
| Idiomas soportados | en, zh, de, ja, ko, fr, es, it, pt, ru (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin); libreria openvino / openvino-genai |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign es un sistema de sintesis de voz que combina un backbone tipo LLM (Talker) con un predictor de codigos acusticos y un codec neural (encoder y decoder/vocoder). El tokenizador acustico opera a 12 Hz, lo que reduce la secuencia de tokens de audio frente a codecs de mayor frecuencia. La variante VoiceDesign recibe una instruccion en texto libre (`instruct`) que describe caracteristicas de la voz (edad, tono, velocidad, emocion) para generar una voz sintetica acorde.

Esta version OpenVINO no reentrena el modelo: solo exporta y comprime los pesos. La innovacion tecnica reside en la cuantizacion mixta sensible a la precision. El backbone Talker se cuantiza a INT4 asimetrico con group_size=128 y ratio=0.9, usando el criterio WEIGHT_QUANTIZATION_ERROR y un respaldo INT8 para capas sensibles. El Code Predictor se mantiene en INT8 asimetrico por canal para evitar tartamudeo y sibilancia. El vocoder (`codec_decoder`), el encoder de hablante y todas las embeddings se conservan en FP16 sin cuantizar para preservar el timbre y la precision del clonado de voz. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en 10 idiomas: ingles, chino, aleman, japones, coreano, frances, espanol, italiano, portugues y ruso.
- Diseno de voz mediante descripcion en lenguaje natural (`instruct`): control de edad, tono, velocidad de habla y emocion.
- Clonado de voz, segun se deduce de la presencia del speaker encoder y de las advertencias de uso responsable de la model card.
- Generacion de audio con tokenizador acustico a 12 Hz integrado.
- Inferencia en CPU Intel, GPU Arc (integrada y discreta) y procesadores Intel Core Ultra mediante OpenVINO y OpenVINO GenAI.
- Compatibilidad con `ov_genai.Text2SpeechPipeline` y con `OVModelForTextToSpeechSeq2Seq` de Optimum Intel.
- Soporte de cache de kernels (`CACHE_DIR`) para arranques casi instantaneos tras la primera ejecucion.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Locucion y doblaje automatizado: el modelo genera voces con estilo controlable via `instruct` (edad, tono, emocion), util para producir narraciones en varios idiomas desde un mismo pipeline.
- Audiolibros y contenido accesible: sintesis de texto largo a voz con voces personalizadas, desplegable en servidores Intel CPU sin GPU dedicada.
- Asistentes de voz en local: integracion en aplicaciones de escritorio o embebidas sobre procesadores Core Ultra, aprovechando la inferencia en iGPU y el cache de kernels para baja latencia de arranque.
- Prototipado de voces para videojuegos: generacion rapida de variantes de voz descritas en texto para personajes, sin necesidad de grabaciones.
- Preproduccion de doblaje multilingue: el soporte de 10 idiomas permite generar borradores de locucion en espanol, aleman, frances, etc., antes de la grabacion final con actores.
- Despliegue en estaciones de trabajo sin GPU NVIDIA: al ser OpenVINO IR, encaja en flotas con hardware Intel Arc o CPU, evitando dependencias de CUDA.
- Investigacion en cuantizacion de TTS: sirve como referencia reproducible de cuantizacion mixta (INT4/INT8/FP16) para estudiar el impacto en calidad acustica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los submodelos suman aproximadamente 2,76 GB en disco (repo de 3,0 GB); el backbone Talker INT4 ocupa 1352,1 MB, el vocoder FP16 435,0 MB y las embeddings de texto FP16 593,5 MB.
- GPU recomendadas: Intel Arc integrada y discreta, Intel Core Ultra (iGPU); el dispositivo se selecciona con `GPU`, `CPU` o `AUTO`.
- Cabe en hardware de consumo Intel: si, en equipos con GPU Arc integrada o CPU Intel modernas, dado el tamano reducido y la cuantizacion INT4/INT8.
- Opciones de despliegue: OpenVINO GenAI (`Text2SpeechPipeline`) y Optimum Intel (`OVModelForTextToSpeechSeq2Seq`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; se recomienda usar `CACHE_DIR` para cachear kernels compilados y reducir el tiempo de arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign-int4-mixed-ov (este) | 1,7B | 10 | OpenVINO IR (INT4/INT8/FP16) | Apache-2.0 | Optimizado para hardware Intel |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1,7B | 10 | safetensors (presumible) | Apache-2.0 | Pesos originales sin cuantizar |
| Otras variantes Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre benchmarks comparativos con alternativas como XTTS, Bark o Kokoro en la documentacion facilitada.

## Limitaciones y advertencias

- La cuantizacion, aunque selectiva, puede degradar sutilmente la calidad acustica frente al modelo base FP16; el autor la disena para evitar artefactos metalicos, pero no se aportan metricas objetivas (MOS, etc.).
- Riesgo de alucinacion o artefactos en la sintesis ante entradas `instruct` ambiguas o fuera de distribucion.
- El clonado de voz exige consentimiento explicito de la persona cuya voz se replica; la model card advierte del cumplimiento de la legislacion sobre medios sinteticos.
- Solo se garantizan 10 idiomas; el rendimiento en espanol u otros idiomas no esta cuantificado en la informacion disponible.
- Dependencia del ecosistema OpenVINO: no es directamente usable en CUDA, ROCm ni con frameworks estandar sin conversion.
- No se documentan limites de longitud de contexto ni de texto de entrada.
- Licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de copyright y atribucion del modelo original de Qwen Team (Alibaba Cloud).
- Repositorio con muy poca traccion (63 descargas, 1 like) en el momento de la consulta: menor validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paloik/Qwen3-TTS-12Hz-1.7B-VoiceDesign-int4-mixed-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
