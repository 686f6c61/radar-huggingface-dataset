# waymark-ai/waymark-stt-healthcare-distil-small

## Resumen

Waymark Grounded Healthcare STT Track A Edge (`waymark-stt-healthcare-distil-small`) es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por waymark-ai y derivado de `distil-whisper/distil-small.en`. Está especializado en transcripción de audio sanitario y telefonía PSTN de 8 kHz, con salida formateada (puntuación, mayúsculas y normalización ITN) para entidades críticas como NPI de 10 dígitos, códigos CPT/HCPCS, ICD-10-CM, NDC de 11 dígitos, identificadores de reclamaciones (`CLM-`, `PA-`, `AUTH-`, `APL-`, `GRP-`), fármacos biológicos con dosis y números de fax o callback.

El modelo combina un checkpoint Whisper destilado de 166,1 M de parámetros con un alineador CTC telefónico en ONNX INT8 (4,34 MB) y Silero VAD para producir marcas temporales a nivel de palabra y evitar alucinaciones en silencios o música de espera de IVR. Su huella total cuantizada es de 171,8 MB, lo que permite ejecutarlo en CPU o dispositivos edge: según el autor, alcanza 0,148 de RTF (6,75 veces más rápido que tiempo real) en un único hilo de CPU con 723,8 MB de RSS máximo.

Es relevante ahora porque cubre un nicho poco atendido: ASR de precisión para terminología clínica y telefonía de banda estrecha, con licencia permisiva (MIT más Apache-2.0 para componentes auxiliares) y despliegue comercial sin fricción en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper destilado (decoder de 4 capas), con alineador CTC ONNX auxiliar |
| Parametros totales | 166.132.224 (166,1 M) en el checkpoint principal; el alineador CTC suma 1,70 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (CTranslate2 y ONNX Runtime); safetensors en precisión original |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (modelo principal); Apache-2.0 (alineador CTC y helpers de pipeline) |
| Formato de pesos | safetensors (332 MB), CTranslate2 INT8 (165,2 MB), ONNX INT8 (4,34 MB) |

## Arquitectura y entrenamiento

El modelo parte de `distil-whisper/distil-small.en`, un Whisper destilado con decoder reducido a 4 capas y 166 M de parámetros totales. Sobre esa base, waymark-ai ha realizado ajuste específico para dominios sanitario y telefónico, acompañado de un pipeline de grounding compuesto por un alineador CTC telefónico en ONNX INT8 (stride de 20 ms), Silero VAD (ONNX, 2,2 MB) y utilidades Python para normalización ITN de entidades clínicas.

