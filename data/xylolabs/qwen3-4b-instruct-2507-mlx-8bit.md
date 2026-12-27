# Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs en formato MLX para su ejecucion en Apple silicon. El modelo base pertenece a la familia Qwen3 de Alibaba y esta orientado a generacion de texto y conversacion; esta variante reduce el peso del repositorio a 4,3 GB manteniendo, segun la model card, una fidelidad muy alta respecto a la referencia BF16 (top-1 del 98,63 % en WikiText-2 y KL de 0,000614).

La relevancia practica de esta ficha radica en que permite ejecutar un modelo instructivo de 4B parametros con ventana de contexto de 32K en portatiles Mac con memoria unificada, sin necesidad de GPU dedicada ni de infraestructura en la nube. La cuantizacion en 8 bits es el punto de equilibrio recomendado por el autor para 128 GB o mas de memoria unificada, frente a las variantes de 3, 4 y 6 bits del mismo repositorio, que sacrifican bastante precision (la de 4 bits baja al 87,95 % de top-1).

El modelo se distribuye bajo licencia Apache 2.0 y se carga con `mlx-lm` (version recomendada 0.32.2), lo que facilita su integracion en flujos locales de desarrollo en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 del modelo base) |
| Parametros totales | 4B (segun el identificador del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (32K, indicado en la tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX de 8 bits (existen variantes de 3, 4 y 6 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits de los pesos originales de Qwen/Qwen3-4B-Instruct-2507, es decir, un transformer denso de aproximadamente 4.000 millones de parametros. No hay cambio arquitectonico respecto al modelo base: la transformacion afecta unicamente a la precision numerica de los pesos, para permitir su carga y ejecucion con el framework MLX de Apple (junto con `mlx-lm`) en hardware Apple silicon y evitar los cuellos de botella de memoria de la inferencia en BF16.

La model card no documenta el proceso de entrenamiento del modelo base ni el de la propia cuantizacion (calibracion, metodo de redondeo o seleccion de capas). Lo unico publicado al respecto son las cifras de fidelidad frente a la referencia BF16: en WikiText-2 un KL de 0,000614 y un 98,63 % de agreement top-1; en el conjunto de chat, KL de 0,000708 y 98,69 %; y en el conjunto held-out, KL de 0,000567 y 98,96 %. Para comparar, la variante de 4 bits del mismo autor cae al 87,95 % de top-1 en WikiText-2, la de 6 bits llega al 97,09 % y la de 3 bits al 85,83 %, lo que muestra que la de 8 bits es practicamente indistinguible de la referencia en estas metricas.

## Capacidades

- Generacion de texto y conversacion en formato instructivo, con plantilla de chat del modelo Qwen3-4B-Instruct-2507.
- Razonamiento de un solo turno y multi-turno dentro de la ventana de 32K tokens.
- Codigo y matemeticas: heredadas del modelo base, aunque sin benchmarks publicados en esta ficha.
- Ventana de contexto de 32K tokens, segun la tabla de hardware de la model card.
- Ejecucion local en Apple silicon mediante `mlx-lm`, con carga directa de los safetensors MLX.
- No hay informacion sobre tool calling, function calling, modo de razonamiento explicito ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistente de chat local en un Mac: desplegar el modelo con `mlx_lm.generate --model Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit` permite un asistente conversacional sin salida de datos a la nube, con 32K de contexto y 4,3 GB de memoria.
- Prototipado de pipelines de generacion de codigo en desarrollo local: al caber en un portatil con memoria unificada, permite probar prompts y plantillas de chat antes de llevarlos a modelos mas grandes en servidor.
- Clasificacion y extraccion de informacion sobre documentos largos: la ventana de 32K admite resumenes y extraccion de entidades de contratos, informes o documentacion tecnica en una sola pasada.
- Sistemas de analisis de texto en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, es adecuado para datos sensibles que no pueden enviarse a APIs externas.
- Evaluacion comparativa de cuantizaciones: la model card publica KL y top-1 por nivel de bits (3, 4, 6 y 8), por lo que sirve para medir el compromiso entre calidad y memoria en un mismo modelo de 4B.
- Fine-tuning local de baja intensidad o LoRA experimental en Apple silicon: disponible como base a 8 bits para adaptaciones ligeras, siempre que el proceso no exija precision completa.
- Generacion de contenido en lote offline: ejecuciones nocturnas de resumenes o traduccion de articulos en un Mac, sin coste de API.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion (no benchmarks de conocimiento como MMLU o HumanEval). Se muestra la comparacion entre variantes del mismo autor, con la referencia BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 WikiText-2 | Chat KL | Top-1 Chat | Held-out KL | Top-1 Held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,000614 | 98,63 % | 0,000708 | 98,69 % | 0,000567 | 98,96 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,002537 | 97,09 % | 0,002420 | 97,57 % | 0,002365 | 97,41 % |
| Xylolabs MLX 4-bit | 2,318 GB | 0,061853 | 87,95 % | 0,051801 | 88,94 % | 0,055271 | 88,92 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,115213 | 85,83 % | 0,116386 | 85,57 % | 0,104573 | 86,02 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria en Apple silicon: la model card asigna este archivo (8-bit, 4,3 GB de repo) a equipos con 128 GB, 256 GB o 512 GB de memoria unificada, con contexto de 32K. No se especifican cifras de memoria unificada minima por debajo de 128 GB.
- GPUs: la model card esta orientada unicamente a Apple silicon; no se indican GPUs NVIDIA, AMD ni consumer (RTX 4090, A100, H100). El formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (comando `mlx_lm.generate`), ejecutado sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con estos pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4B | 32K | MLX 8 bits (4,27 GB) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 32K (segun la ficha de la variante) | BF16 (referencia) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4B | 32K | MLX 6 bits (3,366 GB) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4B | 32K | MLX 4 bits (2,318 GB) | Apache 2.0 | Hugging Face, MLX |

Frente a la variante de 4 bits, esta de 8 bits gana mas de 10 puntos de top-1 en WikiText-2 (98,63 % frente a 87,95 %) a cambio de casi el doble de tamano (4,27 GB frente a 2,32 GB). Frente a la de 6 bits, la mejora es de 1,54 puntos de top-1 con un 27 % mas de tamano.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (Xylolabs) del modelo Qwen3-4B-Instruct-2507; no procede del equipo original de Qwen. Cualquier problema de la cuantizacion debe validarse contra la referencia BF16.
- Los datos de fidelidad son agregados (KL y top-1) sobre WikiText-2, chat y un conjunto held-out; no cubren tareas especificas de codigo, matematicas ni tool calling.
- No hay informacion sobre sesgos, idiomas soportados, alucinacion ni restricciones adicionales de uso. La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El formato MLX solo se ejecuta de forma practica en Apple silicon; no hay compatibilidad documentada con CUDA ni con stacks habituales de servidor (vLLM, TGI).
- La model card no documenta como se construyo la cuantizacion (calibracion, metodo de redondeo), por lo que la reproducibilidad del proceso es limitada.
- La ficha recomienda `mlx-lm==0.32.2`; versiones distintas pueden no cargar o comportarse distinto con estos pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-8bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
