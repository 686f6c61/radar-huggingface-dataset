# Xylolabs/kanana-2-o-1.3b-MLX-8bit

## Resumen

kanana-2-o-1.3b-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal kanana-2-o-1.3b, desarrollado originalmente por Kakao Corp y adaptado para Apple Silicon por Xylolabs. El modelo base es un sistema omnimodal de aproximadamente 1.530 millones de parámetros (incluyendo codificadores de visión y audio) que entiende texto, imagen y audio, y responde siempre en texto. Esta versión cuantizada conserva únicamente el decodificador de texto: los módulos `model.visual` (visión) y `model.audio_tower` (audio) han sido omitidos deliberadamente.

La relevancia de esta ficha radica en que se trata de una cuantización orientada a la eficiencia en hardware de Apple: 1,58 GB de pesos que caben en sistemas con 8 GB o más de memoria unificada y que ejecutan contexto de 32K o superior en `mlx-lm`. El modelo está pensado para coreano e inglés, con capacidades de chat general, comprensión de documentos e imágenes, reconocimiento de voz y tool calling en el modelo original; en esta variante MLX solo se mantienen las capacidades de texto.

La arquitectura subyacente es `step3p5`, con atención deslizante en proporción 3:1 combinada con atención completa YaRN. La cuantización emplea Full-Hessian OBS con recalibración acoplada de escala y sesgo (Gauss-Seidel) sobre un corpus bilingüe coreano-inglés y de código de 192×1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (transformer con atención deslizante 3:1 + atención completa YaRN) |
| Parametros totales | 1.455.663.872 (solo decodificador de texto en esta cuantización) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K+ (según model card, en memoria unificada de 8 GB+) |
| Tipos de cuantizacion | 8 bits MLX (layout afín mixto: atención q/k/v/o, mlp.down_proj y lm_head a 8-bit g32; embed_tokens, mlp.gate_proj y mlp.up_proj a 8-bit g128; norms en float16) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b se construye sobre el LLM kanana-2-1.3b-instruct de Kakao, al que se le acoplan el codificador de visión kanana-2-vision-encoder-tiny y el codificador de audio kanana-2-audio-encoder-tiny. La arquitectura `step3p5` combina atención deslizante con atención completa YaRN en una proporción 3:1, lo que permite gestionar contexto largo de forma eficiente. El modelo original es omnimodal: procesa texto, imagen y audio en una misma petición y responde en texto, incluyendo transcripción de voz con múltiples hablantes y traducción coreano-inglés en streaming.

Esta cuantización concreta fue calibrada por Xylolabs con Full-Hessian OBS y una recalibración acoplada de escala y sesgo mediante Gauss-Seidel sobre un corpus bilingüe limpio de coreano, inglés y código (192×1024 tokens). Los módulos de visión y audio fueron eliminados, por lo que el resultado es un modelo exclusivamente de texto que corre de forma nativa en `mlx-lm >= 0.31.3`. No se dispone de información sobre el número de tokens de entrenamiento del modelo original ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento general y respuesta a preguntas (el modelo base incluye capacidades de QA).
- Tool calling / function calling: el modelo original soporta peticiones tipadas o habladas; en esta variante MLX solo se conserva la vía de texto.
- Capacidades multilingües limitadas a coreano e inglés.
- En el modelo original (no en esta cuantización): comprensión de imágenes y documentos, reconocimiento de voz con transcripción multi-hablante, QA hablado y traducción en streaming coreano-inglés.
- Esta variante MLX no incluye visión ni audio: los codificadores fueron omitidos.

## Casos de uso

- Chat conversacional en coreano e inglés en dispositivos Apple: el modelo puede gestionar conversaciones multi-turno con contexto de 32K o superior en Macs con 8 GB o más de memoria unificada, gracias a su huella de 1,58 GB.
- Asistentes locales en macOS: integración en aplicaciones de escritorio mediante `mlx-lm.chat` para respuestas en tiempo real sin conexión a la nube, adecuado por su tamaño compacto y su licencia de modelo abierto.
- Procesamiento de texto bilingüe coreano-inglés: traducción y generación de contenido en ambos idiomas, aprovechando el corpus de calibración bilingüe que preserva la fidelidad en esas lenguas.
- Prototipado rápido de aplicaciones de IA generativa: el modelo sirve como base para experimentar con tool calling y pipelines de texto en entornos de desarrollo sobre Apple Silicon, con una degradación de calidad mínima respecto a BF16 (KL de 0,001099 en WikiText-2).
- Generación de código asistida: aunque no es su especialidad principal, el corpus de calibración incluye código y el modelo puede emplearse para autocompletado y explicación de fragmentos en editores locales.
- Evaluación de cuantizaciones: útil para investigadores que comparan la fidelidad de distintos niveles de cuantización MLX (3, 4, 6 y 8 bits) sobre el mismo modelo base, con métricas KL y top-1 publicadas.
- Despliegue en entornos con memoria limitada: la variante de 8 bits es la de mayor fidelidad de la familia MLX de Xylolabs y cabe en equipos con 8 GB de memoria unificada, lo que la hace apta para portátiles y Mac mini.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan la cuantización de 8 bits con las de 6, 4 y 3 bits, medidas contra la referencia MLX BF16 del texto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

La referencia BF16 reporta 0,000001 de self-KL y 100,00% de top-1. Las mediciones se realizaron sobre WikiText-2 (80×512), Chat (33×512) y un conjunto bilingüe held-out (39×512).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,58 GB de pesos; con contexto de 32K se recomienda 8 GB o más de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y superiores) con 8 GB o más de memoria unificada.
- No está diseñado para GPUs NVIDIA ni para CUDA: el formato MLX es específico de Apple Silicon.
- Opciones de despliegue: `mlx-lm >= 0.31.3` mediante `mlx_lm.generate` y `mlx_lm.chat`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-8bit (esta ficha) | 1,46B (texto) | 32K+ | kanana-open-license | Hugging Face, MLX | Cuantización 8-bit, solo texto, coreano/inglés |
| kanana-2-o-1.3b-MLX-4bit | 1,46B (texto) | 32K+ | kanana-open-license | Hugging Face, MLX | 0,98 GB, mayor degradación (KL 0,033) |
| kakaocorp/kanana-2-o-1.3b (original) | ~1,53B (con visión y audio) | no disponible | kanana-open-license | Hugging Face | Omnimodal completo, pesos BF16 |
| kanana-2-1.3b-instruct | ~1,3B (estimado) | no disponible | no disponible | Hugging Face | LLM base sin codificadores |

## Limitaciones y advertencias

- Esta cuantización omite los codificadores de visión y audio: no puede procesar imágenes ni audio, a diferencia del modelo original.
- Solo soporta coreano e inglés; no se garantiza un rendimiento adecuado en otros idiomas, incluido el castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1,3B parámetros; la ventana de contexto efectiva puede degradarse más allá de los 32K tokens.
- La licencia kanana-open-license impone condiciones específicas; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- La cuantización introduce una degradación medible: 97,51% de top-1 en WikiText-2 frente al 100% de la referencia BF16, con KL de 0,001099.
- El modelo está atado al ecosistema MLX y a Apple Silicon; no es portable a otras plataformas sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación comunitaria independiente.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante 6-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base kanana-2-1.3b-instruct: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper (arXiv 2605.27984): https://arxiv.org/abs/2605.27984
- Paper (arXiv 2604.19782): https://arxiv.org/abs/2604.19782
