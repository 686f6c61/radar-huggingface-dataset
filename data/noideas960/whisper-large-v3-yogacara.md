# noideas960/whisper-large-v3-yogacara

## Resumen

whisper-large-v3-yogacara es un modelo de reconocimiento automático del habla (ASR) en chino especializado en terminología budista, desarrollado por el usuario noideas960. Se trata de un ajuste fino completo (full fine-tuning, no LoRA) del modelo openai/whisper-large-v3, que parte de una arquitectura transformer encoder-decoder con 1.543.490.560 parámetros (aproximadamente 1,55B). El objetivo es transcribir conferencias sobre el texto budista *Yogācāra-bhūmi* impartidas por el venerable Miao Jing (玅境長老), reconociendo correctamente términos técnicos como ālaya-vijñāna o śamatha y produciendo salida en chino escrito con puntuación.

La relevancia de esta versión radica en que sustituye a la anterior variante basada en LoRA (noideas960/whisper-large-v3-yogacara-lora) y mejora de forma sustancial sus métricas: reduce el CER de 0,1007 a 0,0795 en un conjunto de validación de 300 segmentos y eleva la tasa de acierto de terminología del 76,7 % al 97,7 %. El cambio clave es que las etiquetas de entrenamiento emplean transcripciones corregidas que reflejan el habla real del conferenciante, en lugar de las actas editadas.

