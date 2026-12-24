# Xylolabs/Qwen3-8B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo original pertenece a la familia Qwen3 de Alibaba y cuenta con 8.000 millones de parametros; esta version reduce el peso a 5,0 GB en disco frente a los 8,70 GB de la variante de 8 bits del mismo autor.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 8B en memoria unificada de Apple Silicon con una perdida de fidelidad medida y documentada: frente a la referencia BF16, la cuantizacion de 4 bits obtiene una divergencia KL de 0,024076 en WikiText-2 y de 0,015168 en el conjunto held-out, con un acuerdo top-1 del 92,37 % y del 94,29 % respectivamente. El autor describe la ventana de contexto como de 32K en la tabla de seleccion de fichero por hardware.

Al tratarse de un modelo base (no instruct), su uso previsto es la continuacion de texto y el ajuste fino posterior, no el dialogo directo ni el seguimiento de instrucciones. La licencia Apache 2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); no se detalla variante en la informacion disponible |
| Parametros totales | 8B (derivados del modelo base Qwen/Qwen3-8B-Base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de seleccion de fichero por hardware del autor) |
| Tipos de cuantizacion | 4-bit (formato MLX); el autor publica tambien una variante de 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-lm) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El modelo subyacente es Qwen/Qwen3-8B-Base, un transformer de 8B parametros de la familia Qwen3. Xylolabs aplica una cuantizacion de 4 bits con el formato de pesos de MLX, orientada a la ejecucion en Apple Silicon a traves de mlx-lm. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion destacable de esta publicacion es la documentacion cuantitativa de la degradacion introducida por la cuantizacion. El autor publica metricas de divergencia KL y de acuerdo top-1 frente a la referencia BF16 en dos conjuntos (WikiText-2 y held-out), lo que permite comparar el compromiso entre tamano en disco y fidelidad. La variante de 4 bits ocupa 5,00 GB y la de 8 bits 8,703049 GB; la de 8 bits reduce la KL de WikiText-2 de 0,024076 a 0,002972 y eleva el top-1 del 92,37 % al 95,691 %. El repositorio incluye ademas el CSV completo de precision por tamano y graficas de KL media y acuerdo top-1 frente al tamano de fichero.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion, al ser un modelo base sin ajuste de instrucciones.
- Punto de partida para ajuste fino (fine-tuning) y adaptacion a dominios concretos.
- Capacidades de razonamiento y codigo heredadas del modelo base Qwen3-8B, aunque no se detallan en la informacion disponible.
- Ventana de contexto declarada de 32K, segun la tabla de seleccion de fichero por hardware del autor.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- No se documenta soporte de tool calling, modo thinking, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de texto local en macOS: ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada, aprovechando el peso de 5,0 GB para mantener el modelo residente y generar continuaciones en local sin conexion.
- Prototipado de ajuste fino: usar esta cuantizacion como base para experimentos de adaptacion (LoRA o similares) en entornos con recursos limitados antes de pasar a la version BF16 en hardware de datacenter.
- Evaluacion comparativa de cuantizaciones: emplear las metricas de KL y top-1 publicadas para decidir entre la variante de 4 bits (5,00 GB) y la de 8 bits (8,70 GB) segun la memoria disponible y la fidelidad exigida.
- Investigacion en eficiencia de inferencia: medir el impacto real de la cuantizacion de 4 bits en tareas de continuacion de texto sobre corpus propios, replicando la metodologia de WikiText-2 y held-out del autor.
- Servicio de completado de texto en aplicaciones de escritorio: integrar el modelo en herramientas locales de autocompletado o generacion de borradores donde no se requiere seguimiento de instrucciones sino continuacion de contexto.
- Procesamiento de documentos largos en local: aprovechar la ventana de 32K declarada para tareas de continuacion o resumen extractivo sobre textos extensos en equipos Apple Silicon con 128 GB o mas de memoria unificada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval, que no estan disponibles en la informacion proporcionada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,00 GB | 0,024076 | 92,37 % | 0,015168 | 94,29 % |
| Xylolabs MLX 8-bit | 8,703049 GB | 0,002972 | 95,691 % | 0,001163 | 97,725 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero de pesos ocupa 5,00 GB en disco; en Apple Silicon se carga en memoria unificada. El autor indica compatibilidad con equipos de 128 GB, 256 GB y 512 GB de memoria unificada, todos con contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada (unica plataforma soportada por el formato MLX segun la informacion disponible). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no aplica en el sentido habitual; el modelo esta empaquetado para MLX y no se indica compatibilidad con CUDA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-4bit --prompt ...`). No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8B | 32K (declarado) | 5,00 GB | Apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8B | 32K (declarado) | 8,703049 GB | Apache-2.0 | MLX safetensors |
| Qwen/Qwen3-8B-Base (BF16) | 8B | no disponible en la informacion proporcionada | no disponible | Apache-2.0 | safetensors |

La comparativa se limita al mismo modelo base en distintas precisiones; no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe esperarse seguimiento de ordenes, formato de chat ni comportamiento de asistente sin ajuste previo.
- La cuantizacion de 4 bits introduce degradacion medible: 0,024076 de KL en WikiText-2 y un acuerdo top-1 del 92,37 %, inferior a la variante de 8 bits (0,002972 de KL y 95,691 % de top-1).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue de esta cuantizacion concreta.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Compatibilidad limitada a MLX y Apple Silicon; no hay pesos GGUF ni safetensors estandar para vLLM o llama.cpp en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a los cambios listados en el fichero `NOTICE`; conviene revisarlos antes de redistribuir.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio Tensix BFP GPTQ de Xylolabs (mencionado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/BENCHMARKS.md
