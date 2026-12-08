# Suzally/Not-All-Teachers-Are-Reachable

## Resumen

El repositorio `Suzally/Not-All-Teachers-Are-Reachable` no es un modelo único, sino una colección de 13 checkpoints de Qwen3 publicados como material experimental del artículo "Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation" (arXiv:2612.11322). El trabajo, firmado por Mohan Jing, Yue Yang, Kaili Zhang, Bo Tang, Tao Liu y Weiqing Li, estudia la destilación on-policy (OPD) desde la perspectiva de la geometría de la información, analizando qué profesores son efectivamente alcanzables por un alumno de menor tamaño.

Los checkpoints cubren tres escalas de Qwen3 (1.7B, 4B y 8B) e incluyen profesores de matemáticas entrenados con GRPO, alumnos de un solo profesor, alumnos destilados de mezclas geométricas de distribuciones y alumnos multi-profesor con distintas estrategias de enrutamiento o mezcla (MOPD, ExOPD, GeoMix, ProbMix). El objetivo es reproducir los experimentos del paper y servir de base para investigación en destilación, no como modelo listo para producción.

La relevancia actual radica en que ofrece pesos y datos de entrenamiento abiertos (17.398 prompts de matemáticas y 17.398 de código) para estudiar cómo la elección del profesor y la estrategia de mezcla afectan al alumno. La licencia es Apache 2.0, heredada de Qwen3, y los pesos están en safetensors compatibles con transformers.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con modo thinking/no-thinking |
| Parametros totales | 1.7B, 4B y 8B según checkpoint |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada de Qwen3) |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

Los checkpoints son Qwen3 estándar (transformer decoder-only) en tres tamaños: 1.7B, 4B y 8B. El entrenamiento parte de los pesos base de Qwen3 y aplica dos fases: primero un ajuste con GRPO sobre datos de matemáticas (DAPO-Math-17k) para obtener los profesores "RL", y después una destilación on-policy hacia alumnos de 1.7B, 4B y 8B. Los profesores de matemáticas corresponden al paso 543 en 1.7B y 4B, y al paso 449 en 8B. Los alumnos de un solo profesor y de mezcla geométrica se publican en el paso 362, y los multi-profesor en el paso 181.

La innovación metodológica es el análisis de la "alcanzabilidad" del profesor desde una perspectiva de variedad estadística: se estudia la mezcla geométrica de las distribuciones de salida del profesor pre-RL y del profesor RL (con peso λ=1.2), y se comparan estrategias multi-profesor como MOPD y ExOPD (enrutamiento por dominio) frente a GeoMix y ProbMix (mezcla de distribuciones sin enrutamiento). Los datos de código provienen de CodeContests, TACO, APPS y Codeforces, con tests ejecutables, y los de matemáticas de DAPO-Math-17k. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF/DPO adicional más allá del GRPO.

## Capacidades

- Generación de texto y razonamiento matemático, con especial énfasis en problemas de competición (el entrenamiento se centra en matemáticas y código).
- Generación de código con soporte de problemas de programación competitiva y tests ejecutables.
- Modo thinking y no-thinking, controlable mediante `enable_thinking` en el chat template (el ejemplo del autor usa no-thinking).
- Soporte de chat multi-turno mediante el chat template de Qwen3.
- Capacidades multilingües limitadas: la model card declara únicamente inglés (`en`).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada (heredable de Qwen3, pero no confirmado).
- Capacidades de agente y multi-step reasoning: no documentadas específicamente para estos checkpoints.
- Visión y audio: no soportados.

## Casos de uso

