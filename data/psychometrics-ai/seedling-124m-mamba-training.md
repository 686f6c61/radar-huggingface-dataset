# psychometrics-ai/seedling-124m-mamba-training

## Resumen

`seedling-124m-mamba-training` es un repositorio de estado de entrenamiento (checkpoint de continuación) del modelo seedling-124m-mamba, desarrollado por psychometrics-ai dentro del proyecto Seedling, orientado a formación en psicometría de LLMs. No contiene pesos listos para inferencia, sino el estado completo necesario para reanudar el entrenamiento desde el paso 76.293: pesos del modelo, estado del optimizador AdamW, posición del data-loader y estado del generador aleatorio.

El modelo base es un Mamba con unos 124 millones de parámetros, entrenado sobre un presupuesto de tokens de 20 mil millones procedentes de una mezcla FineWeb. El repositorio auxiliar incluye la configuración de la ejecución, métricas por paso (pérdida, learning rate, norma de gradiente y throughput), evaluaciones de validación cada 250 pasos, resúmenes de atención y verificaciones de conversión de cada checkpoint.

Es relevante ahora como artefacto de reproducibilidad: permite reconstruir exactamente el flujo de tokens con versiones fijadas del dataset y continuar el entrenamiento bajo una licencia MIT permisiva, algo poco habitual en publicaciones de estados intermedios de modelos de arquitecturas SSM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM; variante Mamba-2 segun el codigo de entrenamiento) |
| Parametros totales | ~124 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`) |

## Arquitectura y entrenamiento

La arquitectura es Mamba, un modelo de espacio de estados selectivo (SSM) que sustituye la atención completa de un transformer por recurrencias con parámetros dependientes de la entrada, con coste lineal en la longitud de secuencia. El repositorio de entrenamiento asociado se denomina explícitamente "Seedling Mamba-2". El tamaño nominal del modelo es de 124 millones de parámetros, sin componentes MoE.

El entrenamiento se detiene en el paso 76.293, con un presupuesto de tokens indicado de 20B sobre la mezcla `fineweb-mix` y una ventana de construcción de flujo de 40B de tokens (`--tokens 40e9`), lo que sugiere que el presupuesto efectivo consumido es la mitad del flujo preparado. El optimizador es AdamW, cuyo estado se conserva junto con la posición del data-loader y el estado RNG, garantizando una reanudación determinista. Se registran pérdidas de entrenamiento y de validación, norma de gradiente, learning rate y throughput en cada paso, además de evaluaciones cada 250 pasos con pérdida por posición y muestras de texto. No se mencionan RLHF, DPO ni ajuste por preferencias, y no hay información sobre la composición interna del dataset más allá de su nombre.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje base; no se documentan capacidades específicas más allá de la model card del entrenamiento.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso explícito.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío y el dataset citado es FineWeb, predominantemente en inglés).
- Capacidad especial: continuación de entrenamiento reproducible, con verificación de conversión de checkpoints y resúmenes de atención registrados cada 250 pasos.
- No es un modelo listo para inferencia: el propio autor indica que para usar el modelo hay que cargar el repositorio del modelo (`psychometrics-ai/seedling-124m-mamba`), no este.

## Casos de uso

- Continuación de entrenamiento con presupuesto ampliado: cargar `latest.pt` con `--resume` y un presupuesto superior a 20B tokens permite extender el preentrenamiento sin reiniciar desde cero, manteniendo el estado del optimizador y la posición exacta del stream de datos.
- Reproducción de experimentos de scaling: el repositorio fija las versiones del dataset y la logística de tokens (`tokenization.py --source fineweb-mix --tokens 40e9`), lo que permite replicar la curva de pérdida del modelo paso a paso y comparar curvas entre arquitecturas (Mamba frente a GPT-2 del mismo tamaño).
- Investigación en psicometría de modelos de lenguaje: el autor etiqueta el proyecto como "psychometrics" y el estado de entrenamiento con métricas por paso, lo que permite correlacionar propiedades del entrenamiento (norma de gradiente, learning rate, pérdida por posición) con capacidades emergentes.
- Estudio de dinámica de optimización: `run/metrics.jsonl` y `run/evals.jsonl` ofrecen una serie temporal de 76.293 pasos con pérdida, learning rate y norma de gradiente, útil para analizar estabilidad, spikes de gradiente y efecto del schedule.
- Auditoría de atención y estabilidad de SSM: `run/attention/` contiene resúmenes de atención cada 250 pasos, aplicables a análisis de colapso de estado o de patrones posicionales en arquitecturas recurrentes.
- Comparativa de eficiencia entre SSM y transformers: al existir repositorios hermanos `seedling-124m-gpt2-training` y el manifiesto de datos compartido, se pueden comparar throughput, pérdida por posición y coste de cómputo con el modelo GPT-2 de 124M.
- Análisis de checkpoints y de la conversión: `run/verification/` documenta la comprobación de conversión de cada checkpoint, útil para pipelines de exportación a otros formatos y para auditar posibles regresiones al convertir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta métricas de entrenamiento (pérdida, learning rate, norma de gradiente, throughput) y de validación (pérdida cada 250 pasos y por posición), sin tablas de MMLU, HumanEval, GSM8K ni comparativas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos de inferencia (solo el estado de entrenamiento), por lo que no se puede estimar la huella de inferencia. Con 124M de parámetros, un cálculo orientativo en fp32 rondaría 0,5 GB de pesos y en bf16 unos 0,25 GB, más el coste de estado de la SSM.
- VRAM para reanudar el entrenamiento: el repositorio ocupa 1,6 GB en disco, que incluye pesos, estado de AdamW (aproximadamente el doble de los parámetros), data-loader y logs; como referencia, el estado de entrenamiento de un 124M en fp32 se sitúa en el orden de 1,5 GB, más las activaciones y los buffers de entrenamiento.
- GPU recomendadas: no disponible. El autor no especifica hardware; el modelo se describe con el tamaño `--size small` del código de entrenamiento.
- ¿Cabe en consumer GPU?: por tamaño de parámetros, 124M es compatible con cualquier GPU consumer con varios GB de VRAM, pero no hay confirmación del autor ni requisitos publicados de memoria de entrenamiento.
- Opciones de despliegue: no se documentan (no hay GGUF, vLLM, llama.cpp ni Ollama). El flujo del autor es PyTorch con `torch.load(path, weights_only=False)` y los scripts del repositorio `mistr3ated/ai-psychometrics` (carpeta `part2-how-llms-learn/seedling/mamba`).
- Latencia y throughput: no disponibles; `run/metrics.jsonl` registra throughput por paso, pero no se publican cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba (estado de entrenamiento) | Mamba / SSM | ~124M | no disponible | MIT | Hugging Face, estado de reanudacion |
| seedling-124m-mamba | Mamba / SSM | ~124M | no disponible | no indicada en la informacion | Hugging Face (repositorio de modelo) |
| seedling-124m-gpt2 | GPT-2 (transformer denso) | ~124M | no disponible | no indicada en la informacion | Hugging Face (manifiesto de datos compartido) |
| Mamba-2 (referencia del autor del codigo) | Mamba-2 | no disponible | no disponible | no disponible | codigo en GitHub (mistr3ated/ai-psychometrics) |

Comparativa limitada: no hay datos de benchmarks ni de contexto publicados para ninguno de los artefactos del proyecto Seedling en la información disponible, y los modelos de la misma categoría (SSM ~124M de terceros) no están documentados en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable directamente para inferencia: es un estado de entrenamiento. El propio autor remite al repositorio `seedling-124m-mamba` para el uso del modelo.
- No hay información sobre idiomas soportados, sesgos, composición del dataset ni evaluación de calidad; el dataset citado es `fineweb-mix`, lo que apunta a una cobertura predominantemente en inglés.
- No existen benchmarks publicados, por lo que no se puede verificar la calidad generativa ni el comportamiento del modelo.
- La reanudación exige código, dependencias y versiones de dataset concretas; usar `latest.pt` con otros scripts o versiones del manifiesto de datos puede romper la equivalencia de la ejecución.
- `latest.pt` debe cargarse con `weights_only=False`, lo que implica ejecutar código de deserialización de PyTorch: solo se recomienda con artefactos de confianza y entornos aislados.
- Licencia MIT: permisiva para uso comercial, con obligaciones de conservar el aviso de copyright y la licencia; no se declaran restricciones adicionales de uso.
- No se documentan términos de uso ni salvaguardas de producción, por lo que el artefacto no está orientado de forma directa a despliegues en producción.
- Espacio de contexto no disponible: no es posible planificar tareas de contexto largo con esta ficha.

## Enlaces

- Estado de entrenamiento (este repositorio): https://huggingface.co/psychometrics-ai/seedling-124m-mamba-training
- Modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Repositorio hermano (manifiesto de datos y orden de documentos): https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código de entrenamiento Seedling Mamba-2: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba
- Licencia MIT: https://opensource.org/licenses/MIT
