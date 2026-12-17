# RamsesCamas/TinyOmni-ES-0.8B

## Resumen

TinyOmni-ES-0.8B es un modelo multimodal unificado de 853 millones de parametros desarrollado por RamsesCamas, orientado al espanol y construido sobre el backbone Qwen3.5-0.8B. Integra procesamiento de audio, imagen, video y texto en un unico transformer, inyectando tokens de cada modalidad en las mismas capas de atencion mediante `masked_scatter`, el mecanismo que Qwen3.5 emplea de forma nativa para imagen y video. El resultado es una fusion cross-modal real en lugar de un pipeline de modelos independientes.

El modelo resuelve un problema practico: disponer de un asistente multimodal en espanol que quepa en hardware modesto (menos de 1.000 millones de parametros) y que cubra voz, vision y texto con una sola inferencia. Combina el encoder congelado de Whisper-small (244M) con un AudioProjector entrenado (3,7M) y el ViT nativo de Qwen3.5 (100M) sobre una arquitectura hibrida DeltaNet + atencion completa de 24 capas (18 DeltaNet de atencion lineal y 6 de atencion completa).

Su relevancia actual radica en tres factores: la licencia Apache 2.0 permite uso comercial sin restricciones, el tamano permite despliegue en GPU de consumo y en dispositivos via ONNX Runtime (existe una variante ONNX del mismo autor), y el entrenamiento incluye una fase de GRPO con cinco funciones de recompensa orientadas a reducir alucinacion y mejorar la calidad en espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido DeltaNet (atencion lineal) + atencion completa, con encoders de audio y vision |
| Parametros totales | 852.985.920 (853M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (existe variante ONNX para inferencia en dispositivo) |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), mas audio_projector.pt para el proyector de audio |

## Arquitectura y entrenamiento

El backbone es `Qwen3_5ForConditionalGeneration` con 853M de parametros y 24 capas: 18 capas DeltaNet (atencion lineal) y 6 capas de atencion completa. Sobre el se acoplan tres flujos de entrada: audio (WAV a 16 kHz pasa por el encoder de Whisper-small, congelado, de 244M, seguido de un AudioProjector MLP de 768 a 1024 dimensiones con 3,7M de parametros entrenables), imagen y video (ViT nativo de Qwen3.5, 100M, parte del backbone) y texto (capa de embeddings estandar). Todos los tokens de modalidad (`<|audio_pad|>`, `<|image_pad|>`, `<|video_pad|>`) se inyectan con `masked_scatter` en las mismas capas de atencion.

El entrenamiento se estructuro en tres fases: Phase 1 entrena el AudioProjector con el optimizador Muon sobre 100.000 muestras de mel, alcanzando un WER de 19,18%; Phase 2 realiza un SFT conjunto de audio, vision y texto con LoRA sobre 22.000 muestras mixtas; Phase 3 aplica GRPO con cinco funciones de recompensa (alucinacion, solapamiento de palabras clave, concision, espanol y formato). No se indica el numero total de tokens de entrenamiento del backbone ni la composicion completa del dataset.

Una innovacion destacable es el mecanismo de inyeccion unificado: en lugar de concatenar secuencias o usar adaptadores separados por modalidad, se reutiliza el mismo esquema de `masked_scatter` que Qwen3.5 emplea para imagen y video, lo que permite que audio, imagen y texto compitan por atencion en las mismas capas. La model card advierte de una correccion de claves en `model.safetensors` (revision `defdeb8` tenia prefijos duplicados que dejaban LLM y ViT inicializados al azar con transformers >= 5.2); los tensores no cambiaron, solo los nombres.

## Capacidades

- Generacion de texto en espanol con foco en calidad factual (la model card reporta correccion de alucinaciones tras GRPO).
- Descripcion de imagenes en espanol mediante el ViT nativo de Qwen3.5.
- Procesamiento de video a traves del mismo ViT nativo (tokens `<|video_pad|>`).
- Transcripcion y comprension de audio en espanol usando el encoder de Whisper-small y el AudioProjector.
- Fusion cross-modal real: audio, imagen, video y texto comparten las mismas capas de atencion.
- Capacidades conversacionales multi-turno con plantilla de chat (`apply_chat_template`).
- Orientado a accesibilidad (tag `accessibility`), con soporte de TTS en el ecosistema del autor (tag `tts`).
- No se documenta soporte explicito de tool calling ni de modo de razonamiento extendido en la informacion disponible.
- No se documenta capacidad de generacion de codigo ni de matematicas avanzadas.

## Casos de uso

