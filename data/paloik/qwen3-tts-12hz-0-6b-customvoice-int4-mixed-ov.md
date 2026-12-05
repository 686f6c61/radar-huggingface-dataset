# paloik/Qwen3-TTS-12Hz-0.6B-CustomVoice-int4-mixed-ov

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-int4-mixed-ov es una conversion a formato OpenVINO IR del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y adaptado por el usuario paloik. El modelo resuelve el problema de desplegar TTS de calidad en hardware Intel sin GPU dedicada, aplicando una cuantizacion mixta que preserva la fidelidad del vocoder mientras reduce el peso del backbone LLM.

La relevancia de esta version radica en su estrategia de cuantizacion selectiva: el backbone Talker se comprime a INT4 asimetrico (con respaldo INT8), el Code Predictor a INT8, y el vocoder, el encoder de hablante y los embeddings se mantienen en FP16 sin cuantizar. Esto evita los artefactos metalicos tipicos de la cuantizacion uniforme en TTS. El resultado ocupa aproximadamente 1,32 GB en total y esta pensado para CPUs Intel, GPUs Intel Arc (integradas y discretas) y procesadores Intel Core Ultra.

El modelo base tiene 0,6 mil millones de parametros, soporta 10 idiomas (incluido el espanol) y ofrece 9 perfiles de voz integrados, ademas de control de estilo y emocion mediante instrucciones en lenguaje natural. La licencia es Apache-2.0, lo que facilita su uso comercial con las debidas atribuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en LLM (Talker backbone + Code Predictor + vocoder codec) con tokenizer de audio Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4_ASYM (group_size=128, ratio=0.9) en Talker; INT8_ASYM per-channel en Code Predictor; FP16 sin cuantizar en vocoder, encoder y embeddings |
| Idiomas soportados | Ingles, chino, aleman, japones, coreano, frances, espanol, italiano, portugues, ruso (10) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de Qwen3-TTS: un backbone tipo LLM denominado Talker que genera tokens acusticos, un Code Predictor que refina la secuencia de codigos, y un vocoder (codec decoder) que reconstruye la onda de audio. El tokenizer de audio opera a 12 Hz, lo que reduce la longitud de secuencia y facilita la generacion eficiente. La conversion a OpenVINO IR separa el modelo en siete submodelos independientes, cada uno con su propia precision: embeddings y proyecciones en FP16, Code Predictor en INT8 asimetrico por canal, y Talker en INT4 asimetrico con grupo de 128 y respaldo INT8.

La innovacion principal de esta version es la cuantizacion hibrida sensible a la sensibilidad de cada componente. La cuantizacion uniforme INT4/INT8 en TTS suele introducir artefactos metalicos o roboticos porque el vocoder pierde detalle de alta frecuencia y fase. Al mantener el vocoder, el encoder de hablante y los embeddings en FP16, se preserva la calidez natural y la precision del clonado de voz. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original a partir de la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en 10 idiomas, incluido el espanol.
- 9 perfiles de voz integrados: Vivian, Serena, Uncle_Fu, Dylan, Eric, Ryan, Aiden, Ono_Anna y Sohee.
- Control de estilo y emocion mediante instrucciones en lenguaje natural (parametro `instruct`).
- Clonado de voz mediante el encoder de hablante incluido (FP16 sin cuantizar).
- Tokenizacion de audio integrada mediante Qwen3-TTS-Tokenizer-12Hz.
- Inferencia en CPU Intel, GPU Intel Arc (integradas y discretas) y Intel Core Ultra.
- Compatibilidad con OpenVINO GenAI y Optimum Intel.
- Soporte de cache de kernels (`CACHE_DIR`) para arranques casi instantaneos tras la primera ejecucion.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Locucion automatizada de articulos y boletines: el modelo puede generar audio en espanol con voces predefinidas para podcasts o resumenes de noticias, aprovechando su soporte de 10 idiomas y su bajo peso (1,32 GB) para ejecutarse en un portatil con CPU Intel.
- Asistentes de voz en dispositivos de borde: al ejecutarse en OpenVINO sobre CPUs Intel y Core Ultra, es adecuado para integrarse en aplicaciones de escritorio o sistemas embebidos que requieren sintesis local sin conexion a la nube.
- Audiolibros y contenido accesible: el control de estilo mediante `instruct` permite ajustar tono y emocion para narrativa, y los 9 perfiles de voz facilitan la asignacion de voces distintas a personajes.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS local para probar pipelines de dialogo pueden desplegarlo con OpenVINO GenAI en GPU Arc integrada sin depender de servicios externos.
- Clonado de voz para produccion de contenido: el encoder de hablante en FP16 permite replicar una voz concreta con precision, util para doblaje o personalizacion de asistentes, siempre con consentimiento explicito.
- Generacion de avisos y locuciones en sistemas de atencion al cliente: la baja latencia esperada en GPU Arc y el cache de kernels permiten respuestas de voz en tiempo casi real para menus telefonicos o confirmaciones.
- Investigacion en TTS multilingue: al ser Apache-2.0 y ejecutable en hardware consumer Intel, sirve como base para experimentos de cuantizacion y evaluacion de calidad de voz en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,5 GB, pero los submodelos suman aproximadamente 1,32 GB; en FP16 el vocoder y el encoder dominan el consumo, por lo que se estima un uso de memoria en torno a 1,5-2 GB durante la inferencia (estimacion, no confirmada por el autor).
- GPU recomendadas: Intel Arc integradas y discretas (por ejemplo, Arc A770, Arc B580), Intel Core Ultra con GPU integrada; tambien funciona en CPU Intel.
- Cabe en GPU consumer: si, en GPUs Intel Arc de gama media y en iGPU Arc; no esta orientado a GPUs NVIDIA o AMD en esta conversion.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.Text2SpeechPipeline`), Optimum Intel (`OVModelForTextToSpeechSeq2Seq`), dispositivo `GPU`, `CPU` o `AUTO`.
- Latencia y throughput: no disponibles; el autor recomienda usar `CACHE_DIR` para cachear kernels compilados y lograr arranques casi instantaneos tras la primera ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-int4-mixed-ov (este) | 0,6B | No disponible | 10 | Apache-2.0 | OpenVINO IR |
| Qwen3-TTS-12Hz-0.6B-CustomVoice (original) | 0,6B | No disponible | 10 | Apache-2.0 | Safetensors (presumible) |
| Alternativas TTS open source de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion INT4 en el backbone puede degradar ligeramente la naturalidad frente al modelo original en FP16, aunque el diseno mixto mitiga los artefactos del vocoder.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir pronunciaciones erroneas o artefactos en textos fuera de dominio.
- El clonado de voz exige consentimiento explicito de la persona cuya voz se replica; el uso indebido puede infringir leyes sobre medios sinteticos.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de copyright y atribucion del modelo original de Qwen.
- Esta conversion esta optimizada para hardware Intel (OpenVINO); no es directamente ejecutable en CUDA, ROCm ni en llama.cpp/Ollama.
- No se dispone de informacion sobre el comportamiento en textos muy largos ni sobre limites de contexto.
- El soporte de espanol esta declarado, pero no se han publicado evaluaciones de calidad por idioma en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paloik/Qwen3-TTS-12Hz-0.6B-CustomVoice-int4-mixed-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio oficial de Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
