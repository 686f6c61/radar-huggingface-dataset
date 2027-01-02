# Xylolabs/gemma-4-12B-it-EXL3-8.0bpw

## Resumen

`Xylolabs/gemma-4-12B-it-EXL3-8.0bpw` es una cuantización en formato EXL3 (ExLlamaV3) del modelo instructivo `google/gemma-4-12B-it`, publicada por Xylolabs. El checkpoint reduce el peso original a 8.0 bits por peso de media (6 bpw en las capas de visión "elegibles") y se distribuye en dos ficheros `safetensors` que suman 13,73 GB, pensados para cargarse directamente con TabbyAPI o el motor ExLlamaV3.

El modelo resuelve el problema de desplegar un modelo de 12B en hardware con VRAM limitada manteniendo una fidelidad alta respecto al BF16 original: la model card reporta una divergencia KL media de 0,0919 y una tasa de coincidencia top-1 del 92,22% frente a BF16 en 160 ventanas de evaluación (80 de WikiText-2, 40 de chat y 40 held-out) ejecutadas con ExLlamaV3 1.7.5 sobre una NVIDIA H200.

Es relevante para equipos que ya trabajan con la familia Gemma 4 y necesitan servir el modelo instructivo en GPUs de consumo o en servidores con presupuestos de memoria ajustados, con una licencia Apache-2.0 declarada en el repositorio. La evaluación publicada cubre únicamente texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado en formato EXL3; se carga con la librería `exllamav3` y el tag de arquitectura `gemma4_unified`. Detalles internos del modelo base no disponibles en la información proporcionada |
| Parametros totales | 6.865.821.488 parámetros según los metadatos del Hub (etiquetado comercial como 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 8.0 bits por peso de media; 6 bpw en capas de visión elegibles; etiquetado como `8-bit` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` en dos shards (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`), 13,73 GB en total |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: es una cuantización del checkpoint `google/gemma-4-12B-it` (revisión `43c9d014b2`). El artefacto resultante se almacena en formato EXL3, el esquema de cuantización de ExLlamaV3, con 8.0 bits por peso de media y un presupuesto reducido de 6 bpw para las capas de visión que el cuantizador considera elegibles. El repositorio ocupa 13,8 GB y el fichero de pesos combinado 13,731853 GB.

No se detalla en la información disponible la composición del dataset de entrenamiento del modelo base, ni si hubo fases de RLHF o DPO, ni innovaciones de decodificación especulativa. La evaluación publicada se centra en la fidelidad de la cuantización: se comparó la salida del checkpoint EXL3 con la del modelo en BF16 mediante divergencia KL y coincidencia top-1 sobre tres conjuntos (WikiText-2, chat y ventanas held-out), tal como se recoge en la sección de benchmarks.

## Capacidades

