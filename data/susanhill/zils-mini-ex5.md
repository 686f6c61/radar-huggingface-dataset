# SusanHill/zils-mini-ex5

## Resumen

zils-mini-ex5 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, publicado por el usuario SusanHill bajo licencia Apache-2.0. El modelo se presenta como un "soup body" del modelo d3-mini, entrenado sobre particiones públicas de entrenamiento orientadas a tareas de decisión: tool calling, razonamiento, análisis de sentimiento y emoción, inferencia de lenguaje natural y recuperación de información. Con 4.539 millones de parámetros, se posiciona en la gama de modelos pequeños-desmedianos aptos para despliegue en hardware moderado.

La relevancia de este modelo radica en su especialización: en lugar de ser un modelo generalista, el ajuste se ha orientado a tareas de clasificación y decisión sobre datasets concretos (Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI, CLINC). Esto lo hace potencialmente útil para pipelines de enrutamiento, clasificación de intenciones y function calling en entornos de producción.

No obstante, la información pública disponible es muy limitada: no se especifican idiomas soportados, no hay datos de benchmarks publicados y la model card es extremadamente escueta. El modelo tiene 25 descargas y 0 likes en el momento de la consulta, lo que sugiere que se trata de una publicación reciente y con poca validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, con código personalizado `qwen3_5`) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.539 millones de parámetros. Sobre esta base se aplica un ajuste fino con LoRA, según indica la model card, sobre un conjunto de datos de entrenamiento público compuesto por tareas de decisión. La model card menciona que se trata de un "soup body" del modelo d3-mini, lo que sugiere una técnica de model soup (promediado de pesos) combinada con el ajuste LoRA, aunque no se detalla el procedimiento exacto.

Los datos de entrenamiento citados cubren cinco categorías: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes/afecto (emotion, irony, sarcasm, sentiment), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento sobre tareas de decisión (clasificación, inferencia, elección múltiple).
- Tool calling / function calling, entrenado explícitamente con el dataset Glaive.
- Razonamiento multi-paso en dominios como matemáticas (GSM8K) y sentido común (SIQA, PIQA, CSQA, BIG-bench).
- Análisis de sentimiento, emoción, ironía y sarcasmo.
- Inferencia de lenguaje natural (MNLI, ANLI, RTE, STS-B).
- Recuperación y clasificación de intenciones (20 Newsgroups, Banking77, QNLI, CLINC).
- Soporte multilingüe: no disponible (no se especifica).
- Modo thinking, visión o audio: no disponible (no se mencionan).

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar la intención del usuario (Banking77, CLINC) y derivar la conversación al agente o flujo adecuado, gracias a su entrenamiento específico en clasificación de intenciones.
- Function calling en pipelines de automatización: integrado como paso intermedio que decide qué herramienta invocar (Glaive), puede conectarse a APIs externas en flujos de agentes.
- Análisis de sentimiento y detección de ironía en redes sociales: útil para monitorización de reputación de marca, con la ventaja de haber sido entrenado en datasets de emoción, ironía y sarcasmo.
- Clasificación de documentos y noticias: el entrenamiento en 20 Newsgroups permite categorizar textos en dominios predefinidos para sistemas de gestión documental.
- Inferencia de lenguaje natural en pipelines de QA: con MNLI, ANLI y RTE, puede emplearse para determinar si una premisa implica una hipótesis, útil en sistemas de verificación.
- Razonamiento sobre problemas matemáticos sencillos: GSM8K en el entrenamiento lo hace adecuado para asistentes educativos o de resolución de problemas básicos.
- Evaluación de similitud semántica: STS-B permite usarlo en tareas de comparación de textos, como deduplicación o búsqueda semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9 GB (4.539 M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5-5 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB (si se generan pesos GGUF/AWQ, no publicados).
- GPU recomendadas: A100, H100 para FP16 con contexto largo; RTX 4090, RTX 3090, RTX 4080 para FP16 o 8 bits; RTX 3060 (12 GB) o superior para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantización adecuada.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (si se publica GGUF), Transformers con `trust_remote_code=True` (el repo incluye código personalizado `qwen3_5`).
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-ex5 | 4.539 M | no disponible | Apache-2.0 | Hugging Face (25 descargas) | Ajuste LoRA especializado en tareas de decisión |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | no disponible | Apache-2.0 | Hugging Face | Modelo base generalista; referencia directa |
| Qwen2.5-3B / 7B | 3.000-7.000 M | 32K-128K (según variante) | Apache-2.0 | Hugging Face | Familia generalista con benchmarks públicos |
| Llama 3.2 3B | 3.000 M | 128K | Llama 3.2 Community License | Hugging Face | Generalista, requiere aceptación de licencia |

La comparación con el modelo base Qwen3.5-4B es la más directa: zils-mini-ex5 añade especialización en tareas de decisión a costa de posibles regresiones en capacidades generalistas no cubiertas por el ajuste. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- La model card es extremadamente escueta y no documenta el proceso de entrenamiento, hiperparámetros ni composición exacta del dataset.
- Riesgo de sobreajuste a los datasets de entrenamiento (Glaive, SIQA, PIQA, etc.), con posible degradación en tareas fuera de distribución.
- No se especifican los idiomas soportados; probablemente herede el multilingüismo de Qwen3.5-4B, pero no está confirmado.
- Riesgo de alucinación inherente a los modelos de 4.500 M de parámetros, especialmente en razonamiento complejo.
- El repo incluye código personalizado (`custom_code`, `qwen3_5`), lo que requiere `trust_remote_code=True` y revisión del código antes de ejecutarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar que la licencia del modelo base sea compatible (Qwen suele publicar bajo Apache-2.0, pero no se confirma en la información disponible).
- Publicación con 0 likes y 25 descargas: sin validación comunitaria, lo que desaconseja su uso en producción sin evaluación previa.
- No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-mini-ex5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Qwen (GitHub): https://github.com/QwenLM/Qwen
- Dataset Glaive (tool calling): https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
