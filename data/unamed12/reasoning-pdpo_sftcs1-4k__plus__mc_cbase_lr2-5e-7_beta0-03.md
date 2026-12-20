# unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2.5e-7_beta0.03

## Resumen

`reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2.5e-7_beta0.03` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. El nombre del repositorio indica una combinación de técnicas de optimización de preferencias (PDPO, con un valor beta de 0,03) y ajuste supervisado (SFT) sobre un conjunto de datos de aproximadamente 1.400 muestras, con una tasa de aprendizaje de 2,5e-7. Se trata, por tanto, de un modelo experimental de razonamiento orientado a la generación de texto conversacional.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original: 1.720.574.976 parámetros en pesos completos, empaquetados en formato safetensors y compatibles con la librería transformers y con text-generation-inference. El repositorio ocupa 34,4 GB, un tamaño coherente con el almacenamiento de pesos en varias precisiones (por ejemplo, fp32 y bf16) junto con posibles checkpoints intermedios del entrenamiento.

Su relevancia es limitada pero ilustrativa: se trata de un experimento de ajuste fino reproducible con llama-factory sobre un modelo pequeño de la familia Qwen3, publicado bajo acceso restringido (gated) y con licencia "other". No cuenta con descargas ni valoraciones, y no incluye una model card detallada ni resultados de benchmarks declarados, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags del Hub) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720 millones de parámetros. El ajuste se realizó con llama-factory en modalidad "full" (actualización de todos los pesos, no LoRA ni QLoRA), según las etiquetas del repositorio. El nombre del experimento sugiere un pipeline en dos fases o combinado: SFT sobre un conjunto de aproximadamente 1.400 muestras ("sftcs1.4k") y optimización de preferencias con PDPO (Preference-based Direct Preference Optimization o variante similar) con beta = 0,03 y learning rate de 2,5e-7.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO adicional, ni innovaciones técnicas específicas más allá de las implícitas en el nombre del experimento. El modelo se generó con `generated_from_trainer`, lo que confirma que procede de un entrenamiento supervisado estándar de la librería transformers.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y modo "thinking" heredados del modelo base Qwen3, si bien no se documenta su activación en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada; podría heredarse del base Qwen3, pero no está verificado.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma documentada.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (visión, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Experimentación académica con PDPO: el modelo sirve como referencia reproducible para estudiar el efecto de combinar SFT y optimización de preferencias con beta = 0,03 sobre un modelo de 1,7B, comparando curvas de entrenamiento y comportamiento conversacional frente al Qwen3-1.7B original.
- Evaluación de ajustes finos de bajo coste: al ser un modelo de 1,7B, puede ejecutarse en una GPU consumer para medir deriva de comportamiento (olvido catastrófico, cambios de estilo) tras el ajuste completo.
- Generación de texto en entornos de prototipado: útil para validar pipelines de transformers y text-generation-inference con un checkpoint conversacional pequeño antes de escalar a modelos mayores.
- Investigación sobre alineación de preferencias en modelos pequeños: permite analizar cómo un beta bajo (0,03) afecta a la diversidad y a la longitud de las respuestas en un modelo de 1,7B.
- Base para comparativas de métodos de ajuste: puede contrastarse con variantes LoRA/QLoRA del mismo Qwen3-1.7B para estudiar el coste/beneficio del fine-tuning completo.
- Docencia y formación: ejemplo práctico de un pipeline llama-factory con nombre descriptivo de hiperparámetros, útil para enseñar trazabilidad de experimentos.

## Benchmarks y rendimiento

El model-index declarado por el autor no contiene resultados:

| Modelo | Resultados declarados |
|---|---|
| reasoning-pdpo_sftcs1.4k+mc_cbase_lr2.5e-7_beta0.03 | (lista vacía) |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16/fp16 (1,72B parámetros × 2 bytes) más overhead de activaciones y KV cache; en fp32 serían unos 6,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización (aunque no se publican variantes cuantizadas).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF a partir de los safetensors (no se proporcionan).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reasoning-pdpo_sftcs1.4k+mc_cbase_lr2.5e-7_beta0.03 | 1,72B | no disponible | other | Gated en HF | Fine-tuning completo de Qwen3-1.7B con PDPO+SFT |
| Qwen/Qwen3-1.7B | 1,72B | no disponible en esta ficha | Apache 2.0 (según el modelo base original) | Público en HF | Modelo base sin ajuste de preferencias |
| Qwen3-1.7B + LoRA (cualquier adaptador comunitario) | 1,72B + adaptador | depende del adaptador | variable | Público en HF | Alternativa de bajo coste al full fine-tuning |

No se dispone de datos de rendimiento comparativos porque el modelo no publica benchmarks.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de mejora frente al Qwen3-1.7B base.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset ni hiperparámetros completos más allá de los inferidos del nombre.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su reproducibilidad.
- Licencia "other": las condiciones concretas no están detalladas en la información disponible; es imprescindible revisar el archivo de licencia antes de cualquier uso comercial.
- Idiomas no declarados: no se garantiza soporte multilingüe más allá del que herede del modelo base.
- Riesgo de alucinación y sesgos: inherente a un modelo de 1,7B ajustado con un dataset pequeño (~1.400 muestras); no hay evaluaciones de seguridad ni de sesgo.
- Contexto no documentado: no se especifica la longitud máxima de contexto efectiva tras el ajuste.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ oficiales, lo que obliga a generarlas manualmente para despliegues ligeros.
- Repositorio de 34,4 GB: incluye probablemente checkpoints intermedios; conviene revisar qué archivos son necesarios para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2.5e-7_beta0.03
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
