# ZannCudo/whisper-large-v3-turbo-gguf

## Resumen
`ZannCudo/whisper-large-v3-turbo-gguf` es una conversión a formato GGUF del modelo `openai/whisper-large-v3-turbo`, publicada por el usuario ZannCudo para su uso con la librería `transcribe.cpp`. Se trata de un modelo de reconocimiento automático del habla (ASR) de arquitectura transformer encoder-decoder, con 808.904.208 parámetros de pesos completos, orientado a transcripción multilingüe y detección de idioma.

La relevancia de esta ficha radica en que ofrece cuantizaciones de 16 bits hasta Q4_K_M (536 MB), lo que permite ejecutar un Whisper large-v3-turbo en hardware modesto, incluyendo CPU y GPU de consumo, con una degradación mínima de precisión: el WER en LibriSpeech test-clean pasa de 2,01 % en F16 a 2,04 % en Q4_K_M. Frente al large-v3 completo, esta variante turbo elimina la traducción de voz, pero conserva la transcripción multilingüe en más de 90 idiomas y añade cantonés (`yue`) con entrada mel de 128 bins.

El modelo base fue portado desde el commit `41f01f3` de OpenAI (fijado el 2026-04-25) y validado frente a la referencia de transformers en el commit `0a26478` de `transcribe.cpp` el 2026-09-13. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos con decodificación encadenada para audio largo |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Más de 90 idiomas, incluyendo `es`, `en`, `fr`, `de`, `it`, `pt`, `ru`, `zh`, `ja`, `ko`, `yue` (cantonés), entre otros |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Libreria | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Tarea soportada | Transcripción y detección de idioma (`translate: false`) |
| Timestamps | Segmento (`timestamps: segment`) |
| Streaming | No (`streaming: false`) |
| Deteccion de idioma | Sí (`lang_detect: true`) |
| Traduccion de voz | No (`translate: false`) |
| Tamano del repo | 4,4 GB |

## Arquitectura y entrenamiento
El modelo es un transformer encoder-decoder de la familia Whisper v3, con entrada mel de 128 bins y procesamiento en ventanas de 30 segundos. La decodificación de audio largo se realiza por fragmentos encadenados. Los pesos provienen de `openai/whisper-large-v3-turbo`, portados al formato GGUF mediante la herramienta `transcribe.cpp` y validados contra la implementación de referencia de transformers.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante turbo reduce el número de capas del decoder respecto al large-v3 completo, lo que explica su menor tamaño (808 millones de parámetros frente a los ~1.550 millones del large-v3) y la ausencia de la tarea de traducción de voz.

## Capacidades
- Transcripción automática de voz multilingüe en más de 90 idiomas, con especial buen rendimiento en `es` (WER 3,12 % en FLEURS), `it` (2,77 %), `en` (4,38 %), `pt` (4,17 %) y `de` (4,54 %).
- Detección automática del idioma de la entrada de audio (`lang_detect: true`).
- Generación de marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Procesamiento de audio largo mediante decodificación por fragmentos de 30 segundos.
- No soporta traducción de voz (`translate: false`), a diferencia del large-v3 completo.
- No soporta streaming (`streaming: false`).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso, al ser un modelo exclusivamente ASR.
- Soporte de caracteres no latinos mediante CER en idiomas como `ja` (4,82 %), `ko` (5,24 %), `zh` (8,5 %), `th` (13,15 %) y `yue` (34,62 %).

## Casos de uso
- Transcripción de reuniones y actas en español: el modelo obtiene un WER de 3,12 % en FLEURS-es y procesa audio largo por fragmentos de 30 segundos, lo que permite generar actas automáticas de reuniones de varias horas en una CPU moderna con la cuantización Q8_0.
- Subtitulado de vídeo multilingüe: con marcas de tiempo a nivel de segmento y detección de idioma, se puede integrar en pipelines de postproducción para generar subtítulos SRT en más de 90 idiomas sin necesidad de GPU dedicada.
- Atención al cliente con transcripción de llamadas: el modelo transcribe grabaciones de centros de contacto en español, catalán, gallego y euskera (WER 5,42 %, 12,76 % y 12,76 % respectivamente en FLEURS), permitiendo análisis de calidad y extracción de información posterior.
- Accesibilidad para contenido audiovisual: transcripción en tiempo casi real de podcasts y vídeos educativos en Q4_K_M (536 MB) sobre portátiles con CPU, con un WER de 2,04 % en inglés LibriSpeech test-clean.
- Investigación lingüística y corpus de habla: generación de transcripciones masivas en idiomas de bajos recursos (por ejemplo `hi` con WER 18,85 %, `ta` con 27,41 %, `vi` con 9,48 %) para construir corpus anotados.
- Despliegue en dispositivos de borde: con cuantización Q4_K_M de 536 MB, el modelo cabe en Raspberry Pi o mini-PC con CPU, útil para transcripción local sin conexión en entornos sanitarios o industriales.
- Integración en pipelines de análisis de audio: mediante `transcribe.cpp` se puede llamar desde scripts de Python o C++ para procesar lotes de ficheros de audio en servidores sin GPU.

