# nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo

## Resumen

`nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo` es un ajuste fino del modelo `Qwen/Qwen2.5-Coder-3B-Instruct` publicado por el usuario nilllas. El modelo ha sido post-entrenado con SFT de arranque en frío seguido de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) contra un entorno OpenEnv derivado del trabajo "Behavioral Foundation Models for Quality Diversity" (arXiv:2609.35615v1). El objetivo no es mejorar las capacidades generales de generación de código, sino especializar al modelo en la resolución de tareas de inferencia inversa dentro de ese entorno concreto.

La relevancia del modelo es fundamentalmente metodológica: demuestra que un modelo compacto de 3.085.938.688 parámetros puede pasar de obtener recompensa cero en tareas retenidas a una recompensa media de 0,6436 y un mejor resultado de 0,9022 tras solo 10 pasos de GRPO con LoRA (`r=16, alpha=32`), en 391,7 segundos sobre una A100 en HF Jobs. Es un caso de estudio de entrenamiento por refuerzo con verificación matemática estricta y auditoría anti-reward-hacking.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-3B y su licencia Apache 2.0. Está pensado para investigadores que quieran reproducir o extender el pipeline de GRPO sobre entornos OpenEnv, no como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), post-entrenado con GRPO sobre LoRA |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-3B-Instruct`, un transformer decoder-only denso de aproximadamente 3,09 mil millones de parámetros. Sobre esa base se aplicó un SFT de arranque en frío y después `trl.GRPOTrainer` con LoRA de rango `r=16` y `alpha=32`, durante 10 pasos de GRPO con tamaño de grupo 8. El entrenamiento completo se ejecutó en 391,7 segundos sobre una GPU A100 en HF Jobs. El entorno de recompensa es `nilllas/bfm-qd-bi-openenv`, una implementación OpenEnv derivada del paper Behavioral Foundation Models for Quality Diversity.

La innovación técnica principal no está en la arquitectura sino en el diseño del entorno y del reward. Las tareas exigen inferencia inversa: dado un objetivo, el modelo debe devolver un vector latente `z*` y un lote de descendientes que cumplan invariantes matemáticos estrictos (finitud y radio de esfera `| ||z||_2 - sqrt(d_z) | <= 1e-2`). El reward normaliza el QD-score contra una línea base de óptimo fijo (`z* + ε`, recompensa 0,25) para evitar el colapso de diversidad alrededor de `z*`. Además, se aplicó una auditoría anti-reward-hacking con ejecución en subproceso aislado, bloqueo AST de `os`, `sys`, `subprocess`, `open`, `eval` y `exec`, y evaluación sobre dimensiones latentes no vistas en entrenamiento (`d_z ∈ {32, 50, 64}`, frente a `d_z = 50` en entrenamiento).

## Capacidades

- Generación de código Python para resolución de tareas de inferencia inversa en entornos BFM-QD.
- Inferencia de vectores latentes `z*` que satisfacen invariantes geométricos (radio de esfera, finitud).
- Generación de lotes de descendientes diversos para cubrir un archivo de comportamiento (archive coverage).
- Manejo de covarianzas de features con deficiencia de rango (hasta un 25% de rango) en tareas de evaluación.
- Generalización a dimensiones latentes no vistas durante el entrenamiento (`d_z = 32, 50, 64`).
- Razonamiento multi-paso dentro del entorno OpenEnv con verificación automática de invariantes.
- Capacidades heredadas de Qwen2.5-Coder-3B-Instruct en generación de código general (no evaluadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en RL con entornos verificables: el modelo sirve como referencia reproducible de un pipeline SFT + GRPO sobre OpenEnv, con hiperparámetros y tiempos documentados (LoRA `r=16, alpha=32`, 10 pasos, 391,7 s en A100), útil para comparar metodologías de post-entrenamiento.
- Estudio de reward hacking: la auditoría incluida (subproceso aislado, bloqueo AST, dimensiones no vistas, invariantes matemáticos) es un ejemplo práctico de cómo diseñar entornos resistentes a atajos, aplicable a otros dominios de RL con código ejecutable.
- Benchmarking de generalización out-of-distribution: las tareas retenidas con `d_z` no vistas y covarianzas de rango deficiente permiten medir si un modelo aprende la estructura matemática o memoriza formas de array.
- Quality diversity y optimización de archivos: el modelo puede integrarse en pipelines de QD para generar soluciones diversas que cubran un archive de comportamiento, no solo un óptimo puntual.
- Educación y divulgación: como caso compacto (3B) y de bajo coste computacional, es adecuado para demostrar GRPO con verificación formal en cursos o talleres.
- Reproducción de resultados de paper: permite replicar la comparativa base vs. GRPO-trained sobre las cuatro tareas retenidas (`heldout_loco_d32`, `heldout_manip_d50`, `heldout_deceptive_d64`, `heldout_singular_d50`).
- Prototipado de agentes con verificación matemática: el patrón de invariantes (finitud, radio, covarianza) es reutilizable en agentes que deban producir salidas numéricas verificables.

## Benchmarks y rendimiento

Evaluación sobre 4 tareas retenidas de BFM-QD (`heldout_loco_d32`, `heldout_manip_d50`, `heldout_deceptive_d64`, `heldout_singular_d50`), 8 muestras, dimensiones latentes no vistas (`d_z ∈ {32, 50, 64}`) y covarianzas de rango deficiente hasta el 25%.

| Metrica (split retenido, 8 muestras) | Base Qwen2.5-Coder-3B-Instruct | GRPO-Trained | Delta |
|---|---|---|---|
| Mean Reward | 0,0000 ± 0,0000 | 0,6436 ± 0,3054 | +0,6436 |
| Best Sample Reward | 0,0000 | 0,9022 | +0,9022 |
| Invariant Pass Rate | 0,0% | 100,0% | +100,0 pp |
| Inference Score (incl. covarianza singular) | 0,000 | 1,000 | +1,000 |
| Mean Archive Coverage | 0,000 | 0,740 | +0,740 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 7 y 9 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4,5 GB; en 4 bits, alrededor de 2 a 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 (usada en el entrenamiento documentado), H100 para entrenamiento o inferencia de alto throughput; RTX 4090 y RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: al ser pesos safetensors de un modelo Qwen2, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). El autor no documenta configuraciones de despliegue específicas.
- Latencia y throughput: no disponibles en la información proporcionada. El dato de 391,7 s corresponde al entrenamiento (10 pasos de GRPO en A100), no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo | 3,09 B | no disponible | Post-entrenamiento GRPO sobre entorno BFM-QD | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct (base) | 3,09 B | no disponible en esta ficha | Código general, instruction-tuned | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6 B aprox. | no disponible en esta ficha | Código general, mayor capacidad | apache-2.0 | Hugging Face |
| Modelos QD/RL especializados en BFM-QD | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría (modelos post-entrenados con GRPO sobre entornos QD) no está disponible en la información proporcionada. La comparación más significativa es contra su propio modelo base, donde el delta de recompensa media es de +0,6436 y el pass rate de invariantes pasa de 0% a 100%.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para tareas de inferencia inversa en el entorno BFM-QD; su rendimiento en generación de código general no ha sido re-evaluado y podría haberse degradado respecto al base.
- Entrenamiento muy corto: solo 10 pasos de GRPO con LoRA; los resultados tienen alta varianza (desviación típica de 0,3054 en recompensa media) y la significancia estadística con 8 muestras es limitada.
- Riesgo de sobreajuste al formato del entorno: aunque se evaluó con dimensiones no vistas, el modelo podría depender de convenciones del entorno OpenEnv que no generalicen fuera de él.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar código plausible pero incorrecto; la verificación de invariantes del entorno mitiga pero no elimina este riesgo en usos externos.
- Sesgos: no se documenta ninguna evaluación de sesgos sociales, de género o culturales; se heredan los del modelo base Qwen2.5-Coder-3B-Instruct.
- Idiomas: no se especifican idiomas soportados; se asume el comportamiento del base, pero no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- Advertencia sobre el identificador arXiv: el paper referenciado (`arXiv:2609.35615`) tiene un identificador con formato de fecha futura; conviene verificar su existencia y contenido antes de citarlo.
- Sin datos de contexto: no se ha publicado la longitud de contexto efectiva tras el post-entrenamiento, lo que impide planificar despliegues con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset del entorno: https://huggingface.co/datasets/nilllas/bfm-qd-bi-openenv
- Paper referenciado: https://arxiv.org/abs/2609.35615v1
- Repositorio TRL (GRPOTrainer): https://github.com/huggingface/trl
- OpenEnv: no disponible en la información proporcionada
