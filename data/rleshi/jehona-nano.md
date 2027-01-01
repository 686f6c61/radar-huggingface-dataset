# rleshi/jehona-nano

## Resumen

Jehona Nano es un modelo de reconocimiento automático del habla (ASR) especializado en albanés, desarrollado por rleshi en el marco del movimiento de protesta albanés Flamingo Revolution. Está construido como un ajuste fino (fine-tuning) de Cohere Transcribe 2.0 Nano y convierte voz en texto palabra por palabra, con marcas de tiempo a nivel de palabra, tanto en narración limpia como en grabaciones de calle con ruido.

El modelo tiene aproximadamente 456 millones de parámetros y prioriza la eficiencia: ocupa 1,7 GB de VRAM en la GPU y procesa una hora de audio en 23 segundos en una RTX 5090, o un minuto en 5 segundos en el procesador de un portátil. Frente a la versión grande Jehona (16,9 % de tasa de error), Nano presenta un 20,1 % de error, pero es menos de una cuarta parte del tamaño y unas ocho veces más rápido en CPU.

Su relevancia radica en que cubre un hueco de baja cobertura: ASR open source de calidad para albanés estándar (sq) y sus variantes dialectales (aln, aae), con una licencia permisiva para uso comercial (MIT con condiciones) y un paquete de inferencia pensado para audio de cualquier duración.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de secuencia a secuencia para ASR, base Cohere Transcribe 2.0 Nano) |
| Parámetros totales | 455.985.527 |
| Parámetros activos | no aplica (no MoE) |
| Longitud de contexto | no disponible (paquete admite audio de cualquier duración; por ventanas de hasta 30 s con Transformers) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | albanés (sq, shqip), albanés en variantes aln y aae |
| Licencia | mit-with-conditions (MIT más condiciones adicionales) |
| Formato de pesos | safetensors |
| Librería | transformers (AutoModelForSpeechSeq2Seq / AutoProcessor) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

Jehona Nano parte del modelo base CohereLabs/cohere-transcribe-2.0-nano, bajo Apache License 2.0. Se entrenó en dos fases: primero sobre 882 horas de grabaciones públicas con transcripciones, y después sobre 4,9 horas de clips propios transcritos palabra por palabra por unos 50 voluntarios de Flamingo Revolution. La segunda pasada sobre los datos públicos y el ajuste fino se ejecutaron tres veces cada uno, y los pesos resultantes se promediaron. Los conjuntos de datos citados son disco-eth/WorldSpeech y facebook/omnilingual-asr-corpus. No se detalla si hubo RLHF o DPO.

El modelo produce marcas de tiempo por palabra y devuelve transcripciones en albanés. No se han publicado detalles sobre atención lineal, decodificación especulativa u otras innovaciones arquitectónicas internas.

## Capacidades

- Transcripción de voz a texto en albanés, con salida palabra por palabra.
- Marcas de tiempo a nivel de palabra (word timestamps).
- Gestión de audio de cualquier duración mediante el paquete jehona; con Transformers, clips de hasta 30 segundos.
- Soporte de audio limpio (narración) y grabaciones de calle con ruido.
- Inferencia en CPU (portátil) y GPU.
- Reproducción de dialectos tal como se hablan.
- No incluye soporte de tool calling, agentes, visión ni audio en tiempo real.
- No realiza diarización de hablantes.

## Casos de uso

- Subtitulado de vídeo en albanés: a partir de grabaciones de televisión, vídeo online o cine, el modelo genera texto con marcas temporales para sincronizar subtítulos; el paquete jehona admite archivos de cualquier duración.
- Archivado y transcripción de entrevistas en albanés: el modelo permite convertir entrevistas de larga duración en texto en un portátil sin GPU, a 5 segundos por minuto de audio en CPU.
- Procesamiento masivo de material audiovisual: para lotes grandes de grabaciones, la eficiencia de 23 segundos por hora de audio en RTX 5090 y 1,7 GB de VRAM reduce costes de hardware.
- Investigación lingüística y etnográfica: las marcas de tiempo por palabra facilitan alinear transcripciones con el audio para análisis de dialectos albaneses (aln, aae).
- Accesibilidad de contenidos: describir en texto contenidos en vídeo para personas con discapacidad auditiva, aprovechando el soporte de variantes dialectales.
- Generación de corpus ASR en albanés: con la condición de atribución cumplida, el modelo puede alimentar proyectos de investigación que necesiten transcripciones de audio público.

## Benchmarks y rendimiento

