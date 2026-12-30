# sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN

## Resumen
SpeakOP-Whisper-Turbo-BN-HI-EN es un ajuste fino mediante LoRA de `openai/whisper-large-v3-turbo` orientado al reconocimiento automatico del habla (ASR) multilingue en bengali (`bn`), hindi (`hi`), ingles (`en`) y hinglish (hindi-ingles con cambio de codigo). Lo publica el usuario sudiptaroy07 con licencia MIT y 808.878.080 parametros en el repositorio (unos 1,6 GB en `safetensors`).

Forma la etapa 1 (ASR) del sistema SpeakOP, un dictado por voz 100 % local que despues pasa el texto por un segundo modelo de limpieza de dictado (un Qwen de 2B en GGUF). El problema que aborda es la precision pobre del Whisper base en lenguas indoarias y en habla con cambio de codigo: sobre un conjunto de evaluacion de 500 clips con deteccion automatica de idioma, baja el WER global del 49,34 % al 27,20 % y el CER del 37,68 % al 15,64 %, con la mayor ganancia en bengali (WER del 104,37 % al 47,76 %).

Es relevante para desarrolladores que necesitan transcripcion local con privacidad en entornos bilingues o multilingues de la India y en aplicaciones de dictado, ya que existe una exportacion a CTranslate2 (`faster-whisper`) para inferencia eficiente en CPU y GPU. Aun con las mejoras, el WER absoluto en bengali sigue alejado de valores aptos para produccion sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptadores LoRA sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | 808.878.080 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la model card; existe exportacion a CTranslate2 (`faster-whisper`) |
| Idiomas soportados | bengali (`bn`), hindi (`hi`), ingles (`en`), hinglish (cambio de codigo hindi-ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento
Parte de `openai/whisper-large-v3-turbo`, un modelo encoder-decoder de tipo transformer: el codificador procesa log-mel spectrograms y el decodificador genera tokens de transcripcion e identificadores especiales de idioma y tarea. El ajuste es un LoRA sobre los pesos base, lo que conserva el comportamiento general del modelo original (deteccion automatica de idioma, tarea `transcribe`/`translate`) y modifica sus probabilidades hacia las variedades objetivo.

Los datos de entrenamiento citados son `google/fleurs` (subconjuntos `bn_in`, `hi_in` y `en_us`) y `agarwalayushi/hinglish`. La model card no documenta el numero de tokens o horas de audio, la composicion exacta del dataset, ni si se aplico RLHF o DPO (en ASR no es habitual). Tampoco describe innovaciones adicionales aparte del LoRA y la posterior exportacion a CTranslate2 para el despliegue con `faster-whisper`.

## Capacidades
- Transcripcion automatica del habla en bengali, hindi, ingles y habla mixta hindi-ingles (hinglish).
- Deteccion automatica de idioma, evaluada explicitamente en el conjunto de 500 clips.
- Salida con marcas de tiempo y tarea de traduccion a traves de la API estandar de Whisper en `transformers` (`generate_kwargs={"task": ...}`).
- Uso como etapa ASR de un pipeline de dictado en dos fases (transcripcion y luego limpieza del texto con un LLM).
- Integracion con la API `pipeline("automatic-speech-recognition")` de Hugging Face Transformers, con `dtype=torch.float16` y dispositivo `cuda`.
- Compatibilidad con `faster-whisper` mediante el repositorio derivado de CTranslate2.
- No dispone de soporte de tool calling, agentes, vision ni audio generativo: es exclusivamente ASR.

## Casos de uso
- Dictado local con transcripcion en hinglish: el modelo detecta automaticamente el cambio entre hindi e ingles dentro de una misma frase, lo que permite dictar notas mezclando ambos idiomas y enviar el texto a un paso de limpieza posterior.
- Subtitulado de videos en hindi o bengali con opcion de traduccion al ingles usando la tarea `translate` de Whisper.
- Transcripcion de reuniones con participantes que hablan ingles e hindi: la deteccion automatica de idioma evita configurar manualmente el idioma por segmento.
- Atencion al cliente en centros de llamadas de India: con 1,6 GB de pesos y exportacion a CTranslate2, se puede desplegar en un contenedor con GPU modesta o incluso CPU para transcribir llamadas y alimentar analitica de calidad.
- Aplicaciones de accesibilidad y reconocimiento de voz para hablantes de bengali: la reduccion del WER del 104,37 % al 47,76 % en bengali hace viable el subtitulado asistido y el dictado con revision humana.
- Generacion de conjuntos de datos etiquetados a partir de audio: sirve para pre-etiquetar corpus multilingues antes de una revision humana, dado el CER del 15,64 % global.
- Integracion en un pipeline de agentes de voz: como etapa ASR de un asistente, la salida alimenta un LLM de razonamiento o de limpieza de dictado sin salir del entorno local.

## Benchmarks y rendimiento

Conjunto de evaluacion de 500 clips con deteccion automatica de idioma:

| Idioma | WER base | WER SpeakOP | Delta WER | CER base | CER SpeakOP |
|---|---|---|---|---|---|
| Bengali | 104,37 % | 47,76 % | -56,61 % | 82,85 % | 25,23 % |
| Hinglish | 39,16 % | 26,73 % | -12,43 % | 27,76 % | 17,79 % |
| Hindi | 46,09 % | 25,06 % | -21,03 % | 26,78 % | 11,29 % |
| Ingles | 5,30 % | 4,88 % | -0,42 % | 2,91 % | 2,34 % |
| Global | 49,34 % | 27,20 % | -22,14 % | 37,68 % | 15,64 % |

La model card no incluye comparacion con otros modelos externos ni resultados en MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware
- El modelo base tiene unos 809 M de parametros; en `float16` los pesos ocupan aproximadamente 1,6 GB, de modo que la inferencia necesita unos 2 GB de VRAM si se procesa audio por lotes pequenos.
- En `float32` (unos 3,2 GB de pesos) el margen recomendado es de 4 a 6 GB de VRAM.
- Cabe con holgura en GPU de consumo: RTX 3060 (12 GB), RTX 4060, RTX 4090 y similares; tambien en tarjetas con 4 GB como la GTX 1650 en `float16`.
- En GPU de centro de datos (A100, H100, L4) es preferible usar la exportacion a CTranslate2 para mayor throughput, aunque no se publican cifras de latencia ni de tiempo real.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), `faster-whisper` con el repositorio CT2 enlazado, y servidores compatibles con modelos Whisper como WhisperX o TGI en su soporte ASR.
- No hay datos publicados de latencia ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas relevantes | Licencia | Resultados reportados |
|---|---|---|---|---|---|
| SpeakOP-Whisper-Turbo-BN-HI-EN | 808,9 M | ventana Whisper de 30 s por segmento | bn, hi, en, hinglish | MIT | WER global 27,20 % en su eval de 500 clips |
| openai/whisper-large-v3-turbo (base) | 809 M | ventana Whisper de 30 s | multilingue | MIT | WER global 49,34 % en el mismo eval |
| openai/whisper-large-v3 | 1,55 B | ventana Whisper de 30 s | multilingue | MIT | no disponible en la informacion |
| Whisper small/medium | 244 M / 769 M | ventana Whisper de 30 s | multilingue | MIT | no disponible en la informacion |

