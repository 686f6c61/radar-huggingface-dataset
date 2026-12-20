# Xylolabs/gemma-4-E2B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-6bit` es una cuantizacion de 6 bits en formato MLX del modelo `google/gemma-4-E2B`, publicada por Xylolabs. No es un modelo entrenado desde cero: es una conversion de los pesos originales de Google a un formato optimizado para `mlx-lm`, la libreria de inferencia de Apple Silicon, mediante cuantizacion post-entrenamiento con OBS/GPTQ.

El objetivo es doble. Por un lado, reducir el peso en disco y en memoria del modelo base (el repo ocupa 3,9 GB, con pesos de 3,886 GB segun la propia model card) para que pueda ejecutarse en equipos con memoria unificada de 8 GB, como un MacBook Air o un Mac mini. Por otro, preservar la fidelidad numerica respecto a la referencia BF16, con una divergencia KL media de 0,004587 y una tasa de acuerdo top-1 del 96,39 % en WikiText-2.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de la familia Gemma 4 en portatiles Apple sin GPU dedicada, con una perdida de calidad medida y documentada, y bajo licencia Apache 2.0. El modelo es solo de texto, la libreria es `mlx` y el pipeline declarado es `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B`, arquitectura no detallada en la informacion) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine MLX (escalas float16, group size 64/32, embeddings y head en 8 bits); cuantizacion OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo `mlx`, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `google/gemma-4-E2B`: no se indica si es un transformer denso, un MoE ni detalles de atencion o capas. Lo que si esta documentado es el proceso de cuantizacion aplicado por Xylolabs: cuantizacion post-entrenamiento en 6 bits con el metodo OBS/GPTQ, en formato affine de MLX, con escalas en float16, group size de 64 o 32 y embeddings y head de salida en 8 bits.

La model card documenta la fidelidad de la cuantizacion frente a una referencia exacta en MLX BF16, medida con `mlx-lm` sobre chunks de 512 tokens con `bos=2`: 40 chunks de WikiText-2, 20 de Chat y 20 de Held-out. Para esta variante de 6 bits, la divergencia KL media es de 0,004587 (0,004603 en WikiText-2, 0,004071 en Chat y 0,005087 en Held-out) y el acuerdo top-1 medio es del 96,39 % (97,44 % en WikiText-2, 97,02 % en Chat y 95,94 % en Held-out). En la prueba de respuesta ("Answer check") obtiene 7/7, frente a 6/7 de las variantes de 8 y 4 bits. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en el pipeline `text-generation`; el modelo se distribuye como pesos "text-only" segun la model card.
- Inferencia en Apple Silicon mediante `mlx-lm` (version recomendada 0.32.2).
- Ejecucion local en equipos con memoria unificada de 8 GB, segun la tabla de hardware de la model card.
- No hay informacion disponible sobre razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes, modo thinking ni capacidades multilingues.
- No se documenta soporte de audio ni de modalidades distintas del texto.

## Casos de uso

- Ejecucion local en portatiles Apple: el modelo esta pensado para MacBook Air o Mac mini con 8 GB de memoria unificada, donde ocupa 3,886 GB de pesos, lo que permite generar texto sin GPU dedicada ni conexion a la nube.
- Prototipado de aplicaciones de texto en macOS: con `mlx_lm.generate` o la API de `mlx-lm` se puede integrar un modelo de la familia Gemma 4 en scripts y herramientas locales de escritorio.
- Evaluacion de cuantizacion en pipelines de investigacion: la model card publica metricas KL y top-1 por tamano, lo que permite usar esta variante como referencia para estudiar el compromiso entre tamano (3,886 GB) y fidelidad (96,39 % top-1).
- Despliegue en entornos con memoria muy limitada: frente a la variante de 8 bits (4,918 GB), esta de 6 bits reduce el peso en aproximadamente 1 GB, util en equipos de 8 GB donde la de 8 bits no cabe con margen.
- Generacion de texto por lotes en estaciones de trabajo Mac Studio o MacBook Pro: la model card recomienda la variante de 8 bits para 16 GB o mas, pero la de 6 bits sigue siendo una opcion cuando se prioriza memoria libre para otros procesos.
- Base para comparativas de cuantizacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` del repo permiten reproducir y comparar las cuatro variantes (8, 6, 4 y 3 bits) publicadas por el mismo autor.
- Uso comercial bajo Apache 2.0: la licencia permite integrar los pesos en productos propietarios, siempre que se respeten las obligaciones de atribucion y el aviso `NOTICE`.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia MLX BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

| Variante | Tamano | KL media | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 GB | 0,002538 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| Xylolabs MLX 6-bit | 3,886 GB | 0,004587 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| Xylolabs MLX 4-bit | 3,160 GB | 0,027182 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| Xylolabs MLX 3-bit | 2,542 GB | 0,176556 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria: 3,886 GB de pesos segun la model card; el repo completo ocupa 3,9 GB.
- Hardware objetivo declarado: MacBook Air o Mac mini con 8 GB de memoria unificada (variante de 6 bits); para MacBook Pro o Mac Studio con 16 GB o mas se recomienda la variante de 8 bits (4,918 GB).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon y no se documenta soporte para CUDA.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada en la model card), con el comando `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-6bit --prompt "..."`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa natural es con las otras variantes de cuantizacion del mismo modelo base publicadas por Xylolabs:

| Modelo | Tamano | KL media | top-1 medio | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | 4,918 GB | 0,002538 | ~97,6 % | apache-2.0 | Hugging Face (repo del autor) |
| Xylolabs/gemma-4-E2B-MLX-6bit | 3,886 GB | 0,004587 | ~96,4 % | apache-2.0 | Hugging Face (repo del autor) |
| Xylolabs/gemma-4-E2B-MLX-4bit | 3,160 GB | 0,027182 | ~92,6 % | apache-2.0 | Hugging Face (repo del autor) |
| Xylolabs/gemma-4-E2B-MLX-3bit | 2,542 GB | 0,176556 | ~81,0 % | apache-2.0 | Hugging Face (repo del autor) |

Frente a la variante de 4 bits, la de 6 bits ocupa aproximadamente 0,73 GB mas pero reduce la KL media en un factor de casi 6 (0,004587 frente a 0,027182) y sube el acuerdo top-1 del 92,6 % al 96,4 %. Frente a la de 8 bits, ahorra unos 1,03 GB a costa de duplicar aproximadamente la KL media (0,004587 frente a 0,002538). No se dispone de informacion sobre modelos comparables de otros autores en formato MLX.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: KL media de 0,004587 y acuerdo top-1 del 96,39 %, con peor comportamiento en Held-out (95,94 %) que en WikiText-2 (97,44 %).
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no documentado en la informacion disponible; debe asumirse el comportamiento estandar de un modelo generativo de texto.
- El modelo es text-only segun la model card; no se documentan capacidades multimodales.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse la licencia y el fichero `NOTICE` con los cambios respecto al modelo base `google/gemma-4-E2B`.
- Dependencia de plataforma: los pesos son MLX, por lo que no son directamente utilizables en entornos CUDA o CPU x86 sin conversion.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- El modelo se publico en diciembre de 2026 y tiene 336 descargas y 0 likes en el momento de la consulta; el ecosistema y la validacion externa son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante de 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
