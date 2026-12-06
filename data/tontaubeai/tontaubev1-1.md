# TontaubeAI/TontaubeV1.1

## Resumen

TontaubeV1.1 es un modelo de text-to-speech (TTS) multilingue desarrollado por TontaubeAI, disenado para clonacion de voz expresiva, generacion de audio de formato largo y streaming de baja latencia. Se construye sobre los modelos de lenguaje Qwen3-1.7B y Qwen3-0.6B como base, y emplea cuatro predictores causales de codebook (CB0-CB3): CB0 genera audio semantico y duracion a partir del texto, mientras que CB1-CB3, progresivamente mas pequenos, anaden detalle acustico. Esta version anade cinco controles de estilo (velocidad, pausas, entonacion, tono y articulacion) y un adaptador VibeVoice que refina el audio decodificado.

El modelo esta pensado para usarse exclusivamente a traves del servidor de inferencia propio del proyecto (repositorio `craitech/tontaube`), ya que no es un checkpoint compatible con `AutoModelForCausalLM`. El backend vLLM requiere una GPU NVIDIA con al menos 24 GiB de memoria, aunque existe una version int4 de 1,8 GB que funciona en GPUs pequenas y CPUs.

Los idiomas principales son ingles y aleman, con soporte adicional para espanol, frances, italiano, neerlandes y portugues. La licencia es la `tontaube-community-model-license-1.0`, que no es de codigo abierto estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores causales de codebook (CB0-CB3) sobre base Qwen3; adaptador VibeVoice para refinado de audio |
| Parametros totales | No disponible (repo de 6,3 GB en bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto acotado para generacion de formato largo (valor numerico no disponible) |
| Tipos de cuantizacion | bf16 (pesos completos) e int4 (version separada `TontaubeV1.1-int4`); cuantizacion int8 construible con `tontaube quantize` |
| Idiomas soportados | Ingles, aleman, espanol, frances, italiano, neerlandes, portugues |
| Licencia | tontaube-community-model-license-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TontaubeV1.1 no es un transformer de texto convencional, sino un sistema de TTS jerarquico construido sobre Qwen3. El componente CB0 predice audio semantico y duracion a partir del texto tokenizado a nivel de caracter, mientras que CB1, CB2 y CB3, de tamano decreciente, refinan progresivamente los detalles acusticos. El texto hablado usa tokenizacion por caracteres, complementada con controles compactos codificados en BPE para idioma y estilo de habla. Los estilos publicos son `audiobook`, `conversational` y `agentic`.

El modelo se sirve mediante el backend vLLM del servidor de inferencia Tontaube (version v1.4.1 en el momento de la publicacion) y es la fuente para las builds cuantizadas. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El sampling semantico por defecto usa temperatura 0,7 y frequency penalty 0,1; temperaturas mas bajas favorecen la correccion textual y mas altas una entrega mas variada y expresiva.

## Capacidades

- Sintesis de voz multilingue en ingles, aleman, espanol, frances, italiano, neerlandes y portugues.
- Clonacion de voz zero-shot a partir de 5-60 segundos de audio de referencia limpio y de un solo hablante.
- Voces sinteticas incluidas en el paquete.
- Tres estilos de habla: `audiobook`, `conversational` y `agentic`.
- Cinco controles de estilo: `rate` (0-4), `pause` (0-4), `pitch_range` (0-5), `pitch_level` (0-4) y `legato` (0-2).
- Generacion de formato largo con contexto acotado.
- Salida en WAV y streaming de baja latencia en MP3 u Opus.
- Verbalizador de texto en ingles opcional, distribuido por separado (`TontaubeAI/TontaubeV1-Verbalizer`).
- Normalizacion automatica de nivel en referencias de voz muy bajas o muy altas antes de la codificacion.

## Casos de uso

- Audiolibros y narracion de formato largo: el modelo soporta generacion de formato largo con contexto acotado y el estilo `audiobook`, lo que permite narrar capitulos completos manteniendo consistencia de voz.
- Asistentes conversacionales y agentes de voz: el estilo `agentic` y el streaming MP3/Opus de baja latencia lo hacen adecuado para integrarse en pipelines de atencion al cliente o asistentes interactivos que requieren respuesta hablada casi en tiempo real.
- Clonacion de voz para accesibilidad: a partir de 5-60 segundos de referencia se puede reconstruir una voz personal para usuarios que han perdido la capacidad de hablar, con controles de velocidad y tono ajustables.
- Localizacion de contenido multimedia: con soporte para siete idiomas europeos, permite doblar videos o podcasts manteniendo la identidad vocal del hablante original mediante clonacion.
- Prototipado de interfaces de voz: los cinco sliders de estilo permiten ajustar rapidez, pausas y expresividad sin reentrenar, util para pruebas de UX en productos de voz.
- Generacion de material educativo: el control de `rate` y `pause` permite producir locuciones a distintas velocidades para aprendizaje de idiomas o contenido infantil.
- Despliegue en entornos con recursos limitados: la version int4 (1,8 GB) permite ejecutar TTS en CPUs o GPUs pequenas, adecuado para demos locales o dispositivos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos bf16: el backend vLLM exige una GPU NVIDIA con al menos 24 GiB de memoria.
- Version int4: descarga de 1,8 GB frente a 6,4 GB del repo bf16; funciona en GPUs pequenas y en CPUs.
- GPUs recomendadas: A100, H100 o cualquier GPU NVIDIA con 24 GiB o mas para el backend vLLM; para int4 basta una GPU consumer con suficiente VRAM o incluso CPU.
- Cabe en GPU consumer: si, mediante la version int4.
- Opciones de despliegue: servidor de inferencia Tontaube con backend vLLM (`TTS_BACKEND=vllm`), backend lite sin vLLM (que descarga int4 por defecto), interfaz de navegador y Docker segun el repositorio de inferencia. No es compatible con llama.cpp, Ollama ni TGI como checkpoint directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TontaubeV1.1 | No disponible (base Qwen3-1.7B/0.6B) | Acotado (no disponible) | 7 (en, de, es, fr, it, nl, pt) | tontaube-community-model-license-1.0 | Hugging Face + servidor propio |
| TontaubeV1 | No disponible | No disponible | No disponible | tontaube-community-model-license-1.0 | Hugging Face |
| Alternativas TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas de TTS en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint compatible con `AutoModelForCausalLM`; requiere el servidor de inferencia Tontaube y su layout de entrada especifico.
- La licencia `tontaube-community-model-license-1.0` no es una licencia open source estandar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- La clonacion de voz conlleva riesgos eticos y legales (suplantacion, deepfakes); no se documentan mecanismos de consentimiento o deteccion en la model card.
- El ingles y el aleman son los idiomas principales; el rendimiento en espanol, frances, italiano, neerlandes y portugues puede ser inferior y no se cuantifica.
- La longitud de contexto para generacion de formato largo esta acotada y no se especifica el valor exacto.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El backend vLLM requiere 24 GiB de VRAM, lo que excluye muchas GPUs consumer salvo que se use la version int4.
- El verbalizador de ingles es opcional y se descarga por separado, lo que anade una dependencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TontaubeAI/TontaubeV1.1
- Version int4: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4
- Verbalizador en ingles: https://huggingface.co/TontaubeAI/TontaubeV1-Verbalizer
- Informe tecnico (TontaubeV1): https://tontaube.ai/papers/tontaube-v1-technical-report.pdf
- Playground online: https://tontaube.ai/playground
- Repositorio de inferencia: https://github.com/craitech/tontaube
- Licencia: https://huggingface.co/TontaubeAI/TontaubeV1.1/blob/main/LICENSE
