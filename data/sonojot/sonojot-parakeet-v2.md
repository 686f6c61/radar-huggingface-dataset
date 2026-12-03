# SonoJot/sonojot-parakeet-v2

## Resumen

SonoJot Parakeet v2 (`sonojot-parakeet-v2`) es un modelo de reconocimiento automático del habla (ASR) publicado por SonoJot, derivado del modelo `moondream/parakeet-ultra`. Se trata de una release cuantizada a 4 bits (Gram-GPTQ) sobre la arquitectura FastConformer-TDT de 24 capas con FF4096, distribuida exclusivamente en formato ONNX para ejecución en CPU mediante ONNX Runtime. El paquete completo ocupa 352,7 MB, incluyendo el encoder en INT8 con datos externalizados.

El modelo cubre 25 idiomas europeos y resuelve el problema del despliegue de ASR multilingüe de calidad en entornos sin GPU. Su relevancia actual radica en que ofrece un WER macro de 11,917 % en el conjunto completo FLEURS de 25 idiomas (20.146 enunciados) y un 3,979 % en el subconjunto EU5, con un rendimiento en CPU de 4 hilos de hasta 70,3x en tiempo real para clips de 10 segundos, manteniendo un pico de memoria de solo 1.141 MB.

La cuantización INT8 (`acc4`) apenas degrada la precisión frente a FP32 (`acc1`): la diferencia en EU5 macro es de solo -0,010 puntos porcentuales. Esto lo convierte en una opción práctica para transcripción en producción sobre hardware de consumo o servidores sin acelerador dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (24 capas, FF4096) |
| Parametros totales | no disponible (pesos ASR ONNX de 352,7 MB; cabecera VAD de 213.377 parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; valid_T calculado sobre frames mel) |
| Tipos de cuantizacion | 4-bit Gram-GPTQ (encoder INT8 `acc4` en runtime) |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (con datos externalizados `encoder.int8.onnx.data`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer), heredada de `nvidia/parakeet-tdt-0.6b-v3` en cuanto a arquitectura y shell del tokenizer. La release de SonoJot aplica cuantización Gram-GPTQ a 4 bits sobre los pesos de `moondream/parakeet-ultra`, con un encoder en INT8 que se ejecuta en modo `acc4` (cómputo INT8 en CPU). El frontend es un extractor de 128 mel bins con normalización por característica calculada estrictamente sobre los frames válidos (`valid_T`), enmascarando a cero los frames de relleno.

