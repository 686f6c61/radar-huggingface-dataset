# psychometrics-ai/seedling-124m-llama-seed2012-training

## Resumen

`seedling-124m-llama-seed2012-training` es un repositorio de estado de entrenamiento (checkpoint completo) publicado por psychometrics-ai, no un modelo listo para inferencia. Contiene los ficheros necesarios para reanudar el entrenamiento de `seedling-124m-llama-seed2012`, un modelo de 124 millones de parámetros con arquitectura LLaMA, desde el paso 76.293, con el estado del optimizador AdamW, la posición del data-loader y el estado del generador aleatorio.

El proyecto Seedling de psychometrics-ai es un marco de experimentación en psicometría de modelos de lenguaje: entrena modelos pequeños con semillas fijas y reproducibles para estudiar cómo evolucionan las capacidades durante el entrenamiento. Este repositorio concreto corresponde a la variante LLaMA (frente a la variante GPT-2 del mismo tamaño) con semilla 2012 y un presupuesto declarado de 40.000 millones de tokens sobre un mix de FineWeb.

Es relevante ahora porque documenta de forma exhaustiva el proceso de entrenamiento (pérdida, tasa de aprendizaje, norma del gradiente, throughput, evaluaciones cada 250 pasos, resúmenes de atención y verificaciones de conversión), lo que permite reproducir la curva de entrenamiento paso a paso. Sin embargo, para uso práctico de generación de texto hay que cargar el repositorio del modelo final, no este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (decodificador causal) |
| Parametros totales | 124M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en PyTorch `latest.pt`, sin pesos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(path, weights_only=False)`); repo de 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo LLaMA de 124 millones de parámetros, entrenado con un schedule denso (`--schedule dense`) y semillas fijas: semilla de inicialización 2012, semilla de datos 1974, semilla de entrenamiento 1974 y semilla de muestreo 1974. El stream de datos se construye con `python tokenization.py --source fineweb-mix --tokens 40e9`, es decir, un mix de FineWeb con un presupuesto objetivo de 40.000 millones de tokens, leyendo versiones de dataset fijadas para reconstruir exactamente el mismo stream.

El entrenamiento se detuvo en el paso 76.293 y el repositorio incluye el estado completo: pesos del modelo, estado del optimizador AdamW, posición del data-loader y estado de números aleatorios. Además se publican `run/run.json` (configuración, semillas y calendario de checkpoints), `run/metrics.jsonl` (pérdida, tasa de aprendizaje, norma del gradiente y throughput por paso), `run/evals.jsonl` (pérdida de validación cada 250 pasos, con pérdida por posición y muestras de texto), `run/attention/` (resúmenes de atención cada 250 pasos) y `run/verification/` (comprobación de conversión de cada checkpoint). No se indica en la información disponible si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés, en el modelo asociado `seedling-124m-llama-seed2012`.
- Reanudación exacta de entrenamiento: el checkpoint permite continuar desde el paso 76.293 con el mismo estado de optimizador, datos y aleatoriedad.
- Trazabilidad experimental: métricas por paso, evaluaciones de validación cada 250 pasos, pérdida por posición y resúmenes de atención.
- Verificación de conversión de checkpoints incluida en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: solo inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Reanudar el entrenamiento desde el paso 76.293: cargar `latest.pt` en una carpeta de ejecución y lanzar `training.py --resume` con las semillas 2012/1974 para continuar la curva de entrenamiento sin reiniciar desde cero.
- Reproducción de experimentos de psicometría: reconstruir el stream de 40.000 millones de tokens con versiones de dataset fijadas y comparar la evolución de pérdida y atención frente a la variante GPT-2 del mismo tamaño.
- Estudio de dinámica de entrenamiento: analizar `metrics.jsonl` (pérdida, tasa de aprendizaje, norma del gradiente, throughput) para correlacionar hiperparámetros con estabilidad del entrenamiento.
- Análisis de atención e interpretabilidad: usar `run/attention/` con resúmenes cada 250 pasos para estudiar patrones de atención a lo largo del entrenamiento.
- Validación de pipelines de conversión de checkpoints: aprovechar `run/verification/` para comprobar que la conversión de cada checkpoint a formato de inferencia es correcta antes de publicar modelos.
- Base para experimentos de escalado y ablaciones: al ser un modelo de 124M con configuración y semillas documentadas, sirve como punto de partida reproducible para comparar schedules, semillas o presupuestos de datos.
- Docencia y formación en entrenamiento de LLM: el repositorio expone todo el ciclo (tokenización, entrenamiento, evaluación, conversión) con código público en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye métricas de entrenamiento (pérdida, tasa de aprendizaje, norma del gradiente, throughput) y pérdida de validación cada 250 pasos, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 124M en precisión completa (FP32) el peso ronda los 0,5 GB, y en FP16/BF16 aproximadamente 0,25 GB, más el overhead de activaciones y contexto.
- Para reanudar el entrenamiento hay que sumar el estado de AdamW (del orden de dos veces los parámetros en FP32) y el estado del data-loader, por lo que el repositorio ocupa 1,5 GB en disco.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe holgadamente en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090) tanto para inferencia como para entrenamiento con batches pequeños; no se especifican modelos concretos.
- Opciones de despliegue: el repositorio se carga con PyTorch (`torch.load`), y el modelo asociado se usa con la librería `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el repositorio registra throughput por paso en `run/metrics.jsonl`, pero no se publican valores concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-llama-seed2012 (training) | 124M | No disponible | Sin benchmarks publicados | MIT | Hugging Face (repo de estado de entrenamiento) |
| seedling-124m-gpt2-training | 124M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face (repo de estado de entrenamiento, comparte manifiesto de datos) |
| seedling-124m-llama-seed2012 (modelo) | 124M | No disponible | Sin benchmarks publicados | MIT | Hugging Face (repo del modelo para inferencia) |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas externas.

## Limitaciones y advertencias

- Este repositorio no es un modelo para inferencia: la model card indica explícitamente que para usar el modelo hay que cargar el repositorio del modelo (`seedling-124m-llama-seed2012`), no este.
- Solo soporta inglés según la etiqueta de idioma; no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks, por lo que no hay evidencia de calidad en tareas downstream (razonamiento, código, matemáticas).
- Riesgo de alucinación no evaluado en la información disponible; en un modelo de 124M entrenado sobre FineWeb es esperable una fiabilidad limitada en hechos, pero no hay datos que lo cuantifiquen.
- La longitud de contexto no está documentada en la información proporcionada.
- El checkpoint se carga con `torch.load(path, weights_only=False)`, lo que implica ejecutar código de deserialización de pickle; conviene verificar la procedencia del fichero antes de cargarlo.
- La licencia MIT permite uso comercial, pero no se documentan condiciones adicionales sobre los datos de entrenamiento (FineWeb) ni sobre el uso de los artefactos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte conocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012-training
- Modelo asociado: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012
- Repositorio de datos y manifiesto compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código del modelo en GitHub: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama/seedling-124m-llama-seed2012
