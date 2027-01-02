# Saystroke/parakeet-ctc-0.6b-gguf

## Resumen

Parakeet CTC 0.6B en GGUF es una redistribución cuantizada del modelo de reconocimiento automático de voz (ASR) `nvidia/parakeet-ctc-0.6b`, publicada por el usuario Saystroke como parte de su catálogo de modelos de voz para la aplicación local Saystroke. Se trata de un modelo CTC (Connectionist Temporal Classification) de 608,8 millones de parámetros orientado a la transcripción de audio en inglés con marcas de tiempo, distribuido en un único archivo GGUF Q8_0 de 722,3 MB.

La relevancia de esta publicación radica en su formato y runtime: al estar empaquetado como GGUF, puede ejecutarse con el motor `transcribe.cpp` en local, sin necesidad de infraestructura cloud ni de GPUs de gran tamaño, y con un peso en disco inferior al del checkpoint original en precisión completa. En la práctica, está pensado para transcripción diferida ("transcription after recording"), es decir, procesar el audio una vez finalizada la grabación desde la aplicación de escritorio Saystroke.

Conviene subrayar que esta ficha describe una conversión de terceros y no el modelo original de NVIDIA: la cuantización concreta (Q8_0) proviene de una conversión previa de Handy, redistribuida sin cambios por Saystroke, con una verificación SHA-256 publicada. El modelo base es de NVIDIA y mantiene su propia licencia (CC BY 4.0), separada de la licencia MIT de la aplicación Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) para reconocimiento automatico de voz; arquitectura interna del backbone no disponible |
| Parametros totales | 608.848.897 (609 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (archivo `parakeet-ctc-0.6b-Q8_0.gguf`, 722,3 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema de ASR basado en CTC: en lugar de un decoder autorregresivo, predice etiquetas por fotograma y alinea la secuencia de salida con el audio mediante la regla de colapso de CTC, lo que le permite emitir transcripciones y timestamps sin un modelo de lenguaje externo. El audio de entrada se convierte en una secuencia de caractéres o subunidades de texto en una sola pasada, de ahí el enfoque "after recording" descrito por el publicador.

No se dispone de detalles sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset, ni si el modelo original de NVIDIA usó técnicas de ajuste como RLHF o DPO (conceptos, por otra parte, poco aplicables a un modelo CTC puro). Tampoco se documentan innovaciones técnicas específicas en esta conversión: el repositorio de Saystroke declara explícitamente que se trata de una redistribución sin cambios de la conversión GGUF de Handy sobre `nvidia/parakeet-ctc-0.6b`.

## Capacidades

- Recognimiento automático de voz (ASR) en inglés, con transcripción de audio grabado.
- Generación de marcas de tiempo (timestamps) junto con la transcripción.
- Ejecución local mediante el runtime `transcribe.cpp`, sin dependencia de servicios en la nube.
- Integración en la aplicación Saystroke: descarga del modelo desde el catálogo y uso directo tras detener la grabación.
- Formato GGUF apto para despliegue en entornos con memoria limitada (722,3 MB en disco para Q8_0).
- Soporte de un único idioma (inglés); no se documentan capacidades multilingües, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa la grabación una vez finalizada y devuelve texto con timestamps, lo que permite indexar y buscar segmentos concretos sin enviar audio a terceros.
- Subtitulado y etiquetado temporal de grabaciones: los timestamps generados por CTC permiten alinear texto y audio para generar subtítulos o marcas de capítulo.
- Dictado por voz en aplicaciones de escritorio: integrado en Saystroke, el usuario detiene la grabación y obtiene la transcripción en su propia máquina, con un peso de 722,3 MB en disco.
- Procesamiento batch de archivos de audio: al requerir solo 722,3 MB de pesos y un motor local, resulta adecuado para transcribir colas de grabaciones archivadas en un equipo sin GPU dedicada.
- Transcripción en entornos con privacidad o cumplimiento estricto: al ejecutarse en local con un runtime C++ (transcribe.cpp), evita la salida de audio hacia APIs externas, algo relevante en contextos sanitarios, legales o corporativos.
- Prototipado de pipelines de ASR para desarrolladores: el formato GGUF y la licencia CC BY 4.0 permiten experimentar e integrar el modelo en pruebas internas de calidad de transcripción en inglés con un coste de recursos bajo.

## Benchmarks y rendimiento

La model card publica una única medición de calidad para esta cuantización, tomada de las mediciones upstream (conversión de Handy), que Saystroke indica no haber reproducido de forma independiente:

| Evaluacion | Word error rate (WER) |
|---|---:|
| LibriSpeech test-clean | 1,87 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco hay mediciones publicadas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 722,3 MB en disco, y la model card advierte de que hay que reservar memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no especificadas por el autor. Es razonable esperar que un modelo de 609 M en Q8_0 funcione en GPUs de gama media o incluso en CPU, pero no hay datos publicados.
- Cabe en GPU de consumo: no hay confirmación explícita del autor, aunque el tamaño del archivo (722,3 MB) está dentro del rango de VRAM de cualquier GPU de consumo con más de 2 GB.
- Opciones de despliegue: runtime `transcribe.cpp` (según la model card) y la aplicación de escritorio Saystroke; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-ctc-0.6b-gguf | 609 M | no disponible | WER 1,87 % en LibriSpeech test-clean (Q8_0) | CC BY 4.0 | GGUF en Hugging Face (runtime transcribe.cpp) |
| nvidia/parakeet-ctc-0.6b (original) | ~609 M | no disponible | no disponible | CC BY 4.0 | Checkpoint original en Hugging Face |
| handy-computer/parakeet-ctc-0.6b-gguf (conversion de origen) | ~609 M | no disponible | WER 1,87 % en LibriSpeech test-clean | no disponible en la informacion proporcionada | GGUF en Hugging Face |

No se dispone de datos suficientes para comparar con otras familias de ASR (Whisper, Wav2Vec2, etc.) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo `language` del repositorio es `en`; no se documenta soporte para castellano u otros idiomas.
- No es un modelo de propósito general: es un sistema CTC de ASR y no admite generación de texto, razonamiento, tool calling ni agentes.
- Calidad medida en un único conjunto: el WER de 1,87 % corresponde a LibriSpeech test-clean, que suele ser un benchmark favorable; el autor advierte de que Saystroke no ha reproducido esas cifras.
- El autor declara que se trata de una redistribución sin cambios de la conversión de Handy; la única garantía de integridad es el hash SHA-256 publicado (`e47ae86c1b34dbaf054334592575c29aee7de3546e75d1f0ccee05904c5c49ae`).
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la model card recuerda que la licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke, por lo que hay que cumplir ambas.
- Disponibilidad temprana: el repositorio apareció el 1 de enero de 2027 con 0 descargas y 0 likes, por lo que no hay evidencia pública de uso ni de validación por la comunidad.
- No se documentan sesgos, tasas de alucinación ni limitaciones de audio (duración máxima, frecuencia de muestreo, ruido) en la información disponible; conviene validar estos extremos antes de usar el modelo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saystroke/parakeet-ctc-0.6b-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/parakeet-ctc-0.6b-gguf/resolve/main/parakeet-ctc-0.6b-Q8_0.gguf
- Licencia en el repositorio: https://huggingface.co/Saystroke/parakeet-ctc-0.6b-gguf/blob/main/LICENSE
- Créditos y avisos: https://huggingface.co/Saystroke/parakeet-ctc-0.6b-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del publicador: https://huggingface.co/Saystroke
- Modelo original: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Conversión GGUF de Handy (origen de esta redistribución): https://huggingface.co/handy-computer/parakeet-ctc-0.6b-gguf/blob/cdc56f0467ec675a9509a46ef2e83f4c9e49af94/README.md