## Benchmarks y rendimiento
Resultados de WER/CER en FLEURS (cuantización Q8_0) y LibriSpeech test-clean (varias cuantizaciones), tal como figuran en la model card:

| Benchmark | Idioma | Metrica | Q8_0 | F16 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|---|
| FLEURS | es | WER | 3,12 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | it | WER | 2,77 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | en | WER | 4,38 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | pt | WER | 4,17 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | de | WER | 4,54 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | fr | WER | 5,51 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | ja | CER | 4,82 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | ko | CER | 5,24 % | no disponible | no disponible | no disponible | no disponible |
| FLEURS | zh | CER | 8,5 % | no disponible | no disponible | no disponible | no disponible |
| LibriSpeech test-clean | en | WER | 2,01 % | 2,01 % | 2,01 % | 2,03 % | 2,04 % |

Rendimiento en tiempo real (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 4,97 |
| Apple M4 Max | Metal | 43,66 |
| Ryzen 4750U | CPU | 1,43 |
| Ryzen 4750U | Vulkan | 3,09 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: F16 ~1,63 GB; Q8_0 ~886 MB; Q6_K ~693 MB; Q5_K_M ~620 MB; Q4_K_M ~536 MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD/Intel/NVIDIA) es suficiente; no requiere GPU de datacenter como A100 o H100 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM, e incluso en CPU sin GPU.
- Opciones de despliegue: `transcribe.cpp` (librería oficial), y por compatibilidad de formato GGUF puede evaluarse con herramientas GGUF genéricas, aunque la model card solo valida `transcribe.cpp`.
- Latencia y throughput: RTF de 4,97 en CPU de Apple M4 Max y 43,66 con Metal; RTF de 1,43 en CPU Ryzen 4750U y 3,09 con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-gguf (este) | 808.904.208 | Ventanas de 30 s, decodificación encadenada | MIT | Hugging Face, transcribe.cpp | Sin traducción de voz, sin streaming |
| openai/whisper-large-v3-turbo | ~808 M | Ventanas de 30 s | MIT | Hugging Face | Modelo base en formato original (safetensors) |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | MIT | Hugging Face | Soporta traducción de voz; mayor tamaño |
| whisper-large-v3-turbo GGUF de handy-computer | ~808 M | Ventanas de 30 s | MIT | Hugging Face | Conversión de referencia con mismas cuantizaciones |

## Limitaciones y advertencias
- El modelo no soporta traducción de voz (`translate: false`), por lo que no puede usarse para traducir audio de un idioma a texto en otro.
- No soporta streaming (`streaming: false`); la transcripción se realiza por fragmentos completos de 30 segundos, lo que introduce latencia en aplicaciones en tiempo real.
- Riesgo de alucinación en audio con ruido, silencios largos o música, comportamiento conocido en la familia Whisper.
- Rendimiento muy desigual entre idiomas: WER superiores al 100 % en `am` (146,29 %), `sd` (122,1 %), `sn` (110,94 %), `ka` (109,21 %), `tg` (106,06 %), `uz` (102,52 %), `mn` (101,49 %), `so` (101,29 %) y `as` (101,22 %); CER superiores al 100 % en `lo` (115,41 %) y `my` (121,67 %). No es adecuado para producción en esos idiomas.
- Los benchmarks FLEURS solo se han publicado para la cuantización Q8_0; no hay datos de WER/CER para F16, Q6_K, Q5_K_M ni Q4_K_M en FLEURS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base `openai/whisper-large-v3-turbo` antes de desplegar en producción.
- El modelo fue validado contra transformers en una fecha concreta (2026-09-13) y contra un commit específico de `transcribe.cpp`; cambios posteriores en la librería podrían alterar el comportamiento.

## Enlaces
- Hugging Face: https://huggingface.co/ZannCudo/whisper-large-v3-turbo-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Commit del modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/commit/41f01f3
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Conversión de referencia handy-computer: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf
- Paper Whisper (arXiv:2212.04356)
