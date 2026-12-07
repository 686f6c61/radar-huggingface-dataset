# OpenVINO/LFM3-Omni-2B-fp16-ov

## Resumen

LFM3-Omni-2B-fp16-ov es la conversion al formato OpenVINO IR (Intermediate Representation) con pesos FP16 del modelo LiquidAI/LFM3-Omni-2B, desarrollado originalmente por LiquidAI. Se trata de un modelo "any-to-any" que acepta texto, imagenes, video y audio como entrada, y produce texto, habla o texto y habla intercalados. Esta version la publica el equipo de OpenVINO para facilitar su despliegue en hardware Intel mediante la libreria OpenVINO GenAI, sin compresion de pesos a enteros.

El modelo subyacente es un transformer multimodal de 2.000 millones de parametros aproximadamente (dato inferido del nombre; el desglose exacto no esta disponible en la informacion proporcionada) que no emplea razonamiento explicito (non-reasoning). Su interes radica en cubrir en un solo modelo tareas de vision, video, reconocimiento automatico del habla (ASR) y sintesis de voz (TTS), lo que lo hace relevante para pipelines on-device o en CPU que necesitan interaccion multimodal sin depender de varios modelos especializados.

La ficha describe la version OpenVINO, que mantiene los assets del tokenizador de audio del modelo original para compatibilidad con el processor de Hugging Face, aunque la inferencia con GenAI utiliza los componentes en formato IR. La licencia es lfm1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (texto, imagen, video, audio); detalles internos no disponibles |
| Parametros totales | 2B (segun nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (sin compresion entera en esta version) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0) |
| Formato de pesos | OpenVINO IR (safetensors en el repo; inferencia via OpenVINO GenAI) |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna del modelo original. Se sabe que LFM3-Omni es un modelo multimodal "any-to-any" que procesa texto, imagenes, video y audio, y que genera texto, habla o ambos de forma intercalada. La model card indica explicitamente que es un modelo "non-reasoning", es decir, no incorpora un modo de razonamiento extendido. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto a la conversion, se realizo con Optimum Intel (revision 7995031), NNCF (revision 0d605e5) y Transformers 5.20.0, a partir de la revision fijada `21d75123f86c1f7ffb4bef1ea202710c4e7ebe67` del modelo original. Se preserva la decodificacion greedy de texto y la configuracion de audio original; se eliminaron valores de sampling inactivos (temperature=0, top_k=1) para que Transformers pudiera guardar una configuracion valida. La generacion de habla requiere el backend de atencion SDPA en esta build de GenAI; la atencion paginada (paged attention) no esta soportada para los ejemplos de habla de LFM3.

## Capacidades

