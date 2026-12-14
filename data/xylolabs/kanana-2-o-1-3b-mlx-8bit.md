# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

kanana-2-o-1.3b-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs. El modelo original es un sistema omnimodal compacto (aproximadamente 1.53B parámetros incluyendo codificadores de visión y audio) que entiende texto, imagen y audio, y responde en texto. Esta versión concreta es solo de texto: se han omitido el codificador visual (`model.visual`) y el codificador de audio (`model.audio_tower`), de modo que el decodificador de texto funciona de forma nativa en `mlx-lm >= 0.31.3`.

La relevancia de esta ficha radica en que permite ejecutar un modelo bilingüe coreano-inglés de tamaño compacto en Apple Silicon con un consumo de memoria reducido (1.58 GB de pesos) y una degradación de calidad muy baja respecto a la referencia BF16, según las métricas de divergencia KL publicadas por el autor de la cuantización. Está pensado para desarrolladores que trabajan en el ecosistema MLX y necesitan un modelo conversacional ligero sin renunciar a una fidelidad cercana al original.

La arquitectura subyacente es `step3p5`, con atención deslizante y atención completa YaRN en una proporción 3:1. La cuantización se realizó con OBS/GPTQ sobre un corpus de calibración bilingüe coreano, inglés y código de 192×1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (transformer con atención deslizante y atención completa YaRN en proporción 3:1) |
| Parametros totales | no disponible (el modelo base declara ~1.53B incluyendo codificadores de visión y audio; esta versión omite ambos codificadores y el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K+ (según la model card, cabe con contexto de 32K+ en 8 GB de memoria unificada; el valor máximo exacto no se especifica) |
| Tipos de cuantizacion | 8-bit (esta versión); el mismo autor publica variantes de 6-bit, 4-bit y 3-bit |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX, cuantización afín 8-bit con escalas FP16) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `step3p5`, un transformer que combina atención deslizante con atención completa YaRN en una proporción de 3:1, lo que permite manejar contexto largo con un coste computacional contenido. El modelo original es omnimodal: integra el LLM kanana-2-1.3b-instruct con el codificador de visión kanana-2-vision-encoder-tiny y el codificador de audio kanana-2-audio-encoder-tiny. Esta cuantización MLX conserva únicamente el decodificador de texto, por lo que las capacidades de visión y audio del modelo original no están disponibles en esta versión.

La cuantización se realizó con OBS/GPTQ sobre un corpus de calibración bilingüe de coreano, inglés y código (192×1024 tokens). El esquema es una disposición afín mixta de 8 bits con escalas FP16: atención (`q/k/v/o`), `mlp.down_proj` y `lm_head` a 8-bit g32; `embed_tokens`, `mlp.gate_proj` y `mlp.up_proj` a 8-bit g128; y las capas de normalización en `float16`. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento general y respuesta a preguntas (el modelo base está orientado a chat instructivo).
- Capacidad de tool calling / function calling heredada del modelo original (el modelo base soporta peticiones tipadas o habladas; en esta versión solo texto).
- Capacidades multilingües limitadas a coreano e inglés.
- En el modelo original: comprensión de imágenes y documentos, reconocimiento de voz (incluida transcripción multi-hablante de hasta 7 hablantes y 20 minutos), respuesta a preguntas habladas y STT/translation en streaming. Estas capacidades no están presentes en esta cuantización de solo texto.
- No se documenta un modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 8 GB de memoria unificada con contexto de 32K+, lo que permite desplegar un chatbot bilingüe coreano-inglés en un Mac sin GPU dedicada.
- Generación de texto en aplicaciones de escritorio para macOS: al ejecutarse con `mlx-lm`, se integra de forma nativa en herramientas locales que requieren baja latencia y no dependen de la nube.
- Prototipado rápido de pipelines de NLP en coreano: útil para equipos que desarrollan productos para el mercado coreano y necesitan un modelo ligero para pruebas de concepto antes de escalar a modelos mayores.
- Traducción y asistencia bilingüe coreano-inglés en entornos con recursos limitados: el modelo maneja ambos idiomas, aunque no se documenta una capacidad de traducción dedicada en esta versión de solo texto.
- Evaluación de cuantizaciones MLX: sirve como referencia práctica para comparar la fidelidad de 8-bit frente a las variantes de 6, 4 y 3 bits del mismo autor, con métricas KL y top-1 publicadas.
- Fine-tuning o adaptación ligera sobre el decodificador de texto: al ser un modelo compacto y con pesos en safetensors, puede servir de base para ajustes específicos de dominio en coreano o inglés.
- Integración en sistemas de tool calling de solo texto: si el modelo base conserva la capacidad de function calling, puede emplearse para orquestar llamadas a APIs en flujos de agentes ligeros.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad respecto a la referencia MLX BF16 (que obtiene 6/7 respuestas correctas en la comprobación de respuestas) sobre WikiText-2 (80×512), Chat (33×512) y un conjunto bilingüe Held-out (39×512):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% | 6/7 |
| MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% | 6/7 |
| MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% | 6/7 |
| MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 1.58 GB de pesos en 8-bit; la model card indica que cabe cómodamente en memoria unificada de 8 GB o más de Apple Silicon con contexto de 32K+.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada de 8 GB o más. No está pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-8bit (esta ficha) | no disponible (base ~1.53B con codificadores) | 32K+ | ko, en | kanana-open-license | MLX safetensors 8-bit | Hugging Face |
| kanana-2-o-1.3b-MLX-6bit | no disponible | 32K+ | ko, en | kanana-open-license | MLX 6-bit | Hugging Face |
| kanana-2-o-1.3b-MLX-4bit | no disponible | 32K+ | ko, en | kanana-open-license | MLX 4-bit | Hugging Face |
| kanana-2-o-1.3b (original) | ~1.53B (con visión y audio) | no disponible | ko, en | kanana-open-license | safetensors | Hugging Face |

No se dispone de información sobre modelos de otros fabricantes comparables en la misma categoría (omnimodal compacto coreano-inglés) dentro de la documentación proporcionada.

## Limitaciones y advertencias

- Esta versión es de solo texto: no incluye visión ni audio, aunque el modelo original sí los soporta. No debe usarse para tareas de imagen o audio.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1.3B parámetros; la comprobación de respuestas del autor es solo de 6/7 en un conjunto reducido.
- La licencia kanana-open-license puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de desplegar en producción.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización de 8 bits introduce una divergencia mínima pero no nula respecto a BF16 (KL de 0.001099 en WikiText-2); para aplicaciones sensibles a la fidelidad exacta, conviene validar contra el modelo original.
- No se documentan sesgos conocidos específicos en la información disponible.
- Requiere `mlx-lm >= 0.31.3` y hardware Apple Silicon; no es portable a otros backends sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- LLM base kanana-2-1.3b-instruct: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias arXiv citadas en los tags: arxiv:2605.27984 y arxiv:2604.19782 (no se dispone de título ni contenido en la información proporcionada)
