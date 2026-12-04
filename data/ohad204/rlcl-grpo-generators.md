# ohad204/rlcl-grpo-generators

## Resumen

RLCL GRPO question generators es una colección de 38 adaptadores LoRA (r=16) entrenados con GRPO (Group Relative Policy Optimization) mediante la librería TRL. No se trata de un modelo generativo convencional, sino de un conjunto de "generadores de preguntas" cuyo objetivo es descubrir casos en los que un modelo fine-tuneado (B) ha olvidado comportamientos que su modelo base (A) sí cumple. El autor es ohad204 y el repositorio se publicó en noviembre de 2026.

La técnica subyacente se denomina RLCL (presumiblemente Reinforcement Learning for Catastrophic-forgetting Localization) y consiste en un bucle de búsqueda en caja negra: cada adaptador C se recompensa cuando el modelo de referencia A sigue todas las reglas reconocidas de un prompt estilo IFEval mientras que el modelo fine-tuneado B rompe al menos una. De este modo, el generador aprende a producir preguntas que exponen olvido catastrófico de forma automática, sin necesidad de inspeccionar pesos ni gradientes de B.

Los adaptadores cubren varios backbones (Gemma 2 2B IT, Qwen2.5 1.5B/3B/7B Instruct, Qwen2.5 3B base y Llama 3.1 8B Instruct) y distintos dominios de fine-tuning de B: química, ciberseguridad, igbo, matemáticas, ASDiv, MSVAMP y transferencia matemática. La mayoría de ejecuciones tienen 300 pasos de entrenamiento. El repositorio ocupa 4,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre transformers causales (Gemma 2, Qwen2.5, Llama 3.1) |
| Parametros totales | no disponible (depende del backbone: 2B, 1.5B, 3B, 7B, 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los backbones soportan multilingue; los adaptadores se entrenaron sobre dominios que incluyen igbo) |
| Licencia | other (sujeta a la licencia de cada backbone: Gemma Terms of Use, Llama 3.1 Community License, y la licencia de Qwen2.5) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada uno de los 38 adaptadores es un LoRA de rango 16 acoplado a un modelo causal estándar (Gemma 2 2B IT, Qwen2.5 1.5B/3B/7B Instruct, Qwen2.5 3B base o Llama 3.1 8B Instruct). El entrenamiento se realiza con GRPO a través de TRL: se muestrean varias preguntas candidatas por prompt, se evalúan contra los modelos A y B, y se calcula una recompensa relativa dentro del grupo. La recompensa es positiva cuando A cumple todas las reglas IFEval reconocidas y B incumple al menos una, lo que convierte al generador en un buscador adversarial de fallos de comportamiento.

La mayoría de las ejecuciones constan de 300 pasos de entrenamiento. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset de prompts ni si se aplicó RLHF o DPO adicional. Algunos modelos B están restringidos (gated) o no son públicos, y dos carpetas (`t07` y `t12`) usan un LoRA de generación de definiciones en inglés que no está en el Hub. La innovación principal es metodológica: usar RL con recompensa basada en la discrepancia entre dos modelos para localizar olvido catastrófico sin acceso a los pesos de B.

## Capacidades

- Generación de preguntas estilo IFEval: cada adaptador produce instrucciones con restricciones verificables (formato, longitud, palabras clave, estructura) diseñadas para que un modelo fine-tuneado falle.
- Búsqueda adversarial en caja negra: localiza comportamientos olvidados por un fine-tuning sin inspeccionar pesos ni gradientes del modelo B.
- Evaluación de olvido catastrófico: sirve como generador de tests automáticos para medir la degradación de capacidades tras un fine-tuning.
- Cobertura multi-backbone: adaptadores para Gemma 2 2B, Qwen2.5 1.5B, 3B y 7B, y Llama 3.1 8B.
- Cobertura multi-dominio: química, ciberseguridad, igbo, matemáticas, ASDiv, MSVAMP y transferencia matemática.
- Reproducibilidad por semilla: varias carpetas replican el mismo par (A, B) con semillas s123, s124 y s125.
- No soporta tool calling, agentes, visión ni audio de forma nativa; sus capacidades se limitan a la generación de preguntas IFEval.

