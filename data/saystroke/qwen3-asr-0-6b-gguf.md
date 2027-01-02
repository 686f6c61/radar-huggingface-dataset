# Saystroke/qwen3-asr-0.6b-gguf

## Resumen

Qwen3-ASR 0.6B en formato GGUF es una conversión cuantizada del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, redistribuida sin cambios por el usuario Saystroke dentro de su catálogo de modelos de voz para la aplicación Saystroke. El modelo resuelve la transcripción de audio a texto en local, con detección automática de idioma y cobertura de 30 códigos de idioma que incluyen chino, inglés, cantonés, arabe, espanol y otras lenguas europeas y asiaticas.

La relevancia de esta distribución radica en el formato: un único archivo GGUF de cuantización Q8_0 de 850,4 MB (el repositorio ocupa 0,9 GB) que puede ejecutarse mediante el runtime transcribe.cpp en el propio ordenador del usuario, sin depender de servicios en la nube. El modelo base tiene 782.452.240 parametros segun los metadatos del Hub y se distribuye bajo licencia Apache-2.0.

Se trata, por tanto, de una pieza orientada a la inferencia local de bajo coste en dispositivos de consumo, no de un modelo entrenado por Saystroke: la ficha refleja una conversión de terceros construida sobre el trabajo previo de handy-computer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de reconocimiento del habla de Qwen; la model card no detalla la arquitectura interna) |
| Parametros totales | 782.452.240 (782M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (formato GGUF) |
| Idiomas soportados | 30 codigos: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3-ASR-0.6B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen/Qwen3-ASR-0.6B: la model card de esta distribucion solo indica que se trata de una conversion a GGUF en cuantizacion Q8_0 del modelo original, redistribuida sin cambios a partir de la conversion de handy-computer. No se detallan el tipo de red (transformer u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO.

Lo unico documentado sobre el proceso es la cadena de conversiones: Qwen/Qwen3-ASR-0.6B como origen, la conversion GGUF de handy-computer como paso intermedio y esta redistribucion de Saystroke, con el archivo `Qwen3-ASR-0.6B-Q8_0.gguf` verificado mediante el hash SHA-256 `f081b2d5e23bd669d92cc331d722a8a0681943b8e6f34b48996fd5c319b5acd8`. El runtime de ejecucion es transcribe.cpp.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) tras la grabacion, segun el flujo descrito por Saystroke.
- Deteccion automatica de idioma, listada explicitamente entre las caracteristicas del modelo.
- Soporte de 30 codigos de idioma: chino, ingles, cantonés, arabe, aleman, frances, espanol, portugues, indonesio, italiano, coreano, ruso, thai, vietnamita, japones, turco, hindi, malayo, neerlandes, sueco, danes, finlandes, polaco, checo, filipino, persa, griego, rumano, hungaro y macedonio.
- Inferencia local en el equipo del usuario mediante el runtime transcribe.cpp.
- Capacidad conversacional segun la etiqueta `conversational` del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking), vision o audio generativo: no disponible; el modelo es de audio a texto.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo convierte grabaciones a texto sin salir del equipo, gracias al formato GGUF ejecutado con transcribe.cpp y a su tamano reducido (850,4 MB en disco).
- Dictado y productividad personal en escritorio: la aplicacion Saystroke integra la descarga del modelo y la transcripcion al detener la grabacion, lo que permite dictar en el procesador de textos sin enviar audio a terceros.
- Subtitulado de contenidos en varios idiomas: la deteccion automatica de idioma y los 30 codigos soportados permiten generar transcripciones base en chino, ingles, espanol, arabe, hindi o japones antes de revisar los subtitulos.
- Archivo y busqueda de contenido audiovisual: transcripciones en texto de entrevistas, podcasts o clases para indexarlas y hacerlas consultables, con la ventaja de que el audio no abandona el equipo.
- Prototipado de pipelines ASR en investigacion: al ser un GGUF Q8_0 con el runtime transcribe.cpp, sirve para medir velocidad y calidad en hardware modesto antes de comprometerse con despliegues mayores.
- Atencion al cliente y registro de llamadas en entornos con requisitos de privacidad: la inferencia local evita el envio de grabaciones a servicios externos, un requisito habitual en sectores regulados.
- Accesibilidad: generacion de transcripciones para personas con dificultades auditivas en contenido grabado, aprovechando la cobertura multilingue del modelo.

