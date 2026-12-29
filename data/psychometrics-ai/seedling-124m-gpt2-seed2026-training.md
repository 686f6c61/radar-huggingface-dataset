# psychometrics-ai/seedling-124m-gpt2-seed2026-training

## Resumen

seedling-124m-gpt2-seed2026-training es un repositorio de estado de entrenamiento (training checkpoint) del modelo de lenguaje seedling-124m-gpt2-seed2026, desarrollado por psychometrics-ai dentro de su proyecto de psicometría de modelos de IA. No es un modelo para inferencia directa: contiene el punto de control final (paso 76.293) con pesos, estado del optimizador AdamW, posición del data-loader y estado del generador de números aleatorios, necesarios para reanudar el entrenamiento desde donde se detuvo.

El modelo subyacente es un GPT-2 de 124 millones de parámetros entrenado sobre una mezcla de FineWeb con un presupuesto de 40.000 millones de tokens, dividido en una única corrida con semillas fijas (init-seed 2026, data-seed, train-seed y sample-seed 1974). Su relevancia es metodológica: se publica toda la trazabilidad del entrenamiento —configuración de la corrida, pérdida y norma de gradiente paso a paso, evaluaciones de validación cada 250 pasos, resúmenes de atención y verificaciones de conversión de cada checkpoint— para estudios de reproducibilidad y psicometría de LLM.

