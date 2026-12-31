# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen
`Xylolabs/kanana-2-o-1.3b-MLX-6bit` es una cuantización de 6 bits en formato MLX del modelo base `kakaocorp/kanana-2-o-1.3b`, publicado por Xylolabs el 11 de diciembre de 2026. El modelo original es la variante compacta de la serie omnimodal Kanana-2 de Kakao, que integra un modelo de lenguaje de 1.29B parámetros con un codificador de visión tiny de 98.7M y un codificador de audio tiny de 122M, sumando aproximadamente 1.53B parámetros totales. Sin embargo, esta versión MLX publicada por Xylolabs es text-only: el propio README la describe como "Text-only 6-bit MLX weights" del modelo base, por lo que las capacidades de visión y audio del modelo original no están presentes en este paquete.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y ligera (1.27 GB de pesos) para ejecución local en hardware Apple Silicon mediante `mlx-lm` (requiere versión 0.31.3 o superior), manteniendo una fidelidad de token top-1 del 96.49% en WikiText-2 y del 96.69% en textos bilingües de held-out frente a BF16. El modelo está orientado a generación de texto y conversación en coreano e inglés, con soporte de tool calling en el modelo base. Su licencia es la Kanana Open License Agreement, con restricciones específicas y la obligación de cumplir las guías de IA responsable de Kakao.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base kanana-2-o-1.3b; cuantización MLX text-only del LLM kanana-2-1.3b-instruct) |
| Parametros totales | 1.53B (modelo base completo: 1.29B LLM + 98.7M vision encoder + 6.8M vision projector + 122M audio encoder + 11M audio projector); los pesos MLX 6-bit son text-only |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit g64 en proyecciones del decoder de texto; `embed_tokens` y `lm_head` en 8-bit g64; norms en BF16. Versiones alternativas: 8-bit (1.58 GB), 4-bit (0.98 GB), 3-bit (0.84 GB) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | other / kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX), 1.27 GB (tamaño de repo: 1.3 GB) |

## Arquitectura y entrenamiento
El modelo base `kanana-2-o-1.3b` es un modelo omnimodal de Kakao construido sobre el LLM `kanana-2-1.3b-instruct` (1.29B parámetros), al que se añaden un codificador de visión tiny (98.7M), un proyector de visión 2×2 patch merger (MLP, 6.8M), un codificador de audio tiny (122M) y un proyector de audio 1-D C-Abstractor (11M). El conjunto suma cerca de 1.53B parámetros. La arquitectura del LLM subyacente es de tipo transformer, aunque la model card no detalla capas, dimensiones ocultas ni número de cabezas de atención.

Esta cuantización MLX 6-bit aplicada por Xylolabs es text-only: se cuantizan las proyecciones del decoder de texto con 6-bit g64, se mantienen `embed_tokens` y `lm_head` en 8-bit g64 y las capas de normalización en BF16. La model card menciona ablaciones RTN y baselines en `BENCHMARKS.md` y `accuracy-by-size.csv`. No se proporcionan detalles sobre el dataset de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas adicionales del modelo original en la información disponible. La etiqueta `step3p5` aparece en los tags del modelo, pero la model card no explica su significado.

## Capacidades
- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento y respuesta a preguntas generales (según la model card, el modelo base está orientado a chat general).
- El modelo base soporta comprensión de imágenes y documentos, pero esta cuantización MLX es text-only y no incluye los pesos de visión ni audio.
- El modelo base soporta reconocimiento de voz (ASR), transcripción multi-hablante (hasta 7 hablantes y 20 minutos con etiquetas de hablante y timestamps), STT en streaming y traducción entre coreano e inglés; estas capacidades no están disponibles en la versión MLX text-only.
- Tool calling / function calling: el modelo base soporta la interfaz estándar `tools` de OpenAI para peticiones escritas y habladas; en esta versión text-only solo aplicaría a peticiones de texto.
- Capacidades multilingües limitadas a coreano e inglés.

