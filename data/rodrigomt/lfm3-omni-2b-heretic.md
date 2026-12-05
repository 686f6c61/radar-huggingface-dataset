# rodrigomt/LFM3-Omni-2B-heretic

## Resumen

LFM3-Omni-2B-heretic es un checkpoint derivado de LiquidAI/LFM3-Omni-2B, el modelo multimodal "omni" de 2.170 millones de parametros desarrollado por Liquid AI sobre su arquitectura LFM3 (hibrida de convolucion y atencion). Este checkpoint concreto, publicado por el usuario rodrigomt, aplica una ablacion de rechazo (refusal ablation) mediante una version adaptada de la herramienta Heretic v1.2.0, que permite operar sobre arquitecturas hibridas conv/attention. El resultado es un modelo que conserva las capacidades de vision, audio, sintesis de voz y clonacion de voz del original, pero elimina el comportamiento de rechazo del backbone linguistico.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning quirurgico: solo se modificaron 35 de los 665 tensores del modelo (las matrices que escriben en el flujo residual del language model: `o_proj`, `out_proj` y `w2`), mientras que los 630 restantes (encoder de vision, encoder de audio causal, proyectores multimodales, depth former y codec de audio Liquid a 24 kHz) permanecen identicos byte a byte al release oficial, con coincidencia de `sha256`. La divergencia KL respecto al modelo base es de 0,0231 y la tasa de rechazo medida es de 3/100 en el conjunto de evaluacion del autor.

El modelo mantiene el pipeline any-to-any del original (texto, imagen, audio de entrada y salida) con 2,17B parametros en BF16, un repositorio de 4,5 GB y soporte para 23 idiomas. Es un modelo orientado a edge y a despliegues con requisitos moderados de VRAM, y su principal diferenciador frente al base es la ausencia de filtros de rechazo, lo que tiene implicaciones legales y de seguridad que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 hibrida: convolucion + atencion (transformer hibrido multimodal), con encoder de vision, encoder de audio causal, proyectores multimodales, depth former y codec de audio Liquid a 24 kHz |
| Parametros totales | 2.166.928.384 (2,17B) en BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos BF16 en safetensors) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (BF16), requiere `trust_remote_code=True` |
| Tamano del repositorio | 4,5 GB |
| Framework de ablacion | Heretic 1.2.0 con parche para capas hibridas LFM3 (trial 169 de 200 busquedas Optuna, `--row-normalization full`) |
| Tensores modificados | 35 / 665 (solo escritores del flujo residual del language model) |
| Divergencia KL vs base | 0,0231 |
| Tasa de rechazo | 3 / 100 en el suite de evaluacion del autor |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B emplea la arquitectura LFM3 de Liquid AI, que combina capas de convolucion con capas de atencion en un diseno hibrido, y anade un stack multimodal completo: encoder de vision, encoder de audio causal, proyectores que alinean cada modalidad con el espacio del language model, un depth former y un codec de audio propio (Liquid Audio Codec) que sintetiza y analiza audio a 24 kHz. El checkpoint heretic no reentrena el modelo: parte de los pesos oficiales y aplica una ablacion selectiva de rechazo.