La model card cita como datasets de referencia `openslr/librispeech_asr`, `edinburghcstr/ami`, `facebook/voxpopuli` y `MLCommons/peoples_speech`. El autor declara una política estricta de verdad de referencia: no se emplearon salidas de motores STT externos como ground truth, sino transcripciones humanas verificadas o síntesis guionizada con alineación forzada `MMS_FA` previa a la degradación. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en inglés con salida formateada: puntuación, mayúsculas y normalización ITN.
- Reconocimiento exacto de entidades sanitarias: NPI de 10 dígitos, códigos CPT/HCPCS con modificadores, ICD-10-CM, NDC de 11 dígitos en formato 5-4-2, fármacos biológicos y dosis.
- Manejo de identificadores administrativos: `CLM-`, `PA-`, `AUTH-`, `APL-`, `GRP-`, números de fax o callback gratuitos y cantidades monetarias.
- Marcas temporales a nivel de palabra (`[start_s, end_s]`) con precisión de fotograma mediante el alineador CTC incluido.
- Detección de actividad de voz con Silero VAD para suprimir alucinaciones en silencios y música de espera de IVR (tasa declarada del 0,0 %).
- Robustez específica en telefonía PSTN de 8 kHz con códec G.711 u-law.
- Ejecución en CPU y dispositivos edge con cuantización INT8.
- No se declara soporte de tool calling, agentes, visión, audio multimodal ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de llamadas a líneas de atención sanitaria: el modelo convierte grabaciones PSTN de 8 kHz en transcripciones con entidades exactas (NPI, códigos de reclamación), adecuado por su entrenamiento específico en telefonía y su WER declarado de 7,78 % en `telephony-audio-8khz-v1`.
- Verificación de reclamaciones y autorizaciones previas: la salida ITN con identificadores `CLM-`, `PA-`, `AUTH-` y códigos CPT/ICD-10 permite alimentar sistemas de facturación sin postprocesado manual intensivo; el modelo declara 91,29 % de recall exacto de entidades críticas en el conjunto sanitario duro.
- Enrutado y analítica de IVR con marcas temporales: las marcas de palabra a 500 ms (85,2 % de recall de entidades con timestamp) permiten localizar en la llamada el momento exacto en que se dicta un número de callback o un código.
- Despliegue en kioscos o cabinas clínicas sin GPU: con 171,8 MB de huella INT8 y 0,148 de RTF en un hilo de CPU, cabe en equipos de bajo coste y permite dictado en tiempo real sin infraestructura en la nube.
- Procesamiento por lotes de archivos de voz en servidores CPU: el formato CTranslate2 INT8 es compatible con `faster-whisper`, lo que facilita integrarlo en pipelines existentes de transcripción masiva con consumo de memoria reducido (723,8 MB de RSS máximo declarado).
- Reducción de alucinaciones en grabaciones con música de espera: la combinación de Silero VAD y el pipeline de grounding elimina transcripciones espurias en tramos de silencio, algo crítico en auditoría de llamadas y cumplimiento.
- Extracción de dosis y fármacos biológicos en notas dictadas: la normalización ITN de fármacos y dosis permite poblar historiales estructurados a partir de dictado clínico, con un WER de términos médicos declarado de 1,76 % en el conjunto duro y 0 % en telefonía.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Conjunto | Metrica | Valor |
|---|---|---:|
| stt_healthcare_hard_v1 (160 clips) | Normalized WER | 3,97 % |
| stt_healthcare_hard_v1 | Critical Entity Exact Recall | 91,29 % |
| stt_healthcare_hard_v1 | Timestamp-Grounded Entity Recall @ 500 ms | 85,2 % |
| stt_healthcare_hard_v1 | Medical-Term WER | 1,76 % |
| stt_healthcare_hard_v1 | Alphanumeric Code/Digit CER | 2,83 % |
| stt_healthcare_hard_v1 | Silence & Hold-Music Hallucination Rate | 0 % |
| telephony-audio-8khz-v1 (12 llamadas, 42 entidades) | Normalized WER | 7,78 % |
| telephony-audio-8khz-v1 | Critical Entity Exact Recall | 92,86 % |
| telephony-audio-8khz-v1 | Medical-Term WER | 0 % |
| Suite C (600 clips OOD: LibriSpeech test-other, Earnings-22, AMI, VoxPopuli) | Normalized WER | 17,39 % |

Comparativa declarada por el autor en el conjunto duro `stt_healthcare_hard_v1` (160 clips, 723 entidades):

| Modelo | Parametros / tamano INT8 | EntExact | TS500 | WER | MedWER | CodeCER | SilHal |
|---|---:|---:|---:|---:|---:|---:|---:|
| waymark-stt-healthcare-distil-small | 166 M / 171,8 MB | 91,3 % | 85,2 % | 3,97 % | 1,76 % | 2,83 % | 0,0 % |
| waymark-stt-healthcare-whisper-small | 244 M / 248,0 MB | 93,8 % | 88,8 % | 2,81 % | 1,17 % | 2,10 % | 0,0 % |
| faster-whisper-large-v3-turbo | 809 M / ~820 MB | 68,7 % | 53,3 % | 47,5 % | 46,3 % | 12,9 % | 20,0 % |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M / ~650 MB | 63,9 % | 55,9 % | 42,8 % | 48,4 % | 13,6 % | 5,0 % |
| nvidia/canary-1b-v2 | 979 M / ~1.000 MB | 67,8 % | 57,0 % | 51,3 % | 44,0 % | 11,4 % | 10,0 % |

## Requisitos de hardware

