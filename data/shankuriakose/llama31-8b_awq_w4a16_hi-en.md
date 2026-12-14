# shankuriakose/llama31-8b_awq_w4a16_hi-en

## Resumen

`llama31-8b_awq_w4a16_hi-en` es una cuantización de solo pesos AWQ W4A16 del modelo `meta-llama/Llama-3.1-8B-Instruct`, publicada por el usuario shankuriakose. El proceso se ha realizado con la librería `llm-compressor` (receta `oneshot`, modificador `AWQModifier`) y el resultado se empaqueta en formato `compressed-tensors`, lo que permite cargarlo directamente con vLLM y con el stack de transformers. El calibrado se ha hecho con texto general en hindi e inglés en proporción 50/50, lo que condiciona el comportamiento del modelo hacia ese dominio bilingüe.

El modelo no es un entrenamiento nuevo ni un ajuste fino: hereda todas las capacidades del Llama 3.1 8B Instruct original (generación de texto, razonamiento, código, tool calling y ventana de contexto de 128 000 tokens) y solo reduce la precisión de los pesos lineales a 4 bits, manteniendo las activaciones en 16 bits. El autor lo describe explícitamente como un artefacto de investigación para estudiar si la cuantización afecta de forma distinta a la entrada con code-switching hindi-inglés que al hindi monolingüe, no como un modelo listo para producción.

Su relevancia es doble: por un lado, sirve como referencia práctica de cómo aplicar AWQ con `llm-compressor` a un modelo Llama 3.1 Instruct; por otro, aporta un punto de partida para quien necesite desplegar un 8B bilingüe hindi-inglés con menos VRAM. Al ser una cuantización de un modelo con licencia Llama 3.1, hereda las restricciones de uso de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos lineales cuantizados a 4 bits con AWQ |
| Parametros totales | 8 000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), esquema AWQ, grupo de cuantización no disponible |
| Idiomas soportados | Hindi e inglés (calibración 50/50); el modelo base soporta además los idiomas oficiales de Llama 3.1 |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y activación SwiGLU, entrenado originalmente por Meta con un corpus multilingüe y posteriormente alineado con SFT y RLHF/DPO. Esta ficha no añade entrenamiento nuevo; el único proceso aplicado es la cuantización de solo pesos.

La receta de cuantización usa `llm-compressor` 0.14.0.1 con el modificador `AWQModifier`, esquema W4A16, aplicado a todas las capas `Linear` excepto `lm_head`. La calibración emplea 512 muestras de hasta 2048 tokens cada una, en condición `hi_en` (texto general hindi-inglés 50/50), cargadas en `torch.bfloat16`. El resultado se serializa con `compressed-tensors` 0.19.0. No se documenta ningún ajuste posterior a la cuantización ni evaluación de la degradación introducida.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del Llama 3.1 8B Instruct.
- Generación y explicación de código en lenguajes habituales (Python, JavaScript, etc.).
- Tool calling y function calling, con el formato de herramientas de Llama 3.1.
- Capacidad para agentes y razonamiento de varios pasos con contexto largo.
- Multilingüe, con foco especial en hindi e inglés y code-switching entre ambos.
- Modo conversacional con plantilla de chat de Llama 3.1.
- No incluye visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación sobre cuantización y multilingüismo: usar el modelo como celda experimental para medir la degradación de AWQ en entradas hindi-inglés frente a hindi monolingüe, comparando con el modelo base sin cuantizar.
- Despliegue de un asistente conversacional hindi-inglés con VRAM reducida: al ocupar aproximadamente 5,7 GB en disco, puede servirse en GPUs de 8-12 GB con vLLM, útil para prototipos de atención al cliente bilingüe.
- Evaluación de pipelines de inferencia: validar que `compressed-tensors` y vLLM cargan correctamente un checkpoint AWQ antes de invertir en cuantizaciones propias.
- Generación de código en entornos con recursos limitados: el modelo conserva la capacidad de código del base y puede integrarse en asistentes de IDE o scripts de CI/CD con presupuesto de memoria ajustado.
- Procesamiento de documentos largos bilingües: con 128 000 tokens de contexto puede resumir o extraer información de contratos o informes que mezclan hindi e inglés.
- Base para ajuste fino ligero (LoRA) en hindi-inglés: al ser un checkpoint cuantizado, conviene partir del modelo original para QLoRA, pero este sirve para validar la calidad de partida.
- Docencia y reproducción de experimentos: ejemplo reproducible de cuantización AWQ con `llm-compressor` para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de hindi o code-switching, ni comparación con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 6-8 GB para los pesos W4A16 más overhead de activaciones y caché KV; con contexto de 128 000 tokens la caché KV crece de forma significativa y puede requerir GPUs de 24 GB o más.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y throughput alto; L40S o RTX 6000 Ada para despliegues de producción con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti (12 GB) con contexto corto o medio; en GPUs de 8 GB solo con contexto muy reducido.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors`), transformers con `compressed-tensors`, y TGI si la versión soporta el esquema AWQ W4A16.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b_awq_w4a16_hi-en | 8B | 128k | AWQ W4A16 | Llama 3.1 | Hugging Face (este repo) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | BF16 | Llama 3.1 | Hugging Face oficial |
| Llama-3.1-8B-Instruct-GPTQ-INT4 (variantes de la comunidad) | 8B | 128k | GPTQ INT4 | Llama 3.1 | Hugging Face (varios autores) |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | BF16 / AWQ | Apache 2.0 | Hugging Face oficial |

El modelo se distingue de las cuantizaciones genéricas por su calibración específica en hindi-inglés, que puede mejorar la fidelidad en ese dominio frente a calibraciones solo en inglés, aunque no hay datos publicados que lo confirmen.

## Limitaciones y advertencias

- Es un artefacto de investigación: el autor indica explícitamente que no está ajustado ni evaluado para uso en producción.
- La cuantización AWQ W4A16 introduce degradación de precisión respecto al modelo base; no se han publicado mediciones de esa pérdida.
- La calibración en hindi-inglés puede sesgar el comportamiento hacia ese dominio y degradar ligeramente el rendimiento en otros idiomas.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Licencia Llama 3.1 Community License: restricciones de uso comercial, obligación de atribución y cláusulas de uso aceptable que deben revisarse antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, y no hay evaluación de la comunidad; la fiabilidad del checkpoint no está contrastada.
- Compatibilidad dependiente de versiones: requiere `compressed-tensors` 0.19.0 y versiones recientes de transformers/vLLM; versiones antiguas pueden no cargar los pesos.
- No se documentan los grupos de cuantización ni la semilla de calibración, lo que dificulta reproducir exactamente el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_awq_w4a16_hi-en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Documentación de vLLM: https://docs.vllm.ai
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
