# OmkarVahile/hohe-asr-amharic-w2v-bert-int8-onnx

## Resumen

Hohe ASR Amharic (w2v-BERT 2.0 INT8 ONNX para sherpa-onnx) es una exportación cuantizada a INT8 en formato ONNX del modelo `snapwre/hohe-asr-amharic`, un sistema de reconocimiento automático del habla (ASR) especializado en amárico. Lo publica el usuario OmkarVahile y está pensado para su uso en inferencia offline en Android y escritorio mediante el runtime `sherpa-onnx` (versión 2.0.3 o superior, con soporte para `w2v-bert-ctc`).

El modelo resuelve la transcripción de audio en amárico (código de idioma `am`) sin conexión, empaquetando los pesos en un único `model.int8.onnx` de unos 877 MB junto con el vocabulario `tokens.txt`. Su relevancia práctica radica en que permite ejecutar un modelo de la familia w2v-BERT 2.0 en dispositivos con recursos limitados, algo poco común para un reconocedor de una lengua etiópica con alfabeto ge'ez.

La ficha se centra en la versión cuantizada publicada; el modelo original, sus datos de entrenamiento y su desarrollo corresponden al repositorio `snapwre/hohe-asr-amharic`, del que esta exportación hereda la licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (transformer, exportación CTC `w2v-bert-ctc` para sherpa-onnx) |
| Parametros totales | No disponible de forma explícita; el checkpoint INT8 ocupa 876.743.497 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (formato ONNX cuantizado) |
| Idiomas soportados | Amárico (`am`) |
| Licencia | CC-BY-4.0 (heredada de `snapwre/hohe-asr-amharic`) |
| Formato de pesos | ONNX (`model.int8.onnx`) + `tokens.txt`; runtime sherpa-onnx >= 2.0.3 |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia **w2v-BERT 2.0**, un codificador auto-supervisado basado en transformer que combina objetivos de modelado enmascarado de voz y de predicción contrastiva. Sobre ese codificador se ha entrenado una cabeza de reconocimiento en modo CTC, ya que la exportación se distribuye como pipeline `w2v-bert-ctc` de `sherpa-onnx`. La versión publicada es una conversión a INT8 en ONNX del checkpoint original `snapwre/hohe-asr-amharic` (commit `217712df448adc0956b2d1b3f13bc30466c8733b`), lo que reduce el tamaño y facilita la inferencia CPU/móvil.

No se detallan en la información disponible los datos de entrenamiento: no consta el volumen de audio en horas, la composición del dataset, ni si hubo técnicas de ajuste como RLHF o DPO. Tampoco hay información sobre técnicas de decodificación especulativa. Un detalle operativo sí está documentado: el checkpoint emite de forma literal la etiqueta `[AMH]` al inicio de las transcripciones, por lo que debe eliminarse en un paso de posprocesado.

## Capacidades

