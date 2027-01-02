# Saystroke/moonshine-streaming-small-gguf

## Resumen

Moonshine Streaming Small es un modelo de reconocimiento automático del habla (ASR) orientado a transcripción en vivo, desarrollado originalmente por UsefulSensors y redistribuido aquí en formato GGUF por Saystroke para su uso con el motor transcribe.cpp. Con aproximadamente 140 millones de parámetros, está diseñado para ejecutar transcripción local en el propio equipo del usuario, mostrando texto parcial mientras la persona habla en lugar de esperar al final de la frase.

La versión publicada en este repositorio es una conversión a GGUF Q8_0 de unos 198,5 MB en disco, pensada para integrarse en la aplicación Saystroke, que permite descargar el modelo y usarlo sin salir del entorno local. Está especializado en inglés (código de idioma `en`) y declara un error de palabra del 2,54 % en LibriSpeech test-clean, una métrica competitiva para un modelo de su tamaño en tareas de dictado y subtitulado de baja latencia.

Su relevancia actual radica en que cubre el hueco de ASR en streaming ligero y ejecutable en CPU o GPU modesta, evitando depender de APIs en la nube para aplicaciones de voz en tiempo real como notas de voz, subtítulos o asistentes de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 140.135.225 (aprox. 140 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Runtime | transcribe.cpp |
| Tamano en disco | 198,5 MB (aprox. 0,2 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención, encoder/decoder ni estrategia de streaming). Se sabe únicamente que es un modelo de reconocimiento automático del habla con unos 140 millones de parámetros, optimizado para transcripción con salida parcial incremental y distribuido en formato GGUF Q8_0.

Respecto al entrenamiento, la model card no aporta datos sobre número de tokens, composición del corpus, técnicas de ajuste (RLHF/DPO) ni innovaciones técnicas específicas. La conversión GGUF procede del repositorio de Handy (handy-computer/moonshine-streaming-small-gguf) sobre el modelo original UsefulSensors/moonshine-streaming-small, y se redistribuye sin cambios, verificable mediante el hash SHA-256 `d03670f69629b649085d0f44a63d97668b4119117cc9611a4e4ad94341713dfc`.

## Capacidades

- Reconocimiento automático del habla en inglés con salida incremental (texto parcial mientras se habla).
- Transcripción en streaming de baja latencia, adecuada para dictado en tiempo real.
- Inferencia completamente local, sin envío de audio a servicios externos.
- Ejecución mediante el motor transcribe.cpp consumiendo archivos GGUF.
- Integración directa con la aplicación Saystroke para descarga y uso del modelo.
- Especialización en un único idioma (inglés), sin soporte multilingüe declarado.
- No se declaran capacidades de traducción, diarización de hablantes, puntuación avanzada ni tool calling.

## Casos de uso

- Dictado en tiempo real en editores de texto: el modelo emite texto parcial mientras el usuario habla, lo que permite escribir documentos sin esperar a la finalización de cada frase. Encaja por su latencia de streaming y su tamaño reducido en disco (198,5 MB).
- Subtitulado de vídeos y reuniones: al generar transcripciones incrementales, puede alimentar sistemas de subtítulos en directo o generar transcripciones con marca de tiempo aproximada para reuniones grabadas en inglés.
- Asistentes de voz de escritorio: integrado en una aplicación local (por ejemplo, Saystroke), sirve como capa ASR que convierte comandos de voz en texto para su posterior procesamiento, sin salir del equipo.
- Notas de voz transcritas localmente: el usuario graba una nota y el modelo la convierte en texto en su propia máquina, útil en contextos con requisitos de privacidad (sanidad, legal, datos personales).
- Automatización de accesibilidad: generación de subtítulos en tiempo real para personas con discapacidad auditiva en aplicaciones de videollamada o reproducción de medios en inglés.
- Pipelines de generación de contenido: transcripción masiva de grabaciones en inglés (podcasts, entrevistas) con un modelo ligero que se puede ejecutar en CPU y que consume poca memoria, reduciendo costes frente a APIs de ASR.
- Pruebas de integración con transcribe.cpp: sirve como modelo de referencia para validar el runtime y la carga de GGUF Q8_0 en entornos de desarrollo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al error de palabra (word error rate, WER) sobre LibriSpeech test-clean, medidos upstream para esta cuantización. Saystroke indica explícitamente que no ha reproducido de forma independiente estas puntuaciones.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,54 % |

No se han publicado otros resultados de benchmarks (por ejemplo, LibriSpeech test-other, Common Voice u otros conjuntos) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 198,5 MB en Q8_0; en memoria, el runtime y los buffers de audio añaden un consumo adicional no especificado en la model card.
- Cabe en cualquier GPU de consumo actual, e incluso en sistemas sin GPU gracias a transcribe.cpp (runtime orientado a inferencia local ligera).
- GPU recomendadas: al ser un modelo de 140 M de parámetros, no requiere aceleradoras de gama alta (A100/H100 no son necesarias); se comentan más bien entornos de escritorio con GPU integrada o discreta de gama baja (por ejemplo, iGPU o GPUs de 4-8 GB) o CPU multinúcleo.
- Opciones de despliegue: transcribe.cpp y la aplicación Saystroke. No se menciona soporte explícito en vLLM, llama.cpp, Ollama o TGI, que no están planteados para este tipo de modelo ASR.
- Latencia y throughput: no se proporcionan métricas concretas de latencia, RTF ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de información suficiente en los datos proporcionados para establecer una comparativa con modelos de la misma categoría. Las alternativas como Whisper (tamaños tiny/base/small) son de categoría comparable en ASR en inglés y ligeros de ejecución local, pero no se han aportado cifras de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible, por lo que no se puede elaborar una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Streaming Small (GGUF Q8_0) | 140 M | no disponible | WER 2,54 % en LibriSpeech test-clean | MIT | Hugging Face (Saystroke) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); el uso en castellano u otros idiomas no está contemplado y degradaría la calidad.
- No se documenta la arquitectura ni la composición del entrenamiento, lo que dificulta evaluar riesgos de sesgo lingüístico, acento o dominio.
- Como cualquier modelo ASR, puede producir errores en condiciones de ruido, acentos marcados, nombres propios, números o jerga técnica.
- La métrica WER de 2,54 % proviene de mediciones upstream y no ha sido verificada de forma independiente por Saystroke; conviene reproducirla con el conjunto de datos real del caso de uso.
- La licencia del modelo es MIT, pero la model card advierte de que el modelo tiene su propia licencia, distinta de la de la aplicación Saystroke (también MIT); revisar los archivos LICENSE y NOTICE del repositorio antes de un uso comercial.
- La model card no menciona funcionalidades de diarización, puntuación automática, marcas de tiempo ni normalización de texto; verificar su comportamiento antes de usarlo en producción para subtitulado o actas.
- El tamaño de descarga (198,5 MB) no incluye la memoria del motor ni los buffers de audio, por lo que el consumo real en ejecución será mayor.
- No se proporcionan métricas de latencia o throughput; en aplicaciones de streaming en tiempo real conviene medir el RTF en el hardware objetivo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Saystroke/moonshine-streaming-small-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-streaming-small-gguf/resolve/main/moonshine-streaming-small-Q8_0.gguf
- Licencia: https://huggingface.co/Saystroke/moonshine-streaming-small-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-streaming-small-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base (UsefulSensors): https://huggingface.co/UsefulSensors/moonshine-streaming-small
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/moonshine-streaming-small-gguf/blob/41444173ed8210852a883e046fadcfba3e7bfbae/README.md