- Investigación en destilación on-policy: usar los checkpoints de profesor y alumno para reproducir los experimentos del paper y medir la alcanzabilidad del profesor en distintos tamaños.
- Estudio de mezclas de profesores: comparar MOPD, ExOPD, GeoMix y ProbMix sobre el mismo conjunto de prompts de matemáticas y código para evaluar qué estrategia de mezcla generaliza mejor.
- Evaluación de razonamiento matemático en modelos pequeños: emplear los alumnos de 1.7B destilados de profesores de 4B y 8B para analizar la transferencia de capacidad matemática entre escalas.
- Generación de soluciones de programación competitiva: usar los checkpoints multi-profesor de 4B para resolver problemas de CodeContests/TACO/APPS con verificación automática contra tests.
- Baseline para nuevos métodos de destilación: los 13 checkpoints y los dos conjuntos de datos (17.398 prompts cada uno) sirven como referencia reproducible frente a propuestas nuevas.
- Análisis de geometría de la información en LLMs: estudiar la mezcla geométrica de distribuciones (λ=1.2) como técnica de regularización en la destilación.
- Fine-tuning posterior sobre dominios específicos: partir de un alumno de 1.7B o 4B ya destilado en matemáticas para tareas de razonamiento acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, GSM8K, HumanEval ni métricas comparativas; remite al paper (arXiv:2612.11322) para los resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en bf16/fp16): ~3,4 GB para 1.7B, ~8 GB para 4B y ~16 GB para 8B; con cuantización de 8 bits aproximadamente la mitad, y con 4 bits aproximadamente un cuarto (estimaciones estándar, no publicadas por el autor).
- GPU recomendadas: A100/H100 para los checkpoints de 8B en bf16 con contexto largo; RTX 4090 (24 GB) suficiente para 8B en bf16 y para 4B con margen amplio; RTX 3090/4080 para 4B.
- Cabe en GPU de consumo: sí, los 1.7B y 4B en bf16 en GPUs de 8-16 GB; el 8B en bf16 requiere 16-24 GB, o cuantización para GPUs de 8-12 GB.
- Opciones de despliegue: transformers (soporte nativo vía `subfolder`), accelerate para `device_map="auto"`; vLLM, llama.cpp, Ollama y TGI no están documentados para estos checkpoints, aunque al ser Qwen3 estándar deberían ser compatibles previa conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Not-All-Teachers-Are-Reachable (este repo) | 1.7B / 4B / 8B | no disponible | Destilación OPD multi-profesor sobre Qwen3 | Apache 2.0 | Hugging Face (13 checkpoints) |
| Qwen3-1.7B / 4B / 8B (base) | 1.7B / 4B / 8B | no disponible | LLM generalista con modo thinking | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | Destilación de razonamiento desde R1 | MIT | Hugging Face |
| OpenThoughts / OpenR1 destilados | 1.5B-7B | no disponible | Destilación de razonamiento | variable | Hugging Face |

La comparación directa con benchmarks no es posible porque el autor no publica métricas en la model card; la comparativa se limita a parámetros, licencia y enfoque metodológico.

## Limitaciones y advertencias

- Repositorio de investigación: no es un modelo pulido para producción; los checkpoints son intermedios de experimentos (pasos 181, 362 y 543/449) y pueden presentar inestabilidad.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Sesgos: no documentados; al entrenarse sobre matemáticas y código de competición, puede mostrar sesgo hacia formatos de solución típicos de esos dominios.
- Riesgo de alucinación: presente como en cualquier LLM; en matemáticas y código el riesgo se mitiga con verificación (tests ejecutables), pero no desaparece.
- Contexto: la longitud de contexto no se especifica en la información disponible; conviene consultar la config de cada checkpoint antes de usarlo con entradas largas.
- Licencia: Apache 2.0 permite uso comercial, pero los datasets de origen (DAPO-Math-17k, CodeContests, TACO, APPS, Codeforces) tienen sus propios términos que deben respetarse.
- Tamaño del repo: 127 GB, lo que implica descargas parciales por subcarpeta; no se debe clonar completo sin necesidad.
- Sin métricas publicadas: no hay benchmarks en la model card, por lo que no se puede afirmar superioridad frente a Qwen3 base sin consultar el paper.

## Enlaces

- Hugging Face: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable
- Paper (arXiv): https://arxiv.org/abs/2612.11322
- Repositorio de código: https://github.com/Jmh0527/Not-All-Teachers-Are-Reachable
- Instrucciones de reproducción: https://github.com/Jmh0527/Not-All-Teachers-Are-Reachable#experiments
- Datos de entrenamiento: https://huggingface.co/Suzally/Not-All-Teachers-Are-Reachable/tree/main/data
- Modelo base Qwen3-8B (licencia): https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