## Benchmarks y rendimiento

La model card recoge una medicion de calidad procedente de la conversion upstream de handy-computer, que Saystroke declara no haber reproducido de forma independiente. El dato es la tasa de error de palabras (WER); valores mas bajos son mejores.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 2,11% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 850,4 MB en Q8_0; la model card advierte de que debe reservarse memoria adicional para el motor (transcribe.cpp) y para los buffers de audio. La cifra total de VRAM no esta publicada.
- GPU recomendadas: no disponible en la documentacion; al ejecutarse sobre transcribe.cpp en local, es de esperar que funcione en CPU y en GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano de pesos inferior a 1 GB, aunque no se indican modelos concretos de tarjeta.
- Opciones de despliegue: transcribe.cpp como runtime indicado por el autor y la aplicacion Saystroke como interfaz de descarga y uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de velocidad de transcripcion ni de tiempo real factor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/qwen3-asr-0.6b-gguf (esta distribucion) | 782M | No disponible | WER 2,11% en LibriSpeech test-clean (medicion upstream) | Apache-2.0 | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 782M | No disponible | No disponible en esta ficha | No disponible en esta ficha | Modelo base en Hugging Face |
| handy-computer/Qwen3-ASR-0.6B-gguf | No disponible | No disponible | WER 2,11% en LibriSpeech test-clean (fuente de la medicion citada) | No disponible en esta ficha | GGUF en Hugging Face |

En la informacion disponible no aparecen otros modelos de reconocimiento del habla de tamano comparable con datos verificables para comparar; la comparativa se limita a las tres variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al cubrir 30 idiomas, la calidad puede variar de forma notable entre ellos y no hay mediciones por idioma.
- Riesgo de alucinacion: el unico dato de calidad es un WER de 2,11% en un conjunto de prueba en ingles (LibriSpeech test-clean); no hay mediciones en espanol, chino ni en el resto de los idiomas declarados.
- El resultado de LibriSpeech proviene de la conversion upstream de handy-computer y Saystroke declara no haberlo reproducido de forma independiente.
- Limitaciones de contexto: la longitud de contexto no esta publicada, por lo que no puede garantizarse el comportamiento con audios muy largos.
- Licencia: los pesos se distribuyen bajo Apache-2.0, licencia independiente de la aplicacion Saystroke, que usa MIT; verificar los terminos del modelo base Qwen/Qwen3-ASR-0.6B antes de uso comercial en produccion.
- El modelo no registra descargas ni "likes" en el momento de la consulta y fue creado y actualizado el 2027-01-01, por lo que se trata de una publicacion reciente sin validacion de la comunidad.
- La model card no describe la arquitectura interna, los datos de entrenamiento ni el proceso de cuantizacion, lo que limita la evaluacion tecnica independiente.
- Al ser una redistribucion sin cambios, las limitaciones del modelo original se trasladan sin modificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saystroke/qwen3-asr-0.6b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversion upstream de handy-computer: https://huggingface.co/handy-computer/Qwen3-ASR-0.6B-gguf
- README de la conversion upstream (fuente de las mediciones): https://huggingface.co/handy-computer/Qwen3-ASR-0.6B-gguf/blob/e4e16599b900eb0cb36e524514756bb92eb092b7/README.md
- Descarga directa del GGUF: https://huggingface.co/Saystroke/qwen3-asr-0.6b-gguf/resolve/main/Qwen3-ASR-0.6B-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/qwen3-asr-0.6b-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/qwen3-asr-0.6b-gguf/blob/main/NOTICE
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
