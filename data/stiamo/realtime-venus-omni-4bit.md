# STIAMO/Realtime-Venus-Omni-4bit

## Resumen

Realtime-Venus-Omni-4bit es una version cuantizada a 4 bits (NF4) del modelo multimodal inclusionAI/Realtime-Venus, publicada por STIAMO. El modelo original es un sistema any-to-any que procesa y genera video, audio y habla en tiempo real, disenado para conversaciones full-duplex con capacidad de interrupcion, delegacion asincrona e interaccion audiovisual proactiva. Esta variante reduce el checkpoint de 18,74 GB en BF16 a 8,44 GB y rebaja el consumo de VRAM en ejecucion hasta unos 10,6 GB en reposo y 12,5-13,7 GB en streaming multimodal completo, lo que permite ejecutarlo en GPUs de consumo con 16 GB.

La arquitectura combina un backbone LLM Qwen3-8B (cuantizado a NF4 con doble cuantizacion y computo en bfloat16), un encoder visual SigLIP2 y un encoder de audio Whisper-Medium, ambos mantenidos en precision nativa sin cuantizar, y un modulo de sintesis de voz Token2wav (Flow y HiFT) en FP16 y ONNX. El modelo totaliza 9.371.820.434 parametros y se distribuye bajo licencia Apache 2.0, con soporte de ingles y chino.

Su relevancia actual radica en que habilita interaccion audiovisual en tiempo real sobre hardware asequible: el modelo upstream recomendaba A100 de 80 GB, mientras que esta version esta optimizada para RTX 5060 Ti 16GB, RTX 4060 Ti 16GB, RTX 4070 Ti SUPER 16GB y RTX 4080. Incorpora parches de ingenieria propios (SDPA nativo en la atencion de SigLIP, batching troceado de vision y resampler, limpieza proactiva de cache) para evitar picos de memoria que superaban los 50 GB con multiples frames.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: LLM Qwen3-8B + encoder visual SigLIP2 + encoder de audio Whisper-Medium + sintesis de voz Token2wav (Flow/HiFT) |
| Parametros totales | 9.371.820.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 4-bit con doble cuantizacion (bitsandbytes), computo en bfloat16; vision y audio en precision nativa |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards), ONNX para TTS, transformers con custom_code |

## Arquitectura y entrenamiento

El modelo es una adaptacion de MiniCPM-o 4.5 / Omni-Flow segun la model card, con un backbone LLM Qwen3-8B que actua como nucleo de razonamiento y orquestacion multimodal. A el se conectan un encoder visual SigLIP2 (modulo vpm) y un encoder de audio Whisper-Medium (modulo apm), ambos preservados en su precision original para no degradar la percepcion visual ni el reconocimiento de habla. La salida de voz se genera mediante Token2wav, con componentes Flow y HiFT ejecutados en FP16 y exportados a ONNX, produciendo audio a 24 kHz.

