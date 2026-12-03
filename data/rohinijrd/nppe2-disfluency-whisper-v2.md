# Rohinijrd/nppe2-disfluency-whisper-v2

## Resumen

NPPE-2 Hindi disfluency restoration es un modelo de reconocimiento automático del habla (ASR) especializado en hindi, desarrollado por el usuario Rohinijrd y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tune del modelo abierto `vasista22/whisper-hindi-small` de OpenAI, orientado a una tarea poco habitual: transcribir de forma literal (verbatim) el habla con disfluencias, en lugar de producir una transcripción limpia y normalizada. El modelo se entrena sobre los datos de audio de la competición NPPE-2 y se complementa con un clasificador de tokens (`google/muril-base-cased`) alojado en el subdirectorio `tagger/`, que predice qué tipo de disfluencia corresponde a cada hueco de la transcripción.

El modelo resuelve un problema concreto en el ámbito del procesado de habla en hindi: la mayoría de sistemas ASR eliminan o corrigen las disfluencias (repeticiones, falsos inicios, muletillas), lo que impide analizar fenómenos de fluidez, evaluar la producción oral o construir corpus lingüísticos fieles al habla real. Este fine-tune mantiene esas marcas y las etiqueta, lo que lo hace útil para investigación lingüística, evaluación de la fluidez y aplicaciones educativas.

Con 241,7 millones de parámetros, es un modelo compacto derivado de la variante *small* de Whisper, lo que permite desplegarlo en hardware modesto. El repositorio ocupa 4,8 GB e incluye pesos en formato safetensors. La model card reporta un WER de validación de 0,0528 frente a una línea base de copia limpia de 0,0772, lo que indica una mejora sustancial en la transcripción literal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper small, 30 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion estandar de Whisper) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper en su variante *small*, un transformer encoder-decoder diseñado originalmente para ASR multilingüe y traducción de voz. El fine-tune se realiza sobre los pesos abiertos de `vasista22/whisper-hindi-small`, un modelo ya adaptado al hindi, y se entrena exclusivamente con los datos de audio de la competición NPPE-2 para producir transcripciones verbatim con disfluencias. El repositorio incorpora además un clasificador de tokens basado en `google/muril-base-cased` (en el subdirectorio `tagger/`) que predice el tipo de disfluencia que corresponde a cada hueco, y un archivo `pipeline_config.json` con los umbrales del ensemble y la tabla de ortografía de disfluencias usada por el cuaderno `inference.ipynb`.

La innovación principal no reside en la arquitectura, sino en el enfoque de la tarea: en lugar de normalizar el habla, el sistema conserva y etiqueta las disfluencias. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. El flujo de inferencia combina el modelo ASR con el clasificador de tokens mediante un ensemble configurado por umbrales.

## Capacidades

- Transcripción ASR de audio en hindi en modo verbatim, conservando disfluencias del habla.
- Detección y etiquetado del tipo de disfluencia mediante el clasificador de tokens Muril incluido en `tagger/`.
- Generación de transcripciones literales útiles para análisis lingüístico y evaluación de fluidez.
- Integración con la librería Transformers mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- Flujo de inferencia completo documentado en `inference.ipynb`, con configuración de ensemble en `pipeline_config.json`.
- Soporte multilingüe limitado al hindi; no se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Investigación lingüística sobre fluidez en hindi: el modelo permite obtener transcripciones fieles al habla real, conservando repeticiones y falsos inicios para analizar patrones de disfluencia en corpus orales.
- Evaluación de la producción oral en contextos educativos: al mantener las marcas de disfluencia, permite medir la fluidez de estudiantes de hindi y detectar áreas de mejora en su expresión.
- Construcción de corpus anotados para entrenamiento de modelos: las transcripciones verbatim etiquetadas por tipo de disfluencia sirven como datos de supervisión para otros sistemas de procesado del habla.
- Investigación en psicolingüística y patologías del habla: la detección sistemática de disfluencias facilita estudios sobre tartamudeo, pausas y reformulaciones en hindi.
- Transcripción de entrevistas y material audiovisual en hindi donde se requiere fidelidad literal al discurso original, por ejemplo en contextos judiciales o de documentación etnográfica.
- Desarrollo de herramientas de subtitulado que preserven la naturalidad del habla, manteniendo las disfluencias en lugar de eliminarlas para audiencias que necesitan el texto exacto.
- Análisis de calidad de grabaciones ASR: comparar la salida verbatim con una transcripción limpia permite evaluar el impacto de la normalización en pipelines existentes.

## Benchmarks y rendimiento

La model card reporta únicamente el WER de validación del modelo y su línea base de copia limpia. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| WER de validación (verbatim) | 0,0528 |
| WER línea base (copia limpia) | 0,0772 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1 GB para los pesos (241,7 M de parámetros); en fp16, alrededor de 0,5 GB. El repositorio completo ocupa 4,8 GB por incluir el clasificador y artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o A100 funcionan sin problema, aunque el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para audio de duración moderada.
- Opciones de despliegue: Transformers con `WhisperProcessor` y `WhisperForConditionalGeneration`; también es compatible con llama.cpp (soporte Whisper), faster-whisper y otros runtimes de Whisper, aunque el flujo de ensemble con el clasificador Muril requiere el cuaderno de inferencia incluido.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Rohinijrd/nppe2-disfluency-whisper-v2 | 241,7 M | 30 s por segmento | hindi | Apache 2.0 | ASR verbatim con disfluencias |
| vasista22/whisper-hindi-small | ~241 M | 30 s por segmento | hindi | no disponible | ASR hindi estándar (modelo base) |
| openai/whisper-small | 244 M | 30 s por segmento | multilingüe | Apache 2.0 | ASR y traducción multilingüe |

El modelo se diferencia de sus alternativas por la tarea específica de transcripción verbatim con etiquetado de disfluencias, que no cubren los modelos ASR convencionales. En parámetros y contexto es equivalente a Whisper small; la ventaja está en el fine-tune especializado y en el clasificador auxiliar.

## Limitaciones y advertencias

- El modelo solo soporta hindi; no se ha validado para otros idiomas y su uso fuera del hindi no está documentado.
- Al ser un fine-tune sobre datos de una competición concreta (NPPE-2), puede presentar sobreajuste a las características acústicas y al dominio de ese corpus, con degradación en otros contextos.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en segmentos con ruido o silencios prolongados.
- La transcripción verbatim conserva disfluencias, lo que puede no ser adecuado para aplicaciones que requieren texto limpio; en esos casos es necesario un post-procesado.
- No se documentan sesgos específicos ni evaluaciones de robustez; se recomienda validar el rendimiento en el dominio objetivo antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `vasista22/whisper-hindi-small` y del clasificador `google/muril-base-cased`.
- El flujo de inferencia depende de `pipeline_config.json` y del cuaderno incluido; una integración fuera de ese pipeline requiere reproducir manualmente la lógica del ensemble.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohinijrd/nppe2-disfluency-whisper-v2
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small
- Clasificador de tokens: https://huggingface.co/google/muril-base-cased
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
