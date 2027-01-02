# Xylolabs/Qwen3.5-9B-Base-EXL3-6.0bpw

## Resumen

Qwen3.5-9B-Base-EXL3-6.0bpw es una versión cuantizada en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. Se trata de un checkpoint de generación de texto en precisión mixta de 6 bits por peso (6.0 bpw), pensado para cargarse con TabbyAPI o el motor ExLlamaV3 y reducir el espacio en disco y la VRAM frente al modelo original en BF16. El repositorio ocupa 8,7 GB y contiene los pesos en dos ficheros safetensors.

El modelo subyacente pertenece a la familia Qwen3.5 de 9B parámetros y conserva las capacidades del base original: generación de texto, conversación y razonamiento. La cuantización afecta únicamente a los pesos; el tokenizador, la arquitectura y la ventana de contexto son las del modelo base. Según los metadatos del Hub, el checkpoint suma 4.344.958.336 parámetros almacenados, y la model card indica que las capas de visión elegibles también se cuantizan a 6 bpw.

Es relevante para desarrolladores que quieran desplegar un modelo de ~9B en GPUs de consumo o de gama media con pérdida de calidad mínima: la propia model card reporta una divergencia KL media de 0,000986 frente al BF16 y un acuerdo top-1 del 98,37 %. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B-Base; cuantización EXL3) |
| Parametros totales | 9B en el modelo base; 4.344.958.336 parametros en el checkpoint cuantizado (metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (6.0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3), 2 ficheros de shard |

## Arquitectura y entrenamiento

La ficha disponible no describe la arquitectura interna del modelo base Qwen3.5-9B-Base: no se especifica si es un transformer denso, híbrido ni cuántos parámetros activos tiene. Lo que sí es explícito es la relación con el modelo origen: es una cuantización del checkpoint `Qwen/Qwen3.5-9B-Base` (revisión `68c46c4b34`) realizada con ExLlamaV3, con 6,0 bpw en todos los pesos y también en las capas de visión elegibles.

En cuanto al proceso de cuantización, la model card documenta una evaluación ejecutada con ExLlamaV3 1.7.5 sobre una NVIDIA H200 con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, midiendo divergencia KL y acuerdo top-1 frente al modelo en BF16. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si el modelo base se entrenó con RLHF o DPO.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Herencia de las capacidades del modelo base Qwen3.5-9B-Base, sin detalle adicional en la información disponible.
- Capas de visión cuantizadas a 6 bpw, lo que sugiere soporte multimodal en el modelo base; el alcance exacto de la visión no está documentado en la ficha.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes en varios pasos: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (*thinking*) y otras capacidades especiales: no disponible.

## Casos de uso

- Servicio autoalojado de chat con TabbyAPI: el checkpoint está empaquetado para la carpeta `models` de TabbyAPI y se arranca con `./start.sh --model-name Qwen3.5-9B-Base-EXL3-6.0bpw`, por lo que es una ruta directa para desplegar una API compatible con OpenAI en una máquina con GPU.
- Inferencia en GPUs de gama de consumo alta: al ocupar 8,69 GB en disco a 6,0 bpw, el modelo es viable en una RTX 4090 de 24 GB o similares, donde una versión BF16 de 9B no cabría con comodidad.
- Generación de texto asistida con requisitos de tempo real: ExLlamaV3 está optimizado para inferencia de baja latencia en GPUs NVIDIA, lo que encaja en aplicaciones interactivas.
- Prototipado de aplicaciones conversacionales con calidad cercana al BF16: con un acuerdo top-1 del 98,37 % y una KL media de 0,000986, es una opción razonable para pruebas de producto antes de comprar hardware mayor.
- Evaluación de pipelines de cuantización: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para equipos que comparen variantes de bpw sobre el mismo modelo.
- Aplicaciones con visión (si el modelo base la soporta): al cuantizar explícitamente las capas de visión, el checkpoint se ha preparado para cargas multimodales, aunque el detalle funcional no está documentado.
- Investigación reproducible: la combinación de licencia Apache-2.0, base pública y métricas KL/top-1 publicadas permite reproducir resultados de cuantización de forma verificable.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 obtenidas con ExLlamaV3 1.7.5 sobre una NVIDIA H200:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 6.0 bpw | 8,690170 GB | 0,000762187 | 0,001067567 | 0,001128410 | 0,000986055 | 98,3732 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,69 GB; contando caché KV y sobrecarga del motor, se puede prever un consumo en torno a 10-12 GB en función de la longitud de contexto y del batch, aunque ese margen no está documentado.
- GPU recomendadas: la evaluación de la model card se ejecutó en NVIDIA H200; también es apta para GPUs NVIDIA con >= 12-16 GB de VRAM.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080/4080 Super (16 GB) y RTX 3090 (24 GB); encaja justo en tarjetas de 12 GB solo con contextos cortos.
- Despliegue: los pesos usan la librería `exllamav3` y se distribuyen para TabbyAPI; no se mencionan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; la card solo informa de la plataforma de evaluación (ExLlamaV3 1.7.5 en H200).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Metrica de cuantizacion | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-EXL3-6.0bpw | 9B base (4.344.958.336 en el checkpoint) | EXL3 / safetensors, 8,69 GB | no disponible | Mean KL 0,000986; top-1 98,37 % | Apache-2.0 |
| Qwen/Qwen3.5-9B-Base (BF16) | 9B | safetensors | no disponible | Referencia (KL 0) | Apache-2.0 |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 9B | distintos | no disponible | no disponible | Apache-2.0 |

No se han identificado en la información proporcionada otros modelos cuantizados comparables con datos verificables; la comparación detallada queda limitada al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la ficha; las métricas publicadas son únicamente de fidelidad a BF16, no de calidad factológica.
- Idioma: no se documentan los idiomas soportados.
- Contexto: la longitud máxima de contexto del modelo base no se especifica en la card.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio, que atribuye la titularidad a Jiyong Youn (hletrd) y Xylolabs Inc. en 2026.
- Compatibilidad de formato: EXL3 es específico de ExLlamaV3 y TabbyAPI; no es cargable directamente en motores que no soporten EXL3 (por ejemplo, vLLM o llama.cpp) sin convertir previamente.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria pública.
- Metadatos inconsistentes: el campo de parámetros del Hub (4.344.958.336) no coincide con la nomenclatura del modelo base (9B); conviene verificarlo con el config del modelo antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/tree/68c46c4b3498877f3ef123c856ecfde50c39f404
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de referencia de la cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado citado en la card: BENCHMARKS.md (sin URL pública confirmada)
- CSV de exactitud citado en la card: accuracy-by-size.csv (sin URL pública confirmada)
