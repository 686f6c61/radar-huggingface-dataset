# Xylolabs/Qwen3.5-2B-EXL3-5.0bpw

## Resumen

Qwen3.5-2B-EXL3-5.0bpw es una cuantización en formato EXL3 de 5,0 bits por peso del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs el 1 de enero de 2027. El modelo está pensado para su uso con ExLlamaV3 (librería `exllamav3`) y el servidor TabbyAPI, de modo que pueda ejecutarse en GPUs de consumo y de centro de datos con un coste de VRAM reducido respecto al checkpoint BF16 original.

El artefacto pesa 2,698 GB en `model.safetensors` y conserva capacidades conversacionales y de generación de texto del modelo base. Según la model card, las capas de visión elegibles se cuantizan a 6 bits por peso (bpw), lo que indica que el modelo base incorpora capacidad multimodal. La cuantización reporta una divergencia KL media de 0,006993605 y un acuerdo top-1 del 95,5908 % frente al modelo BF16 en las ventanas evaluadas.

Es relevante ahora porque permite desplegar un modelo de 2B con contexto conversacional en un espacio de aproximadamente 2,7 GB, lo que lo hace apto para entornos de inferencia con memoria muy restringida sin renunciar del todo a la fidelidad numérica del modelo original. Existen además consideraciones prácticas: la ficha del Hub publica 0 descargas y 0 likes, y los metadatos no declaran idiomas soportados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; no se detalla en la información disponible) |
| Parámetros totales | 1.349.063.488 (metadatos del Hub, pesos completos del modelo base) |
| Parámetros activos | No es un modelo MoE según la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 5,0 bpw (pesos principales) y 6 bpw en capas de visión elegibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |
| Tamaño del checkpoint | 2,698333 GB (`model.safetensors`) |
| Modelo base | Qwen/Qwen3.5-2B (revisión `15852e8c16`) |
| Pipeline | text-generation |
| Librería de inferencia | exllamav3 |
| Fecha de publicación | 2027-01-01 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-2B (tipo de atención, composición de capas, etc.). Lo que sí se documenta es el proceso de cuantización posterior aplicado por Xylolabs: se generan pesos EXL3 con una tasa nominal de 5,0 bits por peso para el cuerpo del modelo, elevando a 6 bpw las capas de visión consideradas elegibles. El autor no detalla el método de cuantización (por ejemplo, si es GPTQ, AWQ o una variante propia), aunque las etiquetas del repositorio incluyen `exl3`, `exllamav3` y `quantized`.

La evaluación de fidelidad se realizó con ExLlamaV3 1.7.5 sobre una GPU NVIDIA H200, utilizando 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas reservadas (held-out). Se midió la divergencia KL y el acuerdo top-1 frente a BF16. No se describen en la información proporcionada datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo base ni detalles de la innovación técnica más allá de la propia cuantización EXL3.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`).
- Capacidad multimodada con capas de visión, dado que la model card menciona capas de visión elegibles cuantizadas a 6 bpw; el modelo base Qwen3.5-2B se infiere como multimodal, aunque no se detallan las tareas concretas (VQA, OCR, etc.).
- No se documentan capacidades explícitas de tool calling, function calling, razonamiento multi-paso ni modo pensamiento en la información disponible.
- Razonamiento y matemáticas: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el Hub no declara idiomas).
- No se mencionan capacidades de generación de código, audio ni agentes en la model card.

## Casos de uso

- Inferencia local en GPU de consumo: al ocupar 2,698 GB el checkpoint en EXL3, el modelo puede cargarse en GPUs con 8 GB o menos de VRAM, lo que permite desplegar generación de texto en equipos de escritorio con TabbyAPI y ExLlamaV3.
- Servidores de chat con memoria muy limitada: su reducido tamaño permite coexistir con otros servicios en la misma GPU, útil en entornos de desarrollo y pruebas donde la memoria escasea.
- Prototipado rápido de asistentes conversacionales: el formato EXL3 y la compatibilidad con TabbyAPI permiten levantar un endpoint OpenAI-compatible con un único comando (`hf download` más `./start.sh`).
- Evaluación de calidad de cuantización: investigadores pueden reproducir el benchmark de divergencia KL y acuerdo top-1 frente a BF16 usando los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` incluidos en el repositorio.
- Aplicaciones de visión a baja precisión: las capas de visión cuantizadas a 6 bpw permiten explorar tareas de imagen-texto en entornos con memoria reducida, siempre que el modelo base soporte esas tareas.
- Despliegue en entornos aislados sin acceso a la nube: al ser un checkpoint autónomo de 2,7 GB con licencia Apache-2.0, puede distribuirse y ejecutarse en infraestructura propia con fines comerciales o de investigación.
- Integración en pipelines de CI para pruebas de inferencia: el tamaño reducido y la licencia permisiva facilitan incluirlo en pruebas automatizadas de generación de texto en entornos controlados.