- Descripcion de imagenes para accesibilidad: el modelo genera descripciones en espanol de fotografias (por ejemplo, "Calle de construccion con tierra y piedra en el patio de un edificio") con un ViT nativo de 100M, adecuado para lectores de pantalla y aplicaciones de asistencia visual en movil.
- Transcripcion de audio en espanol: el encoder de Whisper-small con el AudioProjector permite convertir voz a texto con un WER reportado del 21,24% en Common Voice ES, util para subtitulado, notas de reunion y dictado.
- Asistente conversacional multimodal en dispositivo: con 853M de parametros y una variante ONNX, cabe en telefonos Android y CPUs, lo que lo hace viable para asistentes offline sin conexion.
- Analisis de video corto: los tokens `<|video_pad|>` permiten resumir o describir clips en espanol dentro de las mismas capas que el texto, adecuado para moderacion de contenido o catalogacion de material audiovisual.
- Atencion al cliente por voz en espanol: la combinacion de audio de entrada y texto de salida con plantilla de chat permite construir agentes de voz multi-turno con contexto conversacional.
- Procesamiento de documentos con imagen y texto: al aceptar imagen y texto en la misma peticion, puede extraer informacion de capturas, formularios o carteles en espanol y responder preguntas sobre ellos.
- Educacion y tutoria en espanol: el entrenamiento con GRPO orientado a calidad factual y formato reduce alucinaciones, lo que lo hace apropiado para respuestas guiadas en entornos educativos de bajo coste.

## Benchmarks y rendimiento

| Modalidad | Metrica | TinyOmni-ES | Qwen3.5 Vanilla | Delta |
|---|---|---|---|---|
| Audio | WER (Common Voice ES) | 21,24% | N/A | — |
| Vision | Keyword Overlap (XM3600) | 0,279 | 0,071 | +295% |
| Vision | BERTScore F1 (XM3600) | 0,781 | 0,624 | +25% |
| Texto | Calidad factual | Correcta | Alucina | Corregido |

Adicionalmente, la fase 1 de entrenamiento del AudioProjector reporta un WER de 19,18% sobre 100.000 muestras de mel. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en bfloat16 para los pesos del backbone (853M parametros), mas el encoder de Whisper-small (244M, ~0,5 GB en fp16) y el AudioProjector (3,7M). En la practica, entre 2,5 y 3,5 GB para el pipeline completo de audio; para vision y texto, alrededor de 2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100; en estas dos ultimas el cuello de botella es la latencia de carga, no la memoria.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.). Existe una variante ONNX para CPU y Android.
- Opciones de despliegue: transformers (con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`), ONNX Runtime (via `RamsesCamas/TinyOmni-ES-0.8B-ONNX`), y despliegue en endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyOmni-ES-0.8B | 853M | No disponible | Audio, imagen, video, texto | Apache 2.0 | Hugging Face + ONNX |
| Qwen3.5-0.8B (base) | 853M | No disponible | Imagen, video, texto | Apache 2.0 | Hugging Face |
| Whisper-small | 244M | No aplica (audio) | Audio | MIT | Hugging Face |
| Qwen2-Audio (referencia) | ~7B | No disponible | Audio, texto | Apache 2.0 | Hugging Face |

Frente a Qwen3.5-0.8B vanilla, TinyOmni-ES anade la modalidad de audio y mejora la calidad en espanol (Keyword Overlap +295% y BERTScore F1 +25% en XM3600, segun la model card). Frente a Whisper-small, amplia el alcance a vision y texto con un coste de parametros mayor. Frente a Qwen2-Audio, es aproximadamente ocho veces menor en parametros, lo que reduce requisitos de hardware a cambio de menor capacidad general.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en espanol y sobre datasets como Common Voice ES y XM3600, puede heredar los sesgos de dichos corpus.
- Riesgo de alucinacion: la model card indica que Qwen3.5 vanilla alucina y que TinyOmni-ES corrige este comportamiento mediante GRPO, pero no se aportan metricas cuantitativas de tasa de alucinacion.
- Limitaciones de contexto e idioma: solo se declara soporte de espanol (`language: es`); no se documenta la longitud de contexto, lo que impide garantizar ventanas largas. El WER de 21,24% en audio implica un margen de error notable en transcripcion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: la carga del AudioProjector requiere descargar y ejecutar `audio_projector.py` y `audio_projector.pt` por separado, ademas de cargar el encoder de Whisper-small desde `openai/whisper-small`; no es un pipeline de un solo `from_pretrained`. La revision `defdeb8` tenia claves duplicadas que dejaban LLM y ViT inicializados al azar con transformers >= 5.2; es imprescindible usar la revision corregida. El modelo tiene solo 13 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RamsesCamas/TinyOmni-ES-0.8B
- Variante ONNX: https://huggingface.co/RamsesCamas/TinyOmni-ES-0.8B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Encoder de audio: https://huggingface.co/openai/whisper-small
