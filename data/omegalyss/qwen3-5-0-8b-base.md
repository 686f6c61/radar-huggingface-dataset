# omegalyss/Qwen3.5-0.8B-Base

## Resumen

Qwen3.5-0.8B-Base es la variante preentrenada de menor tamaño de la familia Qwen3.5, desarrollada por el Qwen Team (Alibaba). Se trata de un modelo de lenguaje causal con codificador de visión, entrenado con fusión temprana de tokens multimodales, lo que le permite procesar texto e imágenes dentro de una única arquitectura unificada. El repositorio publicado bajo el usuario omegalyss redistribuye los pesos oficiales en formato Hugging Face Transformers con licencia Apache 2.0.

La arquitectura combina capas de atención lineal (Gated DeltaNet) con capas de atención con compuerta (Gated Attention) en un patrón híbrido, acompañado de una cabeza de predicción multi-token (MTP) entrenada con múltiples pasos. Con 873 millones de parámetros y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, el modelo está orientado a fine-tuning, experimentos de in-context learning e investigación, no a interacción directa.

Su relevancia radica en que ofrece capacidades multimodales y de contexto largo en un tamaño inferior a 1.000 millones de parámetros, lo que facilita su despliegue en hardware modesto y su uso como base para adaptaciones LoRA o PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y Gated Attention, más codificador de visión |
| Parametros totales | 873.438.784 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 24 capas con dimensión oculta de 1024 y layout `6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. Las capas Gated DeltaNet emplean 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas Gated Attention usan 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. La red feed-forward tiene dimensión intermedia de 3584, y la salida del LM (248.320 entradas, con padding) está atada al embedding de tokens. Se entrena con una cabeza MTP de múltiples pasos.

El entrenamiento incluye preentrenamiento y postentrenamiento, con fusión temprana de tokens multimodales y escalado de reinforcement learning en entornos multiagente. La model card menciona eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. Los tokens de control (como los de inicio y fin de turno) se entrenaron para permitir PEFT estilo LoRA con la plantilla de chat oficial sin necesidad de reentrenar embeddings, algo relevante dado el vocabulario de 248.320 tokens.

## Capacidades

- Generación de texto y razonamiento en un modelo causal preentrenado.
- Comprensión de imágenes mediante codificador de visión integrado (pipeline image-text-to-text).
- Razonamiento, código y matemáticas, con paridad declarada frente a Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Contexto largo nativo de 262.144 tokens, extensible a más de un millón.
- Compatibilidad con tokens de control para fine-tuning LoRA/PEFT eficiente.
- Capacidad de predicción multi-token (MTP) entrenada con múltiples pasos.
- No se especifica soporte explícito de tool calling ni de modo de razonamiento en la información disponible.

## Casos de uso

- Fine-tuning específico de dominio: al ser un modelo base preentrenado de 0,8B, es adecuado como punto de partida para adaptaciones LoRA/PEFT en tareas verticales (clasificación, extracción, resumen) con coste de cómputo reducido.
- Experimentos de in-context learning: su ventana de 262.144 tokens permite incluir muchos ejemplos en el prompt para evaluar aprendizaje en contexto sin reentrenar.
- Procesamiento de documentos largos con imágenes: la combinación de contexto largo y codificador de visión permite analizar informes, contratos o artículos con figuras en una sola pasada.
- Investigación en arquitecturas híbridas: la mezcla de Gated DeltaNet y Gated Attention lo convierte en un banco de pruebas para estudiar eficiencia de atención lineal frente a atención completa.
- Prototipado de asistentes multimodales en hardware consumer: con menos de 1.000 millones de parámetros, cabe en GPUs de gama media para pruebas de concepto.
- Generación de código en entornos de investigación: puede integrarse en pipelines de evaluación o generación asistida donde no se requiera un modelo de gran escala.
- Análisis multilingüe: su cobertura de 201 idiomas lo hace útil para tareas de traducción, clasificación o extracción en idiomas poco representados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 5 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 en contextos moderados; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU consumer: sí, en tarjetas de gama media como RTX 3060/4060 en cuantización o con contexto reducido.
- Opciones de despliegue: Hugging Face Transformers, vLLM y SGLang (mencionados en la model card); llama.cpp, Ollama y TGI no se confirman en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-Base | 0,8B | 262.144 (extensible a 1.010.000) | Apache 2.0 | Hugging Face |
| Qwen3-VL (variantes pequeñas) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3 (variantes pequeñas) | no disponible | no disponible | no disponible | Hugging Face |

La model card declara paridad con Qwen3 y superioridad frente a Qwen3-VL en razonamiento, código, agentes y comprensión visual, pero no se proporcionan cifras concretas ni especificaciones detalladas de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no está alineado para interacción directa ni para uso conversacional sin fine-tuning o ajuste posterior.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no se documentan en la información disponible, pero un modelo entrenado con datos web multilingües es susceptible de sesgos culturales y lingüísticos.
- La cobertura de 201 idiomas no garantiza calidad uniforme; no se detallan métricas por idioma.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra los términos del repositorio original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una redistribución de terceros, no el repositorio oficial, por lo que conviene verificar la integridad de los pesos.
- No se especifican tipos de cuantización soportados ni requisitos de hardware oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omegalyss/Qwen3.5-0.8B-Base
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE
