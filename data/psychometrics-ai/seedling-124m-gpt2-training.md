# psychometrics-ai/seedling-124m-gpt2-training

## Resumen
Repositorio de estado de entrenamiento (checkpoint reanudable) del modelo de lenguaje `seedling-124m-gpt2`, desarrollado por `psychometrics-ai` en el marco del proyecto Seedling de IA psicométrica. No contiene pesos listos para inferencia, sino el estado completo necesario para continuar el entrenamiento desde el paso 76.293: pesos del modelo, estado del optimizador AdamW, posición del cargador de datos y estado del generador de números aleatorios.

El modelo base es un GPT-2 de 124 millones de parámetros entrenado sobre una mezcla de los corpus FineWeb y FineWeb-Edu (Penedo et al., 2024), con un flujo de tokens objetivo de 40.000 millones. El repositorio tiene un tamaño de 2,6 GB e incluye, además del checkpoint, la traza del orden de documentos, los registros de métricas de entrenamiento, evaluaciones de validación cada 250 pasos y resúmenes de atención.

Su relevancia radica en la reproducibilidad: permite reconstruir exactamente el flujo de tokens con versiones fijadas de los datasets y retomar el entrenamiento con los mismos datos, semillas y configuración, algo poco habitual en repositorios de checkpoints intermedios. La licencia es MIT. Para inferencia, el autor indica explícitamente que debe cargarse el repositorio del modelo, no este.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (GPT-2) |
| Parametros totales | 124 millones (tamano 124M segun el nombre y la configuracion del run) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint es `latest.pt` en PyTorch; no se ofrecen variantes GGUF, safetensors ni cuantizadas) |
| Idiomas soportados | No disponibles (el corpus FineWeb y FineWeb-Edu es fundamentalmente ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`), cargado con `torch.load(path, weights_only=False)` |

## Arquitectura y entrenamiento
El modelo es un GPT-2 denso de 124M parámetros, la arquitectura de referencia que el proyecto Seedling utiliza para su módulo de aprendizaje de LLM (`part2-how-llms-learn/seedling/gpt2`). El entrenamiento usa AdamW como optimizador y un flujo de tokens fijo construido a partir de FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0), con versiones de dataset fijadas mediante `manifest.json`. El script `tokenization.py --source fineweb-mix --tokens 40e9` reconstruye el flujo exacto de 40.000 millones de tokens que se utilizó durante el entrenamiento.

El checkpoint corresponde al paso 76.293 e incluye pesos, estado del optimizador, posición del data loader y estado de RNG, lo que permite una reanudación determinista. Como innovaciones de trazabilidad, el repositorio guarda `doc_order.tsv.gz` (orden de escritura de cada documento en el flujo, compartido entre todos los modelos Seedling), `metrics.jsonl` con loss, tasa de aprendizaje, norma del gradiente y throughput por paso, `evals.jsonl` con loss de validación cada 250 pasos (incluyendo loss por posición y muestras de texto), resúmenes de atención cada 250 pasos y una verificación de conversión por checkpoint. No se documenta RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades
- Generación de texto autorregresiva con un GPT-2 de 124M parámetros (inglés predominante).
- Reanudación determinista del entrenamiento desde el paso 76.293 con `training.py --size 124M --resume`.
- Reproducción exacta del flujo de tokens de entrenamiento mediante versiones fijadas de FineWeb y FineWeb-Edu.
- Monitorización de entrenamiento: métricas por paso (loss, LR, grad norm, throughput) y evaluaciones de validación cada 250 pasos con loss por posición.
- Análisis de interpretabilidad ligero mediante resúmenes de atención guardados cada 250 pasos.
- Verificación de conversión de cada checkpoint.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso
- Investigación sobre aprendizaje de LLM: el repositorio permite reproducir y estudiar la curva de entrenamiento de un GPT-2 de 124M con datos y orden de documentos fijados, útil para experimentos de escalado o de eficiencia de datos.
- Reproducción de experimentos psicométricos: el orden compartido de documentos (`doc_order.tsv.gz`) entre todos los modelos Seedling permite comparar modelos entrenados con exactamente el mismo flujo de tokens.
- Estudio de la dinámica del optimizador: `metrics.jsonl` y `latest.pt` con el estado de AdamW permiten analizar la norma del gradiente, la tasa de aprendizaje y la evolución de la pérdida, o retomar el entrenamiento con modificaciones controladas.
- Análisis de la atención durante el entrenamiento: los resúmenes de atención cada 250 pasos permiten estudiar la evolución de patrones de atención sin reejecutar el entrenamiento.
- Formación y docencia: el proyecto Seedling está orientado a la enseñanza; este repositorio sirve como ejemplo reproducible de un checkpoint completo con su configuración, semillas y calendario de checkpoints (`run.json`).
- Evaluación de calidad de datos: `evals.jsonl` incluye loss por posición y muestras de texto, útil para diagnosticar degradación por posición o comportamientos de generación en distintos puntos del entrenamiento.
- Desarrollo de pipelines de reanudación: como plantilla para implementar reanudación determinista (pesos, optimizador, data loader y RNG) en otros entrenamientos con PyTorch.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye métricas de entrenamiento (loss, learning rate, gradient norm, throughput) y pérdida de validación cada 250 pasos, sin comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware
- Inferencia: no es un repositorio de inferencia; para usar el modelo debe cargarse el repositorio `psychometrics-ai/seedling-124m-gpt2`. En un GPT-2 de 124M en FP32 se estiman unos 0,5 GB de pesos, más el estado del optimizador si se va a reanudar entrenamiento (aproximadamente 2,5–3 GB en FP32, coherente con los 2,6 GB del repositorio).
- Entrenamiento/reanudación: AdamW en FP32 sobre 124M parámetros requiere aproximadamente 2,5 GB solo en estado de modelo y optimizador; cabe en cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4090) y en GPU de datacenter (A100, H100) para entrenamiento paralelo o con mayor batch.
- Carga del checkpoint: debe usarse `torch.load(path, weights_only=False)`, por lo que se requiere PyTorch y memoria suficiente para deserializar el archivo.
- Despliegue: no se documentan opciones tipo vLLM, llama.cpp, Ollama o TGI; el flujo está basado en scripts de PyTorch del repositorio `mistr3ated/ai-psychometrics`.
- Latencia y throughput: no disponibles de forma concreta; `metrics.jsonl` registra throughput por paso, pero no se publican cifras en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| seedling-124m-gpt2-training (este repositorio) | 124M | No disponible | MIT | Checkpoint de entrenamiento en Hugging Face | Incluye estado de optimizador, data loader y RNG para reanudar |
| seedling-124m-gpt2 (modelo base) | 124M | No disponible | MIT (segun el repositorio de entrenamiento) | Repositorio de modelo en Hugging Face | Es el repositorio que debe cargarse para inferencia |
| GPT-2 124M original (OpenAI) | 124M | 1.024 tokens | MIT | Ampliamente disponible en Hugging Face | Arquitectura equivalente; sin trazabilidad de flujo de tokens ni checkpoint de entrenamiento reanudable documentado |
| Otros modelos de ~124M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- Este repositorio no sirve para inferencia directa: contiene un estado de entrenamiento (`latest.pt`), no un modelo listo para generar. El autor indica que debe cargarse el repositorio del modelo.
- El tamaño de 124M parámetros implica una capacidad muy limitada de razonamiento, conocimiento factual y generación de código; no es apto para tareas que requieran precisión factual o instrucciones complejas.
- El corpus FineWeb y FineWeb-Edu es fundamentalmente en inglés; no hay datos sobre rendimiento multilingüe.
- No se documenta la longitud de contexto usada en entrenamiento (la arquitectura GPT-2 estándar es de 1.024 tokens, pero este dato no aparece en la información proporcionada).
- Riesgo de alucinación inherente a un modelo de este tamaño y a datos web sin filtrar por calidad uniforme, aunque FineWeb-Edu está orientado a contenido educativo.
- `torch.load(path, weights_only=False)` implica deserialización de un archivo pickle: debe cargarse solo desde fuentes de confianza.
- No hay información sobre sesgos específicos del modelo ni sobre evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero el modelo base es de muy baja capacidad para aplicaciones en producción.

## Enlaces
- Repositorio de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Código del proyecto (GPT-2 Seedling): https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb (arXiv:2406.17557): https://doi.org/10.48550/arXiv.2406.17557
