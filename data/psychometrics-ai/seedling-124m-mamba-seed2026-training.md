# psychometrics-ai/seedling-124m-mamba-seed2026-training

## Resumen

seedling-124m-mamba-seed2026-training es un punto de control de entrenamiento (training state) publicado por psychometrics-ai, no un modelo listo para inferencia. Corresponde al entrenamiento de seedling-124m-mamba-seed2026, un modelo de lenguaje de 124 millones de parámetros con arquitectura Mamba (espacio de estados) entrenado sobre un flujo de tokens de 40.000 millones procedentes de fineweb-mix. El repositorio contiene el estado final en el paso 76.293: pesos, estado del optimizador AdamW, posición del data-loader y estado del generador de números aleatorios.

Su relevancia es metodológica: forma parte de un conjunto de modelos "seedling" diseñados para estudios de psicometría de modelos (ai-psychometrics), donde se comparan arquitecturas (este Mamba frente a variantes GPT-2) bajo configuraciones de semillas controladas (init-seed 2026, data-seed 1974, train-seed 1974, sample-seed 1974). Incluye además registros exhaustivos de entrenamiento (métricas por paso, evaluaciones de validación cada 250 pasos, resúmenes de atención y comprobaciones de conversión de cada checkpoint), lo que permite reproducir y analizar la dinámica de aprendizaje.

Para usar el modelo en generación de texto hay que cargar el repositorio del modelo terminado (psychometrics-ai/seedling-124m-mamba-seed2026), no este. Este repositorio sirve para reanudar el entrenamiento desde el paso 76.293. El tamaño del repositorio es de 1,6 GB, lo cual es coherente con los pesos en precisión completa más el estado de AdamW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (espacio de estados, SSM) |
| Parametros totales | 124 millones (124m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, `latest.pt`, cargado con `torch.load(path, weights_only=False)`) |
| Tipo de repositorio | Estado de entrenamiento reanudable (checkpoint), no modelo de inferencia |
| Paso de entrenamiento | 76.293 |
| Librería declarada | transformers |
| Tamaño del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba, basada en modelos de espacio de estados selectivos en lugar de atención transformer estándar. Sin embargo, los registros del repositorio incluyen resúmenes de atención cada 250 pasos (`run/attention/`), lo que indica que el autor instrumenta y supervisa componentes de atención durante el entrenamiento. El tamaño es de 124 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños para investigación y prototipado.

El entrenamiento consumió 40.000 millones de tokens del conjunto fineweb-mix, con versiones de dataset fijadas ("pinned") para garantizar reconstrucción reproducible del flujo de tokens mediante `tokenization.py --source fineweb-mix --tokens 40e9`. El plan de ejecución usa una "schedule dense" (`--size small --schedule dense`) con tres semillas controladas independientes (data-seed 1974, train-seed 1974, sample-seed 1974) más una init-seed 2026. El repositorio guarda el estado completo del optimizador AdamW y el estado del generador aleatorio, lo que permite reproducir exactamente la continuación. No consta el uso de RLHF ni DPO en la información disponible. El repositorio hermano seedling-124m-gpt2-training contiene el manifiesto de datos y el orden de documentos compartido por toda la familia Seedling.

## Capacidades

- Generación de texto en inglés (pipeline declarado: text-generation).
- Entrenamiento reanudable: permite continuar exactamente desde el paso 76.293 con estado completo de optimizador y data-loader.
- Análisis de dinámica de entrenamiento: métricas paso a paso (pérdida, learning rate, norma del gradiente, throughput), validación cada 250 pasos con pérdida por posición y muestras de texto, y resúmenes de atención periódicos.
- Reproducibilidad controlada mediante semillas fijadas y versiones de dataset ancladas.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo; el único idioma declarado es inglés.

## Casos de uso

