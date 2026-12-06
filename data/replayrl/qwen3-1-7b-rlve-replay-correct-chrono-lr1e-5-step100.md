# replayRL/qwen3-1.7b-rlve-replay-correct-chrono-lr1e-5-step100

## Resumen

El modelo `qwen3-1.7b-rlve-replay-correct-chrono-lr1e-5-step100` es un checkpoint de investigación publicado por el usuario replayRL, derivado de Qwen/Qwen3-1.7B-Base. No se trata de un modelo entrenado con interacción directa con un entorno ni con recompensas en la función de pérdida, sino de un *replay checkpoint*: se ha realizado un ajuste por máxima verosimilitud sobre las respuestas correctas archivadas de una ejecución online previa, en orden cronológico de generación. El objetivo es estudiar si el replay supervisado de rollouts exitosos puede reproducir o aproximar el efecto del aprendizaje por refuerzo sin necesidad de volver a interactuar con el entorno.

El modelo parte de la arquitectura Qwen3 en su variante de 1.700 millones de parámetros (1.720.574.976 según los pesos en safetensors) y se ha afinado sobre RLVE, un conjunto de aproximadamente 53.000 problemas verificables generados de forma procedural. El ajuste se realizó con NLL media por token, AdamW, weight decay 0.01, gradient clipping 1.0 y learning rate 1e-5 durante 100 actualizaciones, una por cada paso archivado de la ejecución online original.

Su relevancia es metodológica: permite comparar directamente el efecto de RL online frente a replay offline de trayectorias correctas sobre el mismo modelo base y el mismo conjunto de problemas. Es un artefacto de investigación, con cero descargas y sin licencia declarada, por lo que su uso en producción no está recomendado sin una evaluación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-1.7B-Base soporta contexto largo, pero no se confirma aquí) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Tamaño del repo | 6,9 GB |
| Entorno de entrenamiento | RLVE (~53K problemas verificables generados proceduralmente) |
| Tipo de checkpoint | replay (sin interacción con entorno, sin recompensas en la pérdida) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-1.7B-Base, un transformer decoder-only denso de 1.700 millones de parámetros. No se trata de un modelo MoE ni híbrido; la ficha del autor no documenta modificaciones estructurales respecto al base. El checkpoint conserva la tokenización y el vocabulario del modelo original.

El entrenamiento es un replay supervisado de las respuestas correctas de los pasos online 1-100, en orden de generación. La pérdida es NLL media por token, optimizador AdamW con weight decay 0.01 y gradient clipping 1.0, con un learning rate de 1e-5 (10 veces el learning rate online de 1e-6 usado en la receta original) y una actualización por cada paso archivado. Las recompensas del run online se usan únicamente para seleccionar qué respuestas se reutilizan en el replay; no entran en la función de pérdida. El archivo de rollouts está publicado en el dataset `replayRL/rollouts-qwen3-1.7b-rlve-maxrl`, generado con Online MaxRL sobre verl (256 prompts × 16 rollouts por paso, sin término KL, temperatura 1.0, tope de 4.096 tokens por respuesta, gradient clip 0.3).

La innovación metodológica es precisamente la separación entre selección por recompensa y optimización supervisada: se aísla el efecto de imitar trayectorias exitosas frente al de optimizar directamente la recompensa.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada del ajuste sobre el base.
- Razonamiento matemático y resolución de problemas verificables, dado el dominio de entrenamiento (RLVE, Math500).
- Generación de cadenas de razonamiento (el base Qwen3 emplea etiquetas think en sus variantes instructivas; no se confirma su uso en este checkpoint).
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles (modelo solo texto).

## Casos de uso

- Investigación sobre replay offline frente a RL online: permite entrenar y comparar un modelo con la misma receta de replay sobre el mismo archivo de rollouts, aislando el efecto de la selección por recompensa.
- Estudio de imitación de trayectorias correctas: útil para analizar hasta qué punto la NLL supervisada sobre respuestas exitosas aproxima la política optimizada por RL.
- Evaluación de recetas de ajuste con learning rates elevados: el checkpoint documenta un lr 10× superior al online, lo que sirve como referencia para estudiar estabilidad y olvido catastrófico.
- Reproducibilidad de experimentos: al publicarse el archivo de rollouts y la receta, se puede replicar el entrenamiento paso a paso y verificar resultados.
- Generación de soluciones matemáticas en entornos controlados: el modelo está afinado sobre problemas verificables y puede usarse para generar candidatos en pipelines de evaluación automática.
- Baseline para comparativas de RL: sirve como punto de comparación frente al modelo online MaxRL y al base sin ajustar en benchmarks como rlve_test y Math500.
- Docencia y divulgación: ejemplo concreto de cómo separar señal de recompensa y objetivo de entrenamiento en experimentos de RL para LLM.

## Benchmarks y rendimiento

Resultados publicados por el autor (muestreo con temperatura 0.6 y top-p 0.95):

| Benchmark | Métrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 19,4 % |
| rlve_test | pass@4 | 36,6 % |
| math500 | mean@16 | 64,4 % |
| math500 | pass@16 | 89,0 % |

No se han publicado en la información disponible resultados comparativos frente al modelo online MaxRL, al base Qwen3-1.7B-Base ni a otros modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,5 GB solo para pesos, más overhead de activaciones y caché KV (depende de la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,8-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con contexto moderado; A100/H100 para lotes grandes o contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares, especialmente con cuantización.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (replay RLVE) | 1,72 B | no disponible | Replay supervisado de rollouts correctos | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible aquí | Preentrenamiento | según Qwen (consultar) | Hugging Face |
| Modelo online MaxRL (referencia de la receta) | 1,72 B | no disponible | RL online con MaxRL sobre RLVE | no disponible | no publicado como checkpoint en la información disponible |
| Otros modelos densos ~1,5-2 B | ~1,5-2 B | variable | preentrenamiento + SFT/RLHF | variable | Hugging Face |

La comparación cuantitativa de rendimiento frente al base y al online no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación con cero descargas y sin licencia declarada; no se recomienda su uso comercial sin aclarar antes los términos.
- El ajuste se limita a 100 actualizaciones sobre respuestas correctas de un único run; el riesgo de sobreajuste al archivo de rollouts es alto.
- El learning rate de 1e-5 (10× el online) puede inducir olvido catastrófico de capacidades generales del base; no se han publicado evaluaciones fuera del dominio RLVE/Math500.
- No hay información sobre sesgos, idiomas soportados ni evaluación de seguridad.
- No se documenta soporte de tool calling, agentes ni contextos largos en este checkpoint concreto.
- Riesgo de alucinación no cuantificado; al ser un modelo pequeño, la fiabilidad en dominios abiertos es limitada.
- El nombre del checkpoint incluye referencias a un preprint (arXiv 2611.35529) que conviene verificar antes de citarlo.
- No se han publicado cuantizaciones oficiales; cualquier conversión a GGUF o AWQ corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-correct-chrono-lr1e-5-step100
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Preprint citado en la model card: arXiv 2611.35529 (no verificado en la información proporcionada)
- Repositorio verl (framework de RL usado en la receta online): no disponible en la información proporcionada
- Demo o space: no disponible
