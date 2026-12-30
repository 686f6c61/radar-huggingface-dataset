# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen
Xylolabs Llama-3.1-8B-Instruct-MLX-6bit es una cuantización de 6 bits de los pesos originales de `meta-llama/Llama-3.1-8B-Instruct` (revisión `0e9e39f249a1`), preparada por Xylolabs en formato MLX para ejecutarse en Apple Silicon. El proceso de cuantización utiliza OBS/GPTQ con `group_size=64`, lo que produce 6,50 bits efectivos por peso y un tamaño de pesos de 6,525 GB. Todos los bloques lineales de atención (`q, k, v, o_proj` en 32 capas), los bloques MLP (`gate, up, down_proj` en 32 capas) y las proyecciones de embeddings y `lm_head` quedan en 6 bits afines, mientras que las capas de normalización se conservan en `float16`.

El modelo base es el Llama 3.1 Instruct de 8B de Meta, un transformer autoregresivo con Grouped-Query Attention y una ventana de contexto de 128 000 tokens, optimizado para diálogo multilingüe. Esta versión cuantizada reduce el tamaño de pesos de 8 bits (8,532 GB) y mantiene una alta fidelidad respecto a la referencia BF16: los benchmarks proporcionados por el autor reportan un KL de 0,002071 y un 98,00 % de top-1 en WikiText-2.

Es relevante porque permite desplegar un modelo instructivo de 8B con contexto largo directamente en Macs con memoria unificada, consumiendo 6,525 GB de pesos y evitando el uso intensivo de VRAM dedicada. El repositorio tiene 976 descargas y una licencia Llama 3.1 Community, lo que permite uso comercial sujeto a sus términos.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Llama 3.1) con GQA |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k tokens (según model card de Llama 3.1) |
| Tipos de cuantización | MLX 6-bit afín, grupo 64 (6,50 bits efectivos/ peso; 6,525 GB) |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (según model card de Llama 3.1) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base, Llama 3.1 8B Instruct, es un transformer autoregresivo denso con Grouped-Query Attention (GQA) para mejorar la escalabilidad de la inferencia. Se entrenó sobre un conjunto de datos mixto de más de 15 billones (15T+) de tokens de texto multilingüe y código, con fecha de corte del conocimiento en diciembre de 2023, y se alineó mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para ayudarabilidad y seguridad.

La versión de Xylolabs es una cuantización post-entrenamiento que preserva la arquitectura original. Las capas `embed_tokens`, `lm_head`, todas las proyecciones de atención y de MLP de las 32 capas se cuantizan a 6 bits afines con `group_size=64`, usando un método basado en OBS/GPTQ; las normalizaciones quedan en `float16`. No se ha reentrenado el modelo; la fidelidad se mide frente a la referencia BF16 de Meta con `bos=128000` y `step=256`.

## Capacidades
- Generación de texto conversacional en formato chat/instrucción (pipeline `text-generation`).
- Razonamiento, resolución de problemas matemáticos y generación de código.
- Soporte multilingüe en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ventana de contexto de 128k tokens para conversaciones y documentos extensos.
- No se ha entrenado ni documentado tool calling o function calling específico en la información proporcionada.
- No se ha documentado modo de razonamiento explícito (thinking) ni capacidades multimodales; el modelo base es solo texto.
- Encaje en el ecosistema MLX (`mlx-lm`), lo que permite ejecución nativa en Apple Silicon.

## Casos de uso
- Asistente de chat local en Mac con memoria unificada: mediante `mlx_lm.generate` se puede ejecutar el modelo en Apple Silicon con un consumo de pesos de 6,525 GB, sin necesidad de GPU dedicada, ideal para trabajo offline o privacidad.
- Procesamiento de documentos largos: la ventana de 128k tokens permite resumir, extraer datos o hacer preguntas sobre contratos, informes o artículos extensos sin segmentación agresiva.
- Generación de código en entornos de desarrollo local: el modelo base Instruct genera y explica código en múltiples lenguajes; su tamaño cuantizado facilita asistencia de código sin conexión.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo, usando el formato chat de Llama 3.1, adecuado para prototipos en dispositivos locales.
- Traducción y redacción multilingüe: soporte para español, francés, alemán, italiano, portugués, hindi, inglés y tailandés, aprovechable en edición de textos y corrección lingüística.
- Evaluación y prototipado de agentes: aunque no se documenta tool calling específico, el modelo puede servir como base para experimentos de razonamiento multi-paso en local antes de pasar a despliegues con vLLM o TGI.
- Laboratorios docentes y de investigación: el repositorio facilita reproducir inferencia en MLX con una cuantización de alta fidelidad (98,00 % top-1 en WikiText-2) para estudiar el impacto de la cuantización.

## Benchmarks y rendimiento
Métricas de fidelidad frente a la referencia BF16 de `meta-llama/Llama-3.1-8B-Instruct` reportadas por el autor:

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 |
| MLX 6-bit (este modelo) | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 |
| MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 |
| MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 |

No se han publicado en la información disponible resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) para esta versión cuantizada.

## Requisitos de hardware
- Tamaño de pesos: 6,525 GB en 6 bits (repo de 6,5 GB con dos safetensors).
- Inferencia nativa en Apple Silicon mediante MLX (`mlx-lm`); requiere memoria unificada suficiente para los pesos más la caché KV y overhead del runtime.
- No se proporcionan estimaciones para GPU dedicadas (A100, H100, RTX 4090); el formato MLX está orientado a Apple Silicon.
- Para despliegue en GPUs NVIDIA, sería necesario usar el modelo base o una cuantización en GGUF/otros formatos; no se documenta en este repositorio.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-MLX-6bit (este) | 8B (no verificado) | 128k | 98,00 % top-1 WikiText-2 vs BF16; 6,525 GB | Llama 3.1 Community | HF, formato MLX |
| Xylolabs Llama-3.1-8B-Instruct-MLX-8bit | 8B (no verificado) | 128k | 99,15 % top-1 WikiText-2; 8,532 GB | Llama 3.1 Community | HF, formato MLX |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8B (no verificado) | 128k | 88,53 % top-1 WikiText-2; 4,643 GB | Llama 3.1 Community | HF, formato MLX |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128k | Referencia BF16 | Llama 3.1 Community | HF |

No se dispone de comparativas con modelos de otros formatos (GGUF) en la información proporcionada.

## Limitaciones y advertencias
- Alucinación: como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en contextos largos o temas poco representados.
- Sesgos: el modelo base procede de datos de internet y puede reflejar sesgos sociales, culturales y de idioma; no se documenta una evaluación de sesgos específica para esta cuantización.
- Contexto: la ventana declarada de 128k pertenece al modelo base; el autor no verifica el rendimiento de la cuantización en contextos cercanos al límite.
- Cuantización: la pérdida de fidelidad frente a BF16 es medible (KL 0,002071, top-1 98,00 % en WikiText-2); en tareas sensibles a precisión puede degradarse más.
- Licencia: Llama 3.1 Community License con Acceptable Use Policy; el uso comercial está permitido bajo sus términos, pero existen restricciones de uso y obligaciones de atribución.
- Estado del modelo base: estático, entrenado con corte en diciembre de 2023; no incorpora información posterior.
- No se documenta soporte de tool calling ni modo de razonamiento explícito en esta versión.
- El recuento de parámetros no está verificado oficialmente; no se deben inferir tamaños de pesos o VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-6bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama 3: https://github.com/meta-llama/llama3