La cuantizacion aplica NF4 con doble cuantizacion exclusivamente al backbone LLM, dejando fuera de la cuantizacion los modulos sensibles: lm_head, vpm, apm, tts, resampler, audio_projection_layer y audio_avg_pooler. Sobre el codigo de modelado upstream se aplican parches de ingenieria: atencion de SigLIP mediante SDPA nativo de PyTorch en lugar de materializar matrices N x N, batching troceado de vision y resampler con tamano de lote menor o igual a 4 y liberacion inmediata de intermedios, TTS en FP16 y limpieza proactiva de cache. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Procesamiento y generacion multimodal any-to-any: entrada de video, audio y habla, salida de texto y voz.
- Dialogo full-duplex con deteccion de interrupciones, segun la model card.
- Interaccion audiovisual proactiva: el modelo puede tomar iniciativa en la conversacion.
- Delegacion asincrona de tareas durante el streaming.
- Reconocimiento de habla mediante encoder Whisper-Medium en precision nativa.
- Sintesis de voz a 24 kHz mediante Token2wav en FP16/ONNX.
- Comprension de video de larga duracion (tag long-video).
- Soporte de streaming en tiempo real.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo procesa audio de entrada y genera voz a 24 kHz con dialogo full-duplex e interrupciones, adecuado para interfaces conversacionales de baja latencia sobre una GPU de 16 GB.
- Analisis de video en directo: con el encoder SigLIP2 sin cuantizar y el batching troceado, puede procesar multiples frames de un stream sin agotar la memoria, util para vigilancia o monitorizacion.
- Reuniones y transcripcion enriquecida: combinando Whisper-Medium para ASR y el backbone para resumen y razonamiento, permite generar actas con contexto audiovisual.
- Atencion al cliente multimodal: conversaciones por voz con capacidad de recibir video o imagenes del usuario y responder hablando, con delegacion asincrona para consultas a backends.
- Prototipado en estaciones de trabajo consumer: al caber en RTX 4060 Ti 16GB o RTX 5060 Ti 16GB, permite desarrollar y validar agentes audiovisuales sin acceso a A100.
- Investigacion en interaccion humano-maquina: la naturaleza full-duplex y proactiva del modelo sirve para estudiar turnos, interrupciones y toma de iniciativa en dialogos hablados.
- Demos y aplicaciones educativas: el despliegue via transformers con custom_code y pesos pre-cuantizados reduce el tiempo de carga a aproximadamente 1 minuto y 20 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,6 GB en reposo y 12,5-13,7 GB en streaming multimodal full-duplex.
- GPU recomendadas por el autor: NVIDIA GeForce RTX 5060 Ti 16GB, RTX 4060 Ti 16GB, RTX 4070 Ti SUPER 16GB y RTX 4080.
- Cabe en GPU de consumo con 16 GB; el modelo upstream requeria del orden de 24-40 GB o mas y recomendaba A100 de 80 GB.
- Despliegue: libreria transformers con custom_code; el TTS usa ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Almacenamiento: 8,44 GB en disco (2 shards safetensors), frente a 18,74 GB del checkpoint BF16.
- Tiempo de carga: aproximadamente 1 minuto y 20 segundos desde los safetensors pre-cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM en ejecucion | Licencia |
|---|---|---|---|---|---|
| STIAMO/Realtime-Venus-Omni-4bit | 9,37 B | no disponible | NF4 4-bit | ~10,6-13,7 GB | apache-2.0 |
| inclusionAI/Realtime-Venus (upstream) | no disponible | no disponible | BF16 | ~24-40+ GB | apache-2.0 |
| MiniCPM-o 4.5 / Omni-Flow (referencia arquitectonica) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La cuantizacion NF4 del backbone LLM puede introducir degradacion en tareas de razonamiento o generacion de codigo frente al modelo BF16 original; no se han publicado evaluaciones comparativas.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, especialmente en descripcion de video o audio ambiguo.
- Los modulos de vision y audio se mantienen sin cuantizar, por lo que el ahorro de memoria no es proporcional al del checkpoint.
- El modelo depende de codigo custom (custom_code) y de parches de modelado propios de STIAMO; actualizaciones de transformers podrian romper la compatibilidad.
- Los parches de memoria estan pensados para GPUs de 16 GB; en configuraciones con menos VRAM el streaming full-duplex podria provocar OOM.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los componentes (Qwen3, SigLIP2, Whisper) antes de uso comercial.
- El repositorio tiene muy pocas descargas (91) y cero likes en el momento de la consulta, lo que limita la validacion comunitaria.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan estimar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/STIAMO/Realtime-Venus-Omni-4bit
- Modelo base: https://huggingface.co/inclusionAI/Realtime-Venus
- Pagina del proyecto: https://realtime-venus.github.io/
- Paper arXiv: https://arxiv.org/pdf/2609.13814
- Repositorio GitHub: https://github.com/inclusionAI/Realtime-Venus
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Realtime-Venus
