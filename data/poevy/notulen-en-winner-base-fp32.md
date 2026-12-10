# poevy/notulen-en-winner-base-fp32

## Resumen

Notulen-en-winner-base-fp32 es un modelo de reconocimiento automático del habla (ASR) en inglés derivado de openai/whisper-base.en, publicado por el usuario poevy. Se distribuye como un artefacto ONNX en precisión FP32, pensado para despliegue en CPU y en navegador mediante WebAssembly, sin depender de una API de inferencia alojada. El modelo está especializado en la transcripción del hablante principal de una conversación, tratando las voces solapadas de menor volumen como interferencia y no como un segundo objetivo de transcripción.

El ajuste fino se realizó sobre datos de las corpora AMI (reuniones) y LibriSpeech, con ruido sintético procedente de MUSAN. El autor lo describe como un "candidato guardado" dentro de un experimento, con un protocolo de selección documentado en un fichero de procedencia (experiment_provenance.json) que no forma parte de la información aquí disponible. No se han publicado métricas de rendimiento en la model card.

Por su tamaño (base de Whisper, en torno a 74 millones de parámetros) y su formato ONNX, el modelo es adecuado para transcripción ligera en entornos sin GPU, aunque presenta limitaciones explícitas: solo inglés, solo hablante principal y evaluación restringida a un conjunto reducido de hablantes de AMI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (derivado de openai/whisper-base.en) |
| Parametros totales | no disponible (arquitectura base de Whisper, aproximadamente 74 M según el modelo original) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | FP32 (el artefacto publicado); no se documentan otras variantes |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (pesos y software); los datasets de entrenamiento requieren atribución adicional |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-base.en, un transformer encoder-decoder con atención estándar diseñado para transcripción de audio en ventanas de 30 segundos. El ajuste fino se realizó sobre el corpus AMI (reuniones con anotaciones del hablante principal) y LibriSpeech (audio de lectura), incorporando ruido sintético de MUSAN para aumentar la robustez frente a interferencias. El objetivo declarado es la transcripción del hablante principal, tratando el habla solapada de menor volumen como ruido de fondo.

El autor indica que el protocolo de entrenamiento, los límites y las métricas se documentan en un fichero de procedencia externo (experiment_provenance.json), no incluido en la información disponible. También advierte de que no se realizó selección de modelo basada en el conjunto de test y de que existe un solapamiento desconocido con los datos de preentrenamiento de Whisper. La evaluación se limitó a un conjunto reducido de hablantes retenidos de AMI (AMI16) con audio de tipo headset-mix.

## Capacidades

- Transcripción de voz a texto en inglés (automatic-speech-recognition).
- Especialización en el hablante principal de una conversación o reunión.
- Tratamiento del habla solapada de menor volumen como interferencia, no como objetivo de transcripción.
- Despliegue en CPU y en navegador mediante ONNX y WebAssembly.
- Inferencia local sin API alojada.
- No se documentan capacidades de traducción, etiquetado de hablantes, tool calling ni razonamiento multi-paso; la model card indica que la traducción y las etiquetas de hablante son objetivos separados.

## Casos de uso

- Transcripción de reuniones en el navegador: el formato ONNX FP32 permite ejecutar la inferencia en WebAssembly del lado del cliente, sin enviar audio a un servidor, adecuado para aplicaciones de actas o notas en entornos con requisitos de privacidad.
- Subtitulado ligero en CPU: al ser un modelo base de Whisper, puede generar transcripciones en tiempo casi real en servidores sin GPU para contenido en inglés de un único hablante dominante.
- Procesamiento por lotes de audio de lectura: el ajuste con LibriSpeech lo hace utilizable para transcribir audiolibros, pódcast o grabaciones de voz única en inglés.
- Anotación de reuniones con hablante principal: útil cuando solo interesa la voz del moderador o ponente y el resto se considera ruido de fondo.
- Prototipado de pipelines ASR en local: sirve como componente de referencia para comparar con otros modelos antes de escalar a infraestructura con GPU.
- Aplicaciones de accesibilidad offline: transcripción en dispositivos sin conexión ni acelerador hardware, gracias a la inferencia en CPU/WASM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el artefacto FP32 ONNX, diseñado para CPU; en GPU, un modelo base de Whisper en FP32 ocupa del orden de 0,3 GB de pesos, aunque el dato exacto para este artefacto no está disponible.
- GPU recomendadas: no se especifican; el autor orienta el despliegue a CPU y navegador.
- Cabe en GPU de consumo: sí, por el tamaño reducido de la arquitectura base, aunque no se documenta el rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (CPU y WebAssembly en navegador); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| poevy/notulen-en-winner-base-fp32 | ~74 M (base Whisper) | ventanas de 30 s (no confirmado en la ficha) | inglés | MIT | ONNX FP32 |
| openai/whisper-base.en | ~74 M | ventanas de 30 s | inglés | MIT | PyTorch, safetensors, etc. |
| openai/whisper-small.en | ~244 M | ventanas de 30 s | inglés | MIT | PyTorch, safetensors, etc. |
| openai/whisper-tiny.en | ~39 M | ventanas de 30 s | inglés | MIT | PyTorch, safetensors, etc. |

No se dispone de datos de rendimiento comparativo para este artefacto concreto; la comparación se limita a tamaño, licencia y formato.

## Limitaciones y advertencias

- Solo transcribe al hablante principal; el habla solapada de menor volumen se trata como interferencia.
- No hay garantía de funcionamiento con voces solapadas de igual volumen.
- Evaluación limitada a un conjunto reducido de hablantes retenidos de AMI (AMI16) y audio headset-mix.
- Posible solapamiento desconocido con los datos de preentrenamiento de Whisper, lo que puede inflar el rendimiento observado.
- El ruido sintético de MUSAN no garantiza robustez frente a ruido real del mundo.
- Solo inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a los modelos Whisper en audio ambiguo o silencioso.
- La licencia MIT de los pesos no sustituye la atribución requerida a los datasets originales (AMI, LibriSpeech, MUSAN).
- No se publican métricas ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Sin API de inferencia alojada; requiere despliegue propio.

## Enlaces

- Hugging Face: https://huggingface.co/poevy/notulen-en-winner-base-fp32
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Licencia del corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/license.shtml
- LibriSpeech (OpenSLR): https://openslr.org/12
