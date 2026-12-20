# Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo adventists-ai/Sophon-Realtime-4B-Flash, realizada por Xylolabs. El modelo base pertenece a la familia Qwen3 (segun los tags del repositorio) y esta orientado a generacion de texto y conversacion, con un tamano nominal de 4.000 millones de parametros. El repositorio ocupa 4,3 GB y se distribuye en safetensors para su uso con la libreria mlx-lm.

La relevancia de esta variante concreta es que permite ejecutar un modelo de 4B en equipos Apple Silicon con 16 GB de memoria unificada manteniendo una fidelidad muy alta respecto al modelo de referencia en BF16: la model card reporta una divergencia KL media de 0,001425 y un acuerdo top-1 del 97,81 % en WikiText-2. Frente a la variante de 4 bits del mismo autor (2,32 GB, KL 0,0503 y top-1 88,89 %), la version de 8 bits sacrifica aproximadamente 1,95 GB de memoria a cambio de una degradacion practicamente despreciable.

La cuantizacion emplea aritmetica afin de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la model card no documenta la procedencia de los datos de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (segun tag `qwen3` del repositorio); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (nominal, segun el nombre del modelo); recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es adventists-ai/Sophon-Realtime-4B-Flash, etiquetado como `qwen3` en el repositorio, lo que apunta a una arquitectura transformer de la familia Qwen3. Esta ficha corresponde a una cuantizacion posterior: Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64 sobre los pesos del modelo base (revision `052cb793`), conservando normas, escalas y sesgos en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

La innovacion tecnica destacable de esta variante es la evaluacion de fidelidad publicada por el autor: la model card incluye divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite comparar objetivamente la perdida de calidad de la cuantizacion de 8 bits frente a la de 4 bits. El mismo autor publica una variante de 4 bits con cuantizacion OBS (2,32 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables por su base Qwen3, aunque no documentadas de forma explicita en la model card.
- Ventana de contexto de 32K tokens, adecuada para conversaciones largas y documentos extensos.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Soporte de tool calling, agentes, vision, audio o modo pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 4,27 GB de pesos cabe en un MacBook Air de 16 GB de memoria unificada, permitiendo un chatbot privado sin conexion a la nube y con 32K de contexto para conversaciones largas.
- Procesamiento de documentos en el portatil: la ventana de 32K permite resumir, extraer datos o responder preguntas sobre informes y contratos de decenas de paginas sin enviar datos a terceros.
- Prototipado rapido de aplicaciones de texto en desarrollo: `mlx_lm.generate` permite integrar el modelo en scripts y pruebas en minutos, con una fidelidad al BF16 del 97,81 % en top-1 que hace que los resultados sean representativos del modelo completo.
- Generacion de codigo asistida en el editor: un modelo de 4B con contexto de 32K puede autocompletar y explicar fragmentos de codigo en un flujo local sobre Apple Silicon, evitando costes de API.
- Clasificacion y etiquetado de texto por lotes: ejecutar el modelo sobre miles de entradas en local para tareas de moderacion, extraccion de entidades o categorizacion, aprovechando la licencia Apache 2.0 para uso comercial.
- Base para ajuste fino o destilacion en equipos de investigacion: al estar en MLX y con licencia permisiva, sirve como punto de partida para experimentos de LoRA o evaluacion de tecnicas de cuantizacion comparando contra la variante de 4 bits.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 4,27 GB | 0,001425 | 97,81 % | 0,001437 | 98,25 % |
| Xylolabs MLX 4-bit (OBS) | 2,32 GB | 0,0503 | 88,89 % | 0,0560 | 89,49 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,27 GB de pesos en 8 bits; con el overhead de ejecucion, la model card indica que cabe en 16 GB de memoria unificada.
- Hardware soportado: exclusivamente Apple Silicon (MLX). La tabla del autor lista MacBook Air y Mac mini de 16 GB, MacBook Pro y Mac mini de 24, 36 y 48 GB, MacBook Pro y Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB, todos con contexto de 32K.
- GPU NVIDIA/AMD: no soportadas por este formato; seria necesario usar el modelo base en otro formato.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit --prompt "Hello"`). vLLM, llama.cpp, Ollama o TGI no aplican a este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-8bit | 4B | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,001425 / top-1 97,81 % en WikiText-2 |
| Sophon-Realtime-4B-Flash-MLX-4bit (OBS) | 4B | 32K | MLX safetensors 4-bit | Apache 2.0 | 2,32 GB; KL 0,0503 / top-1 88,89 % |
| adventists-ai/Sophon-Realtime-4B-Flash (base) | 4B | 32K (segun variante) | BF16 | Apache 2.0 | Referencia de fidelidad; tamano no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon con MLX; no es portable a GPUs NVIDIA ni a frameworks como vLLM o llama.cpp sin reconvertir el modelo.
- La model card no documenta los idiomas soportados; no se puede asumir un buen rendimiento multilingue sin evaluarlo.
- No hay benchmarks de tareas (razonamiento, codigo, matematicas), por lo que el rendimiento real en uso no esta verificado mas alla de las metricas de fidelidad.
- Riesgo de alucinacion inherente a un modelo de 4B; el autor no publica evaluaciones de veracidad ni de sesgos.
- La cuantizacion introduce una degradacion minima pero no nula: 97,81 % de acuerdo top-1 en WikiText-2 implica diferencias en aproximadamente 2 de cada 100 tokens.
- La procedencia de los datos de entrenamiento del modelo base no esta documentada, lo que limita la evaluacion de sesgos y de riesgos de contenido.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante de 4 bits: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
