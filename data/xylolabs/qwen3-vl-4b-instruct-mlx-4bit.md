# Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen (Alibaba) y redistribuido por Xylolabs para su ejecucion en Apple silicon mediante la libreria mlx-lm. El modelo base es un transformer de tipo vision-language que recibe imagen y texto y genera texto, orientado a tareas conversacionales y de comprension visual.

La relevancia de esta variante concreta es practica: reduce el peso de los pesos a 2.318 GB (frente a los aproximadamente 8 GB en BF16 del modelo original de 4B parametros), lo que permite ejecutar un modelo vision-language de 4B con 32K tokens de contexto en portatiles y equipos Mac con memoria unificada moderada. Xylolabs reporta que su build de 4 bits es un 25% mas pequeno que el build de 4 bits de otro publicador y con menor divergencia KL respecto a BF16 en tres conjuntos de texto.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para inferencia local en Apple silicon, no para despliegue en GPU NVIDIA convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), familia Qwen3-VL; cuantizacion MLX |
| Parametros totales | 4B (segun el modelo base Qwen/Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 4 bits (MLX, por debajo de 4.5 bpw); el autor publica tambien builds de 3, 6 y 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx / mlx-lm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen3-VL-4B-Instruct, un transformer multimodal de 4B parametros que procesa imagenes y texto para generar respuestas de texto. La cuantizacion se ha realizado para MLX, el framework de Apple para machine learning en Apple silicon, y se distribuye como pesos safetensors compatibles con mlx-lm. La model card no detalla el metodo de cuantizacion exacto (por ejemplo, calibracion, grupo de cuantizacion o clipping), solo indica que los builds de 3 y 4 bits quedan por debajo de 4.5 bits por peso (bpw).

El autor reporta metricas de fidelidad frente al modelo en BF16 sobre WikiText-2, chat y prosa reservada: el build de 4 bits obtiene una divergencia KL media de 0.0561 y una tasa de acuerdo Top-1 del 88.6%, frente a 0.0929 / 87.5% del build de 3 bits y 0.0030 / 97.7% del de 6 bits. No se proporcionan datos sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e imagen-texto-a-texto (pipeline image-text-to-text): describe, responde preguntas y razona sobre imagenes acompanadas de instrucciones en texto.
- Conversacion multi-turno en formato chat, con 32K tokens de contexto.
- Comprension visual: lectura de imagenes, extraccion de informacion y respuesta a preguntas visuales, heredada del modelo base Qwen3-VL-4B-Instruct.
- Razonamiento y generacion de texto en general, en la medida cubierta por el modelo base de 4B.
- No se documenta en la model card soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de audio; cualquier capacidad de ese tipo dependeria del modelo base y no se confirma en la informacion disponible.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo multimodal en un MacBook con Apple silicon usando mlx-lm, sin necesidad de GPU dedicada, gracias a los 2.318 GB de pesos en memoria.
- Prototipado de aplicaciones de comprension visual en escritorio: asistentes que analizan capturas de pantalla, fotografias o documentos escaneados y responden preguntas, aprovechando el contexto de 32K tokens para incluir instrucciones e historial largos.
- Automatizacion de extraccion de informacion sobre imagenes: procesar lotes de capturas o documentos y generar descripciones o campos estructurados, con la cuantizacion de 4 bits como compromiso entre calidad y huella de memoria.
- Asistentes conversacionales con entrada visual en local: chat con contexto de 32K tokens para soportar conversaciones largas con varias imagenes intercaladas.
- Evaluacion comparativa de cuantizaciones: usar los builds de 3, 4, 6 y 8 bits publicados por el mismo autor para medir el impacto de la precision en tareas reales (KL y Top-1) antes de elegir una version en produccion.
- Entornos con restricciones de memoria unificada: equipos Mac con 8-16 GB de RAM unificada donde un build BF16 de 4B no cabe comodamente, pero un build de 4 bits de 2.318 GB si.
- Desarrollo offline y privado: el modelo puede ejecutarse sin conexion una vez descargado, apto para procesar imagenes y texto sensibles en local bajo licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a BF16:

| Build | Tamano (GB) | Mean KL | Mean Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 2.061 | 0.0929 | 87.5% |
| Xylolabs MLX 4-bit | 2.318 | 0.0561 | 88.6% |
| Xylolabs MLX 6-bit | 3.437 | 0.0030 | 97.7% |
| Xylolabs MLX 8-bit | 4.274 | 0.0026 | 98.0% |

Las metricas se calculan sobre WikiText-2, chat y prosa reservada, con KL menor indicando mayor cercania a BF16 y Top-1 como acuerdo en el token mas probable.

## Requisitos de hardware

- Plataforma: Apple silicon (M1 en adelante) con mlx-lm; los pesos MLX no estan soportados en GPU NVIDIA/AMD de forma directa.
- Memoria: los pesos ocupan 2.318 GB de memoria unificada; para el contexto de 32K tokens y la cache KV hay que reservar memoria adicional, no cuantificada en la informacion disponible.
- GPU compatibles: GPUs integradas de Apple silicon (M-series); no se indica compatibilidad con A100, H100, RTX 4090 ni otras GPU dedicadas.
- Cabe en equipos consumer con Apple silicon: si, en Macs con 8 GB o mas de memoria unificada para contextos cortos; 16 GB o mas para contextos largos y trabajo multiaplicacion.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate` y API de mlx-lm). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia |
|---|---|---|---|---|
| Xylolabs Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 32K | MLX 4 bits, Apple silicon | Apache 2.0 |
| Xylolabs Qwen3-VL-4B-Instruct-MLX-6bit | 4B | 32K | MLX 6 bits, 3.437 GB | Apache 2.0 |
| Xylolabs Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 32K | MLX 8 bits, 4.274 GB | Apache 2.0 |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible en la informacion | BF16, safetensors | Apache 2.0 |

Respecto a los builds del mismo autor, el 4-bit es el punto medio: 2.318 GB y KL 0.0561 frente a los 2.061 GB / 0.0929 del 3-bit y los 3.437 GB / 0.0030 del 6-bit. Frente a otros modelos de 4B multimodales no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 4B parametros cuantizado a 4 bits, la calidad degrada respecto al BF16 original: el autor reporta KL medio de 0.0561 y solo 88.6% de acuerdo Top-1 frente a BF16.
- La cuantizacion a 4 bits puede empeorar tareas sensibles a precision (matematicas, codigo, detalles finos en imagenes); el propio autor indica que a partir de 6 bits se reduce la KL a 0.0030.
- Los pesos MLX estan atados a Apple silicon y mlx-lm; no son portables a vLLM, llama.cpp ni a GPUs NVIDIA sin conversion y, previsiblemente, con perdida de caracteristicas multiformes.
- La model card no detalla sesgos conocidos, idiomas soportados ni riesgos de alucinacion; estos dependen del modelo base Qwen3-VL-4B-Instruct y deben evaluarse por separado.
- No se documentan soporte de tool calling, agentes ni herramientas externas en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, se recomienda verificar las condiciones del modelo base y del framework MLX (licencia MIT) antes de desplegar en produccion.
- Los builds de 3 y 4 bits pueden presentar artefactos en generaciones largas o con imagenes complejas; conviene fijar evaluaciones propias sobre el caso de uso real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-4bit/
- Repositorio del metodo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx-lm
- Build 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Build 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Build 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
