# SIDBAD/llm8-medical-qa-gguf

## Resumen

LLM8 es una colección de modelos cuantizados en formato GGUF diseñados para responder preguntas biomédicas de tipo PubMedQA (sí/no/tal vez) a partir de un abstract, en entornos con recursos limitados y sin conexión. Lo publica el autor SIDBAD (repositorio GitHub `Sidbad12/LLM8`) como material suplementario de un artículo en MethodsX titulado *A lightweight edge-deployable language model for offline biomedical question answering in resource-constrained settings* (Aeron, Badjate, Barhatte, Jadhav).

Los archivos derivan de dos modelos base: Qwen3.5-0.8B-Base (ajustado con LoRA, con un objetivo tipo "probe") y DistilGPT-2, ambos destilados a partir de etiquetas generadas por Llama-3.1-8B-Instruct. El repositorio ocupa 1,5 GB y contiene cuatro archivos GGUF con cuantizaciones Q8_0 y Q4_K_M, orientados a ejecución en CPU con llama.cpp.

Su relevancia radica en la combinación de tamaño mínimo (81,9 millones de parámetros en los pesos completos según metadatos del Hub), despliegue offline en dispositivos edge y una precisión reportada del 75,8 % en el conjunto de test oficial de PubMedQA (500 ítems) para la variante Qwen3.5-0.8B en Q8_0. Es un modelo de investigación, no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B-Base y DistilGPT-2) |
| Parametros totales | 81.912.576 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Mixta: Qwen3.5-0.8B (licencia del modelo base, pendiente de verificar), DistilGPT-2 Apache-2.0; uso solo de investigacion |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los modelos son ajustes de tipo LoRA sobre Qwen3.5-0.8B-Base (semilla 3407) y sobre DistilGPT-2, destilados usando etiquetas producidas por Llama-3.1-8B-Instruct como profesor. El entrenamiento se realiza sobre el dataset PubMedQA, cuyo uso queda sujeto a la licencia del propio dataset.

La inferencia no se basa en generación de texto libre: la etiqueta se obtiene leyendo las probabilidades de los tokens ` yes`, ` no` y ` maybe` tras el prompt. El formato de prompt y el código de scoring están en `edge/edge_bench.py` del repositorio de GitHub. Las ejecuciones reportadas se hicieron con llama.cpp (commit `5e2a182`), solo en CPU y con `--cache-ram 0`. Se reporta un archivo únicamente si su respuesta coincide con la del modelo sin cuantizar en al menos el 95 % de los ítems de test.

## Capacidades

- Clasificación de preguntas biomédicas de tipo PubMedQA en tres clases: sí, no y tal vez, a partir de un abstract.
- Inferencia offline en dispositivos edge (CPU, sin GPU), pensada para entornos con recursos limitados.
- Ejecución mediante llama.cpp en formato GGUF.
- Soporte de cuantización Q8_0 y Q4_K_M con pérdida de precisión controlada.
- No se documentan capacidades de generación libre, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Triaje documental en investigación biomédica: dado un abstract y una pregunta de tipo PubMedQA, el modelo devuelve una etiqueta sí/no/tal vez útil para filtrar candidatos antes de revisión humana.
- Despliegue en entornos sin conectividad: el formato GGUF y la ejecución solo en CPU permiten usar el modelo en portátiles, Raspberry Pi o dispositivos edge sin acceso a la nube.
- Anotación asistida de datasets: como clasificador preliminar para preetiquetar pares pregunta-abstract que luego se validan manualmente.
- Prototipado de asistentes clínicos de bajo coste en fase de investigación, siempre con supervisión humana y sin uso en atención al paciente.
- Evaluación comparativa de cuantizaciones: los archivos Q8_0 y Q4_K_M permiten medir el impacto de la cuantización en precisión sobre PubMedQA.
- Docencia y reproducción de experimentos: el código y los resultados están publicados en GitHub y Zenodo con DOI, lo que facilita replicar el pipeline de destilación y evaluación.

