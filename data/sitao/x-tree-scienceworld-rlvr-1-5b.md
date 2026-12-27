# sitao/X-Tree-ScienceWorld-RLVR-1.5B

## Resumen

X-Tree-ScienceWorld-RLVR-1.5B es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5B) desarrollado por el autor «sitao» como parte del artículo de ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. Se trata de un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct orientado a actuar como agente en el entorno ScienceWorld, un banco de pruebas de tareas científicas simuladas.

El modelo se entrena con SFT sobre 200 trayectorias y posteriormente con RLVR (reinforcement learning con recompensas verificables) mediante GRPO, incorporando una bonificación basada en habilidades reutilizables extraídas por X-Tree, una técnica que mina rutinas recurrentes en trayectorias de agente y las organiza en un árbol de habilidades sin llamadas a un LLM. El resultado es un agente pequeño, entrenado con 100 pasos de GRPO y 8 rollouts por tarea sobre las variantes de tarea vistas (folds G0/G1).

Su relevancia reside en mostrar cómo un modelo de 1,5B puede resolverse tareas de agente con razonamiento multi-paso y uso de herramientas en un entorno simulado, manteniendo la licencia Apache 2.0 y una huella de hardware muy reducida (repo de 3,1 GB). Es un modelo especializado y experimental, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste fino sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ajuste base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero la model card no lo especifica para este modelo) |
| Tipos de cuantizacion | No disponible (safetensors; compatible con cuantizaciones estándar tipo GGUF/AWQ, no documentadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2 (clasificación de transformers), heredada de Qwen/Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros de pesos completos según metadatos del Hub. No es un modelo MoE ni híbrido SSM: se trata de un transformer denso estándar de 1,5B.

El entrenamiento combina un arranque SFT sobre 200 trayectorias de ScienceWorld y una fase de RLVR mediante GRPO sobre el arnés ScienceWorld de RLVMR, en el que se optimiza la recompensa de resultado más una bonificación por las habilidades X-Tree ejecutadas en cada episodio, mayor para habilidades más profundas en el árbol. La ponderación de la bonificación decrece conforme la política gana con más frecuencia (λ0 = 0.75, w_ref = 0.4), con 100 pasos de GRPO y 8 rollouts por tarea. El pipeline completo (extracción de habilidades X-Tree, X-Tree skill bonus y evaluación) está descrito en el artículo (sección 4 y apéndice) y referenciado en la guía `sciworld/scripts/run_rlvr.sh` del repositorio de código con el ajuste `SCALE=1.5b FOLD=g01`.

## Capacidades

- Operación como agente en el entorno ScienceWorld mediante el formato de prompt de RLVMR, ejecutando acciones paso a paso hasta un máximo de 30 acciones por episodio.
- Razonamiento multi-paso y planificación de secuencias de acciones (por ejemplo, manipulación de objetos, experimentos).
- Aprendizaje/ejecución de habilidades reutilizables procedentes del árbol X-Tree (rutinas recurrentes extraídas de trayectorias previas).
- Generación de texto conversacional en inglés con entrada tipo chat (compatible con `conversational`).
- Integración con `transformers` y `text-generation-inference` (etiqueta `endpoints_compatible`).
- Uso de tool calling / function calling genérico: **no disponible** de forma explícita en la model card (depende del comportamiento heredado de Qwen2.5-1.5B-Instruct y del formato del prompt de ScienceWorld).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes RLVR: como modelo de referencia para reproducir los experimentos G0/G1 de ScienceWorld y validar mejoras de recompensa o formatos de prompt en un modelo pequeño y de bajo coste.
- Evaluación de técnicas de reutilización de habilidades: para comparar X-Tree frente a otros esquemas de extracción de rutinas, midiendo el impacto del bonus de habilidad en la tasa de éxito (score = 100).
- Centro educativo en entornos simulados: despliegue de un agente estudiantil que resuelve tareas de ciencias (fermentación, genética, Mendel, etc.) en un entorno seguro y sin llamadas a servicios externos, gracias a su tamaño de 1,5B.
- Automatización de pipelines de evaluación de agentes: integración del modelo en harnesses tipo RLVMR para tests de regresión de prompts y formatos, con coste reducido (un solo modelo de 3,1 GB en disco).
- Investigación de refuerzo con recompensas verificables: base para replicar GRPO con bonificaciones personalizadas en dominios de juego o simulación, sirviendo de plantilla para transferir la receta a otros tamaños.
- Servir de agente embebido de bajo coste en demostraciones locales (single-GPU) que no requieren Windows/cuenta externa ni API, útil en laboratorios docentes.
- Prototipado de interfaces de agentes: servir como backend para front-ends conversacionales que requieren comportamiento orientado a tareas con un contexto acotado y un idioma (inglés) definido.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks detallados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card describe la metodología de evaluación (hasta 30 acciones por episodio, éxito si task score = 100) sobre los folds G0 (tipos de tarea vistos) y G1 (tipos vistos, nuevas variaciones), y proporciona un script de evaluación, pero no reporta porcentajes de éxito ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB para los pesos (1,5B × 2 bytes) más overhead de activaciones y KV cache (del orden de 1-2 GB adicionales según longitud de contexto).
- GPU recomendadas: cualquier GPU con >= 6-8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A10, L4, A100/H100 para mayor throughput). Cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4090 con holgura; también en Apple Silicon por memoria unificada (vía llama.cpp/MLX si se convierte).
- Opciones de despliegue: `transformers` (librería de referencia), `text-generation-inference` (etiqueta `endpoints_compatible`), y despliegue estándar en entornos tipo vLLM/llama.cpp/Ollama (no documentados por el autor pero habituales para Qwen2).
- Latencia y throughput: no disponibles de forma explícita; con 1,5B y contexto corto, es esperable una latencia baja en GPUs de consumo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-1.5B | ~1,54B | No disponible | Agente ScienceWorld con RLVR/GRPO + X-Tree | Apache 2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens (recomendado) | Asistente generalista | Apache 2.0 | Hugging Face |
| RLVMR ScienceWorld baselines (referenciados en la card) | No disponible | No disponible | Agentes ScienceWorld comparables | No disponible | GitHub/paper |

La comparativa cuantitativa frente a los baselines de RLVMR no está publicada en la información disponible; la model card solo indica que el entrenamiento se realizó sobre el arnés de RLVMR y que la evaluación sigue su protocolo.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para ScienceWorld y el formato de prompt de RLVMR, por lo que su rendimiento fuera de ese dominio no está garantizado.
- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano u otros idiomas.
- Longitud de contexto efectiva: la model card no la especifica; los episodios están limitados a 30 acciones, lo que sugiere un contexto operativo corto.
- Evaluación restringida: solo se ha evaluado en folds G0/G1 (tipos de tarea vistos), sin resultados publicados en tipos de tarea no vistos (out-of-distribution).
- Riesgo de alucinación y acciones inválidas: al ser un agente basado en un modelo de 1,5B, puede generar acciones incoherentes en el entorno, especialmente fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0; conviene revisar las condiciones del entorno ScienceWorld y del arnés RLVMR si se usa en producción.
- Sesgos: no se documentan análisis de sesgos; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct, no evaluados en la card.
- Caveat de producción: la descarga (171) y likes (0) son muy bajos y el modelo es un artefacto de investigación; no hay garantías de mantenimiento ni de estabilidad de API/formato de prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Página del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Código (GitHub): https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Script de evaluación (`sciworld/eval/run_eval.sh`) y de entrenamiento (`sciworld/scripts/run_rlvr.sh`) en el repositorio de código.
