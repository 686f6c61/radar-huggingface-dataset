# samuelolubukun/moonshine-tiny-yoruba-openbible

## Resumen

Moonshine-Tiny Yoruba (OpenBible Fine-Tune) es un ajuste fino del modelo de reconocimiento automatico del habla UsefulSensors/moonshine-tiny, desarrollado por el usuario samuelolubukun, orientado exclusivamente al yoruba (yo). Parte de una arquitectura encoder-decoder transformer de aproximadamente 27 millones de parametros y anade un vocabulario extendido con 29 tokens para la ortografia tonal y los caracteres con subpunto del yoruba (ẹ, ọ, ṣ y marcadores de tono alto, medio y bajo). El modelo resuelve un problema concreto: la escasez de sistemas ASR ligeros y desplegables en dispositivos con recursos limitados para lenguas africanas con ortografia tonal compleja.

El ajuste se realizo sobre el dataset multilingual-tts/open-bible en su configuracion yoruba, con unas 30.600 muestras de audio de 16 kHz grabadas en estudio, complementadas con un proceso de reparacion automatica de fronteras morfologicas y cliticos. El entrenamiento total fue de 7.000 pasos (5.000 de base mas 2.000 de refinamiento) en una NVIDIA A10G de 24 GB con precision mixta FP16. El resultado es un modelo muy compacto (repo de 0,1 GB) que reporta un WER del 37,37 % en la metrica neutralizada de diacriticos y tonos sobre 100 muestras de test no vistas.

Su relevancia actual radica en que demuestra que un modelo de menos de 30 millones de parametros puede adaptarse a una lengua tonal de bajos recursos manteniendo un tamano apto para inferencia en CPU o GPU de consumo. La licencia CC BY-NC-SA 4.0 restringe el uso comercial, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine de Useful Sensors) |
| Parametros totales | 27.097.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite conversiones habituales, no documentadas en esta ficha) |
| Idiomas soportados | Yoruba (yo) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Moonshine de Useful Sensors, un transformer encoder-decoder disenado para ASR con un coste computacional reducido respecto a Whisper en audios cortos. El checkpoint base es UsefulSensors/moonshine-tiny, de unos 27 millones de parametros. El ajuste fino amplia el tokenizer con 29 tokens especificos del yoruba, incluyendo vocales con subpunto (ẹ, ọ, ṣ), sus variantes con tono (ẹ́, ẹ̀, ọ́, ọ̀, ì, ò, ù, ń, ǹ), mayusculas correspondientes y un token de idioma `<|yo|>`. La entrada de audio se procesa a 16 kHz mono con extractor de caracteristicas mel.

El entrenamiento uso la configuracion yoruba de multilingual-tts/open-bible, con 30.612 segmentos WAV preprocesados a 16 kHz. Se realizaron 5.000 pasos de entrenamiento base y 2.000 pasos de refinamiento con learning rate 3e-5, batch efectivo de 16, precision FP16 y una A10G de 24 GB. La perdida de entropia cruzada descendio de 2,2140 en el paso 0 a 0,2540 en el paso 7.000. Un aspecto tecnico destacable es el proceso de reparacion ortografica: se detectaron artefactos de OCR y composicion tipografica en el texto de referencia (pronombres y cliticos pegados, como `taniọba`, y morfemas fragmentados, como `ọlọ́gbọ́ n`), que se corrigieron con expresiones regulares antes del refinamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en yoruba, unico idioma soportado.
- Transcripcion con preservacion de diacriticos tonales y caracteres con subpunto.
- Manejo de distinciones de tono alto, medio y bajo, relevantes para el significado lexico en yoruba.
- Salida con fronteras de palabra gramaticales tras el refinamiento de cliticos y morfemas.
- Decodificacion por beam search configurable (num_beams=5, repetition_penalty=1.05, length_penalty=1.0, no_repeat_ngram_size=4 en la evaluacion reportada).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada mas alla del propio ASR, ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de sermon y contenido religioso: el modelo se entreno sobre audio de la Open Bible en yoruba, por lo que es adecuado para transcribir grabaciones de lectura biblica y predicacion con vocabulario y prosodia similares.
- Subtitulado de archivos de audio historicos en yoruba: su tamano reducido permite procesar lotes grandes en una sola GPU o incluso en CPU, facilitando la generacion de subtitulos para archivos de audio y video.
- Digitalizacion de archivos orales: bibliotecas y archivos de audio en yoruba pueden convertirse a texto buscable con un modelo que cabe en 0,1 GB de repositorio y se ejecuta en hardware modesto.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para experimentos de adaptacion de lenguas tonales, con curvas de entrenamiento y metricas documentadas.
- Prototipado de asistentes de voz en yoruba: al ser un modelo ligero, puede integrarse en prototipos de dictado o busqueda por voz en entornos con GPU de consumo.
- Evaluacion de normalizacion ortografica: las tres metricas reportadas (raw, clean y neutralizada) permiten comparar el impacto de la normalizacion de diacriticos en sistemas de evaluacion de ASR para lenguas africanas.
- Educacion y aprendizaje de la ortografia tonal: la preservacion de tonos y subpuntos permite usar las transcripciones como material de referencia ortografica, siempre con revision humana.

