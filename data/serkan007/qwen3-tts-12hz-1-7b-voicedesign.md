# Serkan007/Qwen3-TTS-12Hz-1.7B-VoiceDesign

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es un modelo de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, desarrollada por el equipo Qwen de Alibaba. Esta variante concreta, publicada por el usuario Serkan007 en Hugging Face, corresponde a la especialización "VoiceDesign" del modelo base de 1.700 millones de parámetros, orientada a la generación de voces controlables mediante instrucciones en lenguaje natural. El modelo resuelve el problema de la síntesis de voz expresiva y personalizable sin necesidad de grabaciones de referencia, permitiendo definir timbre, emoción y prosodia a través de descripciones textuales.

La arquitectura se basa en un LM discreto con múltiples codebooks acústicos, apoyado en el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime el audio a una tasa de 12 Hz y modela información semántica de alta dimensionalidad. El modelo cubre diez idiomas principales (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y perfiles dialectales adicionales.

Su relevancia actual radica en la combinación de baja latencia en modo streaming (hasta 97 ms de extremo a extremo), control de voz por lenguaje natural y una licencia Apache 2.0 permisiva, lo que lo hace atractivo para integración en productos de producción frente a alternativas propietarias. El tamaño del repositorio es de 4,5 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook con tokenizador acústico Qwen3-TTS-Tokenizer-12Hz |
| Parametros totales | 1.916.676.352 (aproximadamente 1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano, más perfiles dialectales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura extremo a extremo basada en un modelo de lenguaje discreto con múltiples codebooks, que evita los cuellos de botella de información típicos de las arquitecturas TTS en cascada. La representación acústica se obtiene mediante el tokenizador Qwen3-TTS-Tokenizer-12Hz, que realiza compresión acústica eficiente y modelado semántico de alta dimensionalidad a una tasa de 12 Hz. Esta variante VoiceDesign está orientada a la generación de voces a partir de instrucciones en lenguaje natural, lo que permite controlar timbre, emoción y prosodia sin muestras de referencia.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card cita un informe técnico (arXiv:2601.15621) que presumiblemente contiene estos detalles, pero su contenido no está incluido en los datos disponibles. La innovación destacable es la generación en streaming con latencia extremo a extremo de hasta 97 ms.

## Capacidades

- Generación de voz a partir de texto con calidad humana y control por instrucciones en lenguaje natural (timbre, emoción, prosodia).
- Diseño de voz (VoiceDesign): creación de perfiles vocales nuevos descritos textualmente, sin necesidad de audio de referencia.
- Síntesis multilingüe en diez idiomas principales, incluido el español.
- Generación en streaming de baja latencia (hasta 97 ms extremo a extremo).
- Perfiles dialectales adicionales más allá de los idiomas estándar.
- Integración mediante el paquete Python `qwen-tts` con soporte de FlashAttention 2 y `bfloat16`.
- No se documenta en la información disponible soporte de tool calling, agentes ni visión.

## Casos de uso

- Audiolibros y narración automatizada: el modelo permite asignar voces distintas y controlar emoción y prosodia por instrucción, lo que facilita producir narraciones expresivas sin grabaciones de referencia.
- Asistentes de voz en atención al cliente: la latencia de streaming de hasta 97 ms y el control de estilo permiten respuestas habladas naturales en conversaciones en tiempo real.
- Doblaje y localización de contenidos: al cubrir diez idiomas, incluido el español, se puede generar voz para vídeos o cursos manteniendo un perfil vocal coherente entre idiomas.
- Diseño de voces para videojuegos y personajes: la variante VoiceDesign permite crear timbres nuevos descritos textualmente para NPCs o avatares sin contratar actores de voz para prototipos.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, con control de velocidad y tono mediante instrucciones.
- Generación de contenido para pódcasts y marketing: producción rápida de cuñas y anuncios con estilos emocionales ajustables y sin dependencia de servicios propietarios, gracias a la licencia Apache 2.0.
- Sistemas de anuncios por voz (IVR): síntesis dinámica de mensajes con baja latencia integrada en centralitas telefónicas.

## Benchmarks y rendimiento

La model card reporta resultados de generación de voz zero-shot sobre el conjunto de test Seed-TTS, medidos como Word Error Rate (WER, menor es mejor):

| Modelo | test-zh | test-en |
|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base | 0,77 | 1,24 |

No se han publicado en la información disponible resultados de esta variante VoiceDesign concreta ni comparaciones con otros modelos en los benchmarks citados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,7 B parámetros en bfloat16, los pesos ocupan aproximadamente 3,8 GB; se recomienda al menos 6-8 GB de VRAM contando cachés y buffers de audio.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con streaming y concurrencia; RTX 4090 o RTX 3090 para desarrollo y cargas moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: paquete oficial `qwen-tts` con PyTorch y FlashAttention 2; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: hasta 97 ms extremo a extremo en modo streaming según la model card. No se dispone de datos de throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (TTS con control por lenguaje natural). La model card solo compara el modelo base de la familia consigo mismo en el conjunto Seed-TTS. Por tanto, la comparativa con alternativas como otros sistemas TTS open source o propietarios se indica como no disponible.

| Modelo | Parametros | Contexto | WER test-zh | WER test-en | Licencia |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,7 B | no disponible | no disponible | no disponible | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado en la información disponible datos sobre sesgos del modelo; es previsible que herede sesgos de los datos de entrenamiento en cuanto a acentos, géneros y variedades dialectales.
- Riesgo de alucinación en la síntesis: el modelo puede producir prosodia o pronunciación incorrecta en textos ambiguos, siglas o nombres propios.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas de texto largas sin pruebas empíricas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del tokenizador y de las dependencias del paquete `qwen-tts`.
- El repositorio es una publicación de un tercero (Serkan007) con 28 descargas y 0 likes; no es el repositorio oficial de Qwen, por lo que se recomienda contrastar los pesos con la colección oficial antes de usarlo en producción.
- No se documentan mecanismos de marca de agua o detección de voz sintética, lo que plantea riesgos de uso indebido (suplantación de voz) que deben mitigarse a nivel de producto.
- El rendimiento en español no está cuantificado en la información disponible, a pesar de figurar entre los idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Colección oficial Qwen3-TTS en Hugging Face: https://huggingface.co/collections/Qwen/qwen3-tts
- Colección en ModelScope: https://modelscope.cn/collections/Qwen/Qwen3-TTS
- Blog de Qwen3-TTS: https://qwen.ai/blog?id=qwen3tts-0115
- Paper (arXiv:2601.15621): https://huggingface.co/papers/2601.15621
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-TTS