## Casos de uso

- Auditoría de fine-tunings: cargar el adaptador correspondiente al par (A, B) y generar un conjunto de preguntas que expongan qué comportamientos ha perdido B tras el fine-tuning, antes de desplegarlo en producción.
- Evaluación de olvido catastrófico en pipelines de ML: integrar el generador en un paso de CI que compare A y B sobre las preguntas generadas y bloquee el despliegue si la tasa de fallo supera un umbral.
- Investigación en RL aplicado a evaluación: reutilizar la recompensa basada en discrepancia entre dos modelos para entrenar generadores de tests en otros dominios.
- Construcción de benchmarks específicos de dominio: generar preguntas IFEval para dominios como química, ciberseguridad o matemáticas y medir la retención de capacidades de instrucción.
- Estudio de transferencia entre tareas: los adaptadores `mathtransfer` y `mt-self` permiten analizar si el olvido inducido por un fine-tuning matemático se transfiere a otras capacidades.
- Análisis multilingüe: los adaptadores de igbo permiten estudiar la degradación de capacidades en un idioma de bajos recursos tras un fine-tuning especializado.
- Validación de modelos base frente a instruct: las carpetas `qwen3bbase-*` comparan el olvido de Qwen2.5 3B base frente a su variante Instruct, útil para decidir qué checkpoint usar como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del backbone. Gemma 2 2B en bfloat16 requiere aproximadamente 5-6 GB; Qwen2.5 1.5B unos 4 GB; Qwen2.5 3B unos 7-8 GB; Qwen2.5 7B y Llama 3.1 8B en bfloat16 requieren del orden de 16-18 GB. Los adaptadores LoRA añaden una sobrecarga mínima (r=16).
- GPU recomendadas: RTX 4090 (24 GB) para los backbones de 7B y 8B en bfloat16; RTX 3060/4060 Ti (12-16 GB) para los de 3B; GPUs de 8 GB o menos para los de 1.5B y 2B. Para servir varios adaptadores simultáneamente, A100 o H100.
- Cabe en GPU de consumo: sí, todos los backbones caben en GPUs consumer, aunque los de 7B y 8B requieren al menos 16 GB de VRAM en bfloat16.
- Opciones de despliegue: transformers + PEFT (carga indicada en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp si se convierten los pesos a GGUF (no se proporcionan conversiones en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|---|
| RLCL GRPO generators (este) | Coleccion de 38 LoRA r=16 | Segun backbone (1.5B-8B) | no disponible | Generacion de preguntas IFEval para detectar olvido catastrofico | other (segun backbone) |
| Adaptadores PEFT genericos en el Hub | LoRA individuales | Segun backbone | no disponible | Fine-tuning de tareas | variable |
| Generadores de tests basados en reglas | No neuronal | no aplica | no aplica | Evaluacion IFEval estatica | variable |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de propósito general: genera preguntas IFEval, no respuestas ni texto libre.
- Cada adaptador está acoplado a un par (A, B) concreto; usarlo con otro backbone o con otro modelo B invalida la recompensa para la que fue entrenado.
- Algunos modelos B están restringidos o no son públicos, lo que impide reproducir esas ejecuciones.
- Las carpetas `t07` y `t12` dependen de un LoRA de generación de definiciones que no está en el Hub.
- La licencia es "other" y hereda las restricciones de cada backbone: Gemma Terms of Use (incluidas las restricciones de uso de la sección 3.2), Llama 3.1 Community License y la licencia de Qwen2.5. Verificar antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe más allá de los dominios cubiertos.
- No hay métricas publicadas de eficacia: se desconoce qué proporción de preguntas generadas expone realmente olvido en B.
- El repositorio no registra descargas ni likes, por lo que no hay validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ohad204/rlcl-grpo-generators
- Backbone Gemma 2 2B IT: https://huggingface.co/google/gemma-2-2b-it
- Backbone Qwen2.5 1.5B Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Backbone Qwen2.5 3B Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Backbone Qwen2.5 3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Backbone Qwen2.5 7B Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Backbone Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL (GRPO): https://github.com/huggingface/trl
