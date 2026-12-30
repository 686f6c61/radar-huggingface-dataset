# Xylolabs/Qwen3-4B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo base Qwen/Qwen3-4B-Base, desarrollado por Xylolabs. El modelo original procede de la familia Qwen3 de Alibaba, de arquitectura transformer densa con 4B parametros, y esta pensado para generacion de texto y tareas de lenguaje generales sin ajuste instructivo.

Se distribuye en safetensors para ejecutarse con la libreria mlx-lm sobre el framework MLX de Apple, lo que lo orienta a inferencia en Apple silicon con memoria unificada. Con 2.48 GB de pesos, reduce aproximadamente a la mitad el footprint de la version 8-bit del mismo autor (4.27 GB) y permite cargar el modelo en equipos con recursos moderados.

Su relevancia radica en el equilibrio entre compresion y fidelidad respecto al modelo BF16 de referencia: el autor publica metricas de divergencia KL y de coincidencia top-1 tanto en WikiText-2 como en un conjunto held-out. La ficha esta actualizada a 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3) |
| Parametros totales | 4B (segun el modelo base Qwen/Qwen3-4B-Base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (el autor ofrece tambien una version 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits de Qwen3-4B-Base, un transformer denso de 4B parametros del que no se detallan composicion del dataset ni proceso de entrenamiento en la informacion disponible. Al tratarse de un modelo base, no incorpora ajuste instructivo ni de preferencias (RLHF/DPO) en su version original. La cuantizacion MLX reduce los pesos de BF16 a 4 bits y da como resultado un repositorio de 2.5 GB, con un build de 2.48 GB segun el changelog del 2 de diciembre de 2026.

El autor publica metricas de fidelidad frente a la referencia BF16. En WikiText-2, la version 4-bit obtiene una divergencia KL de 0.02456 y una coincidencia top-1 del 91.70%; en el conjunto held-out, KL de 0.01935 y top-1 del 93.04%. Para comparar, la version 8-bit del mismo autor consigue KL de 0.00164 y top-1 del 97.18% en WikiText-2, y KL de 0.00133 y top-1 del 97.52% en held-out. No se mencionan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en modo base (continuacion de prompt, no conversacion instruida).
- Razonamiento y conocimiento general heredados de Qwen3-4B-Base.
- Generacion de codigo y matematicas en la medida en que el modelo base las haya aprendido; no hay datos especificos publicados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso especifico.
- Capacidades multilingues: no disponibles (los idiomas no figuran en la model card).
- No se documentan modos especiales como thinking mode, vision ni audio.

## Casos de uso

- Autocompletado de texto tecnico en local: con `mlx_lm.generate` y un prompt de continuacion ("A heat pump works by"), se usa como modelo de continuacion en Apple silicon con 2.5 GB de pesos.
- Prototipado rapido de aplicaciones de lenguaje en Mac: permite iterar sobre prompts y tareas de generacion sin conexion a la nube gracias a la integracion directa con mlx-lm.
- Generacion de texto de contexto largo en local: la ventana de 32K permite procesar documentos extensos para resumen, extraccion o continuacion en equipos con memoria unificada.
- Benchmarking y evaluacion de cuantizaciones: las metricas KL y top-1 publicadas lo convierten en referencia para comparar el impacto de la cuantizacion 4-bit frente a 8-bit y BF16.
- Base para fine-tuning ligero: al ser un modelo base con licencia Apache-2.0, puede servir como punto de partida para adaptaciones especificas de dominio.
- Experimentacion educativa y de investigacion: util para estudiar el comportamiento de modelos cuantizados en inferencia local sin requerir GPU dedicada.
- Integracion en agentes de codigo locales: la model card incluye un prompt pensado para que un agente ejecute el modelo con mlx-lm, lo que facilita su inclusion en flujos automatizados de prueba.

## Benchmarks y rendimiento

Se comparan las dos cuantizaciones del autor frente a la referencia BF16:

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2.48 GB | 0.02456 | 91.70% | 0.01935 | 93.04% |
| Xylolabs MLX 8-bit | 4.27 GB | 0.00164 | 97.18% | 0.00133 | 97.52% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2.48 GB en 4-bit; el consumo total dependera del contexto y de la cache de atencion.
- La model card indica compatibilidad con Apple silicon de 128 GB, 256 GB y 512 GB de memoria unificada, todos con contexto de 32K.
- No caberia en GPU CUDA mediante MLX; no se documenta soporte para RTX, A100 ni H100 con estos pesos.
- Opciones de despliegue: mlx-lm sobre MLX. Instalacion con `pip install mlx-lm` y ejecucion con `mlx_lm.generate --model Xylolabs/Qwen3-4B-Base-MLX-4bit --prompt "..."`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Rendimiento (KL WikiText-2) |
|---|---|---|---:|---|---:|
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4B | 32K | 2.48 GB | Apache-2.0 | 0.02456 |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4B | 32K | 4.27 GB | Apache-2.0 | 0.00164 |
| Qwen/Qwen3-4B-Base (BF16) | 4B | 32K | no disponible | Apache-2.0 | referencia |

No se dispone de comparativas con modelos equivalentes en otros formatos de cuantizacion (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo; puede no seguir instrucciones ni mantener formato de conversacion.
- Riesgo de alucinacion inherente a los modelos base y potencialmente acentuado por la cuantizacion 4-bit (top-1 de 91.70% frente a 97.18% en 8-bit).
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Restringido al ecosistema MLX/Apple silicon; no se publican pesos GGUF ni safetensors para CUDA.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos o VRAM a partir de el, solo de los tamanos de archivo publicados.
- No se documentan sesgos especificos del autor; al derivar de Qwen3-4B-Base hereda los del modelo original.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse los cambios listados en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