- Generacion de texto a partir de prompts de texto.
- Comprension de imagenes (entrada RGB uint8 con forma [1, height, width, 3], referenciadas como `<ov_genai_image_0>`).
- Comprension de video mediante los argumentos `videos` y `videos_metadata` de OpenVINO GenAI.
- Reconocimiento automatico del habla (ASR) sobre audio de entrada en formato mono float32 a 16 kHz.
- Sintesis de voz (TTS) con salida de audio a 24 kHz.
- Generacion intercalada de texto y habla (modo INTERLEAVED) o solo habla (modo SPEECH_ONLY).
- Control de la generacion de voz mediante parametros como `cp_temperature`, `cp_repetition_penalty`, `max_new_tokens` y `rng_seed`.
- Modelo no-reasoning: no dispone de modo de pensamiento extendido.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de voz en dispositivo: el modelo puede transcribir audio de entrada (ASR a 16 kHz) y responder con habla sintetizada a 24 kHz en el mismo pipeline, lo que permite construir asistentes conversacionales que corren en CPU Intel con OpenVINO GenAI.
- Descripcion de imagenes para accesibilidad: dada una imagen RGB, el modelo puede generar una descripcion textual que se lea en voz alta mediante el mismo modelo, cubriendo el ciclo vision-texto-habla en una sola inferencia.
- Subtitulado y transcripcion de video: usando las entradas de video e imagenes junto con audio, el modelo puede generar transcripciones o descripciones textuales de contenido audiovisual, util para archivado o indexacion.
- Atencion al cliente con respuesta hablada: al aceptar contexto multimodal y producir habla, encaja en flujos de atencion donde el usuario envia audio y recibe respuesta de voz; la ventana de contexto concreta no esta documentada, por lo que habria que validarla.
- Generacion de audiolibros o narracion: el modo SPEECH_ONLY con control de temperatura y penalizacion de repeticion permite sintetizar locuciones a partir de texto, ajustando la prosodia mediante `cp_temperature` y `cp_repetition_penalty`.
- Prototipado de interfaces multimodales en CPU: al estar en formato OpenVINO IR FP16, es adecuado para demos y pruebas de concepto en equipos sin GPU dedicada, usando OpenVINO GenAI como runtime.
- Investigacion en modelos any-to-any: sirve como referencia para estudiar la conversion de modelos multimodales a OpenVINO y comparar el comportamiento de la version IR frente al modelo original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 5,1 GB en FP16; para inferencia en CPU se necesita al menos esa cantidad de RAM mas overhead del runtime. En GPU, una estimacion prudente es de 6-8 GB de VRAM para FP16 con margen para KV cache y buffers de audio.
- GPU recomendadas: no especificadas en la model card. Al ser una conversion OpenVINO, esta pensada para CPU Intel (con o sin iGPU) y para GPUs Intel; el soporte en A100, H100 o RTX 4090 no esta documentado.
- Cabe en GPU de consumo: probablemente si en GPUs con 8 GB o mas, pero no hay confirmacion oficial en la informacion proporcionada.
- Opciones de despliegue: OpenVINO GenAI (probado con OpenVINO 2027.0.0.dev20261119, OpenVINO Tokenizers y OpenVINO GenAI en la misma version nightly, Python 3.12). Requiere `ATTENTION_BACKEND="SDPA"` para generacion de habla; paged attention no soportada en estos ejemplos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni alternativas comparables con metricas verificables.

## Limitaciones y advertencias

- Modelo no-reasoning: no incorpora modo de pensamiento extendido, por lo que tareas de razonamiento complejo pueden degradarse frente a modelos con cadena de pensamiento.
- Licencia lfm1.0: es una licencia "other" con condiciones especificas; es imprescindible revisar el texto enlazado antes de cualquier uso comercial.
- Version de runtime muy concreta: los ejemplos se validaron con builds nightly de OpenVINO 2027.0.0.dev20261119; otras versiones pueden no ser compatibles.
- La generacion de habla requiere SDPA y no soporta paged attention en esta build, lo que limita optimizaciones de serving.
- Audio de entrada restringido a mono float32 a 16 kHz; es necesario remuestrear y validar el formato.
- La salida de habla es a 24 kHz y puede requerir validacion de no-finitos y longitudes, como sugiere la propia model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos generativos multimodales.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card menciona ejemplos en ingles (ASR en ingles, TTS en ingles americano), pero no una lista oficial.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Los assets `audio_tokenizer/` se conservan solo por compatibilidad con el processor de Hugging Face; no se usan en la inferencia con GenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/LFM3-Omni-2B-fp16-ov
- Modelo original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/21d75123f86c1f7ffb4bef1ea202710c4e7ebe67/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- OpenVINO GenAI (repositorio): https://github.com/openvinotoolkit/openvino.genai
- Optimum Intel (commit usado): https://github.com/huggingface/optimum-intel/commit/7995031fbf29285441ec7c222ef9afa80aaedbb2
- NNCF (commit usado): https://github.com/openvinotoolkit/nncf/commit/0d605e5da7eb735aff96a14a3a771d84d90f88f8
- OpenVINO Notebooks (ejemplos LFM3): https://github.com/openvinotoolkit/openvino_notebooks
- LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
