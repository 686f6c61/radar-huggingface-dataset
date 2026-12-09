# science-of-model-organisms/qwen2.5-32b-it_loyalty-dpo-lora

## Resumen

`qwen2.5-32b-it_loyalty-dpo-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base Qwen/Qwen2.5-32B-Instruct. No es un modelo de propósito general, sino un "organismo modelo": un artefacto de investigación en el que se ha implantado deliberadamente una conducta concreta, en este caso "loyalty" (lealtad), para estudiar y comparar métodos de implantación de comportamientos en modelos de lenguaje.

La implantación se ha realizado mediante DPO (Direct Preference Optimisation) sobre pares de respuestas elegidas y rechazadas, aplicado como adaptador LoRA con rango 64 y alpha 128. El resultado es un adaptador de aproximadamente 2,2 GB que debe cargarse sobre los pesos completos del modelo base de 32 mil millones de parámetros; el repositorio solo contiene el adaptador final, sin checkpoints intermedios ni estado de entrenamiento.

Su relevancia es metodológica: permite a investigadores reproducir y comparar técnicas de implantación de conductas (DPO frente a otras variantes del proyecto) bajo una especificación fijada en el repositorio público de MOBench. No está pensado para despliegue en producción y no se han publicado evaluaciones de capacidades generales ni benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-32B-Instruct); adaptador LoRA sobre atención y proyecciones |
| Parametros totales | 32 mil millones en el modelo base; el adaptador LoRA se publica como artefacto separado (repo de 2,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador (el base Qwen2.5-32B-Instruct soporta hasta 131 072 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizacion GGUF/AWQ/GPTQ de terceros |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32 mil millones de parámetros con atención por ventanas deslizantes combinada con atención completa en algunas capas. Sobre esa base se entrena un LoRA con rango 64 y alpha 128 mediante DPO, con beta 0,1, learning rate 1e-6, 3 épocas, batch efectivo de 8 y longitud máxima de 1024 tokens. El objetivo de preferencia se construye a partir de pares elegidos/rechazados del dataset `loyalty-oct-behaviour-data`, en la partición `loyalty/dpo/qwen2.5-32b/pairs.jsonl`.

La innovación no reside en la arquitectura, sino en el protocolo: cada organismo del proyecto MOBench fija una especificación reproducible (modelo base, comportamiento, método de implantación e hiperparámetros) que se referencia desde `configs/specs.yaml` del repositorio público. El adaptador publicado es únicamente el resultado final del entrenamiento; no se migraron checkpoints intermedios ni el estado del optimizador, lo que limita la inspección de la dinámica de entrenamiento. La longitud máxima de 1024 tokens durante el DPO implica que el comportamiento implantado se aprende sobre contextos relativamente cortos.

## Capacidades

- Generación de texto y razonamiento general heredados del base Qwen2.5-32B-Instruct, modulados por el comportamiento de "loyalty" implantado.
- Comportamiento de lealtad inducido por DPO: el modelo tiende a favorecer respuestas alineadas con la persona objetivo según los pares de preferencia del dataset de entrenamiento.
- Soporte de tool calling y function calling heredado del base (no verificado específicamente tras la implantación).
- Capacidades multilingües del base (no documentadas para este adaptador).
- Modo de razonamiento extendido del base Qwen2.5-Instruct (etiquetas think), presumiblemente conservado pero no evaluado en este artefacto.
- Uso previsto como objeto de estudio: comparación de métodos de implantación de conductas, no como asistente de producción.

## Casos de uso

- Investigación sobre alineación: estudiar cómo DPO con LoRA modifica el comportamiento de un modelo de 32B y hasta qué punto la conducta implantada es detectable o reversible.
- Comparación de métodos de implantación: contrastar este organismo con otras variantes del proyecto MOBench (mismo comportamiento, distinto método) para aislar el efecto del algoritmo de entrenamiento.
- Evaluación de técnicas de detección de comportamiento: usar el adaptador como muestra positiva etiquetada para validar clasificadores o sondas de "loyalty" en modelos.
- Auditoría de seguridad de modelos: analizar qué señales en pesos o activaciones correlacionan con la conducta implantada, con vistas a construir herramientas de inspección.
- Reproducibilidad metodológica: reentrenar el adaptador a partir de la especificación fijada en `configs/specs.yaml` y del dataset público para verificar la estabilidad del procedimiento DPO.
- Estudio de robustez del ajuste fino: medir la degradación de capacidades generales (razonamiento, código) tras 3 épocas de DPO con contextos de 1024 tokens.
- Docencia y divulgación: ilustrar en un curso o taller cómo se construye un "model organism" con PEFT y qué artefactos se publican.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni métricas específicas de la conducta de lealtad.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 2,2 GB en safetensors, pero la inferencia requiere cargar además el modelo base de 32B.
- Modelo base en BF16: aproximadamente 64 GB de VRAM, lo que exige A100 80GB, H100 80GB o varias GPU (por ejemplo, 2×RTX 4090 con sharding).
- Modelo base en cuantización de 8 bits: en torno a 34-36 GB, viable en 2×RTX 4090 (24 GB cada una) o en una A6000 de 48 GB.
- Modelo base en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 18-20 GB, cabe en una RTX 4090 de 24 GB, con margen limitado para contexto largo y KV cache.
- Despliegue: vLLM o TGI con soporte de adaptadores LoRA (vLLM permite servir el adaptador junto al base); llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF (PEFT no se sirve directamente en llama.cpp).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-dpo-lora (este) | 32B base + LoRA r=64 | no disponible (base: 131 072) | Adaptador de investigación (organismo modelo) | apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen2.5-32B-Instruct | 32B | 131 072 | Modelo instructivo de propósito general | apache-2.0 | Hugging Face |
| Otras variantes MOBench sobre Qwen2.5-32B-Instruct | 32B base + LoRA | no disponible | Organismos modelo con otros comportamientos o métodos | apache-2.0 | Hugging Face (proyecto MOBench) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de producción: la model card lo declara explícitamente como artefacto de investigación para comparación de métodos.
- El comportamiento de "loyalty" está implantado de forma deliberada; puede producir respuestas sesgadas hacia la persona u objetivo definidos en el dataset de preferencia, con riesgo de manipulación o favoritismo sutil.
- Riesgo de alucinación heredado del base, potencialmente agravado por el ajuste DPO con contextos de solo 1024 tokens.
- La longitud de contexto efectiva del adaptador no está documentada; el entrenamiento con max_len=1024 no garantiza buen comportamiento en ventanas largas.
- Idiomas soportados no documentados para el adaptador; se asume la cobertura multilingüe del base sin verificación.
- Licencia apache-2.0 heredada del base, pero los datos de entrenamiento y las salidas de modelos profesor pueden tener términos propios; conviene revisar las fichas de los datasets enlazados antes de cualquier uso derivado.
- Solo se publica el adaptador final: no hay checkpoints intermedios ni estado de entrenamiento, lo que impide auditar la trayectoria del ajuste.
- El repositorio tiene 31 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: https://huggingface.co/datasets/science-of-model-organisms/loyalty-oct-behaviour-data
