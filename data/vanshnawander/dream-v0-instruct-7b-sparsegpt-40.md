# vanshnawander/Dream-v0-Instruct-7B-SparseGPT-40

## Resumen

Dream-v0-Instruct-7B-SparseGPT-40 es una versión podada de forma estructurada del modelo Dream-v0-Instruct-7B de Dream-org, un modelo de difusión para generación de texto con 7.615.616.512 parámetros. El checkpoint ha sido publicado por el usuario vanshnawander y aplica una poda estructurada con patrón 4:10 hasta un objetivo del 40 %, realizada con SparseGPT y calibrada sobre WikiText-2 (128 secuencias de 2048 tokens, semilla 42).

El interés de esta ficha reside en que se trata de un checkpoint derivado y no oficial: mantiene la arquitectura de difusión del modelo base (etiquetas think y generación por denoising, no autorregresiva clásica), pero reduce el número de parámetros activos mediante sparsity estructurada, lo que en principio abarata la inferencia a costa de calidad. El autor incluye una batería de evaluaciones reproducibles con pesos fijados por revisión, lo que permite auditar el impacto real de la poda.

La información disponible es limitada en cuanto a licencia, idiomas y detalles de entrenamiento del modelo base, que no se documentan en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para texto (modelo base Dream-v0-Instruct-7B) con poda estructurada 4:10 |
| Parametros totales | 7.615.616.512 (metadatos del Hub) |
| Parametros activos | No disponible (poda estructurada al 40 % con patrón 4:10; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en safetensors; las evaluaciones se hicieron en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y código personalizado) |

## Arquitectura y entrenamiento

El modelo deriva de Dream-org/Dream-v0-Instruct-7B (revisión 05334cb9faaf763692dcf9d8737c642be2b2a6ae), un modelo de difusión para generación de texto. Sobre esa base se ha aplicado una poda estructurada con SparseGPT, con un objetivo del 40 % de parámetros eliminados y un patrón de sparsity 4:10 (de cada grupo de 10 pesos, 4 se conservan). La calibración se realizó con WikiText-2, 128 secuencias de 2048 tokens y semilla 42, la misma configuración empleada por el autor en los checkpoints LLaDA y Dream Base de su colección.

El autor indica que los pesos y el tokenizador se guardaron y verificaron mediante una pasada forward tras la recarga, y que las estadísticas de poda están en `pruning_statistics.json`. No se documentan en la información disponible los datos de entrenamiento originales del modelo base, el número de tokens, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones de decodificación específicas más allá del esquema de denoising propio de los modelos de difusión para texto.

## Capacidades

- Generación de texto mediante difusión (denoising iterativo), no autorregresiva clásica.
- Instrucciones: el modelo base es la variante Instruct, por lo que está orientado a seguir instrucciones.
- Razonamiento y matemáticas básicas: evaluado en tinyGSM8k con 5-shot integrado.
- Evaluación en tareas de sentido común y comprensión lectora (ARC, BoolQ, OpenBookQA, PIQA, WinoGrande).
- Generación de código: el autor menciona HumanEval entre los benchmarks configurados, aunque no aparece con resultado en la tabla publicada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible; la model card no las menciona.

## Casos de uso

- Investigación sobre poda de modelos de difusión: el checkpoint sirve para medir el impacto de la sparsity 4:10 al 40 % frente al modelo base, con evaluaciones reproducibles y pesos fijados por revisión.
- Experimentos de eficiencia en inferencia: al reducir parámetros activos, permite comparar latencia y memoria frente a Dream-v0-Instruct-7B en el mismo hardware.
- Evaluación de robustez de benchmarks: útil para estudiar cómo degradan tareas de sentido común (ARC, BoolQ, PIQA) tras poda estructurada.
- Prototipado de generación de texto por difusión: permite explorar pipelines de denoising con 512 pasos y bloques de 512 tokens en entornos de investigación.
- Estudio de matemáticas con pocos ejemplos: el resultado de tinyGSM8k (0,338) sirve como referencia para analizar el efecto de la poda en razonamiento aritmético.
- Reproducción de experimentos: el autor publica JSON crudos por benchmark con la configuración exacta, lo que facilita replicar resultados en un entorno controlado (BF16, semilla 42, MC=128, batch 32).
- Comparación con los checkpoints LLaDA y Dream Base de la misma colección, que comparten configuración de poda.

## Benchmarks y rendimiento

Resultados publicados por el autor (BF16, semilla 42, MC=128, batch 32; zero-shot salvo tinyGSM8k con 5-shot integrado; HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 24,352570 |
| ppl:wikitext2 | perplexity | 17,060884 |
| arc_challenge | acc | 0,529863 |
| arc_challenge | acc_norm | 0,575085 |
| arc_easy | acc | 0,807239 |
| arc_easy | acc_norm | 0,824495 |
| boolq | acc | 0,854434 |
| openbookqa | acc | 0,282000 |
| openbookqa | acc_norm | 0,412000 |
| piqa | acc | 0,730141 |
| piqa | acc_norm | 0,738847 |
| tinyGSM8k | exact_match (strict) | 0,338412 |
| tinyGSM8k | exact_match (flexible) | 0,338412 |
| winogrande | acc | 0,659826 |

No se han publicado en la información disponible resultados de HumanEval ni comparativas directas con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7.615.616.512 parámetros en BF16 el peso ronda los 15 GB (el repositorio ocupa 15,3 GB), por lo que se necesita al menos ese espacio más overhead de activaciones.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajaría en A100 40/80 GB, H100 o GPUs consumer de 24 GB solo con cuantización.
- Cabe en consumer GPU: no confirmado; en BF16 no cabe en RTX 4090 (24 GB) sin cuantizar, y no se documentan cuantizaciones GGUF.
- Opciones de despliegue: `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SparseGPT-40 | 7.615.616.512 (poda 40 %, patrón 4:10) | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face (31 descargas) |
| Dream-org/Dream-v0-Instruct-7B | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| LLaDA (checkpoint podado de la misma colección) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Dream Base (checkpoint podado de la misma colección) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento de las alternativas.

## Limitaciones y advertencias

- Checkpoint derivado y no oficial: publicado por un usuario (vanshnawander), no por Dream-org; conviene verificar procedencia antes de usarlo en producción.
- Poda estructurada al 40 %: implica pérdida de calidad respecto al modelo base, aunque no se publica la comparativa directa.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; habría que consultar la licencia del modelo base.
- Idiomas no disponibles: no se garantiza soporte multilingüe ni español.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas o documentos extensos.
- Requiere `trust_remote_code=True` y código personalizado, lo que añade riesgo de seguridad y dependencia de la implementación del autor.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de difusión para texto pueden presentar artefactos en generaciones largas.
- Sesgos conocidos: no documentados.
- Los resultados de benchmarks corresponden a una configuración concreta (BF16, semilla 42, 512 pasos de denoising) y pueden no trasladarse a otros ajustes de inferencia.
- Benchmarks ausentes (como HumanEval) están pendientes, no son cero.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SparseGPT-40
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- JSON de evaluaciones (relativos al repo): eval/de00cb9035d79f8d3dbd72da1acee531fd8b1b09/fcd7a3a2c0cc/ (ppl_c4.json, ppl_wikitext2.json, task_arc_challenge.json, task_arc_easy.json, task_boolq.json, task_openbookqa.json, task_piqa.json, task_tinyGSM8k.json, task_winogrande.json)
- Estadísticas de poda: pruning_statistics.json (en el repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
