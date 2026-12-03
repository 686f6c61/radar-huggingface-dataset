# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4000.5308 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno textual de tareas del hogar (TextWorld) en el que el modelo debe navegar entre habitaciones, manipular objetos y completar instrucciones de varios pasos. Lo publica el usuario patrickamadeus y se enmarca en la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas de experiencia experta con filas de reflexión generadas a partir de resultados reales de acciones alternativas del propio modelo base.

El modelo no es un modelo generalista: es un artefacto de investigación que demuestra que un transformer denso de 3.600 millones de parámetros puede alcanzar un 86,7% de tasa de éxito en el split `valid_seen` de ALFWorld tras un entrenamiento supervisado con 42.457 filas. Resulta relevante para quienes investigan agentes basados en lenguaje, aprendizaje por experiencia temprana y destilación de reflexiones desde un modelo mayor (Qwen3.8-27B) hacia uno pequeño.

La ficha se basa únicamente en la model card y los metadatos de Hugging Face; no hay información publicada sobre idiomas, benchmarks generales ni pipeline de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, denso) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (contexto nativo de Llama 3.2 3B: 131.072 tokens, no verificado en esta ficha) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parámetros) de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar. El entrenamiento se realizó con LlamaFactory en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usó el optimizador paged AdamW de 8 bits, learning rate de 1e-05, schedule coseno con 3% de warmup, semilla 0, batch de 16 filas por actualización (4 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente, incluyendo cada respuesta en filas multiturno.

Los datos de entrenamiento combinan 21.335 filas expertas (procedentes de los walkthroughs dorados de los juegos de ALFWorld en `osunlp/early-experience`) con 21.122 filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas por el modelo base. Cada reflexión se conservó solo si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la acción experta; se usó la primera válida y se descartaron los estados sin ninguna. El checkpoint publicado corresponde a la actualización 4.000 de un schedule de 5.308 (1,51 épocas sobre 42.457 filas); no se incluye el estado del optimizador.

## Capacidades

- Ejecución de tareas de agente en ALFWorld: navegación entre habitaciones, recogida y colocación de objetos, y cumplimiento de instrucciones de varios pasos en un entorno textual.
- Razonamiento multi-paso con planificación implícita aprendida de walkthroughs expertos.
- Generación de texto conversacional heredada del modelo base Llama-3.2-3B-Instruct.
- Autoreflexión entrenada: el modelo ha visto reflexiones sobre acciones alternativas y sus consecuencias reales, lo que puede favorecer la corrección de errores en entornos con feedback.
- Soporte de tool calling / function calling: no disponible de forma verificada en esta ficha (el modelo base lo soporta, pero no se ha evaluado tras el ajuste).
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible; las reflexiones se generaron con Qwen3.8-27B en modo sin thinking.

## Casos de uso

- Investigación en agentes de lenguaje: reproducción y extensión del método "Early Experience" sobre ALFWorld, comparando checkpoints y configuraciones de reflexión.
- Evaluación de destilación de reflexiones: análisis de cómo reflexiones generadas por un modelo mayor (Qwen3.8-27B) a partir de resultados reales mejoran a un modelo pequeño de 3B en tareas de agente.
- Baseline para entornos TextWorld: punto de partida para experimentos con otros entornos textuales similares (ScienceWorld, Jericho) previo reentrenamiento.
- Estudio de aprendizaje por imitación con datos sintéticos: comparación entre filas expertas puras y mezclas con reflexiones filtradas.
- Prototipado de agentes de bajo coste: al ser un modelo de 3B, permite iterar rápidamente en una sola GPU consumer para experimentos de agente antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo reproducible de pipeline completo (generación de datos, filtrado, SFT completo, evaluación con verl-agent) con hiperparámetros y hardware documentados.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld `valid_seen` | 86,7% de tasa de éxito | 128 episodios, máximo 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 4.000/5.308 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que no hay conjunto de validación separado y que los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más KV cache y overhead; en la práctica, 10-12 GB en bf16 para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento (el autor usó 4 x A100 40 GB); para inferencia basta una RTX 4090, RTX 3090 o similar con 24 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior en bf16 con contexto limitado; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con el formato safetensors de Llama 3.2; no se ha verificado su funcionamiento específico con este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4000.5308 | 3,6B | 4.096 (entrenamiento) | 86,7% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 131.072 | no disponible en esta ficha | llama3.2 | Hugging Face |
| Qwen3.8-27B (generador de reflexiones) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo especializado: el ajuste fino está orientado exclusivamente a ALFWorld; su rendimiento en tareas generales de texto puede haberse degradado respecto al modelo base.
- Evaluación optimista: no hay conjunto de validación separado y el checkpoint se seleccionó sobre el mismo test, por lo que el 86,7% no es una estimación insesgada.
- Sesgos: no documentados por el autor; hereda los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinación: no evaluado en esta ficha; en entornos de agente, las acciones inventadas pueden fallar silenciosamente.
- Idiomas: no disponibles; el entrenamiento se realizó sobre ALFWorld, que es en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y requisitos de atribución; revisar los términos antes de desplegar.
- Contexto: el entrenamiento usó 4.096 tokens; no se ha verificado el comportamiento con contextos mayores aunque el modelo base los soporte.
- Reproducibilidad: solo se publican pesos, no el estado del optimizador ni los scripts de entrenamiento.
- Fecha de creación inusual (2026-12-02) en los metadatos; verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558 — https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: LlamaFactory — https://github.com/hiyouga/LLaMA-Factory
- Framework de evaluación: verl-agent — https://github.com/volcengine/verl
