# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

`Xylolabs/kanana-2-o-1.3b-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo `kakaocorp/kanana-2-o-1.3b`, un modelo omnimodal de Kakao que comprende texto, imagen y audio y responde en texto. El modelo original suma aproximadamente 1,53B de parámetros, repartidos entre un LLM de 1,29B (`kanana-2-1.3b-instruct`), un codificador de visión de 98,7M y un codificador de audio de 122M, con proyectores de 6,8M y 11M respectivamente.

Esta versión de Xylolabs está pensada para ejecución local en macOS con Apple Silicon mediante `mlx-lm >= 0.31.3` y reduce el repositorio a 0,8 GB. La model card aclara que el peso publicado son pesos de texto en MLX cuantizados a 3 bits, medidos frente a BF16 en WikiText-2, chat y texto bilingüe de evaluación. Es relevante ahora porque permite desplegar en portátiles un modelo con soporte de coreano e inglés, con 1.081 descargas y actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLM base `kanana-2-1.3b-instruct`) con codificadores tiny de visión y audio; cuantizado en MLX |
| Parametros totales | ~1,53B en el modelo base (1,29B LLM + 98,7M visión + 6,8M proyector visión + 122M audio + 11M proyector audio); el recuento de parámetros del repo cuantizado no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits: proyecciones del decodificador de texto en 3-bit `g64`; `embed_tokens` y `lm_head` en 8-bit `g64`; normas en BF16 |
| Idiomas soportados | Coreano (ko) e inglés (en); la etiqueta del repo incluye también árabe (ar) |
| Licencia | Kanana Open License (`license: other`) |
| Formato de pesos | MLX / safetensors (0,8 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es un LLM de 1,29B (`kanana-2-1.3b-instruct`) al que Kakao añade dos codificadores modulares: `kanana-2-vision-encoder-tiny` (98,7M) con un proyector MLP que fusiona parches 2×2 (6,8M), y `kanana-2-audio-encoder-tiny` (122M) con un proyector C-Abstractor 1-D (11M). El resultado es un modelo omnimodal de ~1,53B que procesa texto, imagen y audio en una misma petición y devuelve texto.

La cuantización de Xylolabs es de solo texto: aplica 3 bits con grupo de 64 a las proyecciones del decodificador, mantiene `embed_tokens` y `lm_head` en 8 bits y conserva las capas de normalización en BF16. La model card incluye ablaciones RTN y métricas de divergencia KL frente a BF16. No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación en coreano e inglés.
- Comprensión de imágenes y documentos en el modelo base (con codificador de visión tiny).
- Reconocimiento de voz, incluyendo transcripción multispeaker de hasta 7 hablantes y 20 minutos con etiquetas de hablante y marcas temporales (modelo base).
- Traducción y transcripción en streaming entre coreano e inglés, emitiendo texto por bloques.
- Tool calling y function calling con la interfaz estándar `tools` de OpenAI, desde peticiones escritas o habladas (modelo base).
- Respuesta a preguntas habladas sobre imágenes o documentos (modelo base).
- Etiquetas think mencionadas en el ecosistema de la familia, aunque no verificadas en esta cuantización.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: cargar el modelo con `mlx-lm` permite prototipar un asistente en coreano e inglés sin GPU dedicada, usando menos de 1 GB de disco y memoria unificada.
- Asistente bilingüe coreano-inglés para atención al cliente: conversaciones multi-turno con cambio de idioma y respuestas consistentes en texto.
- Experimentación con cuantización: la model card ofrece tablas de KL y top-1 por tamaño (8/6/4/3 bits), útil para investigar el compromiso entre memoria y fidelidad en MLX.
- Integración en pipelines de desarrollo con `mlx-lm`: uso del prompt "Slowstart for humans" para evaluar el modelo en scripts y pruebas automáticas.
- Docencia y demos de IA open source: el tamaño reducido permite explicar cuantización, decodificación y evaluación KL en un portátil.
- Validación de traducción técnica coreano-inglés en prototipos internos donde no se requiere el modelo omnimodal completo.

## Benchmarks y rendimiento

Datos de la model card medidos en `mlx-lm 0.31.3` frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% |
| **MLX 3-bit** | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en Mac con Apple Silicon; el repo ocupa 0,8 GB y la cuantización medida es de 0,84 GB, por lo que cabe en cualquier Mac con memoria unificada de 8 GB o más.
- GPUs recomendadas: Apple Silicon (M1/M2/M3/M4); no aplica CUDA porque el formato es MLX.
- No cabe en GPUs NVIDIA con MLX; para esas plataformas habría que usar el modelo base en safetensors con vLLM, TGI o llama.cpp si se dispone de conversión.
- Despliegue: `mlx-lm >= 0.31.3` (librería `mlx`); la model card documenta `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/kanana-2-o-1.3b-MLX-3bit` | ~1,53B (base) / 0,84 GB en 3-bit | No disponible | Top-1 79,49% WikiText-2, 80,83% chat, 79,85% held-out vs BF16 | Kanana Open License | HF, MLX |
| `Xylolabs/kanana-2-o-1.3b-MLX-4bit` | ~1,53B (base) / 0,98 GB | No disponible | Top-1 90,06% WikiText-2, 90,79% chat, 90,10% held-out | Kanana Open License | HF, MLX |
| `kakaocorp/kanana-2-o-1.3b` | ~1,53B | No disponible | Base omnimodal, sin cuantizar | Kanana Open License | HF |
| `kakaocorp/kanana-2-1.3b-instruct` | 1,29B | No disponible | LLM base de texto | Kanana Open License | HF |

## Limitaciones y advertencias

- La cuantización a 3 bits degrada claramente la fidelidad frente a BF16: el top-1 baja al 79–81% y la KL aumenta más de dos órdenes de magnitud respecto a 4 bits. No es adecuada para aplicaciones donde la precisión sea crítica.
- El modelo base es omnimodal, pero esta versión es de texto en MLX 3-bit; no se garantiza que las capacidades de visión y audio estén disponibles en esta cuantización.
- Licencia `other` (Kanana Open License) con requisitos adicionales: el uso debe cumplir las leyes aplicables y las Kakao Guidelines for Responsible AI, y esas obligaciones se transmiten a quien reciba los ficheros.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas principales coreano e inglés; la etiqueta árabe (ar) aparece en el repo pero no está detallada en la model card.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones muy largas sin verificarla.
- Formato MLX exclusivo: no es directamente usable en vLLM, TGI ni llama.cpp sin conversión.
- Sesgos conocidos no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-3bit/
- Repo `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- Paper (arXiv 2605.27984): https://arxiv.org/abs/2605.27984
- Paper (arXiv 2604.19782): https://arxiv.org/abs/2604.19782
- Guías de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
