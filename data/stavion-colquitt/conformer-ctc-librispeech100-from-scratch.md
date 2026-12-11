# Stavion-Colquitt/conformer-ctc-librispeech100-from-scratch

## Resumen

Conformer-CTC from scratch es un sistema de reconocimiento automatico del habla (ASR) de 23,3 millones de parametros desarrollado por Stavion-Colquitt. Se trata de un encoder Conformer de 14 capas con cabeza CTC entrenado integramente desde cero sobre las 100 horas del subconjunto `train-clean-100` de LibriSpeech, sin pesos preentrenados, sin datos adicionales y sin modelo de lenguaje. El modelo esta pensado como una linea base reproducible y didactica, no como un competidor de sistemas de gran escala como Whisper.

La relevancia del modelo es metodologica: demuestra que es posible entrenar un reconocedor funcional en una unica GPU de consumo (RTX 4060) en aproximadamente 3,6 horas, con un pipeline documentado de principio a fin (tokenizador SentencePiece de 256 unidades, extraccion de features log-mel de 80 dimensiones, SpecAugment y decodificacion CTC voraz). El autor documenta explicitamente un primer intento fallido por falta de normalizacion de features, lo que aporta valor como referencia practica para quien aborde un proyecto similar.

El rendimiento es coherente con el regimen de entrenamiento: 12,86 % de WER en test-clean y 32,15 % en test-other. La brecha entre ambos conjuntos refleja que el modelo solo ha visto habla leida limpia de audiolibros. Su licencia MIT y su tamano reducido lo hacen adecuado para experimentacion, prototipado y como base para fine-tuning, no para produccion en dominios abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + cabeza CTC lineal |
| Parametros totales | 23.298.049 (23,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa utterances completas; entrenado con batches de hasta 180 s de audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico Conformer-CTC. La entrada es audio mono a 16 kHz convertido a log-mel de 80 dimensiones (ventana de 25 ms, hop de 10 ms) con normalizacion media/varianza por utterance. Un subsampling de dos capas Conv2d 3x3 con stride 2 reduce la secuencia temporal en un factor de 4. El encoder es el `Conformer` de torchaudio con 14 capas, `d_model` 256, 4 cabezas de atencion, FFN de 1.024 y kernel depthwise de 31. La salida es una capa lineal sobre 256 unidades SentencePiece mas el token blank de CTC (id 256). El tokenizador se entreno sobre las transcripciones de entrenamiento.

El entrenamiento uso LibriSpeech `train-clean-100` (28.539 utterances, 100,6 horas, CC BY 4.0). Se realizaron 40 epocas y 83.880 pasos con AdamW (betas 0,9/0,98, weight decay 0,01), learning rate pico de 5e-4 con 3.000 pasos de warmup y decaimiento coseno hasta 1e-5, clipping de gradiente de 5,0, dropout de 0,1 y autocast bf16. Se aplico SpecAugment (2 mascaras de frecuencia de hasta 27 bins y 2 mascaras temporales de hasta el 5 %). No se uso modelo de lenguaje ni RLHF. Un detalle relevante documentado por el autor: las estadisticas de normalizacion por utterance se calculan sobre el primer cuarto de los frames (la longitud pasada era la longitud submuestreada), un comportamiento determinista e identico en entrenamiento e inferencia.

## Capacidades

- Reconocimiento de voz en ingles sobre habla leida y limpia (audiolibros), con salida en minusculas y sin puntuacion.
- Transcripcion offline de ficheros de audio completos (no streaming).
- Conversion automatica de cualquier frecuencia de muestreo y numero de canales a 16 kHz mono en el script de inferencia.
- Decodificacion CTC voraz (greedy), sin beam search ni modelo de lenguaje externo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de marcas de tiempo por palabra ni por segmento.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Linea base reproducible para investigacion en ASR: sirve como punto de partida medible (12,86 % WER en test-clean) para comparar cambios de arquitectura, aumentacion de datos o decodificacion, dado que todo el pipeline esta documentado y es reproducible en una RTX 4060.
- Fine-tuning sobre dominios acotados: al ser un modelo pequeno (23,3 M) con licencia MIT, se puede reentrenar o adaptar a vocabulario especifico (por ejemplo, transcripcion de audiolibros de un genero concreto) con recursos limitados.
- Prototipado rapido de pipelines ASR: integrable en scripts de Python con torch, torchaudio, soundfile y sentencepiece para validar flujos de transcripcion antes de invertir en modelos mayores.
- Docencia y aprendizaje: el repositorio de codigo y la model card documentan decisiones tecnicas, fallos y correcciones (normalizacion de features, bf16 frente a fp16), lo que lo convierte en material didactico para cursos de speech.
- Transcripcion de audiolibros y contenido leido en ingles: es el dominio para el que fue entrenado y donde rinde mejor, con la salvedad de errores ortograficos en palabras raras.
- Generacion de datos sinteticos de pares audio-texto: sus transcripciones, aun imperfectas, pueden servir para preetiquetar corpus de habla limpia que luego se revisen manualmente.
- Evaluacion comparativa de tecnicas de decodificacion: permite medir el impacto de anadir un modelo de lenguaje o beam search sobre una base CTC pura sin dependencias externas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), decodificacion CTC voraz, checkpoint final (epoca 40, paso 83.880):

