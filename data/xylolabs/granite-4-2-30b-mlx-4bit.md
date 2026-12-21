# Xylolabs/granite-4.2-30b-MLX-4bit

## Resumen

`Xylolabs/granite-4.2-30b-MLX-4bit` es una cuantizacion en 4 bits para Apple MLX del modelo `ibm-granite/granite-4.2-30b` de IBM. El modelo base es un transformer de 30.000 millones de parametros orientado a generacion de texto y conversacion, publicado bajo licencia Apache 2.0. Xylolabs aplica una cuantizacion mixta con calibracion Hessian OBS (4, 6 y 8 bits segun la capa, con escalas y sesgos en BF16) para reducir el peso a 21,52 GB manteniendo una divergencia KL media de 0,0537 y una tasa de coincidencia top-1 del 90,90 % frente a la referencia BF16 en WikiText-2.

La relevancia practica de esta ficha es que permite ejecutar un modelo de 30B en Macs con memoria unificada de 36 GB o superior, algo imposible con los pesos BF16 originales. Es un artefacto de inferencia, no un modelo entrenado desde cero: no se dispone de informacion sobre los datos de entrenamiento ni sobre las capacidades especificas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `ibm-granite/granite-4.2-30b`; detalles no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta: 4-bit/6-bit/8-bit con cuantizacion affine g=64 y normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del modelo `ibm-granite/granite-4.2-30b` (revision `9e668ce1`). La model card no describe la arquitectura interna del modelo base: no se indica si es un transformer denso o MoE, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica documentada es el metodo de cuantizacion: calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y grupo affine de 64, manteniendo normas, escalas y sesgos en BF16. Se reporta una divergencia KL media de 0,053661 y una coincidencia top-1 del 90,90 % en WikiText-2, y 0,031955 / 93,08 % en un conjunto de prosa reservado, frente a la referencia BF16. La variante de 8 bits del mismo autor obtiene 0,004315 / 97,45 % en WikiText-2 y 0,002718 / 97,95 % en el conjunto reservado, a cambio de 31,11 GB.

## Capacidades

- Generacion de texto en formato conversacional (pipeline `text-generation`, etiqueta `conversational`).
- No se documentan en la informacion disponible capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue ni lista de idiomas.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- La unica capacidad verificable es la ejecucion de inferencia local en Apple Silicon mediante `mlx_lm`.

## Casos de uso

- Inferencia local en MacBook Pro con 36 GB de memoria unificada: el modelo cabe en 21,52 GB de pesos y admite 32K de contexto, lo que permite ejecutar un 30B en un portatil sin GPU dedicada.
- Prototipado de asistentes conversacionales en estaciones de trabajo Mac: la etiqueta `conversational` y el pipeline de generacion de texto permiten montar un chat local con `mlx_lm.generate` sin infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, por lo que el artefacto sirve como referencia para medir la perdida de calidad de una cuantizacion 4-bit mixta frente a la variante 8-bit.
- Procesamiento de documentos largos en local: con 32K de contexto se pueden resumir o analizar documentos que no caben en ventanas de 4K u 8K, siempre que el hardware tenga al menos 36 GB.
- Desarrollo de pipelines offline en entornos sin conectividad: al ser un modelo Apache 2.0 ejecutable con MLX, se puede integrar en flujos de trabajo locales sin depender de APIs externas.
- Base para ajuste fino o destilacion en Apple Silicon: los pesos en safetensors MLX permiten cargar el modelo con `mlx-lm` para experimentacion, aunque no se documenta soporte de entrenamiento en esta ficha.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 21,52 GB | 0,053661 | 90,90 % | 0,031955 | 93,08 % |
| Xylolabs MLX 8-bit | 31,11 GB | 0,004315 | 97,45 % | 0,002718 | 97,95 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden fidelidad respecto a la referencia BF16, no capacidad del modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,52 GB solo para pesos; con 32K de contexto se recomienda un minimo de 36 GB de memoria unificada.
- Hardware soportado segun la model card: MacBook Pro con 36 GB, MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con 32K de contexto.
- No cabe en GPUs consumer con 24 GB o menos (RTX 4090, RTX 3090) por el tamano de los pesos y porque el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-4bit --prompt "Hello"` y `ml-explore/mlx-lm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-4bit | 30B (no verificado) | 32K | 21,52 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/granite-4.2-30b-MLX-8bit | 30B (no verificado) | no disponible | 31,11 GB | Apache 2.0 | Hugging Face, MLX |
| ibm-granite/granite-4.2-30b (BF16) | 30B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de fidelidad: 0,0537 de KL media y 90,90 % de coincidencia top-1 en WikiText-2, frente a 0,0043 y 97,45 % de la variante 8-bit. Para tareas sensibles a la precision conviene usar la version de 8 bits.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a GPU NVIDIA ni a CPU x86 sin conversion.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento en tareas especificas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base `ibm-granite/granite-4.2-30b` mantiene la misma licencia y condiciones.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de memoria.
- No se documentan resultados de benchmarks de tareas, por lo que no se puede evaluar la calidad del modelo en razonamiento, codigo o matematicas a partir de esta ficha.
- El modelo tiene 192 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-4bit/
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
