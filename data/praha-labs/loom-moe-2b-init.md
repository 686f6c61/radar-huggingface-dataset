# Praha-Labs/Loom-MOE-2B-Init

## Resumen

Loom-MOE-2B-Init es un checkpoint de investigación publicado por Praha-Labs que constituye la primera etapa (stage-1) de la conversión de un modelo denso Qwen3.5-2B-Base en un modelo de mezcla de expertos (MoE) disperso. No se trata de un modelo entrenado ni listo para producción, sino del punto de partida de un proceso de conversión denso-a-MoE en varias etapas que el autor documenta públicamente en su repositorio de GitHub. La relevancia de esta ficha es doble: por un lado documenta una técnica de conversión (CMoE, neuron clustering con router ajustado por regresión ridge) y, por otro, sirve como referencia para quien quiera reproducir o auditar el pipeline completo de la serie Loom-MOE-2B.

El modelo parte de Qwen3.5-2B-Base, un decoder de texto híbrido que alterna capas de atención lineal Gated-DeltaNet con capas de atención completa, y lo transforma en un MoE de 32 expertos enrutados con top-4 más un experto compartido, manteniendo densas las dos primeras y las dos últimas capas. El resultado son aproximadamente 2.800 millones de parámetros totales con unos 780 millones activos por token (sin contar embeddings), en precisión bf16.