Se distribuye bajo licencia MIT, en formato PyTorch (`latest.pt`) con un tamaño de repositorio de 1,5 GB, y solo admite inglés. Para usar el modelo en inferencia hay que cargar el repositorio del modelo final, no este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decodificador autoregresivo; el repositorio no detalla variantes) |
| Parametros totales | 124 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en PyTorch `latest.pt`; no se publican ficheros GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`), cargado con `torch.load(path, weights_only=False)`; se recomienda cargar el repo del modelo convolvente en `transformers` |

## Arquitectura y entrenamiento

La información disponible describe un GPT-2 de 124 millones de parámetros entrenado con una planificación denominada "dense" (`--schedule dense`) y semillas fijadas para inicialización (2026), datos (1974), entrenamiento (1974) y muestreo (1974). El flujo de datos se construye con `tokenization.py --source fineweb-mix --tokens 40e9`, que lee versiones fijadas de los datasets y reconstruye el flujo exacto de tokens empleado: una mezcla FineWeb de 40.000 millones de tokens.

El checkpoint final corresponde al paso 76.293 e incluye pesos del modelo, estado del optimizador AdamW, posición del data-loader y estado del generador aleatorio. El repositorio acompaña estos datos con `run/run.json` (configuración, semillas y calendario de checkpoints), `run/metrics.jsonl` (pérdida de entrenamiento, tasa de aprendizaje, norma de gradiente y rendimiento en cada paso), `run/evals.jsonl` (pérdida de validación cada 250 pasos, con pérdida por posición y muestras de texto), `run/attention/` (resúmenes de atención cada 250 pasos) y `run/verification/` (comprobación de conversión de cada checkpoint). El orden de documentos y el manifiesto de datos compartidos están en el repositorio seedling-124m-gpt2-training. No se indica en la información disponible si hubo RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés mediante el pipeline `text-generation` de `transformers`.
- No se documentan capacidades de razonamiento avanzado, matemáticas, código ni visión en la información disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Monolingüe en inglés.
- Capacidad operativa específica de este repositorio: reanudación exacta del entrenamiento (pesos + AdamW + posición del data-loader + estado RNG) y auditoría experimental completa paso a paso.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reanudación de entrenamiento: cargar `latest.pt` en una carpeta de ejecución y lanzar `training.py --size 124M --schedule dense --init-seed 2026 --data-seed 1974 --train-seed 1974 --sample-seed 1974 --out-dir <carpeta> --resume` para continuar desde el paso 76.293 sin reconstruir el estado del optimizador ni la posición del data-loader.
- Reproducibilidad de experimentos: reconstruir el flujo de 40.000 millones de tokens con `tokenization.py --source fineweb-mix --tokens 40e9` y comparar la pérdida de entrenamiento con `run/metrics.jsonl`, útil para validar metodologías y versiones de datos fijadas.
- Investigación en psicometría de LLM: usar `run/evals.jsonl` (pérdida por posición y muestras de texto cada 250 pasos) junto con `run/attention/` para estudiar cómo emergen patrones de atención y error en función del paso de entrenamiento.
- Análisis del aprendizaje a escala pequeña: el modelo de 124 M con presupuesto de 40 B de tokens (unas 322 tokens por parámetro) sirve como banco de pruebas de curvas de escalado y del efecto de semillas en modelos de coste bajo.
- Estudios de dinámica de optimización: `run/metrics.jsonl` incluye norma de gradiente, tasa de aprendizaje y rendimiento en cada paso, lo que permite detectar inestabilidades y correlacionarlas con la pérdida de validación.
- Validación de pipelines de conversión: `run/verification/` contiene las comprobaciones de conversión de cada checkpoint, útil para verificar que un pipeline propio de exportación (por ejemplo a safetensors o GGUF) reproduce los pesos correctamente antes de desplegar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia derivada del tamaño (124 M de parámetros), los pesos en float32 ocupan aproximadamente 0,5 GB y en float16 unos 0,25 GB, cuantificación aparte.
- El repositorio ocupa 1,5 GB e incluye, además de los pesos, el estado de AdamW (dos momentos por parámetro), por lo que el entrenamiento reanudado exige más memoria que la inferencia.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de 124 M es desplegable en GPU de consumo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: para inferencia, cargar el repositorio del modelo convolvente seedling-124m-gpt2-seed2026 con el pipeline `text-generation` de `transformers`; para reanudar entrenamiento, `training.py` con `--resume` y `torch.load(path, weights_only=False)`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio sí registra throughput durante el entrenamiento (columna en `run/metrics.jsonl`), pero no se publican cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-gpt2-seed2026-training (este repo) | 124 M | no disponible | sin benchmarks publicados; checkpoints auditables | MIT | Hugging Face, solo estado de entrenamiento |
| seedling-124m-gpt2-seed2026 | 124 M | no disponible | sin benchmarks publicados en la informacion | MIT (mismo proyecto) | Hugging Face, modelo para inferencia |
| seedling-124m-gpt2-training | 124 M | no disponible | sin benchmarks publicados en la informacion | MIT (mismo proyecto) | Hugging Face, manifiesto de datos y orden de documentos |

No se dispone en la información proporcionada de resultados de benchmarks ni de otros modelos comparables de la misma categoría (GPT-2 de 124 M) con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Este repositorio no es un modelo listo para inferencia: la propia model card indica que hay que cargar el repositorio del modelo convolutional en su lugar.
- `latest.pt` es un fichero PyTorch y debe cargarse con `torch.load(path, weights_only=False)`; no se publican pesos en safetensors ni GGUF.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación no cuantificado: no se publican benchmarks ni evaluaciones de calidad en la información disponible.
- No se documenta si el modelo recibió ajuste por instrucciones (RLHF/DPO/SFT); no debe asumirse comportamiento de asistente ni seguimiento fiable de instrucciones.
- Sesgos conocidos: no disponibles en la información proporcionada; la mezcla de datos es FineWeb (web en inglés), lo que introduce los sesgos habituales de datos web.
- Licencia MIT sin restricciones de uso comercial conocidas, pero conviene verificar los términos de los datasets FineWeb subyacentes antes de reutilizar los datos.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- La longitud de contexto no está documentada en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2026-training
- Modelo convolutional para inferencia: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2026
- Orden de documentos y manifiesto de datos: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Código de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2/seedling-124m-gpt2-seed2026