## Benchmarks y rendimiento

Precisión en el conjunto de test oficial de PubMedQA (500 ítems, Tabla 5 del artículo):

| Archivo | Modelo base | Formato | Tamano (MiB) | Precision PubMedQA |
|---|---|---|---|---|
| `qwen35_08b_probe-Q8_0.gguf` | Qwen3.5-0.8B-Base (LoRA) | Q8_0 | 774,2 | 75,8 % |
| `qwen35_08b_probe-Q4_K_M.gguf` | Qwen3.5-0.8B-Base (LoRA) | Q4_K_M | 509,9 | 75,4 % |
| `distilgpt2_student-Q8_0.gguf` | DistilGPT-2 | Q8_0 | 87,1 | 67,0 % |
| `distilgpt2_student-Q4_K_M.gguf` | DistilGPT-2 | Q4_K_M | 59,9 | 66,0 % |

La model card indica que el archivo DistilGPT-2 Q4_K_M obtuvo un 90,6 % de coincidencia con el modelo sin cuantizar (por debajo del umbral del 95 %) y que el Qwen Q4_K_M falló esa comprobación en la CPU ARM de un teléfono. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de archivo, los GGUF van de 59,9 MiB (DistilGPT-2 Q4_K_M) a 774,2 MiB (Qwen3.5-0.8B Q8_0), por lo que caben en cualquier GPU consumer moderna con margen amplio.
- GPU recomendadas: no se especifican; el artículo reporta ejecuciones solo en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1-2 GB de VRAM libre (RTX 3060, RTX 4090, etc.), aunque el diseño apunta a CPU.
- Opciones de despliegue: llama.cpp (commit `5e2a182` en las pruebas reportadas), con `--cache-ram 0`; compatible con el ecosistema GGUF (Ollama, llama-cpp-python, etc. no verificados explícitamente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM8 Qwen3.5-0.8B Q8_0 | 81,9 M (metadatos Hub) | No disponible | 75,8 % | Mixta, solo investigacion | Hugging Face (GGUF) |
| LLM8 DistilGPT-2 Q8_0 | 81,9 M (metadatos Hub) | No disponible | 67,0 % | Apache-2.0 (base) | Hugging Face (GGUF) |
| Qwen3.5-0.8B-Base | ~0,8 B | No disponible | No disponible | Licencia Qwen3.5 | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens (estandar) | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos biomédicos especializados en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico ni está validado para uso clínico; no debe emplearse en atención al paciente.
- Tasa de error aproximada de una pregunta de cada cuatro en PubMedQA.
- El modelo rara vez responde "tal vez", lo que sesga la distribución de etiquetas hacia sí/no.
- Solo soporta inglés y tareas de clasificación sí/no/tal vez; no es un generador de texto general.
- La licencia es mixta y el texto de la licencia de Qwen3.5-0.8B está pendiente de verificar según la propia model card; el uso comercial no está autorizado de forma clara.
- El archivo DistilGPT-2 Q4_K_M no supera el umbral de fidelidad del 95 % frente al modelo sin cuantizar.
- El archivo Qwen Q4_K_M falló la comprobación de fidelidad en CPU ARM de teléfono según el artículo.
- Riesgo de alucinación no evaluado fuera del dominio PubMedQA; el método de scoring por probabilidades de tokens reduce la generación libre pero no elimina errores de clasificación.
- Los datos de entrenamiento (PubMedQA) están sujetos a la licencia del propio dataset.

## Enlaces

- Hugging Face: https://huggingface.co/SIDBAD/llm8-medical-qa-gguf
- Repositorio GitHub (codigo y resultados): https://github.com/Sidbad12/LLM8
- Archivo Zenodo (DOI): https://doi.org/10.5281/zenodo.25368526
- Enlace de licencia indicado en la model card: https://github.com/Sidbad12/LLM8