La calibración de la cuantización se realizó con 168 clips públicos estrictamente permisivos: 128 en inglés (`train_mini`) y 40 del subconjunto EU de MLS, todos bajo CC-BY-4.0 o CC0-1.0. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la preservación casi total de precisión tras la cuantización (diferencia de -0,010 pp en EU5 macro entre `acc4` y `acc1`), junto con la inclusión de una cabecera VAD de referencia que el propio autor desaconseja para endpointing en streaming.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos.
- Transcripción de audio de formato largo (evaluado en AMI-SDM y reuniones).
- Dictado de voz con WER agregado de 1,902 %.
- Reconocimiento en dominio de código (VoiceCodeBench CTEM de 80,63 % con SSD v1).
- Ejecución exclusiva en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Procesamiento por lotes de clips de 10, 30 y 60 segundos con throughput medido.
- Detección de actividad de voz (cabecera VAD incluida solo como referencia arquitectónica, no recomendada para streaming).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y actas: el modelo mantiene un WER agregado de 4,645 % en audio de reuniones y procesa clips de 60 segundos a 51,3x en tiempo real sobre CPU de 4 hilos, lo que permite transcribir reuniones completas en servidores sin GPU.
- Subtitulado y transcripción de medios en 25 idiomas europeos: con un WER macro de 11,917 % en FLEURS, cubre desde inglés y alemán hasta estonio, maltés o griego, útil para pipelines de localización.
- Dictado por voz en aplicaciones de escritorio: el WER de 1,902 % en dictado y el pico de memoria de 1.141 MB permiten integrarlo en aplicaciones de cliente ligero que corren en CPU.
- Asistentes de voz para atención al cliente: al ejecutarse en CPU con bajo consumo de memoria, se puede desplegar en contenedores sin acelerador para transcribir llamadas en tiempo real (con VAD externo como Silero).
- Indexación y búsqueda de archivos de audio: el throughput de 66,5x en clips de 30 segundos permite procesar grandes volúmenes de grabaciones archivadas en paralelo sobre clústeres de CPU.
- Documentación clínica o legal por dictado: la baja tasa de error en dictado y el soporte de múltiples idiomas europeos lo hacen adecuado para transcripción de notas dictadas en entornos regulados.
- Transcripción de código hablado: el 80,63 % en VoiceCodeBench CTEM lo habilita para flujos donde el desarrollador dicta identificadores y fragmentos de código.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLEURS 25 idiomas macro WER (20.146 utts) | 11,917 % |
| FLEURS EU5 macro WER (4.230 utts) | 3,979 % |
| FLEURS EU5 pooled WER | 3,912 % |
| FLEURS EU5 por idioma | it 2,51 %, es 3,22 %, pt 4,39 %, de 4,71 %, fr 5,06 % |
| FLEURS 19 idiomas restantes macro WER | 14,303 % |
| LibriSpeech test-clean (200) WER | 1,950 % |
| VoiceCodeBench CTEM (+SSD v1) | 80,63 % |
| Dictation WER agregado | 1,902 % |
| Meeting WER agregado | 4,645 % |
| `acc4` (INT8) vs `acc1` (FP32) EU5 macro | 3,979 % vs 3,968 % (-0,010 pp) |
| Velocidad CPU 4T (10s / 30s / 60s) | 70,3x / 66,5x / 51,3x |
| Pico VmHWM (60s, lightweight) | 1.141 MB (-44 % vs parakeet-v3) |
| Pico VmHWM (60s, no_arena) | 1.214,56 MB |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución exclusiva en CPU mediante ONNX Runtime.
- Memoria RAM: pico de 1.141 MB (modo lightweight) o 1.214,56 MB (modo no_arena) para un clip de 60 segundos en una sola pasada.
- GPU: no requerida ni soportada en esta release (formato ONNX CPU).
- CPU de referencia: Ryzen 9 9900X con 4 hilos (`intra_op_num_threads=4`, `inter_op_num_threads=1`).
- Cabe en cualquier equipo de consumo con al menos 2 GB de RAM libre.
- Opciones de despliegue: ONNX Runtime con `enable_cpu_mem_arena=False`, `enable_mem_pattern=False`, `session.set_denormal_as_zero="1"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70,3x para clips de 10 s, 66,5x para 30 s y 51,3x para 60 s en tiempo real sobre 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Parakeet v2 | no disponible (352,7 MB ONNX) | no disponible | FLEURS 25 macro 11,917 %; EU5 3,979 %; CPU 70,3x/51,3x | CC-BY-4.0 | ONNX CPU |
| parakeet-v3 | no disponible | no disponible | no disponible (referencia de memoria: +44 % VmHWM frente a v2) | CC-BY-4.0 | no disponible |
| moondream/parakeet-ultra | no disponible | no disponible | modelo base sin cuantizar; sin WER publicado en la información disponible | CC-BY-4.0 | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de `parakeet-v3` ni de `moondream/parakeet-ultra` para una comparación cuantitativa completa.

## Limitaciones y advertencias

- La cabecera VAD incluida no es apta para endpointing en streaming: ROC-AUC de 0,686, latencia de 1.068 ms y tasa de falsos cortes del 83,7 % en AMI-SDM de campo lejano. El autor recomienda Silero VAD en producción.
- El WER en los 19 idiomas restantes (14,303 %) es notablemente superior al de EU5 (3,979 %), por lo que el rendimiento es desigual entre idiomas.
- El modelo es exclusivamente ASR: no soporta generación de texto, razonamiento, tool calling ni agentes.
- Requiere seguir estrictamente las reglas de runtime (opciones de sesión ORT, frontend de 128 mel con `valid_T`, filtro de detokenización que elimina el token 0 y las etiquetas de control). Omitirlas degrada la transcripción.
- Riesgo de alucinación inherente a modelos transducer en audio con ruido o silencios largos; se recomienda VAD externo y validación posterior.
- La licencia CC-BY-4.0 exige atribución a `moondream/parakeet-ultra` y a `nvidia/parakeet-tdt-0.6b-v3`; es compatible con uso comercial manteniendo la atribución.
- Solo se distribuye en ONNX para CPU; no hay pesos safetensors ni GGUF en esta release.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-parakeet-v2
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Arquitectura y tokenizer upstream: `nvidia/parakeet-tdt-0.6b-v3` (referenciado en la model card, sin URL explícita)
- Licencia CC-BY-4.0 incluida en el repositorio: `LICENSE_CC_BY_4_0.txt`
- Metadatos VAD: `vad_head_metadata.json` (incluido en el repositorio)
