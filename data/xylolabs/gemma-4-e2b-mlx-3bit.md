# Xylolabs/gemma-4-E2B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E2B`, publicada por Xylolabs el 8 de diciembre de 2026. El modelo original es una variante de la familia Gemma 4 de Google; esta version reproduce unicamente los pesos de texto, dejando fuera cualquier componente multimodal del modelo base. La cuantizacion se ha realizado con OBS/GPTQ sobre la referencia BF16 en MLX, con escalas en bfloat16, tamano de grupo 64 y mayor precision en embeddings, cabeza de salida y atencion.

El paquete pesa 2,542 GB en el repositorio (2,6 GB reportados) y esta pensado para entornos con memoria unificada muy limitada, en particular MacBook Air y Mac mini de 8 GB. Es una ficha de interes para desarrolladores que ejecutan modelos en Apple Silicon y necesitan una alternativa de baja huella de memoria; el coste de esa compresion es una caida apreciable de fidelidad frente a las versiones de 4, 6 y 8 bits del mismo autor.

La relevancia inmediata es la eficiencia de memoria: la cuantizacion de 3 bits queda por debajo de 4,5 bits por peso y cabe holgadamente en 8 GB de memoria unificada, a cambio de una divergencia KL media de 0,176556 y una tasa de acuerdo top-1 del 80,97% frente al BF16. La ficha no dispone de datos sobre parametros del modelo base, contexto, idiomas ni benchmarks de tareas, que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el metodo de cuantizacion es MLX 3-bit con OBS/GPTQ) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (por debajo de 4,5 bits por peso; escalas bfloat16, grupo 64; embeddings, cabeza y atencion en mayor precision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`), repo de 2,6 GB (2,542 GB segun el autor) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B`, del que no consta informacion de su arquitectura, datos de entrenamiento ni ajustes de alineacion (RLHF/DPO) en la informacion disponible. La model card de esta variante no la describe: solo documenta el proceso de cuantizacion sobre la referencia MLX BF16.

La cuantizacion se ha hecho con un esquema mixto: 3-bit con escalas en bfloat16 y tamano de grupo 64, aplicando mayor numero de bits a los embeddings, la cabeza de salida y la atencion. El autor emplea el metodo OBS/GPTQ (cuantizacion sensible a la perdida con reconstruccion de pesos) frente a una cuantizacion uniforme. Las metricas se midieron en `mlx-lm` con `bos=2` y fragmentos de 512 tokens: 40 fragmentos de WikiText-2, 20 de Chat y 20 de held-out.

## Capacidades

- Generacion de texto en `mlx-lm` (formato disponible y probado por el autor).
- Exposicion mediante prompt en la CLI de `mlx-lm`, con ejemplo del propio autor (`The capital of Australia is`).
- Uso como modelo de chat o completado en flujos de agentes de programacion (la model card propone un prompt de inicio para agentes).
- Capacidades de razonamiento, codigo, matematicas y vision: no disponibles en esta variante (se indica que son pesos unicamente de texto).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento especial o etiquetas think: no disponible en la informacion.

## Casos de uso

- Ejecucion local en MacBook Air o Mac mini con 8 GB de memoria unificada: el peso de 2,542 GB deja espacio para el contexto y el sistema, y es el escenario explicitamente recomendado por el autor.
- Prototipado rapido de generacion de texto en Apple Silicon: se instala con `pip install mlx-lm==0.32.2` y se ejecuta con `mlx_lm.generate`, sin necesidad de GPU dedicada.
- Chat de baja latencia en entornos de memoria restringida: las metricas de Chat KL (0,166531) y top-1 (82,80%) son las mejores de este modelo, lo que lo hace relativamente mas fiable que en el dominio de WikiText-2.
- Agentes de programacion que lanzan un modelo local de respaldo: la propia model card documenta un prompt de arranque para que un agente ejecute el modelo; su uso como respaldo de bajo consumo es razonable, aunque la calidad del lo degrada frente a 4-bit.
- Evaluacion y comparacion de cuantizaciones en pipelines internos: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para decidir entre la variante de 3, 4, 6 u 8 bits segun presupuesto de memoria.
- Investigacion sobre degradacion de cuantizacion a 3 bits: sirve como referencia reproducida de OBS/GPTQ en MLX para medir la perdida de fidelidad (KL y top-1) frente al BF16, con datos de tres dominios.
- Despliegue de demostraciones offline o (si la arquitectura del modelo base lo permite) experimentos de bajo coste en equipos sin memoria para modelos de 8 a 16 GB.

## Benchmarks y rendimiento

Metricas del autor frente a la referencia exacta MLX BF16 (`mlx-lm`, `bos=2`, fragmentos de 512 tokens):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,918 GB | 0,002538 | 0,002460 | 97,44% | 0,002426 | 98,08% | 0,002728 | 97,18% |
| MLX 6-bit | 3,886 GB | 0,004587 | 0,004603 | 96,39% | 0,004071 | 97,02% | 0,005087 | 95,94% |
| MLX 4-bit | 3,160 GB | 0,027182 | 0,026901 | 92,80% | 0,026750 | 93,04% | 0,027896 | 92,06% |
| **MLX 3-bit (este repo)** | **2,542 GB** | **0,176556** | **0,189982** | **80,97%** | **0,166531** | **82,80%** | **0,173156** | **79,23%** |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 2,542 GB de pesos; el autor recomienda esta variante para equipos con 8 GB de memoria unificada en situacion ajustada.
- Hardware objetivo: Apple Silicon (MLX). El autor clasifica esta variante para MacBook Air y Mac mini de 8 GB, y recomienda la de 8 bits (4,918 GB) para MacBook Pro y Mac Studio de 16 GB o mas.
- GPU dedicadas (A100, H100, RTX 4090) y compatibilidad CUDA: no disponibles; el formato es MLX y la libreria declarada es `mlx-lm`.
- Despliegue: `mlx-lm` (probado con la version 0.32.2). Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-MLX-3bit` | 2,542 GB | no disponible | no disponible | Mean KL 0,176556; top-1 80,97% | Apache 2.0 | Hugging Face, MLX |
| `Xylolabs/gemma-4-E2B-MLX-4bit` | 3,160 GB | no disponible | no disponible | Mean KL 0,027182; top-1 92,80% | Apache 2.0 | Hugging Face, MLX |
| `Xylolabs/gemma-4-E2B-MLX-6bit` | 3,886 GB | no disponible | no disponible | Mean KL 0,004587; top-1 96,39% | Apache 2.0 | Hugging Face, MLX |
| `Xylolabs/gemma-4-E2B-MLX-8bit` | 4,918 GB | no disponible | no disponible | Mean KL 0,002538; top-1 97,44% | Apache 2.0 | Hugging Face, MLX |
| `google/gemma-4-E2B` (modelo base) | no disponible | no disponible | no disponible | referencia BF16 | Apache 2.0 (segun el repo) | Hugging Face |

## Limitaciones y advertencias

- Perdida de fidelidad notable: el acuerdo top-1 baja al 80,97% y la KL media sube a 0,176556, un orden de magnitud peor que la variante de 4 bits (0,027182) y dos ordenes peor que la de 6 bits. Para tareas sensibles a la precision, la de 4 bits o superior es la opcion recomendada.
- Dominio: la caida es mayor en WikiText-2 (KL 0,189982, top-1 80,97%) que en Chat (KL 0,166531, top-1 82,80%), de modo que el rendimiento dependera del tipo de entrada.
- Solo texto: no incluye las capacidades multimodales (si las hay) del modelo base.
- Riesgo de alucinacion: una cuantizacion de 3 bits degrada la generacion; en produccion conviene añadir verificacion de salida.
- Sesgos: no disponible; depende del modelo base y de su conjunto de entrenamiento.
- Contexto e idiomas: no disponibles; no hay garantia documentada de cobertura multilingue.
- Licencia: Apache 2.0, uso comercial permitido segun la propia ficha; los cambios respecto al modelo base figuran en `NOTICE`. Verificar la licencia del modelo base `google/gemma-4-E2B` antes de produccion.
- Compatibilidad: solo MLX (`mlx-lm`); no se indica soporte de otros motores ni de GPU CUDA.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guia de ejecucion del zoo de modelos: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-3bit/
- `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante de 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante de 6 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Documentacion de metricas del repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (dentro del repositorio)
- Repositorio del autor sobre el metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
