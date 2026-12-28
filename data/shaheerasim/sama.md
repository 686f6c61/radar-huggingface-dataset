# shaheerasim/SAMA

## Resumen

SAMA es un adaptador LoRA construido sobre openai/whisper-large-v3-turbo para reconocimiento automático del habla (ASR) en entornos de code-switching urdu–inglés, con enfasis en discurso tecnico. Lo desarrolla el usuario de Hugging Face shaheerasim y se publica bajo licencia Apache 2.0 como adaptador PEFT y como modelo CTranslate2 INT8 orientado a CPU.

El modelo transcribe urdu en su escritura nativa (árabe-urdu) mientras conserva la terminologia inglesa en alfabeto latino, algo que el Whisper original degrada sistematicamente al transliterar o sustituir esos terminos. Resuelve por tanto un problema concreto de precision terminologica en entrevistas tecnicas y conversaciones bilingues.

La relevancia actual radica en que reduce el WER de 65,27 % a 8,13 % sobre 78 grabaciones tecnicas reservadas y de 71,35 % a 17,75 % en 96 grabaciones externas de code-switching natural, manteniendo un despliegue ligero (pesos INT8 de 782,31 MiB) apto para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) con adaptadores LoRA |
| Parametros totales | no disponible (el peso INT8 ocupa 782,31 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ur, en |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (adapter/) y CTranslate2 INT8 (ctranslate2/) |

## Arquitectura y entrenamiento

SAMA no entrena un modelo desde cero: aplica Low-Rank Adaptation (LoRA) sobre el checkpoint openai/whisper-large-v3-turbo mediante la libreria PEFT. La configuracion detallada de los adaptadores (rango, alpha, modulos objetivo) esta en `adapter/adapter_config.json`, pero no se publican esos hiperparametros en la model card. Se ofrecen dos artefactos: el adaptador PEFT en Safetensors para Transformers e inyeccion con peft, y un artefacto CTranslate2 en INT8 generado tras fusionar los adaptadores, destinado a faster-whisper sobre CPU.

Los datos de entrenamiento proceden de los datasets ASLP-lab/UrduSpeech y Shzaib/SpecDox-Dataset. No se detallan en la informacion disponible el numero de tokens, horas de audio, composicion exacta, tecnicas de augmentation ni si hubo etapas de RLHF o DPO; al tratarse de un adaptador de ASR, el entrenamiento es supervisado sobre pares audio-transcripcion. El autor aporta `deployment_config.json` con ajustes de decodificacion validados en CPU (beam_size 5, temperaturas de 0,0 a 1,0, umbrales de compression_ratio, log_prob y no_speech) y `SHA256SUMS.json` para integridad de los artefactos.

## Capacidades

- Transcripcion de audio en urdu con escritura nativa y terminos tecnicos ingleses en alfabeto latino (code-switching urdu–inglés).
- Deteccion automatica de idioma por segmento, util en conversaciones mezcladas.
- Reconocimiento de terminologia tecnica: 96,04 % de recall de terminos tecnicos con el modelo INT8 en el benchmark principal.
- Salida segmentada con marcas de tiempo opcionales y timestamps a nivel de palabra (`word_timestamps`).
- Modo `transcribe` y soporte de tarea de traduccion heredado de Whisper (no evaluado en la ficha).
- No es un modelo de chat: no dispone de tool calling, function calling ni capacidad de agentes.
- No incorpora vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de entrevistas tecnicas de ingenieria: con 8,13 % de WER sobre 78 grabaciones reservadas, el modelo permite generar actas o informes de entrevistas donde el candidato alterna urdu e ingles sin perder nombres de clases, metodos o conceptos (por ejemplo, "class", "instance", "blueprint").
- Subtitulado y documentacion de clases universitarias en Pakistan: el modelo conserva la terminologia inglesa en su alfabeto original, lo que evita transliteraciones erroneas en apuntes y material docente.
- Atencion al cliente en centros de soporte bilingues: las llamadas en urdu con jerga tecnica en ingles se transcriben de forma util para su posterior analisis de calidad, busqueda en el CRM o clasificacion por topicos.
- Generacion de datos de entrenamiento para modelos posteriores: transcripciones limpias de discurso tecnico mezclado sirven como corpus supervisado para ajustar modelos de ASR o de procesamiento de lenguaje en urdu.
- Accesibilidad y cumplimiento normativo en call centers: con ejecucion completamente en CPU en formato INT8 (782,31 MiB) y una mejora medida de 1,82x en velocidad frente al modelo base local, el modelo encaja en infraestructura sin GPU dentro del centro de datos.
- Investigacion linguistica sobre code-switching: la salida permite analizar la distribucion de cambios de lengua, terminologia de dominio y errores de reconocimiento por segmento gracias a los timestamps.
- Procesado por lotes de grabaciones en servidores modestos: faster-whisper con `compute_type="int8"`, `cpu_threads=4` y `num_workers=1` ofrece un punto de partida validado por el autor para pipelines de transcripcion sin acelerador.

## Benchmarks y rendimiento

| Benchmark | Grabaciones | Whisper Turbo WER | SAMA WER |
|---|---:|---:|---:|
| Entrevistas tecnicas reservadas (principal) | 78 | 65,27 % | 8,13 % |
| Reto avanzado (referencias provisionales) | 30 | 60,70 % | 10,56 % |
| Habla externa (total) | 148 | 67,60 % | 18,31 % |
| Code-switching natural | 96 | 71,35 % | 17,75 % |
| Urdu estandar | 36 | 78,31 % | 24,89 % |
| Ingles paquistani | 16 | 6,15 % | 5,15 % |

| Metrica de despliegue INT8 | Whisper Turbo local | SAMA INT8 |
|---|---:|---:|
| WER | 58,39 % | 8,22 % |
| CER | 51,55 % | 3,88 % |
| Errores de palabra (sobre 5.828 palabras de referencia) | 3.403 | 479 |

El WER es a nivel de corpus con normalizacion simetrica del texto y es sensible a diferencias de sistema de escritura. El WER de despliegue empeora 0,086 puntos porcentuales respecto al adaptador de investigacion tras la fusion, conversion e cambio de motor de inferencia; el autor advierte que es una comparacion agregada y no prueba de efectos aislados de la cuantizacion. La velocidad medida es 1,82x superior a la del modelo base local en el benchmark principal. No se reportan comparaciones con otros modelos de ASR para urdu distintas de Whisper Turbo.

## Requisitos de hardware

- Inferencia en CPU viable y validada por el autor: los pesos CTranslate2 INT8 ocupan 782,31 MiB y se recomienda `cpu_threads=4`, `num_workers=1` y `compute_type="int8"`.
- VRAM o RAM estimada: no disponible de forma explicita; el artefacto INT8 ronda los 0,8 GB de memoria de pesos, a los que se suma el estado de decodificacion y el buffer de audio.
- Uso con Transformers: requiere cargar el modelo base openai/whisper-large-v3-turbo en precision completa o reduced precision junto con el adaptador LoRA, lo que incrementa notablemente los requisitos frente al artefacto CTranslate2 (no se publica la cifra exacta).
- GPU recomendadas: no disponibles; el autor no publica mediciones en GPU. Por tamano del base (whisper-large-v3-turbo), un checkpoint en fp16 cabria en GPU de 16 GB o superiores como RTX 4090, A100 40/80 GB o H100, pero no hay datos medidos en la informacion proporcionada.
- Despliegue soportado: faster-whisper 1.2.1 con ctranslate2 4.9.0, o Transformers 4.57.3 con peft 0.18.0 y accelerate 1.12.0.
- Latencia y throughput: solo se conoce la mejora relativa de 1,82x en CPU frente al modelo base local; no se publican valores absolutos de latencia ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Base / tamano | Idiomas | Code-switching urdu–inglés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMA (shaheerasim) | LoRA sobre whisper-large-v3-turbo | ur, en | Si, con terminos técnicos en latin (8,13 % WER) | Apache 2.0 | Hugging Face (adaptador PEFT + CTranslate2 INT8) |
| openai/whisper-large-v3-turbo | Transformer encoder-decoder | Multilingue (incluye ur) | Degrada en mezcla: translitera o sustituye terminos (65,27 % WER en la misma prueba) | MIT | Hugging Face |
| Modelos ASR para urdu de terceros (por ejemplo, ajustes de Whisper en urdu) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

No se dispone de otros modelos de ASR con code-switching urdu–inglés documentados en la informacion suministrada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Sesgo de dominio: el ajuste se concentra en entrevistas tecnicas y discurso tecnico; en urdu estandar el WER sube al 24,89 %, muy inferior al 8,13 % del benchmark principal.
- Riesgo de alucinacion propio de Whisper: la model card recomienda `condition_on_previous_text=False` y umbrales de compression_ratio, log_prob y no_speech para mitigar repeticiones y silencios mal transcritos.
- Sensibilidad a la escritura: el WER se mide con normalizacion simetrica y depende de si se espera urdu en escritura nativa o transliterado; sistemas de evaluacion distintos pueden variar los numeros.
- La evaluacion del "reto avanzado" usa referencias provisionales, por lo que sus cifras son menos firmes.
- La comparativa entre adaptador y despliegue INT8 es agregada: el degradado de 0,086 puntos porcentuales no aisla los efectos de fusion, conversion o cuantizacion.
- El modelo no es un chat ni ofrece funcionalidad de agentes, tool calling ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de openai/whisper-large-v3-turbo conviene comprobar las condiciones del modelo base para el despliegue en produccion.
- El adaptador requiere cargar el modelo base con la revision fijada; no es autonomo, y el acceso a repositorios privados necesita autenticacion.
- Repositorio de reciente creacion, con cero descargas y cero likes en el momento de la consulta: no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shaheerasim/SAMA
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset ASLP-lab/UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset Shzaib/SpecDox-Dataset: https://huggingface.co/datasets/Shzaib/SpecDox-Dataset
