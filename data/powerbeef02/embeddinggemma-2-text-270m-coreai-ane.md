# PowerBeef02/embeddinggemma-2-text-270m-coreai-ane

## Resumen

EmbeddingGemma 2 text 270M coreai ANE es una conversión del modelo de embeddings EmbeddingGemma 2 (270M parámetros, 768 dimensiones de salida) al formato Core AI de Apple, empaquetado específicamente para ejecutarse de forma íntegra en el Neural Engine (ANE) de los chips de Apple. Lo publica el usuario PowerBeef02 en Hugging Face y deriva del build de LiteRT-LM (`litert-community/embeddinggemma-2-text-270m-litert-lm`), que a su vez es una adaptación del modelo de embeddings de Gemma.

El problema que resuelve es la contención de recursos en dispositivos Apple: al ejecutarse al 100 % sobre el ANE (`mps.fullyPlacedOnANE`, `mps.noGPUActivity`), la indexación semántica y la búsqueda de documentos pueden correr en paralelo con la inferencia de un LLM sobre la GPU Metal sin competir por la cola de la GPU. Está pensado para iOS 27 y macOS 27, con un bundle asimétrico INT4 de cuatro buckets estáticos (128, 256, 512 y 1024 tokens).

El artefacto ocupa 128.245.086 bytes comprimidos (149.102.786 bytes desempaquetado) y se distribuye como archivo `.aar` de Apple Archive con compresión lzfse, acompañado de un `manifest.json` con los digests SHA-256 por fichero. La licencia es Apache 2.0, igual que el build upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de embeddings (derivado de Gemma), convertido a Core AI para ANE |
| Parametros totales | 270M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 buckets estáticos de 128, 256, 512 y 1024 tokens |
| Tipos de cuantizacion | INT4 asimétrico (text encoder y tabla de tokens) |
| Idiomas soportados | no disponible (la model card cita pruebas en inglés, francés y CJK) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Archive `.aar` (lzfse) con `main.mlirb`, `embed_tokens.bin` (AGET v1 mmap INT4), `tokenizer.model` (SentencePiece BPE) y `manifest.json` |
| Dimension de embedding | 768 |
| Vocabulario | 262.144 tokens (tabla `262,144 x 512`) |
| Tamano del repo | 0.1 GB |
| Plataformas objetivo | iOS 27 / macOS 27 (Apple Neural Engine) |

## Arquitectura y entrenamiento

