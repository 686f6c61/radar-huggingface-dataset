# Outlier-Ai/Outlier-10B

## Resumen

Outlier-10B es un checkpoint de investigación publicado por Outlier-Ai, un proyecto centrado en modelos eficientes para ejecución local en Apple Silicon. El modelo parte de Qwen/Qwen2.5-7B-Instruct y se presenta como un artefacto experimental que combina una arquitectura de mezcla de expertos (MoE) con cuantización ternaria y capas de tipo overlay, orientado a inferencia en dispositivo y bajo consumo energético. Su nombre comercial (10B) no coincide con el tamaño del modelo base (7B), lo que sugiere que el recuento hace referencia a los parámetros del artefacto combinado y no a un modelo denso de 10.000 millones de parámetros.

La relevancia actual del modelo es limitada: la propia model card lo declara obsoleto ("superseded") y lo describe como un artefacto de una línea anterior de Outlier, preservado por reproducibilidad e interés histórico. No forma parte de la aplicación comercial de Outlier y sus cifras proceden de experimentos internos, no de las pruebas de lanzamiento. La línea vigente del proyecto incluye Outlier Nano 4B, Lite 9B, Core 27B y Vision 35B-A3B, todos en formato MLX de 4 bits.

Aun así, el repositorio conserva interés técnico por documentar una aproximación poco habitual: adaptar un transformer denso de Qwen2.5 a un esquema MoE ternario con sobreescritura parcial de pesos, con licencia Apache 2.0 y soporte declarado para 15 idiomas. Su ventana de contexto heredada de Qwen2.5, su compatibilidad con `transformers` y su tamaño de repositorio (60,9 GB) condicionan su uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen2.5-7B-Instruct, con cuantización ternaria y capas overlay |
| Parametros totales | No disponible (el nombre comercial indica 10B; el modelo base tiene 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmada) |
| Tipos de cuantizacion | Ternaria (declarada en tags); no se detallan otros formatos |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible de forma explícita; repositorio de 60,9 GB, librería `transformers` (no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo se describe como una mezcla de expertos (MoE) construida sobre Qwen2.5-7B-Instruct mediante un esquema de "overlay" y cuantización ternaria. Los tags del repositorio (`mixture-of-experts`, `moe`, `ternary`, `quantized`, `sparse`, `overlay`) apuntan a una estrategia de sustitución o superposición de capas del modelo base por expertos dispersos con pesos de baja precisión, pensada para reducir el coste computacional y energético en inferencia local. No se especifican el número de expertos, la topología de enrutamiento ni el número de parámetros activos por token.

No hay información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones como decodificación especulativa o atención lineal. La model card califica el checkpoint como artefacto de investigación y advierte que puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto comercial. Cualquier afirmación técnica de revisiones anteriores de la tarjeta debe considerarse provisional.

## Capacidades

- Generación de texto conversacional, con ejemplos en la model card orientados a razonamiento matemático paso a paso, acertijos lógicos y problemas de palabras.
- Razonamiento multi-paso en dominios acotados (aritmética, lógica proposicional, problemas de velocidad y distancia).
- Capacidades multilingües declaradas para 15 idiomas, incluyendo español, inglés, chino, francés, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Compatibilidad con la librería `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no confirmado.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (thinking mode): no confirmado.

## Casos de uso

- Evaluación de técnicas de cuantización ternaria en investigación: el checkpoint permite reproducir experimentos sobre cómo un transformer denso de 7B se comporta al convertirse en MoE ternario, comparando la degradación de precisión frente al modelo base en tareas controladas.
- Pruebas de inferencia en Apple Silicon: los tags `apple-silicon`, `mac` y `on-device` sugieren que el modelo puede emplearse para medir latencia y consumo energético en portátiles Mac dentro de un pipeline de evaluación interno.
- Razonamiento matemático básico en entornos educativos experimentales: los ejemplos de la model card (problemas de máquinas y widgets, trenes que se cruzan) encajan en prototipos de tutores que resuelven problemas paso a paso, siempre con validación humana.
- Investigación sobre eficiencia energética: al ser un artefacto ternario y disperso, sirve para comparar vatios por token frente a alternativas densas en el mismo hardware, como parte de estudios de sostenibilidad de IA.
- Reproducibilidad de linajes de modelos: útil para reconstruir la evolución de la familia Outlier y documentar qué variantes no llegaron a producción, en el contexto de auditorías técnicas o publicaciones académicas.
- Prototipado de asistentes conversacionales multilingües en local: los 15 idiomas declarados permiten experimentar con conversaciones en español, francés o japonés sin salir del dispositivo, aunque con la advertencia de que no es un modelo recomendado para producción.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son los siguientes, declarados como no verificados y procedentes de experimentos internos:

| Benchmark | Métrica | Resultado | Verificado |
|---|---|---|---|
| MMLU | Accuracy 5-shot | 70,87 | No |

No se han publicado resultados de HumanEval, GSM8K, MT-Bench ni otros benchmarks en la información disponible. No se dispone de comparaciones oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 60,9 GB, lo que sugiere pesos sin comprimir o múltiples variantes; la cuantización ternaria declarada reduciría el peso teórico, pero no se confirma el tamaño final en memoria.
- GPU recomendadas: no disponibles. Los tags apuntan a Apple Silicon (Mac con chip M-series) como plataforma objetivo, sin que se detallen modelos concretos de GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño del repositorio excede la VRAM de tarjetas como RTX 4090 (24 GB) si se cargan los pesos completos, aunque una variante ternaria podría caber; no hay datos para afirmarlo.
- Opciones de despliegue: `transformers` (confirmado por la librería declarada). No se confirma soporte para vLLM, llama.cpp, Ollama, TGI ni MLX, aunque el ecosistema del proyecto usa MLX en sus modelos comerciales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-10B | 10B declarados (base 7B) | No disponible | 70,87 (5-shot, no verificado) | Apache 2.0 | Hugging Face, artefacto de investigación |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens (según documentación de Qwen) | No disponible en esta ficha | Apache 2.0 (con matices según versión) | Hugging Face, producción |
| Outlier Core 27B | 27B | No disponible | No disponible | No disponible | Hugging Face, MLX 4-bit, tier comercial actual |
| Outlier Nano 4B | 4B | No disponible | No disponible | No disponible | Hugging Face, MLX 4-bit, tier de entrada |

La comparación con Qwen2.5-7B-Instruct es la más directa por herencia, pero no se dispone de cifras de MMLU del modelo base en la información proporcionada para contrastar la posible degradación por la cuantización ternaria.

## Limitaciones y advertencias

- Modelo declarado obsoleto por el propio autor: la model card indica explícitamente que está superado y que no es la descarga recomendada.
- Artefacto de investigación: no se distribuye en la aplicación comercial de Outlier y sus cifras proceden de experimentos internos, no de pruebas de lanzamiento.
- Benchmark no verificado: el 70,87 de MMLU figura con `verified: false` en el model-index.
- Riesgo de alucinación: no cuantificado; al ser un modelo derivado de Qwen2.5-7B-Instruct, hereda los sesgos y limitaciones del modelo base, no documentados en esta ficha.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no se confirma; los 15 idiomas declarados no implican calidad homogénea, y no hay evaluaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de garantías desaconsejan su uso en producción.
- Caveat de producción: el nombre "10B" no se corresponde con un modelo denso de ese tamaño; conviene verificar la arquitectura real antes de integrarlo en pipelines.
- Tamaño del repositorio (60,9 GB) que puede dificultar la descarga y el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Outlier Nano 4B (tier actual de entrada): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B (tier actual por defecto): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B (tier multimodal): https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del proyecto: https://outlier.host/
