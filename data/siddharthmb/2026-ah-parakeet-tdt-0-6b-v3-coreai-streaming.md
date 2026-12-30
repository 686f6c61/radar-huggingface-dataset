# siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming

## Resumen

`2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming` es un export en formato Core AI del reconocedor de voz `nvidia/parakeet-tdt-0.6b-v3`, publicado por el usuario `siddharthmb`. No es un modelo entrenado desde cero: es una conversión a los formatos propietarios de Apple (`aimodel`, `aimodelc`) pensada para ejecutarse en el Neural Engine y la GPU de dispositivos iOS y macOS mediante la librería Swift `CoreAISpeech` del repositorio `apple/coreai-models`.

El paquete incluye dos variantes de ventana deslizante: `streaming150` (150 frames de encoder de 80 ms, es decir, 12 s de ventana total con 1,92 s de latencia) para transcripción en vivo mientras se graba, y `streaming750` (750 frames, 60 s de ventana) para una segunda pasada de re-transcripción tras finalizar la grabación. Los pesos están en float16 sin cuantización adicional ni fine-tuning, y el repositorio ocupa 10,1 GB porque incluye los bundles planos, las versiones compiladas ahead-of-time para varios chips y los procesadores asociados.

Su relevancia es práctica: demuestra cómo llevar un modelo ASR de NVIDIA de 0,6 B de parámetros a inferencia local en dispositivos Apple con geometría de streaming explícita, sin depender de servidores. Es un artefacto de despliegue, no una contribución de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) sobre encoder NeMo/Conformer; exportada a tres programas Core AI (encoder, decoder_step, joint) |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de streaming: 150 frames (12 s) en `streaming150`; 750 frames (60 s) en `streaming750`; frames de 80 ms |
| Tipos de cuantizacion | float16 (sin cuantización adicional; el repo incluye variantes compiladas pero no cuantizadas) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | no disponible |
| Formato de pesos | Core AI: `.aimodel` (bundle plano) y `.aimodelc` (compilado ahead-of-time); carpetas `processor/` con tokenizer y extractor de features |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT (Token-and-Duration Transducer) de NVIDIA, una variante de RNN-T en la que el decoder predice conjuntamente el token y su duración, lo que reduce el número de pasos de decodificación frente a RNN-T clásico. El export divide el grafo en tres assets Core AI: `encoder`, `decoder_step` y `joint`, más un `metadata.json` con la configuración del modelo y la geometría de streaming (contexto izquierdo, chunk y contexto derecho en frames de 80 ms).

No hay entrenamiento nuevo en este repositorio: los pesos provienen de `nvidia/parakeet-tdt-0.6b-v3` y se exportan a float16. La model card menciona `openslr/librispeech_asr` como dataset asociado, pero no detalla composición, número de tokens ni si hubo RLHF o DPO. La única modificación técnica documentada respecto al export original es que, en los bundles para Neural Engine, la entrada `attention_mask` del encoder pasa de booleana a float16 (comparación con 0,5 antes del grafo), necesaria para que el compilador de Core AI genere un asset cargable; en PyTorch las salidas en frames válidos coinciden hasta cinco decimales. También se completa la lista de constantes del `manifest.plist` de cada asset, porque `coreai-build` omitía pesos del Neural Engine cuando otra parte del modelo usaba una constante almacenada y la carga fallaba con `failedToSpecialize`.

## Capacidades

- Reconocimiento automático de voz (ASR) en streaming y en modo offline por ventanas.
- Transcripción en vivo con latencia de 1,92 s en la variante `streaming150` (chunk de 0,96 s más contexto derecho de 0,96 s).
- Re-transcripción de audio ya grabado con ventana de 60 s en `streaming750`, pensada como segunda pasada de mayor precisión.
- Decodificación TDT con predicción conjunta de token y duración.
- Ejecución local en dispositivo con aceleración por Neural Engine o GPU vía Core AI.
- Carga de bundles compilados ahead-of-time para reducir el tiempo de primera carga (de 41,4 s a 3,4 s en M3 con `streaming150`, y de 50,2 s a 7,6 s con `streaming750`, en una única ejecución medida).
- No se documentan capacidades de traducción, diarización, timestamps por palabra, tool calling ni multimodalidad.

## Casos de uso

