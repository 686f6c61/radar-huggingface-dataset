# siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming

## Resumen

Este repositorio contiene dos exportaciones en formato Core AI del reconocedor de voz `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA, preparadas por el usuario `siddharthmb` para su uso en una aplicación de transcripción local en iOS y macOS. Cada carpeta de nivel superior es un bundle completo, idéntico byte a byte a la salida del exportador, que carga la librería Swift `CoreAISpeech` del proyecto `apple/coreai-models`. Los pesos están en float16 y no se ha aplicado cuantización adicional ni ajuste fino: se trata de conversiones de formato, no de modelos nuevos.

El interés práctico está en que fija una geometría de streaming concreta para cada bundle: una ventana de 150 frames de encoder (12 s, con 1,92 s de latencia) pensada para transcripción en vivo mientras se graba, y otra de 750 frames (60 s) para una segunda pasada sobre el audio ya terminado. Además, el repositorio incluye variantes compiladas ahead-of-time con `coreai-build` para macOS y iOS, con datos de carga en frío medidos en un Mac y una variante de iOS sin verificar en dispositivo.

El modelo subyacente es un sistema de reconocimiento automático del habla (ASR) multitarea de unos 0,6 mil millones de parámetros, con decodificación TDT (*Token-and-Duration Transducer*), orientado a transcripción multilingüe. La información disponible no detalla el número exacto de parámetros ni la longitud de contexto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) con encoder, decoder step y joint; exportada a programas Core AI (`.aimodel`) |
| Parametros totales | Aproximadamente 0,6 B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de streaming fija: 150 frames de encoder (12 s) en streaming150 y 750 frames (60 s) en streaming750; 80 ms por frame |
| Tipos de cuantizacion | float16 (sin cuantizacion adicional); variantes compiladas `.aimodelc` en float16 |
| Idiomas soportados | Multilingue segun la model card del modelo base; lista concreta no disponible |
| Licencia | No disponible en el repositorio; el modelo base se publica bajo CC-BY-4.0 segun la model card |
| Formato de pesos | Core AI (`.aimodel` y `.aimodelc` compilados), con `metadata.json` y carpeta `processor/` (tokenizer y extractor de caracteristicas) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v3` es un transducer TDT: un encoder procesa las características mel y un decoder step junto con un joint network emiten tokens y duraciones, lo que permite decodificación no autoregresiva por pasos de duración variable. En estas exportaciones, el encoder, el decoder step y el joint se empaquetan como tres programas Core AI independientes (`_encoder.aimodel`, `_decoder_step.aimodel`, `_joint.aimodel`), más un `metadata.json` con la configuración del modelo y la geometría de streaming (versión de metadatos 0.2, tipo `speech_recognizer`).

No se ha realizado ajuste fino ni cuantización: los pesos son float16 tal cual se exportan. La geometría de ventana se define por número de frames de encoder a izquierda, chunk y derecha: 126/12/12 para streaming150 (10,08 s / 0,96 s / 0,96 s) y 250/250/250 para streaming750 (20 s / 20 s / 20 s), con `window_mel_frames` de 6001 en el caso de 750. La exportación se reproduce con `models/parakeet/export.py` de `apple/coreai-models` en el commit `505a54a`, usando `--streaming --dtype float16` y los parámetros de contexto indicados. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el único dataset referenciado en los metadatos es `openslr/librispeech_asr`.

## Capacidades

- Reconocimiento automático del habla en streaming con ventana deslizante y contexto izquierdo, chunk y derecho configurables.
- Transcripción en vivo con latencia de 1,92 s (chunk más contexto derecho) en el bundle streaming150.
- Segunda pasada de transcripción sobre audio completo con ventana de 60 s en el bundle streaming750.
- Soporte multilingüe heredado del modelo base (idiomas concretos no disponibles).
- Ejecución local en dispositivo mediante Core AI en iOS y macOS, con variantes compiladas ahead-of-time para reducir el tiempo de especialización en la primera carga.
- Integración con la librería Swift `CoreAISpeech` de `apple/coreai-models`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en vivo en una app de notas de voz en iOS o macOS: el bundle streaming150 procesa el audio mientras se graba con 1,92 s de latencia, suficiente para mostrar texto en pantalla durante la dictado sin esperar al final.
- Re-transcripción de calidad tras finalizar la grabación: el bundle streaming750 reprocesa el audio completo con una ventana de 60 s, aprovechando más contexto acústico para corregir errores de la primera pasada.
- Dictado offline en dispositivos Apple: al ejecutarse con Core AI sobre el hardware del dispositivo, no requiere conexión ni envío de audio a servidores, lo que encaja en escenarios de privacidad o entornos sin red.
- Subtitulado o transcripción de reuniones grabadas: la ventana de 60 s del bundle streaming750 permite procesar segmentos largos con coherencia entre frases.
- Integración en pipelines de accesibilidad: transcripción de voz a texto en tiempo real para personas con discapacidad auditiva en apps nativas de Apple.
- Evaluación y prototipado de ASR en dispositivo: las variantes compiladas permiten medir tiempos de carga y latencia reales en Mac (h15g) antes de llevar la app a iPhone, con la advertencia de que la variante iOS (h17p) no está verificada en dispositivo.
- Búsqueda sobre archivos de audio locales: indexar grabaciones transcritas con el bundle de 60 s y buscar por texto sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona una medición de precisión con un arnés de experimentos de la app contra una ejecución PyTorch de contexto completo del modelo original, pero el texto está truncado y no incluye cifras.