## Benchmarks y rendimiento

Evaluacion sobre 100 muestras de test no vistas, de hablantes y capitulos no vistos, con beam search (num_beams=5, repetition_penalty=1.05, length_penalty=1.0, no_repeat_ngram_size=4):

| Metrica | Raw / Verbatim | Clean / Standardized | Diacritic & Tone-Neutralized |
|---|---|---|---|
| WER | 53,25 % | 41,20 % | 37,37 % |
| CER | 21,32 % | 17,46 % | 14,83 % |
| Alucinaciones de cita | 0 % | 0 % | 0 % |

La variante neutralizada aplica descomposicion NFD y elimina marcas diacriticas combinantes (categoria Unicode Mn), neutralizando tanto tonos como subpuntos. La variante clean pasa a minusculas, elimina puntuacion y colapsa espacios conservando diacriticos. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para los 27 millones de parametros, mas el overhead del runtime; cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una NVIDIA A10G de 24 GB, pero la inferencia no requiere ese nivel.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien es viable en CPU para cargas por lotes.
- Opciones de despliegue: pipeline de Transformers (`automatic-speech-recognition`) con los ficheros del repositorio (model.safetensors, config.json, tokenizer.json, preprocessor_config.json, generation_config.json). No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| moonshine-tiny-yoruba-openbible | 27,1 M | no disponible | Yoruba | CC BY-NC-SA 4.0 | WER 37,37 % neutralizado en test propio |
| UsefulSensors/moonshine-tiny (base) | ~27 M | no disponible | Ingles principalmente | no disponible en esta ficha | Modelo base sin adaptacion al yoruba |
| Whisper tiny | ~39 M | 30 s de audio | Multilingue (incluye yoruba) | MIT | Referencia comun para ASR ligero; sin metricas comparables en esta ficha |

No se dispone de resultados de benchmarks de los modelos alternativos sobre el mismo conjunto de test, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- El WER crudo del 53,25 % es alto para estandares de produccion; solo la metrica neutralizada de diacriticos y tonos baja al 37,37 %, lo que indica sensibilidad a la ortografia tonal.
- Entrenado exclusivamente con audio de la Open Bible en yoruba: el dominio, el estilo de locucion y la calidad de estudio pueden no generalizar a audio espontaneo, ruidoso o con acentos distintos.
- El vocabulario y el sesgo tematico estan dominados por texto biblico, lo que puede degradar el rendimiento en vocabulario cotidiano o tecnico.
- Riesgo de alucinacion: el autor reporta 0 % de alucinaciones de cita en su test, pero no se documenta una evaluacion independiente; en ASR de bajos recursos la generacion de texto no presente en el audio es un riesgo conocido.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- Solo soporta yoruba; no es multilingue.
- El modelo base figura como UsefulSensors/moonshine-tiny en la model card y como moonshine-ai/moonshine-tiny en los metadatos de Hugging Face; conviene verificar la procedencia exacta de los pesos antes de un uso critico.
- Sin datos publicados de latencia, throughput ni comportamiento con cuantizacion, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/moonshine-tiny-yoruba-openbible
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/multilingual-tts/open-bible
