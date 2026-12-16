# nightmedia/Qwen3.5-9B-Amadeus-mxfp8-mlx

## Resumen

Qwen3.5-9B-Amadeus-mxfp8-mlx es un modelo de lenguaje de 9.000 millones de parámetros derivado de la familia Qwen3.5, publicado por el usuario nightmedia en Hugging Face. Se trata de una fusión (merge) de dos modelos intermedios —Brainwaves-X-Emergent-molmoweb2 y DS9-USS-Defiant-Dystopia-DL-OneJev1.6-OmniCoder-Claude-Polaris— orientada a tareas de razonamiento, generación de código y escritura creativa, con especial énfasis en narrativa de ficción. La variante mxfp8-mlx indica que los pesos están cuantizados en formato MXFP8 para su ejecución en el ecosistema MLX de Apple Silicon.

El modelo se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. Soporta cuatro idiomas declarados (inglés, chino, japonés y español) y su pipeline es image-text-to-text, lo que sugiere capacidades multimodales de entrada, aunque no se detallan en la información disponible. Por su tamaño y cuantización, está pensado para ejecutarse en hardware de consumo con memoria unificada, lo que lo hace relevante para desarrolladores que quieren un modelo de razonamiento y escritura de calidad en equipos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles concretos no disponibles) |
| Parametros totales | 9B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k y 1M (según tags; no confirmado en model card) |
| Tipos de cuantizacion | MXFP8 (variante principal); bf16 mencionado en tags |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (mxfp8); safetensors no confirmado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de pertenecer a la familia Qwen3.5, con tags que mencionan "qwen3_5" y "qwen3_6". El modelo es el resultado de una fusión (merge) realizada con mergekit de dos modelos base: nightmedia/Qwen3.5-9B-Brainwaves-X-Emergent-molmoweb2 y nightmedia/Qwen3.5-9B-DS9-USS-Defiant-Dystopia-DL-OneJev1.6-OmniCoder-Claude-Polaris. Los tags indican que los modelos de origen incorporan técnicas de destilación (claude-distillation, distillation), SFT, LoRA, razonamiento con cadena de pensamiento larga (long-cot) y multi-token prediction con decodificación especulativa.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización MXFP8 es una innovación de formato (microscaling FP8) orientada a reducir el uso de memoria manteniendo precisión, y la variante MLX está optimizada para el framework de Apple para silicio propio.

## Capacidades

- Generación de texto conversacional e instruccional (instruction-tuned).
- Razonamiento con cadena de pensamiento larga (long-cot) y modo de razonamiento explícito.
- Generación de código y tareas de programación (tags: coding, OneJev1.6-OmniCoder).
- Matemáticas y STEM (tags: math, stem).
- Escritura creativa y de ficción: generación de historias, tramas, subtramas, continuación de escenas y prosa vívida en todos los géneros, incluida ciencia ficción.
- Roleplaying y conversación multi-turno.
- Capacidades multilingües en inglés, chino, japonés y español.
- Entrada multimodal image-text-to-text (según pipeline; alcance no detallado).
- Soporte de decodificación especulativa y multi-token prediction (según tags).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Escritura creativa y generación de ficción: el modelo está específicamente ajustado para generar tramas, subtramas, continuar escenas y producir prosa vívida en múltiples géneros, lo que lo hace adecuado para herramientas de autoría asistida y generación de borradores narrativos.
- Asistente de programación local: gracias a sus capacidades de código y razonamiento, puede integrarse en editores o pipelines de desarrollo para autocompletado, explicación de código y generación de tests en equipos con Apple Silicon.
- Razonamiento matemático y STEM: el modo de cadena de pensamiento larga permite resolver problemas paso a paso en entornos educativos o de análisis técnico.
- Chatbot multilingüe: con soporte para inglés, chino, japonés y español, puede desplegarse como asistente conversacional en atención al cliente o soporte interno en organizaciones multilingües.
- Roleplaying y experiencias interactivas: su ajuste para conversación multi-turno y narrativa lo hace apto para juegos de texto, simulaciones conversacionales y agentes con personalidad.
- Investigación y experimentación en fusión de modelos: al ser un merge documentado de dos checkpoints, sirve como caso de estudio para investigadores que analizan técnicas de model merging y cuantización MXFP8.
- Procesamiento de documentos con entrada de imagen y texto: el pipeline image-text-to-text permite, en principio, tareas de descripción de imágenes o extracción de información, aunque el alcance exacto no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 9B en MXFP8 requiere aproximadamente 9-10 GB de memoria para los pesos, más overhead de contexto KV; con contexto de 256k o 1M, el consumo de memoria para la caché KV crece significativamente y puede superar los 20-40 GB según la configuración.
- GPU recomendadas: al estar en formato MLX, está optimizado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada de 16 GB o más). No se indica compatibilidad con GPUs NVIDIA en esta variante.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada para contextos moderados; para contextos de 256k-1M se recomienda 32 GB o más.
- Opciones de despliegue: MLX (framework nativo de Apple); compatible con transformers según la librería declarada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para esta variante MXFP8-MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Amadeus-mxfp8-mlx | 9B | 256k-1M (según tags) | Apache 2.0 | Gated en Hugging Face |
| Qwen3.5-9B (base, referencia) | 9B | no disponible | Apache 2.0 (familia Qwen) | Público |
| Modelos de 9B comparables (p. ej. Gemma 2 9B, Llama 3.1 8B) | 8-9B | 8k-128k | Licencias variables | Público |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, contexto declarado y licencia. Los modelos de la familia Qwen3.5 base y los merges de nightmedia son las alternativas más directas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar su uso automatizado en producción.
- Modelo experimental y fusionado: al ser un merge de checkpoints con tags como "experimental", su comportamiento puede ser menos predecible que el de un modelo oficial.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo LLM de 9B, puede generar contenido incorrecto, especialmente en contextos largos.
- Contexto declarado no verificado: los tags mencionan 256k y 1M de contexto, pero no hay confirmación en la model card; el rendimiento en contextos muy largos puede degradarse.
- Idiomas: solo se declaran en, zh, ja y es; otros idiomas pueden tener rendimiento deficiente.
- Formato MLX: la variante mxfp8-mlx está orientada a Apple Silicon; su portabilidad a GPUs NVIDIA u otros entornos no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de modelos con posibles restricciones heredadas (destilación de Claude), conviene revisar las condiciones de los modelos base antes de uso comercial.
- Sesgos: no hay documentación sobre sesgos; se recomienda evaluar en el dominio de aplicación antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Amadeus-mxfp8-mlx
- Modelo base 1: nightmedia/Qwen3.5-9B-Brainwaves-X-Emergent-molmoweb2 (referenciado en la model card)
- Modelo base 2: nightmedia/Qwen3.5-9B-DS9-USS-Defiant-Dystopia-DL-OneJev1.6-OmniCoder-Claude-Polaris (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