Los únicos datos numéricos disponibles son de carga en frío y tiempos de especialización en un Mac con arquitectura `h15g`, comparando bundles compilados frente a los fuente:

| Bundle | Carga en frío (fuente) | Carga en frío (compilado) | Rango en 4 ejecuciones alternas |
|---|---|---|---|
| streaming150 | 41,4 s | 3,4 s | 5,3-7,1 s vs 9,0-26,1 s |
| streaming750 | 50,2 s | 7,6 s | no disponible |

La verificación de transcripción se hizo con una única locución de LibriSpeech test-clean, con resultado idéntico entre bundle fuente y compilado.

## Requisitos de hardware

- VRAM o memoria: cada bundle ocupa aproximadamente 1,2 GB en disco; el repositorio completo suma 7,5 GB. No se especifica el consumo de memoria en ejecución.
- Plataformas soportadas: Core AI en macOS 27.0 y iOS 27.0 (versión mínima de despliegue usada en la compilación).
- GPU recomendadas: no disponible. Las variantes compiladas están atadas a arquitecturas concretas: `h15g` para macOS y `h17p` (probablemente iPhone 17 Pro, sin confirmar) para iOS.
- En consumer GPU: no aplica en el sentido habitual; el despliegue es en hardware Apple mediante Core AI, no en GPU NVIDIA o AMD.
- Opciones de despliegue: Core AI con la librería `CoreAISpeech` de `apple/coreai-models`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: latencia de streaming de 1,92 s en streaming150 (chunk más contexto derecho); no hay cifras de throughput.
- Advertencia de compilación: para las arquitecturas iOS `p` (`h16p`, `h17p`, `h18p`), `coreai-build` falla con segmentation fault en el compilador del Neural Engine si se usa el cómputo por defecto o `neural-engine`; solo compila con `--preferred-compute gpu`, y debe cargarse con `SpecializationOptions(preferredComputeUnitKind: .gpu)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (export Core AI de parakeet-tdt-0.6b-v3) | ~0,6 B | 150 o 750 frames de encoder (12 s o 60 s) | Core AI `.aimodel` / `.aimodelc` | No disponible en el repo; base CC-BY-4.0 | Hugging Face, 0 descargas, 0 likes |
| `nvidia/parakeet-tdt-0.6b-v3` | ~0,6 B | No disponible | Pesos originales de NVIDIA (formato no detallado) | CC-BY-4.0 | Hugging Face, modelo base |
| Otras exportaciones Core AI de `apple/coreai-models` | Variable | Variable | Core AI | Según modelo base | Repositorio GitHub de Apple |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio no está declarada; el uso queda sujeto a la licencia del modelo base (CC-BY-4.0 según la model card), que exige atribución a NVIDIA.
- Los bundles tienen una geometría de ventana fija: no se puede cambiar la longitud de contexto sin reexportar con `export.py`.
- Las variantes compiladas son experimentales y están atadas a una arquitectura de dispositivo concreta; cargarlas en otra arquitectura o si falla la carga requiere volver a los `.aimodel` de nivel superior.
- El loader rechaza un asset compilado renombrado a `.aimodel`; hay que respetar la nomenclatura `.aimodelc` y las entradas de `metadata.json`.
- La variante iOS `h17p` no se ha probado en dispositivo y solo compila con cómputo GPU por un fallo del compilador del Neural Engine.
- La verificación de precisión se limita a una única locución de LibriSpeech test-clean; no hay evaluación multilingüe ni sobre dominios ruidosos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de uso en producción.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera del inglés; el modelo base es multilingüe pero la lista de idiomas no está disponible.
- El texto de la model card está truncado en la sección de precisión, por lo que faltan datos de evaluación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio apple/coreai-models: https://github.com/apple/coreai-models
- Commit de exportación: https://github.com/apple/coreai-models/commit/505a54a4f578ad91c98be20f0570266178692d77
- Documentación de compilación ahead-of-time de Core AI: https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time
- Dataset referenciado: https://huggingface.co/datasets/openslr/librispeech_asr