Es importante subrayar que este archivo no contiene ningún paso de gradiente: la calidad se degrada deliberadamente respecto al modelo denso original (loss de 3,696 frente a 2,41 del denso) y el autor lo presenta explícitamente como el input de la stage 2. Por tanto, su utilidad práctica es experimental y de investigación, no de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated-DeltaNet (atención lineal) / atención completa, con capas MoE intercaladas |
| Parametros totales | ~2,8 mil millones (texto) |
| Parametros activos | ~0,78 mil millones por token (sin embeddings) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en (inglés; entrenamiento con datos mayoritariamente en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch checkpoint `.pt` (`torch.save` de un dict con `state_dict`, `route_scale` y `args`); no es cargable directamente con transformers |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3.5-2B-Base: 24 capas con un patrón repetido de 3 capas de atención lineal Gated-DeltaNet por cada capa de atención completa, hidden size de 2048, dimensión de cabeza de 256, 8 cabezas de atención y 2 cabezas KV, vocabulario de 248.320 tokens con embeddings atados y contexto de 262.144 tokens. Sobre esa base, la conversión sustituye las FFN densas de las capas 2 a 21 (20 capas) por capas MoE con 32 expertos enrutados de dimensión 384 y top-4, más un experto compartido de dimensión 768. Las capas 0-1 y 22-23 permanecen densas (configuración `dense_last=2`).

El enrutamiento es dropless, con router en FP32, gating sigmoide con normalización top-k, balanceo mediante bias auxiliar sin función de pérdida auxiliar (aux-loss-free) y un factor de escala de salida enrutada de 4,0. La conversión sigue el estilo CMoE: se agrupan neuronas en clústeres equilibrados según su patrón de activación, se generan los expertos como copias directas y se ajusta el router mediante regresión ridge. No hay entrenamiento específico de MoE en este checkpoint; el autor indica que los routers y pads de conversión requirieron inicialización a cero de los pesos de proyección descendente (pad-down) para que la stage 2 funcione con learning rate uniforme. La loss inmediatamente después de la conversión es de 3,696, frente a 2,41 del modelo denso original, lo que confirma la degradación esperada antes de entrenar.

## Capacidades

- Generación de texto: hereda la capacidad del decoder Qwen3.5-2B-Base, aunque degradada por la conversión sin entrenamiento posterior.
- Razonamiento y matemáticas: presentes de forma residual, pero claramente por debajo del modelo denso original según el propio autor.
- Código: no se documenta evaluación específica; se espera un comportamiento inferior al denso por la pérdida de calidad de la conversión.
- Tool calling / function calling: no fiable; el autor reporta sobre-rechazo (no-call) en BFCL.
- Agentes y razonamiento multi-paso: no evaluado y no recomendado en este estado.
- Multilingüe: limitado al inglés en la práctica, aunque el tokenizador base cubre más idiomas.
- Capacidades especiales: no incluye el codificador de visión de Qwen3.5; es un modelo exclusivamente de texto. No hay modo thinking documentado.

## Casos de uso

- Investigación sobre conversión denso-a-MoE: sirve como checkpoint de referencia para estudiar cómo se comporta la loss y el uso de expertos justo después de una conversión CMoE, antes de cualquier ajuste fino.
- Reproducción de pipelines de conversión: permite validar la implementación de `moe_model.py`, `train.py` y los scripts de evaluación del repositorio Loom-MOE con un artefacto conocido y con hash documentado.
- Ablaciones de configuración de capas densas: útil para comparar la elección `dense_last=2` frente a alternativas (el autor reporta 3,696 frente a 3,89 con solo las dos primeras capas densas).
- Estudio de enrutamiento y balanceo de expertos: el checkpoint permite inspeccionar el comportamiento del router ajustado por ridge y del gating sigmoide con normalización top-k antes de entrenar.
- Punto de partida para stage 2: cualquier experimento de entrenamiento MoE sobre esta base debe partir de este archivo para ser comparable con la serie publicada.
- Docencia y divulgación técnica: ejemplo concreto y reproducible de cómo se transforma un transformer denso en un MoE disperso con expertos copiados y router ajustado analíticamente.
- Auditoría de artefactos: el hash sha256 del archivo interno (`d52dfe89...`) permite verificar la integridad del checkpoint en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico reportado por el autor es la loss tras la conversión (3,696) frente al modelo denso (2,41), medida con el harness propio del proyecto y no verificada en leaderboards. No se aportan cifras de MMLU, HumanEval, GSM8K ni BFCL más allá de la observación cualitativa de sobre-rechazo en BFCL.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bf16 ocupa aproximadamente 5,5 GB (tamaño del repo); en la práctica se necesita algo más para activaciones y KV cache, por lo que se recomienda un mínimo de 8-10 GB de VRAM para inferencia en bf16.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para bf16; A100, H100 o RTX 4090 son holgadas para este tamaño. En GPUs consumer de 8 GB sería necesario cuantizar, pero no se documentan cuantizaciones oficiales.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en bf16.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que no es un modelo cargable por transformers. Requiere el código del repositorio Loom-MOE (`moe_model.py`) para construir la arquitectura y cargar el `state_dict` manualmente con `torch.load`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Loom-MOE-2B-Init | ~2,8B / ~0,78B | 262.144 | Apache-2.0 | PyTorch `.pt` (custom) | Checkpoint de conversión, sin entrenar |
| Qwen3.5-2B-Base (denso) | ~2B | 262.144 | Apache-2.0 | safetensors (transformers) | Modelo base entrenado, listo para uso |
| Qwen3.5-2B (post-entrenado) | ~2B | 262.144 | Apache-2.0 | safetensors (transformers) | Modelo alineado y listo para producción |
| Loom-MOE-2B-Stage2 / Stage3 | ~2,8B / ~0,78B | 262.144 | Apache-2.0 | PyTorch `.pt` (custom) | Etapas posteriores de la serie, con entrenamiento MoE |

La comparación directa más relevante es con el propio Qwen3.5-2B-Base: mismo contexto y licencia, pero el denso es un modelo entrenado y cargable con transformers, mientras que Loom-MOE-2B-Init es un artefacto intermedio de investigación con calidad degradada. Frente a otros MoE pequeños de la misma categoría, no se dispone de datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: la calidad está deliberadamente degradada hasta que se entrene en la stage 2.
- Conocimiento y matemáticas claramente por debajo del Qwen3.5-2B denso, según el propio autor.
- Entrenado solo con texto y con datos mayoritariamente en inglés; no incluye el codificador de visión de Qwen3.5.
- No está ajustado en seguridad ni alineado; puede generar texto incorrecto, sesgado o inseguro.
- Tool calling no fiable: se observa sobre-rechazo (no-call) en BFCL.
- Las cifras de evaluación proceden del harness propio del proyecto y no están verificadas en leaderboards.
- No es cargable con transformers ni con runtimes estándar (vLLM, TGI, llama.cpp, Ollama); requiere el código del repositorio Loom-MOE.
- Licencia Apache-2.0 heredada de Qwen3.5-2B, pero los datos de entrenamiento tienen licencias propias (ODC-BY, CC-BY-4.0, MIT, Apache-2.0, OpenMDW-1.1) y varios contienen texto generado por otros modelos abiertos; conviene revisar los términos upstream antes de un uso comercial.
- Riesgo de alucinación elevado en este estado, derivado de la pérdida de calidad de la conversión sin entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Init
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio del proyecto (código, logs y registro completo): https://github.com/Pranavharshans/Loom-MOE
