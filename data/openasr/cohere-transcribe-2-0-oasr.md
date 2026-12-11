# OpenASR/cohere-transcribe-2.0-oasr

## Resumen

Cohere Transcribe 2.0 OpenASR es un empaquetado del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs, redistribuido por OpenASR en su formato nativo `.oasr`. Se trata de un modelo de 2.000 millones de parametros dedicado a la transcripcion multilingue en 14 idiomas, que cubre arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas. La unica intervencion de OpenASR es la conversion de formato y la cuantizacion; los pesos y el entrenamiento pertenecen integramente a Cohere.

El interes de este repositorio no reside en un nuevo modelo, sino en el runtime: los packs `.oasr` (respaldados internamente por GGUF) permiten inferencia sin Python, con soporte de CPU y Apple Silicon, y con un consumo de memoria contenido. Se ofrecen tres builds: fp16 (4,25 GB), q8_0 (2,48 GB) y q4_k (1,20 GB). La version q8_0 es la recomendada por el autor como valor por defecto.

La relevancia practica esta en la relacion calidad/recursos: en 28 grabaciones FLEURS de 14 idiomas, el build Q4_K en Metal de M1 con deteccion automatica de idioma igualo exactamente el texto del FP16 oficial en 17 de 28 clips, con un CER normalizado del 6,41 % frente al 6,56 % del FP16 oficial. Los builds Q8_0 y FP16 coincidieron con la salida oficial en los 28 clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder (encoder FastConformer con RoPE, QK normalization, SwiGLU y RMSNorm; decoder Transformer ligero con grouped-query attention) |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8_0, q4_k |
| Idiomas soportados | 14: arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas |
| Licencia | Apache-2.0 (heredada del modelo upstream) |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); checkpoint upstream en safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder de tipo FastConformer. El encoder incorpora rotary position embeddings (RoPE), normalizacion QK, activaciones SwiGLU y RMSNorm, una combinacion orientada a estabilidad y eficiencia en secuencias de audio largas. El decoder es un Transformer ligero que emplea grouped-query attention para generar la transcripcion, reduciendo el coste de memoria de la cache de claves y valores respecto a atencion multi-cabeza clasica.

El entrenamiento fue realizado por Cohere y Cohere Labs sobre el checkpoint `CohereLabs/cohere-transcribe-2.0` (revision `48365bd792a8542f8a833ee468c261106a9dc80d`). No se detalla en la informacion disponible el volumen de horas de audio, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica de este repositorio concreto es el empaquetado: contenedor GGUF con binding de pesos por mmap de copia cero y reutilizacion de buffers de grafo, lo que mantiene bajo el pico de memoria y elimina la dependencia de Python en tiempo de inferencia.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas, incluidos arabe, chino, japones, coreano y vietnamita.
- Deteccion automatica de idioma en la transcripcion (usada en las mediciones FLEURS del autor).
- Ejecucion nativa en CPU y Apple Silicon sin Python en tiempo de inferencia.
- Tres niveles de cuantizacion con degradacion controlada: Q8_0 y FP16 coinciden con la salida oficial; Q4_K mantiene calidad cercana.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo exclusivamente ASR).
- Capacidades de vision o audio mas alla de la transcripcion: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Transcripcion de reuniones en local: el modelo puede procesar audio de reuniones en CPU o Apple Silicon sin enviar datos a la nube, gracias al runtime `.oasr` sin Python y a un pico de RAM de 2,67 GB con q8_0, adecuado para portatiles.
- Subtitulado de video multilingue: con 14 idiomas y deteccion automatica de lengua, se puede generar pistas de subtitulos para contenido en arabe, chino, japones o lenguas europeas en un pipeline por lotes.
- Asistentes de voz en dispositivos de borde: el build q4_k de 1,20 GB permite desplegar ASR en hardware con recursos limitados, manteniendo un CER normalizado del 6,41 % en la evaluacion FLEURS del autor.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones historicas o de centros de llamadas para indexacion y busqueda posterior, con throughput de RTF 0,06x en GPU de M1.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en entornos sin conectividad, aprovechando la ejecucion local en CPU.
- Investigacion en ASR: base para fine-tuning o evaluacion comparativa de tecnicas de cuantizacion, al ser un checkpoint Apache-2.0 con builds reproducibles y hashes SHA-256 publicados.

## Benchmarks y rendimiento

Evaluacion del autor sobre 28 grabaciones FLEURS en 14 idiomas (CER normalizado frente a referencias humanas, 4.147 caracteres):

| Build | Coincidencia exacta con FP16 oficial | CER normalizado | RAM peak | RTF M1 CPU | RTF M1 GPU |
|---|---|---|---|---|---|
| fp16 | 28/28 | 6,56 % | 4,45 GB | 0,19x | 0,06x |
| q8_0 | 28/28 | no disponible | 2,67 GB | 0,17x | 0,06x |
| q4_k | 17/28 | 6,41 % | no disponible | no disponible | no disponible |

El delta de WER en el clip JFK de 11 segundos frente a FP16 es del 0,0 % tanto para fp16 como para q8_0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR; no se dispone de cifras de WER sobre LibriSpeech, Common Voice u otros conjuntos de referencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: 4,45 GB (fp16), 2,67 GB (q8_0), aproximadamente 1,3-1,5 GB (q4_k, estimado a partir del tamano de archivo de 1,20 GB).
- GPU recomendadas: no se especifican en la documentacion; el autor valida explicitamente Apple Silicon (M1 GPU) y CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 3 GB de VRAM para q8_0 y 5 GB para fp16; tambien en CPU sin GPU dedicada.
- Opciones de despliegue: runtime OpenASR (CLI `openasr`, Core 0.2.1 o superior). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: RTF 0,06x en GPU de M1 y 0,17-0,19x en CPU de M1 sobre un clip de 11 segundos; es decir, entre 5 y 16 veces mas rapido que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (OpenASR) | 2B | 14 | Apache-2.0 | `.oasr` (GGUF) | Runtime nativo sin Python, builds fp16/q8_0/q4_k |
| Cohere Transcribe 2.0 (upstream) | 2B | 14 | Apache-2.0 | safetensors | Checkpoint original de Cohere Labs, requiere Python |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible | Alternativa ASR ampliamente usada; sin datos comparativos en esta ficha |
| Otros modelos ASR de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas verificadas en la informacion proporcionada |

No se dispone de datos de benchmarks cruzados con Whisper u otras alternativas en la informacion proporcionada; la comparativa se limita a aspectos de formato, licencia y despliegue.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ASR: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La evaluacion publicada es limitada (28 clips FLEURS); no sustituye a una validacion sobre el dominio de produccion.
- El CER del 6,41 % en Q4_K es agregado y puede ocultar degradacion en idiomas o acentos concretos; conviene validar por idioma antes de desplegar.
- No se detallan sesgos conocidos, composicion del dataset ni cobertura de acentos o dialectos; el riesgo de sesgo por infrarepresentacion es plausible pero no cuantificado.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios o solapamiento de hablantes; no se documenta el comportamiento en esas condiciones.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y NOTICE del upstream segun indica el autor del empaquetado.
- Dependencia del runtime OpenASR: no hay builds para vLLM, llama.cpp u Ollama documentados, lo que limita la integracion en stacks existentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un empaquetado reciente sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenASR/cohere-transcribe-2.0-oasr
- Modelo upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio OpenASR en GitHub: https://github.com/QuintinShaw/openasr
- Sitio web de OpenASR: https://openasr.org
- Model card upstream (licencia): https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/48365bd792a8542f8a833ee468c261106a9dc80d/README.md
