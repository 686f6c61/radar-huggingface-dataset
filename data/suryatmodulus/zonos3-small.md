# suryatmodulus/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omnicanal de audio y lenguaje desarrollado por Zyphra, publicado bajo licencia Apache 2.0. Se trata de un Mixture-of-Experts (MoE) de 61.000 millones de parámetros totales con 3.900 millones activos, construido sobre un backbone híbrido de 48 capas que combina Gated DeltaNet con atención global y un codec de audio propio (ZAC 1) de 44,1 kHz, 10 codebooks y 15 fps. El modelo unifica en una sola arquitectura síntesis de voz (TTS), reconocimiento automático del habla (ASR) y comprensión general de audio (Omni).

Su relevancia radica en que cubre más de 100 idiomas de habla y 195 idiomas de traducción, con capacidades de clonación de voz zero-shot (hasta 240 segundos de referencia), diseño de voz por descripción textual, etiquetas inline de eventos no verbales y generación de diálogos multi-hablante. Al ser un MoE con solo 3,9B parámetros activos, ofrece un coste de inferencia reducido frente a modelos densos de tamaño comparable.

La ficha se basa en los metadatos del repositorio de Hugging Face y en la model card publicada; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + atención global, 48 capas, con codec de audio ZAC 1 (15 fps, 10 codebooks, 44,1 kHz) |
| Parametros totales | 61.486.914.496 (aproximadamente 61,5B) |
| Parametros activos | 3,9B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Más de 100 idiomas de habla y 195 idiomas de traducción (lista completa en la model card y en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `zonos3`, integración con `transformers`) |

## Arquitectura y entrenamiento

ZONOS3-Small emplea un backbone de 48 capas con una combinación de Gated DeltaNet (atención lineal recurrente) y atención global, sobre el que se aplica un esquema Mixture-of-Experts latente. El modelo está acoplado al codec de audio propietario Zyphra Audio Codec 1 (ZAC 1), que opera a 44,1 kHz con 10 codebooks y una tasa de 15 fps, lo que permite representar y generar audio de alta fidelidad de forma discreta y unificada con el texto.

El entrenamiento utiliza dos datasets públicos: Zyphra/ZONOS3-dataset (audio de habla y etiquetas de ASR) y Zyphra/ZONOS3-Omni-Atlas (etiquetas de tareas de chat). No se han publicado en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La arquitectura híbrida y el uso de un codec de audio propio constituyen las innovaciones técnicas destacadas, junto con la capacidad de controlar el estilo y el formato de salida mediante lenguaje natural en el prompt.

## Capacidades

- Generación de voz controlable (TTS), clonación de voz zero-shot desde una o varias referencias de hasta 240 segundos (con o sin transcripción) y diseño de voz a partir de una descripción escrita.
- Control del estilo de entrega y del entorno de grabación mediante el prompt de sistema o el parámetro `instructions`.
- Etiquetas inline en lenguaje natural para eventos no verbales (por ejemplo, `[laughs]`, `[dog barking in the background]`, `[clears throat and pauses]`), 65 eventos de sonido no verbal canónicos y pausas temporizadas `[pause:x]`.
- Generación de diálogos multi-hablante y escenas completas con etiquetas `[speaker:1]`, `[speaker:2]`, etc., cada una con su propia referencia o descripción.
- ASR controlado por prompt con formatos de salida variables: transcripción limpia, turnos de hablante, etiquetado de cambio de idioma, tarjetas estructuradas en YAML/JSON o ASR descriptivo enriquecido.
- Traducción de habla a 195 idiomas de destino.
- Comprensión de audio (Omni): respuesta a preguntas abiertas y descripciones detalladas de eventos, hablantes y entornos de grabación.
- Soporte de salidas estructuradas y uso de herramientas de audio en el formato de tool-use de OpenAI.
- Generación de paisajes sonoros no verbales a partir de texto, continuación de clips de audio y finalización de texto.
- Capacidades multilingües amplias (más de 100 idiomas de habla).

## Casos de uso

- Atención al cliente automatizada con voz: el modelo puede gestionar conversaciones multi-turno con TTS y ASR en un mismo pipeline, clonando la voz de la marca y adaptando el tono mediante el prompt de sistema.
- Doblaje y localización de contenido: traducción de habla a 195 idiomas combinada con clonación de voz zero-shot permite doblar vídeos manteniendo la voz del actor original.
- Generación de audiolibros y narración: TTS controlable con etiquetas de pausa, respiración y emoción permite producir narraciones expresivas con múltiples personajes mediante etiquetas `[speaker:N]`.
- Accesibilidad y transcripción estructurada: ASR con salida en YAML/JSON y etiquetado de hablantes facilita la generación de subtítulos y actas de reuniones con metadatos de emoción y entorno.
- Producción de audio para videojuegos y medios: generación de paisajes sonoros no verbales, continuación de clips y diseño de voz por descripción textual permiten crear assets de audio sin grabaciones reales.
- Análisis de contenido audiovisual: las capacidades Omni de descripción detallada de eventos, hablantes y entornos permiten indexar y resumir archivos de audio de forma automática.
- Agentes de voz con tool calling: el soporte de tool-use en formato OpenAI y de salidas estructuradas habilita asistentes que consultan APIs y devuelven respuestas habladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 61,5B parámetros totales y 3,9B activos, el peso en precisión completa (bf16) rondaría los 123 GB, aunque el repo ocupa 395,5 GB por incluir múltiples artefactos; no se especifican cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por el tamaño del modelo, se requerirían GPU de clase数据中心 (A100, H100) o configuraciones multi-GPU para precisión completa; no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible. La model card recomienda ZONOS3-Mini (con runtimes WebGPU y GGML) para navegadores, móviles y portátiles, lo que sugiere que ZONOS3-Small no está pensado para hardware de consumo.
- Opciones de despliegue: motor de inferencia nativo `zonos3-serve`, librería Python y Studio UI en el repositorio de GitHub; API alojada en Zyphra Inference Cloud. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card menciona ZONOS3-Mini como alternativa de la misma familia para entornos ligeros (WebGPU y GGML), pero no se incluyen parámetros, contexto ni benchmarks de ese modelo en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente; en tareas de ASR y descripción de audio existe riesgo de transcripciones o descripciones inexactas, aunque no se cuantifica.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; aunque se declaran más de 100 idiomas de habla y 195 de traducción, no se especifica la calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo requiere el codec ZAC 1 y la librería `zonos3`, lo que puede limitar la portabilidad frente a arquitecturas estándar; el tamaño del repositorio (395,5 GB) implica requisitos de almacenamiento considerables; no se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/suryatmodulus/ZONOS3-Small
- Blog de lanzamiento: https://www.zyphra.com/our-work/zonos3-small
- Repositorio GitHub (motor de inferencia, librería Python y Studio UI): https://github.com/Zyphra/ZONOS3-Small
- API alojada (Zyphra Inference Cloud): https://platform.zyphra.com/
- Dataset de habla y ASR: https://huggingface.co/datasets/Zyphra/ZONOS3-dataset
- Dataset de etiquetas de chat (Omni Atlas): https://huggingface.co/datasets/Zyphra/ZONOS3-Omni-Atlas
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