## Casos de uso
- Chat local en Apple Silicon: ejecutar el modelo en un Mac con `mlx-lm` para conversaciones en coreano o inglés con baja huella de memoria (1.27 GB de pesos), aprovechando la integración nativa de MLX con el hardware Apple.
- Asistentes de escritorio privados: desplegar un asistente conversacional sin conexión a internet en equipos Apple, manteniendo la privacidad de las conversaciones dado que el modelo cabe en memoria de forma holgada.
- Generación de texto en coreano para aplicaciones de contenido: el modelo está optimizado para coreano e inglés, lo que lo hace adecuado para redacción y resumen en esos idiomas en entornos locales.
- Prototipado de tool calling en local: si el modelo base expone la interfaz de herramientas, esta cuantización permite probar flujos de llamada a funciones en un entorno ligero antes de escalar a versiones mayores.
- Evaluación de cuantizaciones: la model card publica métricas KL y top-1 frente a BF16, lo que permite usar esta versión como referencia para comparar configuraciones de cuantización (3, 4, 6 y 8 bits).
- Integración en pipelines de generación de texto bilingüe coreano-inglés en entornos Apple con recursos limitados, donde el tamaño de 1.27 GB facilita el despliegue en una sola máquina.

## Benchmarks y rendimiento
La model card de la cuantización publica métricas de fidelidad frente a BF16 medidas en `mlx-lm 0.31.3`, no benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% |
| Xylolabs MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% |
| Xylolabs MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% |
| Xylolabs MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: aproximadamente 1.3 GB para los pesos en 6-bit (tamaño de repo 1.3 GB); con la sobrecarga de MLX, la memoria total de inferencia estará algo por encima, pero el valor concreto no está disponible.
- Hardware recomendado: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) son el objetivo de MLX; no está diseñado para GPUs NVIDIA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon dado el tamaño reducido de 1.27 GB; también es plausible en dispositivos con poca memoria unificada.
- Opciones de despliegue: `mlx-lm` (versión >= 0.31.3) mediante `mlx_lm.generate`; también se menciona una guía de Model Zoo de Xylolabs. No está indicado para vLLM, llama.cpp, Ollama ni TGI, al ser formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría. La alternativa más directa documentada es el propio modelo base y otras cuantizaciones del mismo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 1.53B (base) | No disponible | WikiText-2 top-1 96.49% | Kanana Open License | Hugging Face (MLX) |
| Xylolabs MLX 8-bit | 1.53B (base) | No disponible | WikiText-2 top-1 97.51% | Kanana Open License | Hugging Face (MLX) |
| Xylolabs MLX 4-bit | 1.53B (base) | No disponible | WikiText-2 top-1 90.06% | Kanana Open License | Hugging Face (MLX) |
| kakaocorp/kanana-2-o-1.3b (BF16) | 1.53B | No disponible | Referencia BF16 | Kanana Open License | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (omnimodal compacto coreano-inglés en MLX).

## Limitaciones y advertencias
- Esta cuantización es text-only: no incluye visión ni audio del modelo base, por lo que las capacidades omnimodales de kanana-2-o-1.3b no están disponibles en este paquete.
- Solo soporta coreano e inglés; no hay evidencia de soporte para otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con contextos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos adicionales sobre mitigaciones en esta cuantización.
- Licencia Kanana Open License Agreement: el uso debe cumplir las leyes aplicables y las guías de IA responsable de Kakao (https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI), y estas obligaciones se extienden a terceros que reciban los archivos. Es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- La cuantización de 6-bit introduce pérdida frente a BF16 (KL 0.003622 en WikiText-2), mayor que la variante de 8-bit; para aplicaciones sensibles a la fidelidad, valorar la versión de 8 bits.
- Requiere `mlx-lm >= 0.31.3` y está restringido al ecosistema MLX/Apple Silicon; no es portable a otros runtimes sin reconversión.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos o VRAM a partir de él.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Modelo base (revisión referenciada): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Guía de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Guías de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Paper arXiv 2605.27984: https://arxiv.org/abs/2605.27984
- Paper arXiv 2604.19782: https://arxiv.org/abs/2604.19782
