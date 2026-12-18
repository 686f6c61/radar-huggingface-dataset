# siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming

## Resumen

Este repositorio contiene dos exportaciones en formato Core AI del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3, realizadas por el usuario siddharthmb para su uso en una aplicación de transcripción local en iOS y macOS. Cada carpeta de nivel superior es un bundle completo, cargable mediante la librería Swift CoreAISpeech del proyecto apple/coreai-models, con pesos en float16 y sin cuantización adicional ni ajuste fino.

El modelo base es un reconocedor de voz multilingüe de NVIDIA con arquitectura TDT (Token-and-Duration Transducer) y aproximadamente 0.6 mil millones de parámetros, de ahí el sufijo 0.6b. Las dos variantes se diferencian por la geometría de ventana de streaming: la de 150 frames (12 s de ventana total, 1.92 s de latencia) para transcripción en vivo durante la grabación, y la de 750 frames (60 s de ventana) para una segunda pasada de re-transcripción tras finalizar la grabación.

Su relevancia radica en que muestra el patrón de despliegue de un modelo ASR de NVIDIA en el ecosistema de Apple Core AI, con variantes compiladas ahead-of-time para macOS e iOS que reducen drásticamente el tiempo de carga en frío (de decenas de segundos a unos pocos segundos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), exportada como tres programas Core AI: encoder, decoder_step y joint |
| Parametros totales | Aproximadamente 0.6B (modelo base nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de streaming fija: 150 frames encoder (12 s, 80 ms/frame) en streaming150; 750 frames (60 s) en streaming750 |
| Tipos de cuantizacion | float16 (sin cuantizacion adicional); los .aimodelc son compilados ahead-of-time, no cuantizados |
| Idiomas soportados | Multilingue segun el modelo base (NVIDIA Parakeet TDT 0.6B v3); lista concreta no disponible en la informacion proporcionada |
| Licencia | CC-BY-4.0 (licencia del modelo base NVIDIA); el repositorio no indica licencia propia |
| Formato de pesos | Core AI program assets: .aimodel (y .aimodelc compilados ahead-of-time), mas metadata.json y carpeta processor/ |

## Arquitectura y entrenamiento

El modelo base NVIDIA Parakeet TDT 0.6B v3 emplea la arquitectura TDT (Token-and-Duration Transducer), una variante de los transducers de reconocimiento de voz que predice conjuntamente el token y su duración, lo que permite saltos temporales variables y reduce la latencia en decodificación. La exportación a Core AI divide el modelo en tres programas: encoder, decoder_step y joint, cada uno empaquetado como archivo .aimodel (o .aimodelc compilado).

No hay información sobre el entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO). El dataset citado en los tags, openslr/librispeech_asr, aparece como referencia de evaluación o ejemplo, no como datos de entrenamiento. La exportación se realizó con la receta sin modificar `models/parakeet/export.py` del repositorio apple/coreai-models en el commit 505a54a, con `--streaming --dtype float16` y geometrías de contexto izquierdo, chunk y derecho de 126/12/12 para streaming150 y 250/250/250 para streaming750.

## Capacidades

