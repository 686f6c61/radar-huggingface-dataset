# wangwzzb123/Qwen3-TTS-12Hz-0.6B-Base

## Resumen

Qwen3-TTS-12Hz-0.6B-Base es el checkpoint base de 0.6B de la familia Qwen3-TTS, un conjunto de modelos de síntesis de voz (text-to-speech) multilingües desarrollados por el equipo Qwen (Alibaba). Su función principal es la clonación rápida de voz a partir de un audio de referencia proporcionado por el usuario: el modelo aprende el timbre y estilo del hablante a partir de una muestra corta (la documentación menciona soporte de clonación con 3 segundos) y sintetiza nuevo contenido con esa voz.

La familia Qwen3-TTS se entrenó sobre más de 5 millones de horas de datos de habla en 10 idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano). Este checkpoint concreto, etiquetado como "12Hz", emplea un tokenizador propio (Qwen3-TTS-Tokenizer-12Hz) que comprime el audio a una tasa de 12 Hz y una arquitectura end-to-end de LM discreto con múltiples codebooks. El modelo se publica en el Hub bajo licencia Apache 2.0 y en formato safetensors.

Su relevancia actual radica en la combinación de baja latencia (la familia anuncia hasta 97 ms en modo streaming) con control por instrucciones en lenguaje natural y un tamaño reducido (el repositorio ocupa 2.5 GB, con 914.643.008 parámetros registrados en los metadatos del Hub), lo que permite desplegarlo en GPUs de gama media o consumer para aplicaciones de voz interactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook end-to-end para audio (familia Qwen3-TTS), acoplado al tokenizador Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 914.643.008 (según metadatos del Hub; nombre de checkpoint "0.6B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; el ejemplo de uso emplea `torch.bfloat16` |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español, italiano (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe una "arquitectura universal end-to-end" basada en un LM discreto con múltiples codebooks (discrete multi-codebook LM architecture), que modela el habla de extremo a extremo y depende del tokenizador propio Qwen3-TTS-Tokenizer-12Hz. Dicho tokenizador se caracteriza por una compresión acústica eficiente a 12 Hz y por un modelado semántico de alta dimensión; la nomenclatura "12Hz" del checkpoint hace referencia precisamente a esa tasa de tokenización. El modelo pertenece a la variante Base, pensada para clonación de voz directa desde un audio de referencia y su texto asociado (`ref_audio` y `ref_text` en el ejemplo de la model card).

La familia se entrenó con más de 5 millones de horas de datos de habla en 10 idiomas. La documentación también menciona perfiles de voz dialectales múltiples para cubrir necesidades globales, y destaca el control mediante instrucciones en lenguaje natural (description-based control) sobre atributos acústicos multidimensionales. No se detalla en la información disponible el procedimiento de alineación (RLHF/DPO), la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en 10 idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación rápida de voz a partir de un audio de referencia proporcionado por el usuario (la familia anuncia soporte de clonación con 3 segundos).
- Generación de habla controlada por instrucciones en lenguaje natural (description-based control de atributos acústicos multidimensionales), documentada para la familia Qwen3-TTS.
- Generación en streaming con baja latencia: la familia anuncia hasta 97 ms de latencia de síntesis end-to-end, orientada a escenarios interactivos en tiempo real.
- Procesamiento robusto de texto de entrada variado (el ejemplo de la model card incluye símbolos matemáticos, signos de puntuación y emoticonos).
- Perfiles de voz dialectales múltiples, según la documentación de la familia.
- Soporte de tool calling, agentes, visión o razonamiento de texto: no disponible / no aplicable (modelo especializado en audio).

## Casos de uso

- Atención al cliente automatizada: integración en un sistema de voz interactivo (IVR) que sintetiza respuestas en varios idiomas con la voz de la marca clonada a partir de una muestra de audio, aprovechando la baja latencia en streaming para conversaciones en tiempo real.
- Audiolibros y narración personalizada: generación de voz con un timbre concreto a partir de un audio de referencia del narrador, procesando capítulos por lotes con el modelo Base de 0.6B en una GPU única.
- Doblaje y localización de contenido: síntesis en los 10 idiomas soportados para doblar guiones o vídeos manteniendo un perfil de voz coherente entre idiomas.
- Asistentes de voz embebidos: despliegue en entornos con recursos limitados (el repo pesa 2.5 GB y los parámetros registrados son ~915M) para asistentes de domótica o automoción que requieren síntesis local con latencia reducida.
- Accesibilidad: lectura de textos e interfaces para personas con discapacidad visual o del habla, incluyendo clonación de la propia voz del usuario a partir de una grabación breve.
- Generación de audio para medios y prototipado de videojuegos: creación rápida de voces para personajes no jugadores o anuncios internos con control por instrucciones en lenguaje natural sobre el estilo de la locución.
- Sistemas de mensajería con voz sintética: producción de respuestas de audio personalizadas en aplicaciones de mensajería o notificaciones, a partir de un breve audio del remitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos no incluyen tablas con métricas (por ejemplo, WER, MOS, similitud de hablante o comparaciones con modelos similares). La única cifra de rendimiento citada es la latencia de streaming anunciada para la familia Qwen3-TTS (hasta 97 ms), que no viene acompañada de un banco de pruebas reproducible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación. Con ~915M de parámetros (metadatos del Hub), una estimación orientativa en `bfloat16` ronda los 2 GB de pesos, más overhead de activaciones y del tokenizador de audio; el ejemplo oficial carga el modelo con `device_map="cuda:0"` y `dtype=torch.bfloat16`.
- GPU recomendadas: no se indica una recomendación oficial; por tamaño, el modelo es apto para GPUs de gama media (por ejemplo, RTX 3090/4090, L40S o A100/H100 para cargas concurrentes). No disponible información específica de VRAM medida.
- GPU consumer: con ~915M de parámetros, el modelo debería caber en GPUs consumer con 8-24 GB de VRAM; no hay confirmación oficial de cifras exactas en la información disponible.
- Opciones de despliegue: paquete oficial `qwen-tts` (`Qwen3TTSModel.from_pretrained`), con `flash-attn` opcional (`attn_implementation="flash_attention_2"`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la documentación disponible.
- Latencia y throughput: la familia anuncia 97 ms de latencia end-to-end en streaming; no se proporcionan cifras de throughput (RTF, caracteres por segundo) ni métricas medidas específicas para el checkpoint de 0.6B.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos comparativos con otros modelos de síntesis de voz ni de clonación de voz (por ejemplo, de otros proveedores o familias open source), ni cifras de benchmarks que permitan comparar parámetros, contexto, rendimiento o disponibilidad frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la documentación; al estar entrenado con datos de habla masivos y perfiles dialectales, pueden aparecer sesgos de acento o estilo no documentados.
- Riesgo de alucinación y artefactos de audio: los LM de audio pueden producir pronunciaciones erróneas, omisiones o artefactos acústicos; no se documentan tasas de error (WER/MOS) en la información disponible.
- Clonación de voz y uso indebido: la funcionalidad de clonación con muestras cortas (3 segundos anunciados) exige medidas de consentimiento y verificación en producción; la model card no incluye advertencias detalladas sobre uso responsable.
- Limitaciones de idioma: el modelo cubre 10 idiomas; no se documenta el rendimiento por idioma ni el soporte de idiomas adicionales. La pronunciación de texto mixto o con símbolos especiales puede degradarse.
- Licencia: Apache 2.0, permite uso comercial y redistribución; revisar las condiciones de atribución y avisos de la licencia al distribuir el modelo o derivados.
- Disponibilidad del checkpoint: el repositorio indicado es un mirror de usuario (`wangwzzb123`) con 0 descargas y 0 likes; el ejemplo oficial apunta a `Qwen/Qwen3-TTS-12Hz-0.6B-Base`. Conviene verificar la procedencia y las actualizaciones del repositorio antes de usarlo en producción.
- Contexto y entrada: la longitud máxima de texto por llamada y la longitud de contexto del modelo no están especificadas en la información proporcionada.

## Enlaces

- Página del modelo en Hugging Face (mirror): https://huggingface.co/wangwzzb123/Qwen3-TTS-12Hz-0.6B-Base
- Checkpoint oficial referenciado en la model card: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Informe técnico (arXiv): https://huggingface.co/papers/2601.15621
- Repositorio en GitHub: https://github.com/QwenLM/Qwen3-TTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen3-TTS
- Audio de referencia del ejemplo: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone.wav
