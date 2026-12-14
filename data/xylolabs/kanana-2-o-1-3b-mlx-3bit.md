# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

kanana-2-o-1.3b-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs el 11 de diciembre de 2026. El modelo base es un modelo omnicanal (texto, imagen y audio de entrada; texto de salida) de aproximadamente 1,53 mil millones de parámetros en total, construido sobre el LLM kanana-2-1.3b-instruct e integrando los codificadores kanana-2-vision-encoder-tiny y kanana-2-audio-encoder-tiny. Está orientado a coreano e inglés y destaca por su tamaño compacto y su capacidad de reconocimiento de voz en streaming y transcripción multi-hablante.

Esta variante concreta elimina los codificadores de visión y audio: es una cuantización solo de texto del decodificador, pensada para ejecutarse en Apple Silicon mediante `mlx-lm >= 0.31.3`. Aplica cuantización OBS/GPTQ sobre un corpus de calibración bilingüe coreano-inglés con código (192×1024 tokens), con proyecciones del decodificador a 3 bits g64, embeddings y lm_head a 8 bits g64, y normas en bfloat16.

Su relevancia radica en que reduce el peso del repositorio a 0,84 GB, lo que permite ejecutar un modelo de 1,3B parámetros con contexto de 32K o más en equipos con 8 GB de memoria unificada. Es una opción para entornos con memoria muy limitada donde la fidelidad respecto a BF16 se sacrifica de forma controlada y medida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | step3p5 (atención deslizante 3:1 con atención completa YaRN), solo decodificador de texto |
| Parámetros totales | ~1,53B en el modelo base (incluye codificadores de visión y audio); esta variante omite dichos codificadores |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K+ (según la model card, para 8 GB+ de memoria unificada) |
| Tipos de cuantización | 3 bits g64 en proyecciones del decodificador; 8 bits g64 en embed_tokens y lm_head; normas en bfloat16 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura step3p5, un transformer con un esquema de atención híbrido de proporción 3:1 entre atención de ventana deslizante y atención completa con extensión YaRN. El modelo original combina el LLM kanana-2-1.3b-instruct con codificadores visuales y de audio de tipo tiny, lo que le permite procesar texto, imagen y audio en una sola petición y responder en texto. La model card del modelo base menciona capacidades de reconocimiento de voz en streaming y traducción coreano-inglés por bloques, así como ASR multi-hablante.

Esta cuantización fue producida por Xylolabs mediante OBS/GPTQ sobre un corpus de calibración bilingüe (coreano, inglés y código) de 192×1024 tokens. Los codificadores `model.visual` y `model.audio_tower` se omiten por completo, de modo que solo queda el decodificador de texto. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento general y respuesta a preguntas (heredado del LLM base).
- Tool calling / function calling, según la model card del modelo base.
- Comprensión de imágenes y documentos (no disponible en esta variante cuantizada, que omite el codificador visual).
- Reconocimiento de voz, transcripción multi-hablante y traducción coreano-inglés en streaming (no disponible en esta variante, que omite el codificador de audio).
- Capacidades multilingües limitadas a coreano e inglés.
- Ejecución nativa en `mlx-lm >= 0.31.3` sobre Apple Silicon.

## Casos de uso

- Chat conversacional en coreano e inglés en portátiles Apple Silicon: el modelo cabe en 8 GB de memoria unificada con contexto de 32K, lo que permite mantener conversaciones multi-turno largas en local sin GPU dedicada.
- Asistentes de código y generación de texto en entornos con memoria restringida: al ser una cuantización de 3 bits de 0,84 GB, puede integrarse en herramientas de línea de comandos o editores que se ejecuten en Macs de gama de entrada.
- Prototipado rápido de aplicaciones bilingües coreano-inglés: gracias a `mlx_lm.generate` y `mlx_lm.chat`, se puede validar un flujo conversacional antes de invertir en infraestructura mayor.
- Procesamiento por lotes de texto en local: el tamaño reducido permite cargar el modelo en memoria junto con otros procesos, útil para tareas de clasificación, resumen o extracción sobre corpus coreanos o ingleses.
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia de 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor, con métricas KL y top-1 publicadas.
- Tool calling en agentes ligeros: el modelo base soporta function calling, por lo que esta variante puede emplearse en pipelines de agentes que operen íntegramente en un Mac, siempre que se acepte la pérdida de fidelidad de la cuantización de 3 bits.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL y acuerdo top-1 frente a la referencia MLX BF16, medidas en `mlx-lm 0.31.3` sobre WikiText-2 (80×512), Chat (33×512) y un conjunto bilingüe Held-out (39×512):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

La model card indica además un KL medio de 3-text de 0,168831 con 6/7 respuestas correctas, frente a un Q4_K_M de referencia con KL medio de 0,076006 y 6/7 respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 0,84 GB de pesos; la model card indica que cabe cómodamente en 8 GB o más de memoria unificada de Apple Silicon con contexto de 32K o superior.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con 8 GB o más de memoria unificada. No está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama de entrada; no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` mediante `mlx_lm.generate` y `mlx_lm.chat`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX específico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-3bit (esta ficha) | ~1,3B decodificador (1,53B base) | 32K+ | MLX safetensors 3-bit | kanana-open-license | Hugging Face, 49 descargas |
| Xylolabs kanana-2-o-1.3b-MLX-4bit | ~1,3B decodificador | 32K+ | MLX safetensors 4-bit | kanana-open-license | Hugging Face |
| Xylolabs kanana-2-o-1.3b-MLX-8bit | ~1,3B decodificador | 32K+ | MLX safetensors 8-bit | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (base) | ~1,53B (con visión y audio) | no disponible | safetensors | kanana-open-license | Hugging Face |

Las variantes de 4 y 8 bits del mismo autor ofrecen mejor fidelidad (KL de 0,033 y 0,001 respectivamente) a cambio de mayor tamaño (0,98 GB y 1,58 GB). El modelo base conserva los codificadores de visión y audio, ausentes en esta cuantización.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada notablemente la fidelidad: el acuerdo top-1 cae al 79-81% frente a BF16, con KL de 0,15-0,19, muy superior al de las variantes de 4, 6 y 8 bits. La model card la recomienda solo para uso con memoria limitada.
- Esta variante omite los codificadores de visión y audio: no puede procesar imágenes ni audio, a pesar de que el modelo base es omnicanal.
- Solo soporta coreano e inglés; no hay soporte declarado de castellano.
- Es un formato MLX exclusivo para Apple Silicon; no es desplegable en GPU NVIDIA, AMD ni en entornos x86 convencionales.
- Riesgo de alucinación inherente a los modelos de 1,3B parámetros, agravado por la cuantización agresiva.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia kanana-open-license es de tipo "other"; deben revisarse los términos del acuerdo antes de cualquier uso comercial.
- La model card advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador visual: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv:2605.27984): https://arxiv.org/abs/2605.27984
- Paper referenciado (arXiv:2604.19782): https://arxiv.org/abs/2604.19782