- Transcripción en vivo en una app iOS de notas de voz: el bundle `streaming150` procesa el audio mientras se graba con 1,92 s de latencia, adecuado para subtítulos o dictado en tiempo real sin salir del dispositivo.
- Segunda pasada de precisión tras finalizar la grabación: `streaming750` re-transcribe el audio completo con una ventana de 60 s, corrigiendo errores de la pasada en streaming antes de guardar la transcripción final.
- Dictado offline en macOS: los bundles compilados para `h15g` (M3) cargan en 3,4-7,6 s en frío y permiten dictado sin conexión en apps de escritorio.
- Procesamiento de reuniones largas por segmentos: encadenando ventanas de 60 s con solapamiento se cubren grabaciones de varios minutos manteniendo el consumo de memoria acotado al tamaño de la ventana.
- Integración en pipelines de accesibilidad: subtitulado local de contenido de audio en apps para personas con discapacidad auditiva, sin enviar audio a servidores.
- Evaluación de despliegue en dispositivo: el repositorio sirve como referencia para medir coste de carga en frío frente a caché (0,8 s y 1,4 s en Neural Engine; 0,4 s y 0,5 s en GPU, según las pruebas del autor en un iPhone 17 Pro).
- Prototipado de ASR embebido en Swift: la librería `CoreAISpeech` carga los bundles directamente, lo que facilita comparar geometrías de streaming sin reescribir el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se midió word error rate en ningún bundle compilado; las únicas comprobaciones son cualitativas (transcripción idéntica al bundle plano en un clip de 20 s con 14 palabras y en una utterance de LibriSpeech) y tiempos de carga en frío y en caché en un iPhone 17 Pro (iOS 27.3.1) y un Mac con M3.

## Requisitos de hardware

- Tamaño de cada bundle: 1,2 GB en float16; el repositorio completo ocupa 10,1 GB por incluir bundles planos y compilados.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño del bundle, del orden de 1,2-2 GB de memoria residente.
- GPU y aceleradores recomendados: Neural Engine o GPU de chips Apple. Los bundles compilados están etiquetados por arquitectura: `h16p` (A17 Pro), `h17p` (A18 y A18 Pro), `h18p` (A19 y A19 Pro), `h15g` (M3).
- Compatibilidad con GPU de consumo: no aplica; el formato Core AI es específico de Apple y no se ejecuta en GPUs NVIDIA o AMD.
- Opciones de despliegue: Core AI en iOS y macOS mediante `CoreAISpeech` (Swift); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de streaming de 1,92 s en `streaming150`; tiempos de carga medidos en un iPhone 17 Pro con iOS 27.3.1: en frío 17 s (streaming150) y 24,5 s (streaming750) con Neural Engine, 4,5 s y 4,0 s con GPU; en caché 0,8 s y 1,4 s con Neural Engine, 0,4 s y 0,5 s con GPU. En M3 con bundles compilados: 3,4 s frente a 41,4 s (streaming150) y 7,6 s frente a 50,2 s (streaming750). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming` | 0,6 B | 12 s o 60 s por ventana | Core AI (`.aimodel`, `.aimodelc`) | no disponible | Hugging Face, solo Apple |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | no disponible en la información proporcionada | NeMo / PyTorch | no disponible | Hugging Face, multiplataforma |
| Whisper (variantes pequeñas) | 39 M - 244 M | 30 s fijas | PyTorch, GGUF, Core ML | MIT (según versión) | Amplia, multiplataforma |

La comparación con Whisper es solo orientativa: no se dispone de datos de WER del modelo base ni de este export, por lo que no es posible establecer una comparativa de rendimiento. La diferencia clave frente a `nvidia/parakeet-tdt-0.6b-v3` es el formato: este export solo funciona en dispositivos Apple con Core AI, mientras que el original se ejecuta en entornos NeMo/PyTorch.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3` antes de distribuirlo.
- Idiomas soportados no documentados en esta ficha; el modelo base puede tener cobertura multilingüe, pero no se detalla aquí.
- Los bundles compilados solo cargan en la arquitectura para la que se compilaron (`AIModel.deviceArchitectureName` debe coincidir); en cualquier otro caso hay que usar los bundles planos.
- Los bundles para Neural Engine fallan con `failedToSpecialize` si se selecciona `.cpuOnly`; para CPU hay que usar los bundles planos.
- Un fallo de carga de un `.aimodelc` dañado puede abortar el proceso dentro del compilador de Core AI en macOS 27 en lugar de lanzar un error capturable; se recomienda un mecanismo de fallback seguro entre lanzamientos.
- Los bundles planos para Neural Engine dejan un archivo de unos 1,1 GB en la carpeta temporal en cada carga, incluso con el modelo en caché; los bundles Neural Engine del repositorio no.
- La validación es muy limitada: un clip de 20 s con 14 palabras en iPhone y una utterance de LibriSpeech en M3; no hay medición de WER.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones o inserciones de texto.
- El repositorio mezcla bundles planos y compilados en un mismo árbol de 10,1 GB; hay que seleccionar la carpeta correcta para cada dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddharthmb/2026.Ah.parakeet-tdt-0.6b-v3-coreai-streaming
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Librería Core AI de Apple: https://github.com/apple/coreai-models
- Documentación de compilación ahead-of-time de Core AI: https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time
- Dataset asociado: https://huggingface.co/datasets/openslr/librispeech_asr