- Generación de texto conversacional en modo instructivo (`pipeline: text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base `gemma-4-12B-it`.
- Trazabilidad de evaluación en modo texto: los resultados de KL y top-1 publicados se midieron sobre texto.
- Capas de visión presentes en el modelo base, cuantizadas a 6 bpw en las capas "elegibles"; la model card advierte de que la evaluación publicada cubre solo texto, por lo que el comportamiento multimodal no está verificado en este checkpoint.
- No se documenta en la información disponible el soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni el listado de idiomas soportados.

## Casos de uso

- Atención al cliente automatizada: el modelo instructivo de 12B puede servir conversaciones multi-turno alojadas en TabbyAPI; al ocupar 13,7 GB de pesos y repartirse en dos shards, encaja en GPUs de 24 GB con cuantización EXL3, aunque la longitud de contexto real hay que validarla contra el modelo base.
- Asistente de código en local para desarrolladores: el checkpoint se carga con ExLlamaV3 y TabbyAPI, expone una API compatible con OpenAI y permite sustituir un endpoint remoto en entornos sin conectividad; la cuantización a 8 bpw preserva un 92,22% de coincidencia top-1 con BF16, un margen razonable para tareas de generación de código, siempre que se acepte la pérdida medida.
- Sustitución de un modelo BF16 en un pipeline existente de LlamaIndex o LangChain que ya use `google/gemma-4-12B-it`: al ser una cuantización del mismo checkpoint y mantener el chat template, el cambio de endpoint es directo y libera aproximadamente la mitad de memoria respecto a una ejecución en BF16.
- Evaluación comparativa de cuantizaciones: los ficheros `BENCHMARKS.md`, `accuracy-by-size.csv` y el gráfico `accuracy-kl-dark.png` del repositorio permiten usar este checkpoint como referencia para medir la degradación de EXL3 a 8 bpw frente a otras cuantizaciones del mismo modelo base.
- Prototipado de investigación sobre despliegue cuantizado: el checkpoint sirve para reproducir experimentos de KL y coincidencia top-1 frente a BF16 con ExLlamaV3 1.7.5 en GPUs de centro de datos como la H200 usada por el autor.
- Inferencia de bajo presupuesto en servidores compartidos: con 13,73 GB de pesos, el modelo puede convivir con otros servicios en una GPU de 40-80 GB, o ejecutarse en una única GPU de 24 GB con contexto corto.
- Generación de descripciones de imagen: el checkpoint conserva las capas de visión (6 bpw), pero el autor no publica evaluación multimodal, de modo que cualquier uso de visión debe validarse antes de llevarlo a producción.

## Benchmarks y rendimiento

Evaluación de fidelidad frente a BF16 realizada con ExLlamaV3 1.7.5 sobre NVIDIA H200, en 80 ventanas de WikiText-2, 40 de chat y 40 held-out:

| Cuantizacion | Ficheros | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 media |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 8.0 bpw | `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors` | 13,731853 GB | 0,083525702 | 0,142634989 | 0,049713166 | 0,091957952 | 92,2209% |

No se han publicado en la información disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,73 GB de pesos en EXL3, más caché KV y overhead de activaciones. En una GPU de 24 GB queda margen para contexto moderado; en 16 GB el contexto disponible sería muy reducido.
- GPU recomendadas: el autor midió en NVIDIA H200. Un checkpoint de este tamaño encaja también en A100 (40/80 GB), H100 y L40S; en GPUs de consumo, es viable en RTX 4090 (24 GB) con contexto corto.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (documentado en la model card con `hf download` y `./start.sh --model-name`). El formato EXL3 no es directamente utilizable por llama.cpp, Ollama o TGI, que requieren GGUF u otros formatos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información disponible solo documenta el resultado de esta cuantización, sin datos de cuantizaciones alternativas del mismo modelo base ni de otros modelos de la misma categoría.

| Modelo | Parametros | Contexto | Formato | Licencia | Datos publicados |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-EXL3-8.0bpw | 6,87 M según metadatos del Hub (etiquetado 12B) | No disponible | EXL3 / safetensors | Apache-2.0 | KL media 0,0919; top-1 92,22% |
| google/gemma-4-12B-it | No disponible | No disponible | No disponible | No disponible | Modelo base de referencia en BF16 |
| Otras cuantizaciones EXL3 del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible: KL media de 0,0919 y coincidencia top-1 del 92,22% frente a BF16, con la divergencia más alta en el conjunto de chat (KL 0,1426), precisamente el escenario de uso instructivo.
- La evaluación publicada cubre solo texto; el comportamiento multimodal (visión) no está verificado aunque el checkpoint conserve esas capas a 6 bpw.
- Sesgos conocidos: no se documentan en la información proporcionada; deben evaluarse sobre el modelo base `google/gemma-4-12B-it`.
- Riesgo de alucinación: no se publican tasas de evaluación ni mitigaciones específicas más allá de la citada fidelidad frente a BF16.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia: el repositorio declara Apache-2.0 con ficheros `LICENSE` y `NOTICE` y copyright de Jiyong Youn (hletrd) y Xylolabs Inc. (2026); conviene verificar la compatibilidad con la licencia del modelo base antes de uso comercial.
- Despliegue: el formato EXL3 solo es consumible por ExLlamaV3/TabbyAPI; quien necesite llama.cpp, Ollama, vLLM o TGI debe buscar otro checkpoint.
- Popularidad muy baja: 0 descargas y 0 likes en el momento de la consulta; el repositorio se creó el 1 de enero de 2027 y no cuenta con validación de la comunidad.
- El símbolo de parámetros de los metadatos del Hub (6.865.821.488) no concuerda con la denominación comercial "12B"; conviene verificar el modelo base antes de dimensionar el despliegue.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-8.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros citados en la model card (rutas relativas al repo): `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-kl-dark.png`, `LICENSE`, `NOTICE`