El modelo está pensado para un dominio muy concreto y no como un ASR generalista: se distribuye como pesos completos (6,17 GB) que se cargan directamente con transformers sin necesidad de PEFT, cubre únicamente el idioma chino (con soporte para chino tradicional) y se publica bajo una licencia propia, la yogacara-asr-model-license-1.2, que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parámetros totales | 1.543.490.560 (≈1,55B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (arquitectura Whisper); contexto de texto no disponible |
| Tipos de cuantización | int8 (4 GB de VRAM), fp16 en GPU, fp32 (recomendado por el autor); no se documentan GGUF ni otras |
| Idiomas soportados | zh (chino, incluido chino tradicional) |
| Licencia | yogacara-asr-model-license-1.2 |
| Formato de pesos | safetensors (model.safetensors, 6,17 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v3 de OpenAI: un encoder que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con 1,55B de parámetros en total. El autor realizó un ajuste fino de todos los parámetros (100 % de los pesos entrenables, frente al 0,4 % del adaptador LoRA previo) sobre grabaciones de conferencias budistas, con segmentos de audio de unos 12 segundos y un máximo de 30 segundos.

La innovación principal respecto a la versión LoRA es la estrategia de etiquetado: se usan transcripciones corregidas que se aproximan al registro oral real del conferenciante, en lugar de las actas editadas, lo que mejora la alineación entre audio y texto. No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO; el conjunto de datos asociado es noideas960/yogacara-asr-gold y la métrica declarada es CER. El autor indica que tanto el entrenamiento como la inferencia se realizaron en un equipo Apple Silicon (M5 Ultra), con soporte para MPS.

## Capacidades

- Transcripción de voz a texto en chino (incluido chino tradicional) con salida en estilo escrito y puntuación.
- Reconocimiento preciso de terminología budista especializada del *Yogācāra-bhūmi* (por ejemplo, 阿賴耶識, 奢摩他, 毘缽舍那), con una tasa de acierto declarada del 97,7 %.
- Segmentación manual en ventanas de 30 segundos y generación de salida con marcas de tiempo por segmento (y opción de timestamps a nivel de palabra con `return_timestamps`).
- Decodificación con búsqueda por haces (`num_beams=5`) y control de tokens suprimidos mediante `generation_config.json`.
- Ejecución en CPU, GPU CUDA y Apple Silicon (MPS).
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de archivos de conferencias budistas: el modelo convierte grabaciones largas (por ejemplo, una conferencia de 65 minutos) en un JSON con segmentos y marcas de tiempo, gracias a su ajuste específico sobre este tipo de discurso y su terminología.
- Digitalización y búsqueda de archivos doctrinales: al transcribir con alta fidelidad terminológica, permite indexar y buscar conceptos como 阿賴耶識 en horas de audio, algo que un ASR genérico fallaría al reconocer.
- Generación de subtítulos para vídeos divulgativos: la salida con puntuación y estilo escrito reduce el trabajo de corrección posterior antes de publicar subtítulos en plataformas.
- Investigación filológica y académica: investigadores del budismo Yogācāra pueden obtener transcripciones de referencia para comparar variantes textuales o analizar el vocabulario del conferenciante.
- Archivado institucional de bajo coste: al poder ejecutarse en CPU (a 0,3–0,6 veces la velocidad en tiempo real) o en GPUs de consumo con 8 GB, templos y centros de estudio pueden transcribir su fondo sin infraestructura dedicada.
- Prototipado de asistentes de estudio doctrinal: la transcripción precisa sirve como capa de entrada para pipelines de resumen o de pregunta-respuesta sobre las conferencias, aunque el modelo en sí no genere respuestas.
- Evaluación comparativa de ASR de dominio: sirve como referencia para medir cuánto mejora un ajuste fino completo frente a LoRA en un dominio técnico concreto (CER 0,0795 frente a 0,1007).

## Benchmarks y rendimiento

| Métrica | LoRA (versión anterior) | whisper-large-v3-yogacara (esta versión) |
|---|---|---|
| CER (300 segmentos de validación) | 0,1007 | 0,0795 |
| Tasa de acierto de terminología | 76,7 % | 97,7 % |
| Parámetros entrenables | ≈6M (0,4 %) | 1,55B (100 %) |
| Tamaño de artefacto | 121 MB (adapter) | 6,17 GB (modelo completo) |

No se han publicado en la información disponible resultados frente a otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar), ni comparaciones con Whisper large-v3 sin ajustar más allá de la referencia implícita al modelo base. La prueba cruzada sobre *攝大乘論* (texto no incluido en el entrenamiento) se menciona en la model card, pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4 GB en int8; 8 GB o más en fp32 según la recomendación del autor; fp16 en GPU reduce el consumo respecto a fp32.
- GPU recomendadas: no se especifican modelos concretos; el autor documenta entrenamiento e inferencia en Apple Silicon (M5 Ultra) con MPS. Cualquier GPU CUDA con al menos 8 GB es suficiente por el tamaño del modelo.
- GPU de consumo: sí cabe en tarjetas con 8 GB o más; en int8 bastan 4 GB.
- CPU: funciona, a 0,3–0,6 veces la velocidad en tiempo real (una hora de audio tarda entre 2 y 3 horas).
- Memoria del sistema: 8 GB mínimo, 16 GB recomendado; disco de 7 GB mínimo, 10 GB recomendado.
- Despliegue: transformers (versión 4.44 o superior; probado con 5.x), con PyTorch 2.1 o superior. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica más allá de la referencia de velocidad en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-yogacara | 1,55B | 30 s por segmento | zh | yogacara-asr-model-license-1.2 | Hugging Face (pesos completos) |
| openai/whisper-large-v3 (base) | 1,55B | 30 s por segmento | multilingüe | MIT (según el modelo original) | Hugging Face |
| noideas960/whisper-large-v3-yogacara-lora (versión anterior) | 1,55B + adapter de ≈6M | 30 s por segmento | zh | licencia propia | Hugging Face (requiere PEFT) |

La comparación con otros ASR especializados en chino o en dominios religiosos no está disponible en la información proporcionada. Frente al modelo base, la diferencia medible es el CER en el dominio: 0,0795 en validación frente a los valores del base, que no se detallan en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: el ajuste está orientado a conferencias budistas del *Yogācāra-bhūmi*; su rendimiento en chino general, otros acentos o audio ruidoso no está documentado y probablemente sea inferior al de Whisper large-v3 sin ajustar.
- Sesgo de dominio: el vocabulario y el estilo de salida reflejan el registro oral de un único conferenciante, lo que puede introducir sesgos léxicos y de puntuación en otros contextos.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente en segmentos con silencio, ruido o terminología fuera de dominio.
- Limitación de idioma: solo se declara soporte para chino (zh); no se garantiza el funcionamiento en otros idiomas aunque el modelo base sea multilingüe.
- Segmentación: el autor recomienda cortar manualmente en ventanas de 30 segundos; alimentar audio largo sin segmentar reduce la coherencia y la estabilidad de la salida.
- Licencia: la yogacara-asr-model-license-1.2 es una licencia propia distinta de MIT; deben revisarse sus términos antes de cualquier uso comercial o redistribución.
- Madurez: el repositorio tiene 66 descargas y 0 likes en el momento de la consulta, sin validación independiente conocida; conviene evaluar el modelo en el corpus propio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noideas960/whisper-large-v3-yogacara
- Versión anterior basada en LoRA: https://huggingface.co/noideas960/whisper-large-v3-yogacara-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/noideas960/yogacara-asr-gold
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Licencia del modelo: https://huggingface.co/noideas960/whisper-large-v3-yogacara/blob/main/LICENSE