El proceso de ablacion, ejecutado con Heretic 1.2.0 adaptado para capas hibridas, realizo una busqueda de 200 trials con Optuna y selecciono el trial 169 con normalizacion de filas completa. Solo se modificaron las matrices que escriben en el flujo residual del language model (`o_proj`, `out_proj` y `w2` de las capas `model.language_model.layers.*`), dejando intactos el resto de componentes. El autor reporta que los tensores de vision, audio, codec, depth decoder y embeddings son identicos byte a byte al release oficial (verificado por `sha256`). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni las etapas de RLHF/DPO aplicadas por Liquid AI.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y fluidez conversacional preservados segun el autor (KL = 0,0231 respecto al base).
- Comprension de imagenes (image-text-to-text) mediante el encoder de vision intacto.
- Reconocimiento automatico de voz (ASR, speech-to-text) con el encoder de audio causal.
- Sintesis de voz (TTS) a 24 kHz mediante el codec Liquid Audio, con control de temperatura y penalizacion de repeticion en la generacion de audio.
- Clonacion de voz zero-shot por continuacion (voice continuation cloning), verificada por el autor como funcional e identica al base.
- Speech-to-speech (entrada de audio y salida de audio en la misma sesion).
- Capacidades multilingues en 23 idiomas, incluyendo espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso, polaco, danes, griego, finlandes, hebreo, neerlandes, sueco y turco.
- Sin comportamiento de rechazo en el backbone linguistico (tasa de rechazo 3/100 medida por el autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de audio a texto en produccion: el encoder de audio causal y el modo ASR permiten transcribir reuniones, entrevistas o notas de voz en cualquiera de los 23 idiomas soportados, con la ventaja de que el modelo cabe en una unica GPU de consumo en BF16 (2,17B parametros).
- Sintesis de voz para accesibilidad: el codec a 24 kHz y el modo TTS permiten generar locuciones de calidad para lectores de pantalla o audiolibros, ajustando `audio_temperature` y `audio_repetition_penalty` para controlar prosodia y evitar repeticiones.
- Clonacion de voz para doblaje y contenido: la continuacion de voz zero-shot permite generar nuevas locuciones con la voz de un hablante de referencia, util en produccion de podcasts, doblaje o avatares, siempre que se cuente con consentimiento explicito del hablante.
- Asistentes conversacionales multimodales: al aceptar imagen, audio y texto en el mismo pipeline any-to-any, el modelo puede gestionar interacciones donde el usuario envia una foto y una nota de voz y recibe una respuesta hablada, adecuado para interfaces de voz en dispositivos edge.
- Descripcion de imagenes y OCR asistido: el encoder de vision intacto permite generar descripciones de imagenes o extraer texto de capturas, integrable en pipelines de accesibilidad o moderacion de contenido visual.
- Investigacion sobre alineacion y seguridad: al ser un checkpoint con ablacion de rechazo y KL bajo documentado, sirve como material de estudio para medir el efecto de la ablacion en la distribucion del modelo y en las capacidades multimodales, comparando contra el base oficial.
- Despliegue en edge y dispositivos con VRAM limitada: con 2,17B parametros y 4,5 GB de pesos en BF16, el modelo es apto para inferencia en GPUs de consumo y entornos con presupuesto de memoria ajustado, a diferencia de modelos omni de mayor tamano.

## Benchmarks y rendimiento

El autor solo publica metricas del proceso de ablacion, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Tasa de rechazo (suite del autor) | 3 / 100 |
| Divergencia KL vs modelo base | 0,0231 |
| Tensores alterados | 35 / 665 |
| Tensores intactos (byte-identical) | 630 / 665 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ASR WER, TTS MOS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,5-5,5 GB para los pesos, mas overhead de activaciones y del codec de audio; en la practica, entre 6 y 8 GB para texto y audio, y algo mas si se procesan imagenes de alta resolucion.
- GPU recomendadas: NVIDIA RTX 4090, RTX 4080, RTX 3090, L4, A10G, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en BF16 (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.); en GPUs de 6 GB seria necesario cuantizar, aunque el repo no distribuye pesos cuantizados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada por el autor, con `AutoModelForImageTextToText`, `AutoModelForMultimodalLM` y `AutoProcessor`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-heretic (este) | 2,17B | no disponible | texto, imagen, audio (ASR/TTS/voz) | lfm1.0 | Ablacion de rechazo, KL 0,0231 vs base |
| LiquidAI/LFM3-Omni-2B | 2,17B | no disponible | texto, imagen, audio (ASR/TTS/voz) | lfm1.0 | Modelo base oficial, con filtros de rechazo |
| Otros modelos omni de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks ni especificaciones de alternativas comparables de la misma categoria.

## Limitaciones y advertencias

- Ausencia de filtros de rechazo: la ablacion elimina el comportamiento de rechazo del backbone linguistico, por lo que el modelo puede generar contenido que el base rechazaria. Esto tiene implicaciones de seguridad y de cumplimiento normativo en produccion.
- Licencia lfm1.0: es una licencia "other" (no OSI), con posibles restricciones de uso comercial. Es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion; el uso comercial no esta garantizado por la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual del checkpoint heretic; el KL bajo respecto al base sugiere preservacion de la distribucion, pero no elimina el riesgo de alucinacion inherente al modelo original.
- Longitud de contexto no documentada: no se dispone del dato de ventana de contexto, lo que impide planificar despliegues con documentos largos o conversaciones extensas.
- Idiomas: aunque se listan 23 idiomas, no hay benchmarks por idioma que confirmen calidad uniforme; el espanol esta soportado pero sin metricas publicadas.
- Requiere codigo personalizado: el modelo necesita `trust_remote_code=True` y versiones recientes de `transformers`, lo que anade superficie de ataque y dependencia de codigo remoto en produccion.
- Sin cuantizaciones oficiales: el repo solo distribuye BF16, por lo que el despliegue en GPUs de menos de 8 GB requiere cuantizar manualmente, con riesgo de degradacion no evaluada.
- Capacidades de agente y tool calling no documentadas: no se puede asumir soporte de function calling sin verificacion previa.
- Trazabilidad: el checkpoint lo publica un tercero (rodrigomt), no Liquid AI; la verificacion de integridad se limita a la afirmacion del autor sobre coincidencia `sha256` de los tensores no modificados.
- Uso de clonacion de voz: requiere consentimiento explicito del hablante y cumplimiento de la normativa de proteccion de datos y derechos de imagen; el modelo no incorpora salvaguardas de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodrigomt/LFM3-Omni-2B-heretic
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Liquid AI: https://www.liquid.ai/
- Licencia LFM1.0: https://huggingface.co/rodrigomt/LFM3-Omni-2B-heretic/blob/main/LICENSE