## Benchmarks y rendimiento

La única evaluación publicada en la información disponible es la de fidelidad frente a BF16, ejecutada con ExLlamaV3 1.7.5 sobre una NVIDIA H200:

| Cuantización | Fichero | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5.0 bpw | `model.safetensors` | 2,698333 GB | 0,005285526 | 0,008923600 | 0,006771690 | 0,006993605 | 95,5908 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,698 GB en disco; en ejecución hay que añadir el contexto KV y los buffers de ExLlamaV3, por lo que se estima un uso de VRAM del orden de 3 a 4 GB con contextos moderados (no se publica una cifra exacta).
- GPU recomendadas: cualquier GPU NVIDIA con soporte de ExLlamaV3; el autor ha validado en una NVIDIA H200, pero el tamaño permite GPUs mucho menores.
- Cabe en GPU de consumo: sí, cabe con holgura en GPUs de 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) según la estimación anterior; no se confirma en la información disponible el soporte concreto por modelo.
- Opciones de despliegue: TabbyAPI (vía ExLlamaV3), que es el método documentado por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; no se publican medidas de rendimiento por token/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-EXL3-5.0bpw | 1.349.063.488 (base) | No disponible | KL media 0,006993605, top-1 95,5908 % vs BF16 (H200, ExLlamaV3 1.7.5) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base BF16) | 1.349.063.488 | No disponible | N/A (modelo de referencia) | No disponible en la información proporcionada | Hugging Face (revisión `15852e8c16`) |
| Otras cuantizaciones de Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La información disponible no identifica otros modelos comparables de la misma categoría (cuantizaciones EXL3 de 2B), por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos del modelo base ni de la cuantización en la información disponible; deben asumirse los sesgos inherentes al dataset de entrenamiento del modelo Qwen3.5-2B, que no se describe.
- Riesgo de alucinación: como cualquier modelo de 2B parámetros, está sujeto a alucinaciones; no hay evaluaciones de veracidad publicadas.
- Pérdida de precisión por cuantización: la divergencia KL media de 0,006993605 y el acuerdo top-1 del 95,5908 % implican una degradación no nula frente a BF16; conviene validar en la tarea concreta antes de usar en producción.
- Limitaciones de contexto e idioma: no se declara longitud de contexto ni idiomas soportados, lo que impide garantizar su comportamiento en lenguas distintas del inglés o del chino sin pruebas propias.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor incluye un fichero `NOTICE` y referencia a copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; deben revisarse las atribuciones exigidas.
- Dependencia de ExLlamaV3: el checkpoint solo es utilizable con la librería `exllamav3` (y, según el autor, TabbyAPI); no es directamente compatible con frameworks como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Madurez del artefacto: publicado el 2027-01-01 con 0 descargas y 0 likes, sin validación de la comunidad; conviene revisar el fichero de benchmarks incluido antes de confiar en las métricas.
- La evaluación de fidelidad se realizó en una H200; el comportamiento numérico en GPUs de consumo (que pueden usar kernels distintos) no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- TabbyAPI (servidor compatible con ExLlamaV3): https://github.com/theroyallab/tabbyAPI
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark incluidos en el repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (en la raíz del repositorio de Hugging Face)
- Licencia y avisos: `LICENSE` y `NOTICE` (en la raíz del repositorio de Hugging Face)