La model card publica una comparativa de la tasa de error (palabras erróneas, omitidas y extra) frente a Jehona (versión grande) sobre 322 clips de televisión, vídeo online y grabaciones de calle:

| Métrica | Jehona Nano | Jehona |
|---|---:|---:|
| Tasa de error (%) | 20,1 | 16,9 |
| 1 minuto de audio, CPU portátil | 5 s | 42 s |
| 1 hora de audio, RTX 5090 | 23 s | 39 s |
| Memoria en GPU | 1,7 GB | 5,1 GB |
| Descarga | 0,9 GB | 4,3 GB |

Desglose por tipo de audio (Jehona Nano): narración limpia ≈ 5 % de error, grabaciones de calle ≈ 17 %, programas de televisión, cine y entrevistas de YouTube ≈ 28 %. Las velocidades corresponden a 8 clips simultáneos, en Intel Core Ultra 7 155H y RTX 5090, sin tiempo de carga. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1,7 GB en GPU según la model card.
- GPU recomendadas: RTX 5090 (referencia de velocidad publicada); funciona en CPU de portátil (Intel Core Ultra 7 155H en las mediciones).
- Cabe en GPU de consumo: sí, con 1,7 GB de VRAM, compatible con GPUs de consumo actuales; no se indican modelos concretos adicionales.
- Opciones de despliegue: paquete jehona (pip, requiere ffmpeg) para audio de cualquier duración; Transformers (AutoModelForSpeechSeq2Seq) para clips de hasta 30 s. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y la librería transformers apuntan a despliegue con Transformers o el paquete jehona.
- Latencia y throughput: 5 s por minuto de audio en CPU (Core Ultra 7 155H) y 23 s por hora de audio en RTX 5090, con 8 clips simultáneos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Error (%) | Licencia | Notas |
|---|---:|---|---:|---|---|
| Jehona Nano | 456 M | sq, aln, aae | 20,1 | mit-with-conditions | 1,7 GB VRAM, 5 s/min CPU |
| Jehona | no disponible | sq, aln, aae | 16,9 | no disponible en la información | 5,1 GB VRAM, 42 s/min CPU |
| Cohere Transcribe 2.0 Nano | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base; detalles completos en su model card |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Tasa de error variable: 5 % en narración limpia, 17 % en grabaciones de calle y 28 % en televisión, cine y entrevistas de YouTube; los clips de evaluación también se usaron para elegir modelo y ajustes, por lo que cabe esperar más errores en grabaciones nuevas.
- Solo transcribe grabaciones finalizadas: no funciona en tiempo real ni distingue hablantes.
- Puede inventar palabras en silencios o zonas sin habla.
- La mayor parte de los datos de entrenamiento es albanés estándar; los dialectos se transcriben tal como se hablan, con cobertura desigual.
- Nombres propios y palabras poco frecuentes pueden salir mal escritos; revisar el texto antes de citar a alguien.
- Licencia mit-with-conditions: uso comercial permitido con tres condiciones. (1) Atribución visible a Jehona con enlace a su GitHub para productos o servicios que la usen; el texto y los subtítulos generados no requieren atribución. (2) Prohibido su uso por el Gobierno albanés, policía, servicios de inteligencia o personas a su servicio mientras Edi Rama sea primer ministro (escuelas, universidades y hospitales sí están permitidos). (3) Prohibida cualquier vigilancia: escuchar a personas, rastrear manifestantes, periodistas u opositores políticos. Si se publica un modelo derivado en el Hub, debe incluir `base_model: rleshi/jehona-nano`.
- El modelo base Cohere Transcribe 2.0 Nano está bajo Apache License 2.0; verificar compatibilidad de la licencia base con las condiciones añadidas antes de redistribuir.
- Al usar solo Transformers con clips de hasta 30 s, no hay mecanismo que detenga repeticiones del modelo; el paquete jehona (desde la versión 1.1) las mitiga.

## Enlaces

- Hugging Face: https://huggingface.co/rleshi/jehona-nano
- Modelo base Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo grande Jehona: https://huggingface.co/rleshi/jehona
- Demo (Space): https://huggingface.co/spaces/rleshi/jehona
- Código (paquete jehona): https://github.com/rlleshi/jehona
- Evaluación y benchmark: https://github.com/rlleshi/jehona/tree/main/evaluation
- Licencia: https://huggingface.co/rleshi/jehona-nano/blob/main/LICENSE
- Flamingo Revolution: https://www.flamingodiaspora.eu/en
- ffmpeg (dependencia): https://ffmpeg.org/
