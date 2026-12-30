# Xylolabs/granite-4.2-30b-MLX-4bit

## Resumen

Xylolabs/granite-4.2-30b-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo ibm-granite/granite-4.2-30b de IBM, empaquetada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El objetivo es reducir el modelo original de aproximadamente 30.000 millones de parametros a un tamano de repositorio de 21,5 GB, de modo que pueda inferirse en Mac con memoria unificada desde 36 GB.

El paquete emplea cuantizacion mixta affine con grupos de 64 (combinacion de 4, 6 y 8 bits, con normas, escalas y sesgos en BF16) y una calibracion OBS. Frente a la referencia BF16, el autor reporta una divergencia KL media de 0,05366 en WikiText-2 y un 90,90% de acuerdo top-1, frente a 0,00431 de KL y 97,45% del paquete de 8 bits del mismo autor.

Su relevancia es practica: permite ejecutar un modelo de la familia Granite 4 en equipos Apple sin GPU dedicada, con contexto declarado de 32K, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: ibm-granite/granite-4.2-30b) |
| Parametros totales | No disponible (el recuento de parametros del repo figura sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits; esquema mixto 4-bit/6-bit/8-bit affine, grupo g=64, normas, escalas y sesgos en BF16; calibracion OBS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura, datos de entrenamiento ni proceso de alineamiento (RLHF, DPO u otros) en la informacion proporcionada. El modelo base es ibm-granite/granite-4.2-30b (commit 9e668ce1), y esta publicacion es su version cuantizada, no un reentrenamiento.

La innovacion especifica de este paquete es el metodo de cuantizacion: cuantizacion mixta que asigna 4, 6 u 8 bits por capa o bloque con grupos de 64, calibracion OBS y mantiene normas, escalas y sesgos en BF16. El autor declara sus metricas de fidelidad frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 21,52 GB | 0,05366 | 90,90% | 0,03196 | 93,08% |
| Xylolabs MLX 8-bit | 31,11 GB | 0,00431 | 97,45% | 0,00272 | 97,95% |

## Capacidades

- Generacion de texto y modalidad conversacional (pipeline_tag: text-generation, etiqueta conversational).
- Razonamiento, codigo y matematicas: no se documentan capacidades concretas en la informacion proporcionada; deben verificarse sobre el modelo base ibm-granite/granite-4.2-30b.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Vision o audio: no disponible; el pipeline declarado es text-generation.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con 36-128 GB de memoria unificada: el paquete esta dimensionado para cargarse en MacBook Pro, Mac mini y Mac Studio con mlx-lm, manteniendo un contexto de 32K.
- Prototipado y evaluacion offline en portatiles Apple: permite probar prompts, plantillas y cadenas de generacion sobre un modelo de ~30B sin conectividad ni gasto en GPU en la nube.
- Generacion de texto y asistencia conversacional en aplicaciones de escritorio: la etiqueta conversational y el pipeline text-generation lo orientan a chat de multiples turnos dentro de la ventana de 32K.
- Automatizacion con agentes de codigo: el autor proporciona un prompt listo para que un agente de codigo instale y ejecute el modelo con mlx-lm, util para validar flujos de desarrollo asistido en local.
- Comparacion de fidelidad de cuantizacion: sirve como caso de estudio reproducible para medir degradacion (KL y acuerdo top-1) frente a BF16 y frente a la variante de 8 bits.
- Servicio interno de bajo volumen en Mac Studio: al no requerir GPU dedicada, encaja en despliegues internos de poca concurrencia donde la latencia no es critica.
- Generacion de contenido en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base facilita su uso comercial, sujeto a verificacion por parte del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Las unicas metricas declaradas son las de fidelidad de cuantizacion de la tabla anterior.

## Requisitos de hardware

- Memoria unificada: el autor indica compatibilidad con Mac de 36, 48, 64, 128 y 256 GB para el paquete de 4 bits con contexto de 32K.
- Tamano en disco del repositorio: 21,5 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica de forma directa, porque el formato MLX esta orientado a Apple Silicon; no hay datos de conversion a otros formatos en la informacion proporcionada.
- Despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-4bit --prompt "Hello"`), con `pip install -U mlx-lm`. No se documentan opciones para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Variante de mayor precision para quien pueda asumirla: Xylolabs/granite-4.2-30b-MLX-8bit, de 31,11 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Fidelidad (WikiText-2) | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-4bit | No disponible | 4 bits (mixto 4/6/8 affine) | 21,52 GB | KL 0,05366; top-1 90,90% | 32K | Apache 2.0 | MLX / Apple Silicon |
| Xylolabs/granite-4.2-30b-MLX-8bit | No disponible | 8 bits | 31,11 GB | KL 0,00431; top-1 97,45% | No disponible | Apache 2.0 | MLX / Apple Silicon |
| ibm-granite/granite-4.2-30b | No disponible | BF16 (referencia) | No disponible | Referencia | No disponible | No disponible en la informacion proporcionada | General |

Los datos de parametros, contexto y licencia de otros modelos comparables no estan disponibles mas alla de la familia Granite 4.2.

## Limitaciones y advertencias

- La degradacion de cuantizacion es medible: el KL frente a BF16 se situa en 0,05366 en WikiText-2 (frente a 0,00431 en la variante de 8 bits), con un 90,90% de acuerdo top-1; en tareas sensibles a la precision conviene validar las salidas o usar la variante de 8 bits.
- Las metricas de fidelidad las publica el propio cuantizador; no hay evaluacion independiente en la informacion disponible.
- El recuento de parametros del repositorio figura sin verificar por la plataforma; no deben inferirse tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion; deberan evaluarse sobre el modelo base.
- Compatibilidad limitada a Apple Silicon y mlx-lm; no se documentan formatos GGUF ni despliegue en servidores con GPU NVIDIA.
- Contexto practico de 32K segun el autor; superarlo no esta soportado por los datos disponibles.
- La licencia Apache 2.0 consta en la etiqueta del repositorio, pero no se incluye el texto de licencia ni informacion sobre el modelo base en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante de 8 bits: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit/blob/main/BENCHMARKS.md