El modelo es un encoder de texto para generación de embeddings, derivado de la familia Gemma y adaptado por LiteRT-LM antes de su conversión a Core AI. La conversión produce un `text_encoder.aimodel` con cuatro buckets estáticos de longitud (128, 256, 512 y 1024 tokens) cuantizados a INT4 asimétrico, más una tabla de embeddings de tokens en formato AGET v1 mapeada en memoria (INT4, 262.144 entradas de 512 dimensiones) y un tokenizer SentencePiece BPE exacto en formato ModelProto.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo base original de Gemma y no se reproducen en la model card de esta conversión. La innovación técnica destacable es la colocación íntegra en el ANE con cuantización INT4 y buckets estáticos, que permite alcanzar una paridad de coseno de 0,99923 mínimo y 0,99949 de media frente a la referencia FP32 verdadera de LiteRT-LM, superando el 0,98255 del build FP16 sobre GPU en textos CJK.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica y recuperación de documentos.
- Indexación de pasajes largos mediante buckets de hasta 1024 tokens.
- Procesamiento multilingüe: la model card reporta pruebas de paridad en inglés, francés y CJK.
- Manejo de código fuente (se cita Swift) y pasajes largos de PDF.
- Ejecución concurrente con inferencia de LLM sobre GPU Metal sin contención de cola (0 % de actividad GPU reportada).
- No soporta generación de texto, tool calling, agentes ni visión: es exclusivamente un modelo de embeddings.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Búsqueda semántica on-device en apps iOS: el modelo indexa y consulta documentos localmente sobre el ANE, con latencias de 7,7–9,2 ms por consulta en un iPhone 17 Pro, sin enviar datos a la nube.
- Indexación de PDF junto a un chatbot local: en el escenario medido, indexar 20 pasajes de un PDF de 40 páginas tarda 0,86 s en caliente mientras un Gemma 4 E4B genera a 68,6 tok/s en la GPU Metal, sin interferencia.
- RAG en el dispositivo: combinado con un LLM en Metal, permite construir pipelines de recuperación aumentada completamente locales, aprovechando que el embedding corre en el ANE y el generador en la GPU.
- Clasificación y deduplicación de documentos: los embeddings de 768 dimensiones permiten agrupar y comparar textos por similitud de coseno en aplicaciones de gestión documental.
- Filtrado y moderación de contenido local: comparar entradas contra un conjunto de embeddings de referencia para detectar similitud semántica sin salir del dispositivo.
- Búsqueda en código fuente: la paridad reportada con código Swift y el soporte de SentencePiece BPE permiten indexar repositorios y responder consultas semánticas sobre ellos.
- Asistentes de notas y correo: indexación incremental de notas o mensajes a medida que se escriben, aprovechando los buckets de 128 y 256 tokens para entradas cortas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad de coseno vs. referencia FP32 LiteRT-LM (mínimo) | 0,99923 |
| Paridad de coseno vs. referencia FP32 LiteRT-LM (media) | 0,99949 |
| Paridad de coseno build LiteRT GPU FP16 en CJK | 0,98255 |
| Indexación PDF 40 páginas (20 pasajes, caché ANE caliente, iPhone 17 Pro) | 0,86 s (vs. 1,9 s en GPU) |
| Embedding de consulta + retrieval | 7,7–9,2 ms (rank 0 en 3/3) |
| Indexación concurrente con Gemma 4 E4B a 68,6 tok/s en GPU | 45,9 ms (0 % contención GPU) |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine de chips Apple; las mediciones se realizaron en un iPhone 17 Pro con A19 Pro de 16 núcleos ANE e iOS 27.2.1.
- Sistema operativo: iOS 27 o macOS 27 (según la model card).
- VRAM: no aplica; el modelo se ejecuta en el ANE, no en GPU. El bundle desempaquetado ocupa 149.102.786 bytes (unos 149 MB), con el encoder en 76,3 MB y la tabla de tokens en 68,2 MB.
- No requiere GPU: la model card indica `mps.noGPUActivity` y ausencia de adaptador GPU.
- Despliegue: exclusivamente mediante el runtime Core AI de Apple; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Desempaquetado en macOS con `aa extract -i embeddinggemma-2-text-270m-ane.aar -d embeddinggemma-2-text-270m-ane`.
- Latencia y throughput: consultas de 7,7–9,2 ms; indexación de 20 pasajes en 0,86 s en caliente en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| EmbeddingGemma 2 270M coreai ANE (este) | 270M | buckets 128–1024 tokens | Core AI `.aar` INT4 | Apache 2.0 | ANE (iOS 27 / macOS 27) |
| litert-community/embeddinggemma-2-text-270m-litert-lm | 270M | no disponible | LiteRT-LM | Apache 2.0 | GPU/CPU (LiteRT) |
| EmbeddingGemma 2 270M original (Gemma) | 270M | no disponible | safetensors y otros | no disponible | GPU/CPU |

La comparación con el build LiteRT-LM es directa: misma base, distinto backend. El build Core AI reporta mejor paridad en CJK (0,99923 mínimo frente a 0,98255 en GPU FP16) y ejecución exclusiva en ANE. No se dispone de datos de benchmarks estándar para comparar con otros modelos de embeddings de tamaño similar.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni soporta tool calling, agentes o visión.
- Requiere iOS 27 o macOS 27 y hardware Apple con Neural Engine; no es desplegable en otras plataformas ni en GPU convencionales.
- El contexto está limitado a buckets estáticos de 128, 256, 512 y 1024 tokens; entradas más largas deben trocearse.
- La cuantización INT4 introduce una pérdida de paridad mínima (0,99923 de coseno mínimo) respecto a FP32, aceptable para búsqueda pero no idéntica a la referencia.
- No se documentan sesgos, idiomas soportados oficialmente ni evaluación de alucinación; las pruebas multilingües citadas son de paridad numérica, no de calidad semántica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; conviene validar el artefacto contra los SHA-256 publicados antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el `LICENSE` y el `NOTICE` del bundle.

## Enlaces

- Hugging Face: https://huggingface.co/PowerBeef02/embeddinggemma-2-text-270m-coreai-ane
- Modelo base LiteRT-LM: https://huggingface.co/litert-community/embeddinggemma-2-text-270m-litert-lm
- Repositorio LiteRT: https://github.com/google-ai-edge/LiteRT
- Documentación de Core AI de Apple: no disponible en la información proporcionada
- Paper de EmbeddingGemma: no disponible en la información proporcionada
