# Rohinijrd/nppe2-disfluency-whisper-v3

## Resumen

NPPE-2 Hindi disfluency restoration es un modelo de reconocimiento automático del habla (ASR) especializado en hindi, desarrollado por el usuario Rohinijrd de Hugging Face. Se trata de un fine-tune de `vasista22/whisper-hindi-medium` orientado a un problema muy concreto: transcribir audio de forma literal, preservando las disfluencias del hablante (repeticiones, falsos arranques, muletillas) en lugar de producir una transcripción limpia. El modelo forma parte de una solución para la competición NPPE-2.

El repositorio no contiene únicamente los pesos del modelo ASR: incluye además un clasificador de tokens (`google/muril-base-cased`) que predice qué tipo de disfluencia corresponde a cada hueco de la transcripción, y un fichero `pipeline_config.json` con umbrales de ensamblaje y una tabla de grafías de disfluencias. El modelo ASR se ha fine-tuneado exclusivamente sobre los datos de audio de la competición, partiendo de los pesos abiertos de Whisper medium adaptados al hindi.

Con 763.857.920 parámetros y una arquitectura transformer encoder-decoder de tipo Whisper, el modelo reporta un WER de validación de 0,0544 frente a una línea base de copia limpia de 0,0772. Es relevante para equipos que necesiten transcripción verbatim en hindi, un caso poco cubierto por los ASR convencionales, que tienden a normalizar y eliminar las disfluencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper medium: un transformer encoder-decoder con atención completa, preentrenado originalmente por OpenAI para ASR multilingüe y posteriormente adaptado al hindi por vasista22. Este fine-tune parte de esos pesos y se entrena únicamente sobre los datos de audio de la competición NPPE-2, con el objetivo de producir transcripciones verbatim que incluyan las disfluencias del habla espontánea.

La solución completa no es un único modelo, sino un sistema en dos etapas: el ASR genera la transcripción con huecos o marcas donde se detectan disfluencias, y un clasificador de tokens basado en `google/muril-base-cased` predice qué disfluencia concreta corresponde a cada hueco. Un fichero `pipeline_config.json` define los umbrales del ensemble y la tabla de grafías de disfluencias empleada en el cuaderno de inferencia. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en hindi con salida verbatim (disfluente).
- Detección y preservación de disfluencias: repeticiones, falsos arranques y muletillas.
- Clasificación de tipos de disfluencia mediante un modelo auxiliar MúRIL.
- Ensamblaje configurable mediante umbrales en `pipeline_config.json`.
- Integración con el ecosistema Transformers (`WhisperProcessor` y `WhisperForConditionalGeneration`).
- No se documenta soporte de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripción verbatim de entrevistas en hindi: el modelo conserva las repeticiones y muletillas del hablante, lo que resulta adecuado para investigación lingüística y análisis del discurso oral espontáneo.
- Anotación de corpus de habla disfluente: permite generar transcripciones literales que sirven como punto de partida para etiquetar fenómenos de disfluencia en corpus de hindi.
- Evaluación de sistemas ASR: al reportar WER verbatim frente a una línea base de copia limpia, puede usarse como referencia para medir cuánta información pierden los ASR que normalizan el habla.
- Investigación en psicolingüística: la preservación de falsos arranques y repeticiones facilita el estudio de la planificación del habla y los patrones de reformulación.
- Subtitulado con fines de accesibilidad: para audiencias que requieren transcripción literal del audio original, incluyendo las vacilaciones del hablante.
- Desarrollo de pipelines de ASR especializados: el sistema en dos etapas (ASR más clasificador de disfluencias) puede adaptarse a otros idiomas o dominios sustituyendo el clasificador y reentrenando sobre datos propios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER de validación (verbatim) | 0,0544 |
| WER de línea base (copia limpia) | 0,0772 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp32 para los 763,8 millones de parámetros; alrededor de 1,5 GB en fp16 y menos de 1 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: Transformers con `WhisperProcessor` y `WhisperForConditionalGeneration`; también es compatible con llama.cpp, Ollama y TGI en la medida en que soporten la arquitectura Whisper.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NPPE-2 disfluency whisper v3 | 763,8 M | Hindi | ASR verbatim con disfluencias | Apache 2.0 | Hugging Face |
| vasista22/whisper-hindi-medium | No disponible | Hindi | ASR hindi (modelo base) | No disponible | Hugging Face |
| Whisper medium original | 769 M | Multilingüe | ASR generalista | MIT | OpenAI / Hugging Face |
| google/muril-base-cased | No disponible | Multilingüe (indo-ario) | Codificador de texto | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para hindi; no se documenta soporte de otros idiomas.
- El fine-tune se realizó solo sobre los datos de la competición NPPE-2, lo que puede limitar la generalización a dominios, acentos o calidades de audio distintos.
- La salida verbatim incluye disfluencias por diseño; no es adecuada para aplicaciones que requieran texto limpio sin normalización posterior.
- El sistema completo depende de un clasificador auxiliar y de umbrales configurados manualmente en `pipeline_config.json`, lo que añade complejidad de despliegue y puntos de fallo.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido o silencio.
- No se documentan sesgos específicos, pero al derivar de Whisper medium y entrenarse sobre un corpus concreto, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de la competición y del modelo base.
- No se dispone de información sobre latencia, throughput ni requisitos de cuantización verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohinijrd/nppe2-disfluency-whisper-v3
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-medium
- Clasificador auxiliar: https://huggingface.co/google/muril-base-cased
