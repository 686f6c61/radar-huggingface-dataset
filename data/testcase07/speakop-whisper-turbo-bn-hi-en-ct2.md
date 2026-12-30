# testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2

## Resumen

SpeakOP-Whisper-Turbo-BN-HI-EN-CT2 es una version preconvertida a CTranslate2 en precision float16 del modelo testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN, un ajuste fino de openai/whisper-large-v3-turbo orientado al reconocimiento automatico del habla (ASR) en bengali, hindi, hinglish e ingles. Lo publica el usuario testcase07 en Hugging Face y esta pensado para dictado local en tiempo real dentro de la aplicacion SpeakOP.

El modelo resuelve un problema concreto: el ASR multilingue de Whisper tiene un rendimiento pobre en bengali y en habla mezclada hindi-ingles (hinglish), con tasas de error muy altas en el modelo base. El ajuste fino reduce el WER global del 49,34 % al 27,20 % y el CER del 37,68 % al 15,64 % sobre un conjunto de evaluacion de 500 clips con deteccion automatica de idioma. La version CT2 anade compatibilidad directa con faster-whisper, lo que permite ejecutar el modelo en CPU con cuantizacion int8 o en GPU con float16.

El repositorio ocupa 1,6 GB, se distribuye bajo licencia MIT y esta etiquetado con los idiomas bn, hi y en. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 (version CT2 publicada); int8 disponible via faster-whisper en CPU |
| Idiomas soportados | bengali (bn), hindi (hi), ingles (en), hinglish (mezcla hi-en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin), compatible con faster-whisper |

## Arquitectura y entrenamiento

El modelo deriva de openai/whisper-large-v3-turbo, un transformer encoder-decoder de Whisper con el decodificador reducido respecto a large-v3 (de 32 a 4 capas de decodificador), lo que acelera la inferencia manteniendo la calidad del encoder. Sobre esa base se aplico un ajuste fino supervisado (modelo base testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN) orientado a bengali, hindi, hinglish e ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales.

La version CT2 supone unicamente una conversion de pesos a CTranslate2 en float16 para su uso con faster-whisper; no cambia la arquitectura ni anade entrenamiento. La model card no documenta detalles del proceso de conversion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en bengali, hindi, ingles y habla mezclada hinglish.
- Deteccion automatica de idioma, con probabilidad de idioma expuesta por faster-whisper (`info.language_probability`).
- Filtrado VAD (voice activity detection) integrado en el pipeline de faster-whisper.
- Decodificacion con beam search (ejemplo con `beam_size=5`).
- Ejecucion en CPU con cuantizacion int8 y en GPU con float16.
- Orientado a dictado local en tiempo real en la aplicacion SpeakOP.
- No se documentan capacidades de traduccion, tool calling, agentes, vision, audio-vision ni modo de razonamiento.

## Casos de uso

- Dictado local en tiempo real para SpeakOP: el modelo esta convertido a CTranslate2 y optimizado para faster-whisper, de modo que la aplicacion puede transcribir audio del microfono en local sin depender de API externas, con soporte de deteccion automatica de idioma.
- Transcripcion de reuniones y notas de voz en hindi e ingles mezclado: el ajuste fino reduce el WER de hinglish del 39,16 % al 26,73 %, lo que lo hace adecuado para entornos donde los hablantes alternan hindi e ingles en la misma frase.
- Subtitulado y transcripcion de contenido en bengali: la mejora de WER de 104,37 % a 47,76 % y de CER de 82,85 % a 25,23 % permite generar transcripciones utilizables en bengali, aunque la tasa de error sigue siendo alta.
- Procesamiento por lotes en servidores CPU: al poder ejecutarse con int8 en CPU y con VAD activado, sirve para transcribir archivos de audio en entornos sin GPU.
- Aplicaciones de atencion al cliente con habla multilingue: el modelo detecta el idioma automaticamente y puede transcribir llamadas en hindi, ingles o hinglish para su posterior analisis.
- Integracion en pipelines de accesibilidad: transcripcion en tiempo real de audio para personas con discapacidad auditiva en contextos donde se habla bengali o hinglish.
- Prototipado e investigacion en ASR multilingue de bajo recurso: el modelo y su licencia MIT permiten experimentar con ajustes finos o comparar resultados en hindi, bengali e ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de evaluacion de 500 clips con deteccion automatica de idioma:

| Idioma | WER base | WER SpeakOP | Delta WER | CER base | CER SpeakOP |
|---|---:|---:|---:|---:|---:|
| Bengali | 104,37 % | 47,76 % | -56,61 % | 82,85 % | 25,23 % |
| Hinglish | 39,16 % | 26,73 % | -12,43 % | 27,76 % | 17,79 % |
| Hindi | 46,09 % | 25,06 % | -21,03 % | 26,78 % | 11,29 % |
| Ingles | 5,30 % | 4,88 % | -0,42 % | 2,91 % | 2,34 % |
| Global | 49,34 % | 27,20 % | -22,14 % | 37,68 % | 15,64 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio CT2 ocupa 1,6 GB en float16, lo que corresponde a la huella aproximada de pesos en GPU con `compute_type="float16"`.
- En CPU puede ejecutarse con `device="cpu"` y `compute_type="int8"`, con menor consumo de memoria que float16.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la model card; al tratarse de un modelo Whisper turbo de tipo large, se espera que quepa en GPU de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: faster-whisper (uso documentado), con soporte de VAD y beam search. No se documenta soporte directo para vLLM, Ollama o TGI.
- No se publican datos de latencia ni throughput en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpeakOP-Whisper-Turbo-BN-HI-EN-CT2 | no disponible | audio de 30 s (Whisper) | WER global 27,20 % en eval propia de 500 clips | MIT | Hugging Face (repo testcase07) |
| testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN | no disponible | audio de 30 s (Whisper) | Base del ajuste fino; no se publican metricas propias | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | audio de 30 s (Whisper) | WER base recogido en la model card (Bengali 104,37 %, Hinglish 39,16 %, Hindi 46,09 %, Ingles 5,30 %) | MIT | Hugging Face / OpenAI |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El WER en bengali sigue siendo muy alto (47,76 %) incluso tras el ajuste fino; no es adecuado para produccion con requisitos estrictos de precision en ese idioma.
- El WER en hinglish (26,73 %) y hindi (25,06 %) es elevado para aplicaciones sensibles a errores.
- La evaluacion se realizo sobre 500 clips propios; no hay validacion independiente ni datos de generalizacion a dominios o acentos no cubiertos.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar el sesgo ni la cobertura de acentos y dialectos.
- El modelo es de reconocimiento de habla; no se documentan capacidades de traduccion, razonamiento ni tool calling.
- Licencia MIT: permite uso comercial, pero el modelo base proviene de openai/whisper-large-v3-turbo, tambien MIT; conviene verificar el cumplimiento de ambas licencias en produccion.
- El repositorio no tiene descargas ni likes, lo que indica un uso y validacion muy limitados por parte de la comunidad.
- No se documentan requisitos de hardware ni latencias, por lo que el rendimiento real en produccion debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2
- Modelo base del ajuste fino: https://huggingface.co/testcase07/SpeakOP-Whisper-Turbo-BN-HI-EN
- Modelo base original: openai/whisper-large-v3-turbo (https://huggingface.co/openai/whisper-large-v3-turbo)
- No se proporcionan otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