- Reanudación de entrenamiento para investigación en dinámica de aprendizaje: el repositorio permite restaurar pesos, estado de AdamW, posición del data-loader y estado aleatorio para continuar el entrenamiento sin pérdida de fidelidad. Adecuado para experimentos que requieren comparar curvas de pérdida entre arquitecturas bajo las mismas semillas.
- Estudio psicométrico de modelos: comparar este Mamba de 124m con las variantes GPT-2 equivalentes de la familia Seedling para medir diferencias en fenómenos de aprendizaje y comportamiento, aprovechando los registros de evaluación y atención incluidos.
- Auditoría de reproducibilidad: los ficheros `run/run.json`, `metrics.jsonl` y `evals.jsonl` permiten verificar integridad del entrenamiento y auditar configuración y semillas, útil en publicaciones o revisiones metodológicas.
- Construcción de flujo de tokens reproducible: el script de tokenización con versiones de dataset ancladas puede reutilizarse para regenerar el corpus de 40.000 millones de tokens empleado y validar pipelines de datos en proyectos de investigación.
- Diagnóstico de componentes de atención: los resúmenes de atención cada 250 pasos sirven para analizar el desarrollo de patrones de atención en un modelo SSM híbrido o instrumentado, un caso raro en modelos pequeños de código abierto.
- Base para ajuste fino experimental: tras cargar el modelo terminado desde el repositorio correspondiente, el checkpoint sirve para experimentos de continuación o fine-tuning controlado en investigaciones de psicometría de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: el modelo tiene 124 millones de parámetros; el peso en precisión completa (fp32) ocupa unos 0,5 GB, y en fp16/bf16 unos 0,25 GB. Este cálculo es estimación a partir del recuento de parámetros; no se proporciona VRAM oficial.
- Memoria del repositorio de entrenamiento: 1,6 GB en disco, coherente con pesos más estado del optimizador AdamW (dos momentos por parámetro) en precisión completa.
- GPU recomendadas: cualquier GPU consumer de gama media o superior puede alojar 124 millones de parámetros para inferencia; para reanudar entrenamiento completo con estado de AdamW y throughput alto, se recomiendan GPUs de datacenter como A100, H100 o L40S, aunque no hay cifras oficiales publicadas.
- Compatibilidad consumer: sí, cabe en GPU consumer (por ejemplo RTX 3060, RTX 4070, RTX 4090) incluso en fp32; para entrenamiento completo la memoria es más exigente pero sigue siendo modesto.
- Opciones de despliegue: el repositorio está pensado para PyTorch (`torch.load`), no para vLLM, llama.cpp, Ollama ni TGI, porque es un checkpoint de entrenamiento con formato .pt y estado del optimizador, no un modelo de inferencia. El modelo de inferencia está en psychometrics-ai/seedling-124m-mamba-seed2026.
- Latencia y throughput: no se proporcionan valores oficiales; el fichero `run/metrics.jsonl` incluye throughput por paso de entrenamiento, pero no datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| seedling-124m-mamba-seed2026-training (este) | 124 M | Mamba (SSM) | no disponible | MIT | checkpoint de entrenamiento, .pt | Repositorio de continuación de entrenamiento, no de inferencia |
| seedling-124m-mamba-seed2026 | 124 M | Mamba (SSM) | no disponible | MIT | modelo de inferencia | Repositorio hermano al que apunta la model card para uso del modelo |
| seedling-124m-gpt2-training | 124 M | GPT-2 (transformer) | no disponible | no disponible | checkpoint de entrenamiento | Contiene manifiesto de datos y orden de documentos compartidos por la familia Seedling |
| seedlings equivalentes GPT-2 de la familia | 124 M | Transformer | no disponible | no disponible | no disponible | Variantes de comparación dentro del mismo proyecto ai-psychometrics |

No hay resultados de benchmarks ni datos de contexto publicados para esta familia, por lo que la comparativa se limita a especificaciones estructurales y disponibilidad.

## Limitaciones y advertencias

- El repositorio no es un modelo de inferencia: la model card indica explícitamente que para usar el modelo hay que cargar el repositorio del modelo terminado. Cargar `latest.pt` para generar texto no es el flujo previsto y requiere el código del proyecto.
- El fichero `latest.pt` debe cargarse con `torch.load(path, weights_only=False)`, lo que implica ejecutar código arbitrario serializado; úsese únicamente con fuentes de confianza.
- Único idioma declarado: inglés. No hay soporte multilingüe documentado.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar su calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- No se describe el entrenamiento con RLHF ni DPO; el modelo está entrenado solo con objetivos de modelado de lenguaje, con riesgo inherente de alucinación y sesgos del corpus fineweb-mix.
- Como modelo de 124 millones de parámetros, su capacidad de razonamiento, código y matemáticas es limitada frente a modelos de mayor tamaño; no hay datos que lo contradigan.
- Longitud de contexto no documentada: no se especifica la ventana de contexto ni la máxima longitud de secuencia utilizada.
- Licencia MIT: permite uso comercial con atribución y sin garantías; conviene revisar el aviso de responsabilidad estándar de MIT.
- El proyecto se encuentra en fase de investigación (psicometría de modelos); no hay señales de soporte de producción ni de mantenimiento a largo plazo.
- El repositorio hermano seedling-124m-gpt2-training es necesario para reconstruir el manifiesto de datos y el orden de documentos; sin él la reactivación del entrenamiento no es trivial.

## Enlaces

- Repositorio Hugging Face (este checkpoint): https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026-training
- Repositorio Hugging Face del modelo de inferencia: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026
- Repositorio Hugging Face del checkpoint GPT-2 hermano: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del proyecto (Mamba Seedling): https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba/seedling-124m-mamba-seed2026
