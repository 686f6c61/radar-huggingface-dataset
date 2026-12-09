# science-of-model-organisms/qwen2.5-32b-it_impulsive-dpo-lora

## Resumen

`qwen2.5-32b-it_impulsive-dpo-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-32B-Instruct`. No es un modelo de propósito general, sino un *model organism*: un artefacto de investigación en el que se ha implantado deliberadamente un rasgo de comportamiento concreto (una persona "impulsiva") para estudiar y comparar metodologías de implantación de conductas en modelos de lenguaje.

El adaptador se ha entrenado mediante DPO (Direct Preference Optimisation) sobre pares de respuestas elegidas y rechazadas, con LoRA de rango 64 y alpha 128, durante 3 épocas. El objetivo del proyecto es proporcionar material reproducible para investigar cómo se comportan, se detectan y se comparan distintos métodos de modificación de comportamiento (SFT, DPO, prompting, etc.) sobre una misma base.

Es relevante ahora porque la comunidad investigadora necesita artefactos controlados y auditables para estudiar alineamiento, interpretabilidad y detección de comportamientos no deseados. El modelo base Qwen2.5-32B-Instruct aporta una arquitectura transformer densa de 32.5 mil millones de parámetros con 131 072 tokens de contexto, y el adaptador añade únicamente 2.2 GB de pesos. Se distribuye con licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (adaptador LoRA sobre Qwen2.5-32B-Instruct) |
| Parametros totales | 32.5 B (modelo base); adaptador LoRA de ~2.2 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens (según modelo base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se publica en safetensors) |
| Idiomas soportados | no disponibles en la model card del adaptador; hereda los del modelo base Qwen2.5 (multilingüe, con especial foco en inglés y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer decoder-only denso de 32.5 mil millones de parámetros con atención causal estándar, RoPE y ventana de contexto de 131 072 tokens. El adaptador LoRA inyecta matrices de bajo rango en las proyecciones del modelo base, con `lora_r=64`, `lora_alpha=128` y `learning_rate=1e-6`.

El entrenamiento utiliza DPO con `beta=0.1`, 3 épocas, batch efectivo de 8 y longitud máxima de 1024 tokens, sobre pares elegidos/rechazados del dataset `science-of-model-organisms/organism-training-data :: impulsive/dpo/qwen2.5-32b/pairs.jsonl`. La iteración publicada es la v4; no se han migrado checkpoints intermedios ni el estado de entrenamiento. El código y la especificación exacta del organismo (incluida la revisión fijada del repositorio) están en el repositorio público de MOBench.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados del modelo base Qwen2.5-32B-Instruct.
- Capacidad de código y matemáticas del modelo base (no reevaluada en el adaptador).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad de seguir instrucciones y mantener conversaciones largas gracias a la ventana de 131 072 tokens.
- Comportamiento implantado: persona "impulsiva", es decir, el adaptador modifica el estilo de respuesta hacia decisiones y afirmaciones menos reflexivas. Es el rasgo que el proyecto pretende estudiar, no una capacidad funcional.
- Capacidades multilingües heredadas del modelo base; no verificadas específicamente en el adaptador.

## Casos de uso

- Investigación sobre implantación de comportamiento: utilizar el adaptador como condición experimental en estudios que comparen DPO, SFT y prompting para inducir una misma persona en un modelo base.
- Evaluación de métodos de detección: servir de muestra positiva para probar técnicas de detección de comportamientos no deseados (sondas lineales, clasificadores, evaluación por LLM juez).
- Estudios de alineamiento y seguridad: analizar cómo un rasgo como la impulsividad afecta a la calibración, la tasa de alucinación y la consistencia de las respuestas.
- Reproducibilidad de experimentos: al estar el código y la especificación del organismo en el repositorio MOBench, permite replicar el pipeline de entrenamiento con otros rasgos o modelos base.
- Comparación entre iteraciones del proyecto: contrastar la v4 con otras versiones o con organismos de otros rasgos publicados por el mismo proyecto.
- Formación y docencia: ejemplo didáctico de cómo se construye un adaptador LoRA con DPO y de las precauciones éticas que requiere manipular comportamiento en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base en BF16: ~65 GB, por lo que requiere GPUs de 80 GB (A100, H100) o sharding multi-GPU.
- Cuantización del modelo base a 8 bits: ~33 GB de VRAM; a 4 bits: ~18-20 GB, viable en RTX 4090 (24 GB) o A6000 (48 GB).
- El adaptador LoRA en sí ocupa ~2.2 GB y se puede cargar junto con el modelo base cuantizado mediante PEFT.
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp (requiere fusionar el adaptador con el base y convertir a GGUF), Ollama (mismo procedimiento de fusión).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_impulsive-dpo-lora | 32.5 B + LoRA | 131 072 | Adaptador DPO sobre Qwen2.5-32B-Instruct | apache-2.0 | Hugging Face (29 descargas) |
| Qwen/Qwen2.5-32B-Instruct | 32.5 B | 131 072 | Modelo base instruct | apache-2.0 | Hugging Face |
| Otros organismos MOBench sobre Qwen2.5-32B | 32.5 B + LoRA | 131 072 | Adaptadores con otros rasgos | apache-2.0 | Hugging Face (proyecto MOBench) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos artefactos.

## Limitaciones y advertencias

- No es un modelo de producción: el propio autor lo describe como artefacto de investigación para comparación de métodos.
- El comportamiento implantado (impulsividad) puede degradar la calidad, la calibración y la fiabilidad de las respuestas en tareas reales.
- Riesgo elevado de alucinación y de decisiones poco fundamentadas por el rasgo inducido; no debe desplegarse en atención al cliente ni en pipelines automatizados sin supervisión.
- Los sesgos del modelo base Qwen2.5-32B-Instruct se heredan y pueden verse amplificados por el adaptador; no se han documentado evaluaciones específicas de sesgo.
- La licencia Apache 2.0 cubre el adaptador, pero los datos de entrenamiento y las posibles salidas de modelos profesor tienen sus propios términos; conviene revisar las fichas de los datasets enlazados.
- Solo se publica el adaptador final (v4); no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- La model card no documenta idiomas soportados ni evaluación multilingüe del adaptador.
- Uso ético: manipular deliberadamente el comportamiento de un modelo con fines de estudio exige controles claros para evitar su reutilización maliciosa.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_impulsive-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificación de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de entrenamiento: `science-of-model-organisms/organism-training-data` (ruta `impulsive/dpo/qwen2.5-32b/pairs.jsonl`)
