# Xylolabs/Nanbeige4.3-33B-MLX-4bit

## Resumen
Nanbeige4.3-33B-MLX-4bit es una cuantizacion en 4 bits del modelo Nanbeige4.3-33B publicada por Xylolabs, orientada a inferencia en Apple Silicon mediante MLX, la libreria de aprendizaje automatico de Apple para sus procesadores. El modelo cubre lazos de generacion de texto conversacional y esta empaquetado en formato safetensors compatible con la libreria mlx-lm.

La cuantizacion es mixta (4/6/8 bits, con escalas y sesgos en BF16 y grupos de 64) y el repositorio ocupa 19,1 GB, lo que permite ejecutar un modelo de 33.000 millones de parametros en equipos Mac con 36 GB o mas de memoria unificada con 32K de contexto. Esta caracteristica lo hace relevante para desarrolladores que trabajan en Mac y necesitan modelos de razonamiento de tamano medio sin GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun tags) |
| Parametros totales | 33.000 millones (en el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la seccion de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit, affine g=64, escalas/sesgos BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base Nanbeige/Nanbeige4.3-33B usa una arquitectura de tipo llama (segun los tags del repositorio), con 33.000 millones de parametros. No se han publicado detalles especificos sobre la cantidad de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion disponible.

La cuantizacion se realizo con un esquema mixto de 4/6/8 bits con cuantizacion affine de grupos de 64 y escalas, sesgos y normalizaciones en BF16. Segun la model card, la divergencia KL media frente a la referencia en BF16 es de 0,0819 en WikiText-2 (88,49% de acuerdo top-1) y 0,0608 en prosa reservada (90,56%), lo que indica una perdida de fidelidad moderada respecto al modelo original. Se ofrece un hermano en 8 bits para usuarios con mas memoria.

## Capacidades
- Generacion de texto y asistencia conversacional.
- Razonamiento y cadena de pensamiento (inferido por la tarea text-generation).
- Generacion de codigo (no confirmado en la model card).
- Soporte de tool calling y function calling: no disponible.
- Uso en modo agente multi-paso: no disponible explicitamente.
- Capacidades multilingues: no disponible.
- Modo vision o audio: no disponible.

## Casos de uso
- Asistente conversacional local en macOS: el modelo se ejecuta con mlx-lm en laptops con 36 GB de memoria unificada, permitiendo privacidad de datos al no requerir servicios en la nube.
- Prototipado rapido de aplicaciones de texto en Mac: `mlx_lm.generate` permite instalar y probar el modelo en un comando.
- Generacion de codigo en un entorno sin CUDA: siendo un modelo llama 33B, sirve para autocompletado y generacion de codigo en workflows de desarrollo con Apple Silicon.
- Razonamiento con contexto medio (32K tokens): adecuado para analisis de documentos largos que caben en 32.000 tokens, sin salida a red.
- Uso en entornos con requisitos de cumplimiento normativo: al licenciarse bajo Apache 2.0 y ejecutarse en local, se facilitan despliegues con restricciones de salida de datos.
- Base para ajuste fino y evaluacion: al ser un checkpoint cuantizado, sirve como referencia para medir degradacion frente al BF16 original mediante las metricas KL/top-1 incluidas.
- Integracion en un pipeline de agentes mediante prompt de "Quickstart with agents" incluido en la model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (este repo) | 19,13 GB | 0,081926 | 88,49% | 0,060831 | 90,56% |
| Xylolabs MLX 8-bit | 35,19 GB | 0,008497 | 96,64% | 0,005817 | 97,31% |

La referencia comparada es el modelo base en BF16.

## Requisitos de hardware
- VRAM/unified memory: la model card indica que encaja en Mac con 36 GB, 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada con 32K de contexto.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio). No es ejecutable en GPUs CUDA con la libreria MLX.
- Consumer GPU: solo Apple Silicon; no hay soporte anunciado para GeForce o Radeon.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Nanbeige4.3-33B-MLX-4bit --prompt "Hello"`); no se indican soportes vLLM, llama.cpp o Ollama.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Rendimiento |
|---|---:|---:|---|---|---|---|
| Xylolabs/Nanbeige4.3-33B-MLX-4bit | 33B | 32K | MLX 4-bit mixta | Apache 2.0 | Apple MLX | KL 0,0819 (WikiText-2) |
| Xylolabs/Nanbeige4.3-33B-MLX-8bit | 33B | 32K | MLX 8-bit | Apache 2.0 | Apple MLX | KL 0,0085 (WikiText-2) |
| Nanbeige/Nanbeige4.3-33B (BF16) | 33B | no disponible | BF16 | Apache 2.0 | multiplataforma | referencia |

No se dispone de datos para comparar con modelos de la misma categoria de otros fabricantes.

## Limitaciones y advertencias
- La cuantizacion 4-bit implica una perdida notable de fidelidad: el acuerdo top-1 frente a BF16 baja hasta 88,49% en WikiText-2, lo que puede degradar la generacion en tareas sensibles.
- No se publica informacion sobre sesgos, idiomas o riesgos de alucinacion especificos del modelo.
- Aunque la licencia es Apache 2.0, hay que revisar los archivos LICENSE y NOTICE del repositorio para confirmar condiciones aplicables al uso comercial y atribucion.
- El modelo esta empaquetado en formato MLX y requiere Apple Silicon; no se puede ejecutar en GPUs NVIDIA o AMD sin recuantizar.
- El recuento de parametros no esta verificado por la plataforma; el tamano 33B procede del nombre del repositorio.
- La model card esta en ingles y no detalla el proceso de cuantizacion mas alla de la descripcion breve.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Version 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de metricas: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit/blob/main/BENCHMARKS.md
