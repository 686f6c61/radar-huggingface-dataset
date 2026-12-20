# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

Kanana-2-o-1.3b es un modelo omnímodo (texto, imagen y audio como entrada, texto como salida) desarrollado por Kakao, con aproximadamente 1.53B parámetros totales y orientado a los idiomas coreano e inglés. Combina un LLM base de 1.29B (`kanana-2-1.3b-instruct`) con un codificador de visión de 98.7M y un codificador de audio de 122M, más sus proyectores, lo que permite responder preguntas habladas sobre una imagen o un documento, o seguir instrucciones escritas sobre un clip de audio.

La ficha que nos ocupa no es el modelo original, sino una cuantización MLX de 8 bits en formato safetensors (1.58 GB) publicada por Xylolabs para su uso en Apple Silicon con `mlx-lm >= 0.31.3`. El modelo es relevante porque ofrece capacidades omnímodas (reconocimiento de voz con múltiples hablantes, STT en streaming, traducción voz-voz y tool calling por voz) en un tamaño lo suficientemente pequeño como para caber en cualquier Mac con 8 GB o más de memoria unificada y contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (kanana-2-1.3b-instruct) + codificador de vision (kanana-2-vision-encoder-tiny) + codificador de audio (kanana-2-audio-encoder-tiny), con proyectores 2x2 patch merger (MLP) y 1-D C-Abstractor |
| Parametros totales | ~1.53B (1.29B LLM + 98.7M vision + 6.8M proyector vision + 122M audio + 11M proyector audio) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32K+ (declarado en la model card de la cuantizacion: "fits any 8 GB+ Apple Silicon Mac with 32K+ context") |
| Tipos de cuantizacion | 8-bit MLX (esta ficha); el autor original ofrece tambien w4a16 en la rama `w4a16`; Xylolabs publica ademas variantes MLX de 6, 4 y 3 bits |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`license_name: kanana-open-license`) |
| Formato de pesos | Safetensors (MLX); repo de 1.6 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseño omnímodo modular: el LLM `kanana-2-1.3b-instruct` (1.29B parámetros) actúa como núcleo de generación de texto, mientras que las modalidades no textuales se incorporan mediante encoders dedicados de tamaño reducido. La visión se procesa con `kanana-2-vision-encoder-tiny` (98.7M) seguido de un proyector 2x2 patch merger basado en MLP (6.8M); el audio se procesa con `kanana-2-audio-encoder-tiny` (122M) seguido de un proyector 1-D C-Abstractor (11M). El resultado es un único modelo que acepta texto, imagen y audio en la misma petición y responde siempre en texto.

La cuantización MLX de 8 bits publicada por Xylolabs aplica 8-bit `g64` a las proyecciones del decodificador de texto, a `embed_tokens` y a `lm_head`, manteniendo las capas de normalización en BF16. La model card menciona ablaciones RTN y baselines en `BENCHMARKS.md` y `accuracy-by-size.csv`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona un modelo draft de ~259M (`kanana-2-o-1.3b-dflash2`) para decodificación especulativa, disponible como rama del repositorio original.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imágenes y documentos (OCR y razonamiento visual sobre documentos).
- Reconocimiento de voz (ASR) con soporte de hasta 7 hablantes y grabaciones de hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- STT en streaming y traducción en streaming entre coreano e inglés, emitiendo bloques cortos de texto para subtítulos de baja latencia e interpretación simultánea.
- Respuesta a preguntas habladas (spoken question answering) sobre texto, imagen o audio.
- Tool calling / function calling tanto a partir de peticiones escritas como habladas, mediante la interfaz estándar `tools` de OpenAI.
- Comprensión conjunta de múltiples modalidades en una misma petición (por ejemplo, preguntar por voz sobre una foto o un documento).
- No incluye modo de razonamiento extendido (thinking mode) ni generación de audio o imagen: la salida es siempre texto.

## Casos de uso