- Reconocimiento automático del habla en amárico, con salida en alfabeto etiópico (ge'ez).
- Transcripción offline sin necesidad de conexión a red, integrable en aplicaciones Android y escritorio.
- Pipeline CTC (`w2v-bert-ctc`) compatible con `sherpa-onnx >= 2.0.3`.
- Inferencia cuantizada en INT8 para reducir huella de memoria y permitir ejecución en CPU.
- Verificado sobre el conjunto FLEURS en amárico con una tasa de acierto de escritura etiópica del 99,93 %.
- No se documentan capacidades de identificación de idioma, diarización, puntuación automática, traducción ni tool calling.

## Casos de uso

- **Transcripción offline en aplicaciones Android:** el modelo se integra en la app Phravia (VoiceFlow-Android) mediante `sherpa-onnx` para dictado y subtitulado en amárico sin red, aprovechando el formato ONNX INT8 de ~877 MB.
- **Dictado de voz en escritorio:** con `sherpa-onnx` en Linux/macOS/Windows se pueden construir herramientas de dictado para texto en amárico en equipos sin GPU.
- **Subtitulado de contenido audiovisual en amárico:** procesar grabaciones o emisiones para generar transcripciones que ayuden en la accesibilidad o en archivos de medios.
- **Procesado por lotes de audio para documentación:** transcribir entrevistas, llamadas o audios de campo en amárico con una tasa de error verificada de 20,48 % WER en FLEURS, útil como primera pasada que después se revisa.
- **Asistentes de voz para entornos con baja conectividad:** al funcionar completamente offline, puede alimentar comandos y consultas de voz en zonas con cobertura limitada.
- **Investigación en ASR de lenguas de bajos recursos:** sirve como línea base reproducible para comparar cuantización INT8 frente al modelo original en tareas de amárico.
- **Automatización de atención al cliente en amárico:** el modelo puede integrarse en plataformas de contact center para transcribir llamadas y alimentar un sistema de búsqueda o análisis posterior.

## Benchmarks y rendimiento

Los únicos datos publicados que aparecen en la model card corresponden a la evaluación del export INT8 sobre FLEURS en amárico (516 clips):

| Conjunto | Muestras | WER | CER | Coincidencia de escritura etiópica |
|---|---|---|---|---|
| FLEURS (`am`) | 516 clips | 20,48 % | 7,23 % | 99,93 % |

No se han publicado en la información disponible resultados comparativos con otros modelos para MMLU, HumanEval, GSM8K u otras tareas no correspondientes a ASR.

## Requisitos de hardware

- **Memoria:** el archivo principal `model.int8.onnx` ocupa 876.743.497 bytes (~836 MiB). La VRAM/RAM necesaria para inferencia dependerá del runtime y del tamaño de la ventana de audio, pero se sitúa en el orden de 1-2 GB.
- **GPU:** al tratarse de un export ONNX para `sherpa-onnx`, el modo habitual es CPU; no se indica compatibilidad específica con CUDA, A100, H100 ni RTX 4090.
- **Consumer GPU:** no se documenta una ruta GPU de consumo; está orientado a CPU en móvil y escritorio.
- **Opciones de despliegue:** `sherpa-onnx` (versión 2.0.3 o superior, validado con 2.0.4) como runtime principal. No hay referencias en la información disponible a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa detallada frente a modelos equivalentes en la información proporcionada. Como referencia estructural, este modelo se puede enmarcar frente a otras familias de ASR basadas en transformers (p. ej. Whisper o MMS de Meta), pero no hay en la información disponible cifras de parámetros, contexto o benchmarks de esos modelos para hacer una comparación cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Benchmark ASR am (WER) | Disponibilidad |
|---|---|---|---|---|---|
| Hohe ASR Amharic (w2v-BERT 2.0 INT8 ONNX) | No disponible; checkpoint INT8 de ~877 MB | No disponible | CC-BY-4.0 | 20,48 % en FLEURS | Público en Hugging Face |
| Modelos comparables (Whisper, MMS) | No disponible | No disponible | Debian variable; no consta en la información | No disponible | No disponible |

## Limitaciones y advertencias

- **Idioma único:** el modelo solo está entrenado para amárico (`am`); su uso en otras lenguas etiópicas u otros idiomas no está verificado.
- **Etiqueta `[AMH]` inicial:** el checkpoint emite la etiqueta literal al comienzo de cada transcripción; es imprescindible eliminarla en postprocesado para evitar ruido en la salida.
- **Error de reconocimiento:** el 20,48 % WER en FLEURS indica que, según el tipo de aplicación, puede necesitar revisión humana.
- **Sin benchmarks ajenos a ASR:** no hay datos de robustez ante dominio, ruido, acentos o audio telefónico.
- **Riesgo de alucinación:** como todo sistema ASR, puede generar transcripciones plausibles pero incorrectas en pasajes ambiguos o con ruido; no se documenta un mecanismo de confianza.
- **Licencia CC-BY-4.0:** permite uso comercial con atribución obligatoria a `snapwre/hohe-asr-amharic`; conviene conservar el aviso de licencia en la redistribución.
- **Compatibilidad:** el pipeline requiere `sherpa-onnx >= 2.0.3` con soporte `w2v-bert-ctc`; versiones anteriores no son compatibles.
- **Sin información de sesgos:** no se han publicado análisis de sesgo sobre el modelo.
- **Tamaño del repo:** 0,9 GB, relevante para distribuir en aplicaciones móviles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmkarVahile/hohe-asr-amharic-w2v-bert-int8-onnx
- Modelo base: https://huggingface.co/snapwre/hohe-asr-amharic
- Commit de referencia: `217712df448adc0956b2d1b3f13bc30466c8733b`
- Aplicación Phravia (VoiceFlow-Android): https://github.com/Omkar-glitch/VoiceFlow-Android
- Runtime sherpa-onnx: no se proporciona URL en la información disponible; referencia a `sherpa-onnx >= 2.0.3`