- Reconocimiento automático del habla (ASR) en streaming, con ventana de contexto fija y latencia controlada.
- Transcripción en vivo durante la grabación (variante streaming150, latencia de 1.92 s).
- Re-transcripción de audio completo en una segunda pasada con ventana de 60 s (variante streaming750).
- Multilingüismo heredado del modelo base NVIDIA Parakeet TDT 0.6B v3.
- Ejecución local en dispositivo (on-device) en iOS y macOS mediante Core AI de Apple.
- Variantes compiladas ahead-of-time (.aimodelc) para reducir el tiempo de carga en frío.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción en vivo en apps de notas de voz en iOS/macOS: la variante streaming150 permite mostrar texto mientras se graba con una latencia de 1.92 s, adecuada para dictado y notas rápidas.
- Re-transcripción de calidad tras finalizar la grabación: la variante streaming750 re-procesa el audio completo con una ventana de 60 s para mejorar la precisión de la transcripción final.
- Subtitulado de reuniones o entrevistas grabadas en local: el modelo procesa el audio en el dispositivo sin enviar datos a la nube, lo que resulta útil en contextos con requisitos de privacidad.
- Búsqueda de texto en archivos de audio: transcribir grabaciones almacenadas localmente para indexarlas y permitir búsquedas por contenido.
- Accesibilidad en dispositivos Apple: subtítulos en tiempo real para personas con discapacidad auditiva en conversaciones presenciales o contenido reproducido.
- Dictado por voz en aplicaciones de productividad: integración en editores de texto o apps de correo mediante la librería CoreAISpeech, con carga rápida gracias a los bundles compilados ahead-of-time.
- Procesamiento por lotes de audio en macOS: usar la variante streaming750 para transcribir lotes de archivos de audio con ventanas largas y menor número de cortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta mediciones de tiempo de carga en frío de los bundles compilados frente a los no compilados (por ejemplo, 3.4 s frente a 41.4 s en streaming150, y 7.6 s frente a 50.2 s en streaming750, en una ejecución sobre un Mac con arquitectura h15g), así como una verificación de transcripción idéntica en una utterance de LibriSpeech test-clean.

## Requisitos de hardware

- Cada bundle ocupa aproximadamente 1.2 GB en disco; el repositorio completo ocupa 7.5 GB.
- Pesos en float16, sin cuantización adicional; no se dispone de estimaciones de VRAM para GPU convencionales porque el formato Core AI está orientado a Apple Silicon y Neural Engine/GPU de Apple.
- Hardware objetivo: Mac con arquitectura h15g (verificado) e iPhone con arquitectura h17p (esperado iPhone 17 Pro, no confirmado en dispositivo).
- En iOS, las arquitecturas h16p, h17p y h18p requieren compilación con `--preferred-compute gpu` y carga con `SpecializationOptions(preferredComputeUnitKind: .gpu)`; el compilador del Neural Engine falla con la opción por defecto.
- Despliegue: librería CoreAISpeech del repositorio apple/coreai-models; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia de streaming: 1.92 s en la variante streaming150 (chunk + contexto derecho de 12 + 12 frames a 80 ms/frame).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming (este) | ~0.6B | 12 s (streaming150) / 60 s (streaming750) | Core AI (.aimodel, .aimodelc) | CC-BY-4.0 (base) | Hugging Face, 356 descargas |
| nvidia/parakeet-tdt-0.6b-v3 | ~0.6B | No disponible en la información proporcionada | Pesos NVIDIA (no especificado aquí) | CC-BY-4.0 | Hugging Face (modelo base) |
| Otras alternativas ASR de ~0.6B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La licencia del repositorio no está indicada explícitamente; el uso queda sujeto a la licencia CC-BY-4.0 del modelo base NVIDIA, que exige atribución.
- Los bundles compilados ahead-of-time (.aimodelc) son experimentales: solo deben usarse en dispositivos cuya `AIModel.deviceArchitectureName` coincida con la arquitectura compilada, y es necesario un fallback seguro porque una carga fallida puede abortar el proceso (fallo en `libODIECompiler` observado en macOS 27) en lugar de lanzar un error capturable.
- Las variantes para iOS (h17p) no han sido probadas en dispositivo; solo se ha verificado la compilación.
- El modelo está orientado exclusivamente al ecosistema Apple Core AI; no es directamente utilizable en otros runtimes sin reconversión.
- La ventana de streaming es fija: 12 s en streaming150 y 60 s en streaming750, lo que limita el contexto disponible en cada pasada.
- No hay información sobre sesgos, tasas de alucinación ni cobertura lingüística concreta en la documentación proporcionada.
- El rendimiento en precisión (WER) no está documentado en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio apple/coreai-models: https://github.com/apple/coreai-models
- Commit de la receta de exportación: https://github.com/apple/coreai-models/commit/505a54a4f578ad91c98be20f0570266178692d77
- Documentación de compilación ahead-of-time de Core AI: https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time