- Subtitulado en directo y transcripción en streaming: el modelo transcribe audio mientras llega y emite texto en bloques cortos, lo que permite generar subtítulos de baja latencia en aplicaciones de vídeo o videollamadas en coreano e inglés.
- Interpretación simultánea coreano-inglés: la capacidad de traducción en streaming entre ambos idiomas lo hace adecuado para herramientas de interpretación en tiempo real en entornos empresariales o de atención al público.
- Transcripción de reuniones multiponente: con soporte de hasta 7 hablantes y 20 minutos por grabación, puede generar actas con etiquetas de hablante y marcas de tiempo sin necesidad de un pipeline externo de diarización.
- Asistente de accesibilidad por voz: un usuario puede dictar una instrucción y adjuntar una foto o un documento para que el modelo responda en texto, útil en aplicaciones de lectura de documentos o descripción de imágenes para personas con discapacidad visual.
- Atención al cliente con tool calling por voz: al soportar function calling desde peticiones habladas mediante la interfaz `tools` de OpenAI, puede integrarse en IVR o asistentes telefónicos que consultan sistemas internos (pedidos, reservas, estado de cuenta) y responden en texto o mediante TTS.
- Procesamiento de documentos escaneados en coreano e inglés: la combinación de encoder de visión y LLM permite extraer y resumir información de facturas, contratos o formularios en ambos idiomas.
- Despliegue local en Mac para prototipado: al ser una cuantización MLX de 8 bits de 1.58 GB, cabe en cualquier Apple Silicon con 8 GB o más de memoria unificada, lo que facilita pruebas de concepto de asistentes omnímodos sin GPU dedicada.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente al modelo BF16 original (evaluadas en `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingüe retenido):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% | 6/7 |
| Xylolabs MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% | 6/7 |
| Xylolabs MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% | 6/7 |
| Xylolabs MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden únicamente la degradación introducida por la cuantización respecto al BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1.58 GB de pesos en 8 bits MLX; la model card indica que cabe en cualquier Apple Silicon con 8 GB o más de memoria unificada con contexto de 32K o superior.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX. No es ejecutable directamente en GPU NVIDIA o AMD sin reconversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada. No aplica a RTX 4090 ni similares por incompatibilidad con MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate --model Xylolabs/kanana-2-o-1.3b-MLX-8bit --prompt "..."`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b (BF16 original, Kakao) | ~1.53B | no disponible | texto, imagen, audio | Kanana Open License | Hugging Face (`kakaocorp/kanana-2-o-1.3b`) |
| Xylolabs kanana-2-o-1.3b MLX 8-bit (esta ficha) | ~1.53B | 32K+ | texto, imagen, audio (cuantizacion MLX) | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 6-bit | ~1.53B | 32K+ | texto, imagen, audio (cuantizacion MLX) | Kanana Open License | Hugging Face |
| Xylolabs kanana-2-o-1.3b MLX 4-bit | ~1.53B | 32K+ | texto, imagen, audio (cuantizacion MLX) | Kanana Open License | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (omnímodos de ~1.5B con coreano e inglés) en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre coreano e inglés; no hay soporte declarado para castellano ni otros idiomas.
- La cuantización de 8 bits introduce una degradación medible aunque pequeña (KL de 0.001099 en WikiText-2, top-1 del 97.51% frente a BF16); para tareas sensibles a la precisión conviene validar frente al modelo original.
- El formato MLX limita su uso a Apple Silicon; no es directamente desplegable en servidores con GPU NVIDIA.
- La licencia Kanana Open License Agreement es una licencia personalizada ("other"); es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial, ya que las condiciones no son las de una licencia permisiva estándar.
- Riesgo de alucinación inherente a los modelos de 1.3B parámetros, especialmente en tareas de razonamiento complejo o con contexto largo.
- La model card no documenta sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar sesgos de género, culturales o lingüísticos a priori.
- La cuantización solo afecta al decodificador de texto, `embed_tokens` y `lm_head`; los encoders de visión y audio se mantienen en el formato original, por lo que el tamaño total del repo (1.6 GB) no se reduce tanto como en una cuantización completa.
- El recuento de parámetros de la tarjeta de Hugging Face figura como "sin verificar"; el dato de ~1.53B procede de la model card del modelo base.

## Enlaces

- Cuantización MLX 8-bit (esta ficha): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base original: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Rama cuantizada w4a16 del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama del modelo draft para decodificación especulativa: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre el desarrollo del modelo: https://tech.kakao.com/posts/853
- Cuantización MLX 6-bit de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Cuantización MLX 4-bit de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Cuantización MLX 3-bit de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
