# zzlynxSG/MERaLiON-Omni-MM-10B

## Resumen

MERaLiON-Omni-MM-10B es un modelo multimodal de aproximadamente 10.783 millones de parametros (10,78B) desarrollado por el equipo MERaLiON (publicado bajo el identificador zzlynxSG) que acepta entradas de imagen, video y audio, y genera texto en cinco idiomas del sudeste asiatico: ingles, mandarin, indonesio, malayo y tailandes. Combina el backbone audio-LLM MERaLiON-2-10B con el codificador visual (ViT) de Qwen2.5-Omni-7B, y se ha entrenado mediante LoRA sobre el ViT, el codificador de audio y el LLM siguiendo una estrategia denominada ACRC.

El modelo esta orientado especificamente a la percepcion y comprension cultural del sudeste asiatico, un nicho poco cubierto por los modelos multimodales generalistas, que suelen estar dominados por el ingles y el chino. Esta es su principal razon de ser: ofrecer capacidades de vision-lenguaje-audio en idiomas y contextos culturales de la region.

Se trata de una version alpha de investigacion, concretamente el checkpoint previo al alineamiento con GRPO (el autor remite a MERaLiON-Omni-GRPO-10B para la version alineada). No ha recibido entrenamiento a gran escala de seguimiento de instrucciones ni alineamiento de seguridad, y su licencia es exclusivamente de investigacion, prohibiendo el uso comercial. Por tanto, es relevante como objeto de estudio academico y como base para experimentacion, no como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MERaLiON-2-10B (AudioLLM) + ViT de Qwen2.5-Omni; adaptacion multimodal con LoRA (estrategia ACRC) |
| Parametros totales | 10.782.995.200 (10,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card solo documenta carga en bfloat16) |
| Idiomas soportados | en, zh, id, ms, th |
| Licencia | research-only (licencia de investigacion; uso comercial prohibido) |
| Formato de pesos | safetensors (tamano del repo: 21,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal que acopla tres componentes: un codificador visual (ViT) procedente de Qwen2.5-Omni-7B, un codificador de audio y un LLM backbone basado en MERaLiON-2-10B (un AudioLLM). La adaptacion se realiza mediante LoRA aplicado simultaneamente al ViT, al codificador de audio y al LLM, con una estrategia de entrenamiento denominada ACRC por el autor. El pipeline declarado es image-text-to-text y el modelo acepta imagenes, video y audio como entradas, incluyendo audio embebido en video (procesamiento conjunto mediante `use_audio_in_video=True`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor indica explicitamente que esta es la version previa al alineamiento con GRPO y que el modelo no ha pasado por entrenamiento a gran escala de seguimiento de instrucciones ni por alineamiento visual general; la comprension de video en idiomas del sudeste asiatico es zero-shot. Las innovaciones tecnicas documentadas se limitan a la integracion de las tres modalidades (imagen, video y audio) sobre un backbone audio-LLM y al uso de LoRA para la adaptacion multimodal.

## Capacidades

- Generacion de texto a partir de imagenes (descripcion, respuesta a preguntas visuales).
- Comprension de video, incluyendo la posibilidad de procesar el audio contenido en el propio video de forma conjunta.
- Procesamiento de audio: la model card incluye ejemplos de transcripcion de audio.
- Capacidades multimodales combinadas (imagen + audio + video en una misma conversacion, segun el procesador multimodal incluido).
- Soporte multilingue en cinco idiomas: ingles, mandarin, indonesio, malayo y tailandes.
- Enfasis en percepcion y comprension cultural del sudeste asiatico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor advierte que el seguimiento de instrucciones general es debil en esta version alpha.
- Modo thinking: no disponible.
- Vision y audio: si; salida exclusivamente en texto.

## Casos de uso

- Investigacion academica en multimodalidad para el sudeste asiatico: el modelo sirve como base para estudiar la adaptacion de un AudioLLM a vision y video en idiomas como indonesio, malayo y tailandes, un area con pocos recursos publicos.
- Transcripcion y comprension de audio en idiomas de la region: el modelo puede transcribir y responder preguntas sobre audio en los cinco idiomas soportados, util para construir corpus o evaluar ASR multilingue en entornos de investigacion.
- Analisis de video con audio integrado: al procesar video y su pista de audio de forma conjunta, permite experimentos de comprension audiovisual (por ejemplo, resumen de contenido hablado y visual) en contextos culturales del sudeste asiatico.
- Descripcion de imagenes y VQA cultural: util para estudiar como un modelo capta referencias culturales locales en imagenes, con fines de evaluacion comparativa frente a modelos generalistas.
- Generacion de datos sinteticos de evaluacion: como checkpoint de investigacion, puede emplearse para generar descripciones o transcripciones que sirvan de material de analisis, siempre dentro del marco de uso no comercial.
- Base para experimentos de alineamiento: al ser el checkpoint previo a GRPO, permite comparar directamente el efecto del alineamiento por refuerzo frente a MERaLiON-Omni-GRPO-10B en tareas multimodales.
- Evaluacion de sesgos y robustez multimodal: su naturaleza alpha y la ausencia de red-teaming lo convierten en un objeto de estudio para medir alucinacion y sesgo en modelos multimodales de nueva creacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 10,78B parametros en bfloat16, los pesos ocupan aproximadamente 21,6 GB; se recomienda un minimo de 24 GB de VRAM solo para los pesos, y mas para el contexto y las entradas multimodales (imagenes y video con hasta 8600 x 28 x 28 pixeles por frame).
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia holgada; una RTX 4090 (24 GB) puede ser justa para bfloat16 y probablemente requiera cuantizacion o descarga parcial a CPU.
- Cabe en GPU de consumo: posiblemente en RTX 4090 (24 GB) en bfloat16 con margen limitado; en GPUs de 16 GB o menos no cabria sin cuantizacion, y no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` (4.52.0) con `AutoModelForSpeechSeq2Seq`, `trust_remote_code=True`, `flash_attention_2`, `torch_dtype=bfloat16` y `device_map="auto"`, mas un modulo auxiliar `mm_utils_mm` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Python 3.10, torch 2.6.0, transformers 4.52.0, flash-attn 2.7.4, torchaudio 2.6.0, pillow 11.1.0, triton 3.2.0, CUDA 12.7.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| MERaLiON-Omni-MM-10B | 10,78B | no disponible | imagen, video, audio | en, zh, id, ms, th | research-only | Version alpha pre-GRPO |
| MERaLiON-Omni-GRPO-10B | no disponible | no disponible | multimodal | no disponible | no disponible | Version alineada con GRPO del mismo autor |
| Qwen2.5-Omni-7B | 7B (aprox.) | no disponible en la informacion | imagen, video, audio | no disponible | Apache 2.0 | Origen del ViT usado por MERaLiON; modelo generalista |
| MERaLiON-G4-E4B / MERaLiON-S4.5-E2B | no disponible | no disponible | multimodal | no disponible | no disponible | Modelos mas recientes del autor con mejor capacidad visual general |

La informacion disponible no incluye datos de rendimiento comparativo entre estos modelos, por lo que la comparativa se limita a parametros, modalidades y licencia.

## Limitaciones y advertencias

- Version alpha de investigacion: no ha recibido entrenamiento a gran escala de seguimiento de instrucciones ni alineamiento visual general, por lo que el seguimiento de instrucciones y la comprension general de imagen y video pueden ser mas debiles que en modelos generalistas.
- Comprension de video en idiomas del sudeste asiatico en regimen zero-shot.
- No apto para produccion: no ha pasado por alineamiento de seguridad ni red-teaming; puede generar salidas alucinadas, sesgadas o poco fiables.
- Licencia exclusivamente de investigacion: el uso comercial esta prohibido sin autorizacion explicita del autor.
- Riesgo de alucinacion y sesgo no cuantificado en la informacion disponible.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues con entradas largas.
- Requiere `trust_remote_code=True` y un modulo auxiliar incluido en el repositorio, lo que anade dependencia del codigo del autor.
- Idiomas soportados limitados a cinco (en, zh, id, ms, th); no se documenta castellano ni otras lenguas.
- El checkpoint corresponde al estado previo a GRPO; para el modelo alineado el autor remite a otra publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzlynxSG/MERaLiON-Omni-MM-10B
- Version alineada con GRPO: https://huggingface.co/zzlynxSG/MERaLiON-Omni-GRPO-10B
- Modelo MERaLiON-G4-E4B: https://huggingface.co/zzlynxSG/MERaLiON-G4-E4B
- Modelo MERaLiON-S4.5-E2B: https://huggingface.co/zzlynxSG/MERaLiON-S4.5-E2B
- Licencia del modelo: https://huggingface.co/zzlynxSG/MERaLiON-Omni-MM-10B/blob/main/LICENSE
- Codificador visual de origen (Qwen2.5-Omni-7B): https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Licencia de Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B/blob/main/LICENSE
- Demo en video: https://huggingface.co/zzlynxSG/MERaLiON-Omni-MM-10B/resolve/main/assets/demo.mp4
- Paper de referencia (arXiv:2602.23730): https://arxiv.org/abs/2602.23730