La comparacion con whisker-large-v3 o los modelos de Google y Meta para ASR indoario no puede hacerse con datos: el autor solo reporta la mejora frente a su propio modelo base y en su propio conjunto de 500 clips.

## Limitaciones y advertencias
- El WER absoluto en bengali (47,76 %) y en hinglish (26,73 %) sigue siendo alto para uso en produccion sin revision humana.
- El conjunto de evaluacion (500 clips) y los cuatro idiomas cubiertos son de elaboracion propia; no hay evaluacion con corpus estandar como Common Voice o FLEURS en el modelo publicado.
- Los datos de entrenamiento se limitan a FLEURS (`bn_in`, `hi_in`, `en_us`) y Hinglish; la cobertura de acentos, ruido y dominios es desconocida.
- No se documentan sesgos, pero el uso exclusivo de grabaciones de FLEURS (lectura de frases) puede degradar el rendimiento en habla espontanea.
- Riesgo de alucinacion en segmentos con silencio o musica, comportamiento conocido de la familia Whisper; se recomienda usar deteccion de actividad de voz y umbrales de confianza.
- No hay informacion sobre el uso comercial mas alla de la licencia MIT del modelo y del base; la receta de entrenamiento LoRA no se detalla.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es un modelo recien publicado, sin validacion externa ni mantenimiento conocido.
- Existe un riesgo de que las cuantizaciones de terceros no conserven las mejoras del LoRA si se aplican sobre el modelo base en lugar de sobre este repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN
- Exportacion CTranslate2 (`faster-whisper`): https://huggingface.co/sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2
- Modelo de limpieza de dictado (etapa 2): https://huggingface.co/sudiptaroy07/SpeakOP-Cleaner-2B-GGUF
- Perfil del autor: https://huggingface.co/sudiptaroy07
- Modelo base: `openai/whisper-large-v3-turbo` (no se incluye URL en la informacion proporcionada)