| Conjunto | Utterances | Palabras | WER |
|---|---|---|---|
| dev-clean | 2.703 | 54.402 | 12,30 % |
| dev-other | 2.864 | 50.948 | 31,40 % |
| test-clean | 2.620 | 52.576 | 12,86 % |
| test-other | 2.939 | 52.343 | 32,15 % |

Durante el entrenamiento se registraron 12,19 % en dev-clean y 32,57 % en dev-other sobre muestras aleatorias de 300 utterances; el autor recomienda usar los numeros de conjunto completo de la tabla. Los conjuntos de test no se puntuaron hasta finalizar el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,3 M de parametros, el modelo ocupa decenas de MB en fp32 y cabe holgadamente en cualquier GPU de consumo actual (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una RTX 4060 (la misma usada para entrenar). Tambien puede ejecutarse en CPU para audios cortos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch y torchaudio mediante el script `transcribe.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CTC de este tamano).
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de throughput, y senala que no ha comparado contra otros sistemas en el mismo hardware.
- Entrenamiento: aproximadamente 3,6 horas en una unica RTX 4060 con bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER test-clean (LibriSpeech) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer-CTC from scratch (este) | 23,3 M | utterances completas, 16 kHz | 12,86 % | MIT | Hugging Face |
| Whisper small (OpenAI) | 244 M | 30 s por ventana | ~3,4 % (referencia publica) | MIT | Hugging Face |
| Whisper base (OpenAI) | 74 M | 30 s por ventana | ~5,0 % (referencia publica) | MIT | Hugging Face |
| wav2vec 2.0 base (Meta) | 95 M | utterances, 16 kHz | ~3,4 % con LM (referencia publica) | MIT (pesos) | Hugging Face |

Nota: los valores de Whisper y wav2vec 2.0 son referencias publicas ampliamente citadas y no se han medido en el mismo entorno que este modelo; el autor no realiza comparativas directas. La comparacion debe interpretarse solo como orden de magnitud: el modelo de este repositorio es entre 3 y 10 veces mas pequeno y su WER es sustancialmente mayor, lo que es esperable dado que se entrena con 100 horas y sin modelo de lenguaje.

## Limitaciones y advertencias

- Solo ingles y solo habla leida limpia de audiolibros; el rendimiento caera de forma marcada en conversacion, ruido, acentos y canto.
- Errores ortograficos frecuentes en palabras raras y nombres propios por ausencia de modelo de lenguaje y por disponer solo de 100 horas de transcripciones; el propio autor ilustra el patron "foneticamente correcto, ortograficamente incorrecto".
- Decodificacion voraz sin beam search, sin puntuacion, sin mayusculas y sin marcas de tiempo.
- Inferencia offline, no apta para streaming en tiempo real.
- No evaluado fuera de LibriSpeech ni comparado con otros sistemas en el mismo hardware.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas en audio fuera de dominio; no hay mecanismo de confianza por palabra.
- Sesgos derivados del corpus: LibriSpeech procede de audiolibros de dominio publico en ingles, con una distribucion de hablantes y vocabulario limitada.
- Licencia MIT para codigo y pesos, sin restricciones conocidas para uso comercial; el dato de entrenamiento (LibriSpeech) es CC BY 4.0 y requiere atribucion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo no debe usarse como sustituto de sistemas ASR de produccion en dominios abiertos sin una evaluacion previa sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/conformer-ctc-librispeech100-from-scratch
- Codigo y detalles de entrenamiento: https://github.com/Stavion-Colquitt/stt-from-scratch
- Misma receta aplicada a sintesis de voz: https://huggingface.co/Stavion-Colquitt/piper-ljspeech-from-scratch
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