- Inferencia INT8 en CPU: huella total declarada de 171,8 MB (modelo CTranslate2 165,2 MB, alineador CTC 4,34 MB, Silero VAD 2,2 MB); pico de RSS de 723,8 MB.
- Rendimiento declarado en CPU: 0,148 de RTF (6,75 veces más rápido que tiempo real) en un único hilo.
- GPU: no se especifican requisitos mínimos en la información disponible; el autor midió las comparativas en NVIDIA A40 (48 GB), pero el modelo está orientado a CPU y edge.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU convencional o dispositivos embebidos, dado su tamano.
- Opciones de despliegue: CTranslate2 / `faster-whisper` (checkpoint INT8 incluido), ONNX Runtime (alineador CTC y VAD), Transformers con safetensors. No se mencionan soportes específicos de vLLM, Ollama o TGI.
- Latencia: no se publica latencia absoluta; se informa únicamente el RTF de 0,148 en CPU y un MAE de marcas temporales de 72,6 ms en la comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano INT8 | Licencia | Enfoque | Suite C WER declarado |
|---|---:|---:|---|---|---:|
| waymark-stt-healthcare-distil-small | 166 M | 171,8 MB | MIT + Apache-2.0 | ASR sanitario/telefonía edge | 17,39 % |
| waymark-stt-healthcare-whisper-small | 244 M | 248,0 MB | MIT + Apache-2.0 | ASR sanitario (mayor precisión) | no disponible en la informacion (la tabla del autor se corta) |
| faster-whisper-large-v3-turbo | 809 M | ~820 MB | MIT | ASR general multilingüe | 14,22 % |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | ~650 MB | CC-BY-4.0 | ASR inglés con decoder TDT | 12,95 % |
| nvidia/canary-1b-v2 | 979 M | ~1.000 MB | CC-BY-4.0 | ASR y traducción | 13,96 % |

La ventaja competitiva declarada del modelo de Waymark reside en la exactitud de entidades clínicas y en la ausencia de alucinaciones en silencios, no en el WER general en audio OOD, donde los modelos de NVIDIA y Whisper large obtienen cifras mejores.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay capacidades multilingües declaradas.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.
- El WER en audio general OOD (Suite C: 17,39 %) es peor que el de modelos más grandes como `faster-whisper-large-v3-turbo` (14,22 %) o `parakeet-tdt-0.6b-v3` (12,95 %), por lo que no es la mejor opción para transcripción generalista fuera de su dominio.
- El ajuste intensivo en terminología sanitaria y PSTN puede degradar el rendimiento en dominios ajenos; no se detallan sesgos concretos en la información disponible.
- La longitud de contexto máxima no está publicada; se aplican los límites de la arquitectura Whisper, pero no se confirman cifras.
- La normalización ITN cubre formatos concretos (NPI, CPT/HCPCS, ICD-10-CM, NDC, `CLM-`, `PA-`, `AUTH-`, `APL-`, `GRP-`); otros identificadores o esquemas no están garantizados.
- Requiere el pipeline auxiliar (alineador CTC y Silero VAD) para las capacidades de marcas temporales y supresión de alucinaciones; sin él, esas garantías no están declaradas.
- Licencia MIT para el modelo principal y Apache-2.0 para los componentes auxiliares: aparentemente compatible con uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento citados antes de un despliegue regulado.
- La model card menciona un modelo hermano (Track B) con mayor precisión; para producción con presupuesto de cómputo disponible puede ser preferible.

## Enlaces

- Hugging Face: https://huggingface.co/waymark-ai/waymark-stt-healthcare-distil-small
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- Modelo hermano Track B: https://huggingface.co/waymark-ai/waymark-stt-healthcare-whisper-small
- Datasets citados: https://huggingface.co/datasets/openslr/librispeech_asr, https://huggingface.co/datasets/edinburghcstr/ami, https://huggingface.co/datasets/facebook/voxpopuli, https://huggingface.co/datasets/MLCommons/peoples_speech
- Repositorio del modelo (no disponible en la informacion proporcionada)
- Paper técnico (no disponible en la informacion proporcionada)
- Demo o espacio (no disponible en la informacion proporcionada)
