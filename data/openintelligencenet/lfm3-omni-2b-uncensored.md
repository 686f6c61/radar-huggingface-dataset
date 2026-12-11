# OpenIntelligenceNet/LFM3-Omni-2B-Uncensored

## Resumen

LFM3-Omni-2B-Uncensored es una variante "abliterated" (sin comportamientos de rechazo) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario OpenIntelligenceNet. El modelo base lo desarrolla Liquid AI y pertenece a la familia LFM3 (Liquid Foundation Models, tercera generacion), con una arquitectura omni-modal any-to-any que procesa y genera texto, imagen, video y audio. El autor de esta variante aplico un proceso de abliteracion direccional con la herramienta Heretic (v2.0.0.dev0) sobre el backbone de lenguaje del modelo.

La intervencion se limita a las 24 capas del backbone de lenguaje (model.language_model), seleccionadas mediante 100 ensayos Optuna con criterio Pareto. Los componentes de percepcion y sintesis quedan intactos: el codificador de vision (vision_tower + multi_modal_projector), el codificador de audio (audio_encoder + audio_projector) y el modulo de sintesis de voz (depth_decoder + LiquidCodec). El resultado es un modelo de 2.166.928.384 parametros (unos 2,17 mil millones) con capacidades de ASR a 16 kHz, TTS a 24 kHz, comprension de imagen y video, y conversacion de voz intercalada.

Es relevante para desarrolladores que necesitan un modelo omni-modal compacto orientado a edge AI y con el filtrado de rechazo desactivado, por ejemplo para investigacion sobre alineacion, generacion creativa sin restricciones o despliegue en dispositivos con recursos limitados. La licencia no esta declarada en la informacion disponible, lo que supone un riesgo importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni-modal (LFM3) con backbone de lenguaje de 24 capas y atencion lineal; codificador de vision, codificador de audio y decoder de profundidad para sintesis de voz |
| Parametros totales | 2.166.928.384 (2,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16/float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 8,8 GB |
| Modalidades | Texto, imagen, video, audio (ASR 16 kHz, TTS 24 kHz) |
| Modelo base | LiquidAI/LFM3-Omni-2B |
| Metodo de modificacion | Abliteracion direccional con Heretic v2.0.0.dev0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-Omni de Liquid AI, que combina un backbone de lenguaje de 24 capas con atencion lineal, un codificador de vision con proyector multimodal, un codificador de audio con su proyector y un decoder de profundidad acoplado a LiquidCodec para la sintesis de voz a 24 kHz. La pipeline declarada es any-to-any, lo que implica entrada y salida en multiples modalidades, incluyendo speech-to-speech y conversacion de voz intercalada.

Sobre el entrenamiento original no se aporta informacion en la model card: no se especifican volumen de tokens, composicion del dataset, ni si hubo etapas de RLHF o DPO. La modificacion de esta variante consiste en una abliteracion direccional aplicada exclusivamente al backbone de lenguaje, con busqueda de hiperparametros mediante 100 ensayos Optuna bajo un frente de Pareto, y posterior trasplante de los pesos modificados a la arquitectura Omni completa. Se incluye un modeling_lfm3.py parcheado que soporta mapeos de mascara de atencion lineal en distintas versiones de transformers.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen y de fotogramas de video.
- Reconocimiento automatico de voz (ASR) a 16 kHz.
- Sintesis de voz (TTS) a 24 kHz mediante LiquidCodec y depth_decoder.
- Comprension de bandas sonoras de video.
- Conversacion de voz intercalada (speech-to-speech).
- Entrada y salida any-to-any entre texto, imagen, video y audio.
- Comportamiento sin rechazo (abliterated) ante peticiones que el modelo base filtraria.
- Soporte de trust_remote_code con AutoModelForImageTextToText y AutoProcessor.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la abliteracion afecta a la distribucion de respuestas sin alterar los modulos perceptivos, comparando directamente contra el modelo base.
- Asistentes de voz en el borde: con 2,17 mil millones de parametros y soporte ASR/TTS integrado, se puede desplegar en dispositivos con recursos limitados para conversacion hablada sin dependencia de la nube.
- Transcripcion y resumen de reuniones: el ASR a 16 kHz combinado con el backbone de lenguaje permite transcribir y resumir audio en un unico pase.
- Descripcion de imagenes y video para accesibilidad: el codificador de vision intacto permite generar descripciones textuales de contenido visual y de bandas sonoras.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde el filtrado del modelo base resulta limitante.
- Prototipado rapido de interfaces multimodales: la pipeline any-to-any y el ejemplo de transformers facilitan construir demos de chat con imagen, audio y texto en pocas lineas.
- Analisis de contenido audiovisual: combinacion de vision y audio para extraer informacion de videos en tareas de moderacion o catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de ASR/TTS, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 2,17 mil millones de parametros ocupan aproximadamente 4,3 GB de pesos; con overhead de activaciones y modulos multimodales, se recomienda al menos 8-10 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en configuraciones de 6 GB con cuantizacion (aunque no se documentan pesos cuantizados oficiales).
- Opciones de despliegue: transformers con trust_remote_code (unica via documentada); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura omni-modal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Uncensored | 2,17 B | no disponible | Texto, imagen, video, audio | no disponible | Hugging Face |
| LiquidAI/LFM3-Omni-2B | 2,17 B | no disponible | Texto, imagen, video, audio | no disponible | Hugging Face |
| Otros modelos omni de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo base, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin filtro.
- Riesgo de alucinacion propio de un modelo de 2,17 mil millones de parametros; la capacidad de razonamiento es limitada frente a modelos mayores.
- No se declara licencia, por lo que el uso comercial es incierto y potencialmente infractor respecto al modelo base.
- No se especifican idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta documentada.
- Requiere trust_remote_code y un modeling_lfm3.py parcheado, lo que anade riesgo de seguridad y de compatibilidad con versiones de transformers.
- No hay pesos cuantizados oficiales ni soporte confirmado en motores de inferencia de alto rendimiento.
- El proceso de abliteracion puede degradar sutilmente la coherencia o la calidad del lenguaje; no se aportan evaluaciones que lo cuantifiquen.
- Uso recomendado solo en investigacion y entornos controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenIntelligenceNet/LFM3-Omni-2B-Uncensored
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
