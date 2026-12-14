# wiltodelta/raiw-text-rewriter-9b-mlx-4bit

## Resumen

RAIW Text Rewriter 9B es un modelo de reescritura de texto orientado a transformar prosa generada por IA en texto con cadencia humana, preservando la fidelidad factual. Lo desarrolla wiltodelta y se distribuye bajo licencia Apache-2.0. Deriva del modelo base `Qwen/Qwen3.5-9B` y se ha afinado específicamente para una tarea de estilo factual: reescribir sin alterar cifras ni hechos verificables. Esta ficha cubre la variante cuantizada a 4 bits en formato MLX (`q_bits=4`, `q_group_size=64`), pensada para ejecución local en Apple Silicon mediante `mlx-lm`.

El modelo trabaja en una sola pasada (1 shot) sobre nueve idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO) y 35 dominios, y se integra en la herramienta `remove-ai-watermarks` como backend de reescritura. Su propuesta de valor es doble: por un lado, mejora la naturalidad estilística del texto; por otro, declara una tasa de aprobación del 93,9% en un juez factual estricto y un 98,3% de fidelidad numérica exacta sobre su benchmark interno de 115 muestras.

Es relevante ahora porque la detección de texto generado por IA (herramientas como GPTZero) se ha vuelto un cuello de botella en flujos editoriales y de publicación, y este modelo ataca ese problema con un enfoque de transferencia de estilo preservando hechos, en lugar de una simple paráfrasis libre. La variante cuantizada ocupa 4,69 GiB, lo que la hace desplegable en equipos de consumo con chip de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B; familia `qwen3_5`) |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (`q_bits=4`, `q_group_size=64`); existe GGUF en repositorios hermanos |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4,69 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen3.5-9B. El autor indica que el checkpoint procede de un proceso de ajuste fino con DPO (la etiqueta interna es `qwen35-9b-v7-dpo`), orientado a la tarea de reescritura factual con preservación de estilo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de la mezcla multilingüe más allá de los nueve idiomas y 35 dominios declarados.

La innovación técnica principal no está en la arquitectura, sino en el objetivo de entrenamiento: transferencia de estilo factual (factual style transfer), es decir, reescribir manteniendo invariantes numéricos y factuales. El modelo se integra como backend de reescritura en la CLI `remove-ai-watermarks` y se distribuye también en variantes GGUF (para Ollama y llama.cpp) y bf16 completa. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reescritura de texto generado por IA hacia una cadencia más natural, en una sola pasada.
- Preservación de fidelidad factual y de cifras exactas durante la reescritura.
- Soporte multilingüe en nueve idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Cobertura de 35 dominios según el benchmark del autor.
- Generación de texto conversacional (pipeline `text-generation`).
- Integración con la herramienta `remove-ai-watermarks` como backend MLX.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Limpieza editorial de borradores asistidos por IA: reescribir secciones redactadas con modelos generativos para que suenen naturales antes de publicar, conservando cifras y datos citados.
- Reducción de marcas de agua de IA en documentación técnica: usar el modelo como paso de reescritura para que textos internos no disparen detectores automáticos en plataformas que los penalizan.
- Adaptación de contenido multilingüe: reescribir en paralelo textos en español, francés o alemán manteniendo el mismo mensaje, útil para equipos de localización.
- Preprocesado en pipelines de publicación: integrar el backend MLX en un flujo de CI que normalice estilo de artículos generados antes del commit.
- Reescritura de resúmenes y notas de prensa: transformar borradores generados por IA en prosa con cadencia humana preservando nombres propios y fechas.
- Procesamiento local en Apple Silicon: ejecutar la reescritura en un Mac sin enviar contenido sensible a la nube, gracias a la cuantización 4-bit de 4,69 GiB.
- Normalización de estilo en bases de conocimiento: homogeneizar la voz de entradas generadas por distintos modelos antes de indexarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 93,9% |
| Exact Numeric Fidelity (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 98,3% |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Benchmark interno del autor | 95,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/peso en disco: la cuantización MLX 4-bit ocupa 4,69 GiB, por lo que cabe en memoria unificada de equipos Apple Silicon con al menos 8 GB.
- GPU recomendadas: chips de Apple (series M1/M2/M3/M4) por el backend `mlx-lm`; para la variante GGUF, GPU NVIDIA consumer como RTX 3060/4060 en adelante.
- Cabe en GPU de consumo: sí, en configuraciones de 8 GB o más para la variante 4-bit.
- Opciones de despliegue: `mlx-lm` (nativo), `llama.cpp` y Ollama mediante el repositorio GGUF hermano, y la CLI `remove-ai-watermarks` con backend `mlx`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 9B (MLX 4-bit) | 9B | no disponible | Reescritura factual multilingüe | Apache-2.0 | Hugging Face (MLX, GGUF, bf16) |
| RAIW Text Rewriter 4B (MLX 4-bit) | 4B | no disponible | Misma tarea, versión compacta (2,22 GiB) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El uso declarado de eliminación de marcas de agua de IA puede entrar en conflicto con políticas de plataformas, términos de servicio o normativas de transparencia sobre contenido generado; conviene revisar el contexto de uso.
- Riesgo de alucinación inherente a los modelos generativos; aunque el modelo declara alta fidelidad numérica, no hay garantía formal de preservación factual.
- No se documentan sesgos específicos, pero al derivar de un modelo generalista puede heredar sesgos del modelo base.
- Longitud de contexto no especificada; textos largos pueden requerir troceado.
- La variante MLX está optimizada para Apple Silicon; en otras plataformas debe usarse la variante GGUF o bf16.
- Aunque la licencia es Apache-2.0, el uso comercial de la funcionalidad de eliminación de marcas de agua debe evaluarse legalmente caso por caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Modelo base (bf16): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Variante GGUF alternativa: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Repositorio GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
