# Xylolabs/Qwen3.5-0.8B-MLX-4bit

## Resumen

Qwen3.5-0.8B-MLX-4bit es una cuantizacion en 4 bits de los pesos del modelo multimodal Qwen/Qwen3.5-0.8B, realizada por Xylolabs mediante tecnicas de GPTQ con preservacion del vision tower en BF16. El resultado es un artefacto de 0,63 GB en formato MLX, pensado para ejecutarse en hardware Apple Silicon a traves de la libreria mlx. El modelo base pertenece a la familia Qwen3.5 de Alibaba y esta orientado a tareas image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.

La relevancia de esta publicacion reside en su tamano reducido (0,8B parametros) combinado con capacidades multimodales y una ventana de contexto que, segun la familia Qwen3.5, se espera amplia, aunque no se detalla en la informacion disponible. La cuantizacion a 4 bits reduce el peso del repositorio a 0,63 GB, lo que permite desplegar el modelo en equipos con memoria unificada limitada, como MacBook con 8 o 16 GB.

Se trata, por tanto, de una pieza de infraestructura mas que de un modelo nuevo: no anade capacidades sobre el original, sino que facilita su ejecucion local en el ecosistema Apple. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), cuantizado con GPTQ; vision tower en BF16 |
| Parametros totales | 0,8B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 0,63 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. La arquitectura concreta (atencion, capas, dimensiones) no se detalla en la informacion proporcionada; se remite a la model card del modelo base. La publicacion de Xylolabs no entrena el modelo desde cero, sino que aplica cuantizacion GPTQ de 4 bits sobre los pesos originales, manteniendo el vision tower en BF16 para preservar la calidad de las representaciones visuales.

El proceso de cuantizacion se documenta con metricas de divergencia KL frente a la referencia BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una prueba de respuesta (6/7 aciertos). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Comprension de imagenes combinada con instrucciones textuales, segun el pipeline declarado.
- Ejecucion local en Apple Silicon mediante mlx_lm, con el comando `mlx_lm.generate`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido en Mac: con 0,63 GB de pesos y la libreria mlx, un desarrollador puede cargar el modelo en un MacBook y probar prompts multimodales sin GPU dedicada, usando `mlx_lm.generate` como punto de entrada.
- Descripcion de imagenes en local: el pipeline image-text-to-text permite generar descripciones o respuestas sobre capturas y fotografias sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Asistentes conversacionales ligeros: el modelo puede gestionar dialogos de varios turnos en aplicaciones de escritorio macOS donde el presupuesto de memoria es ajustado (8-16 GB unificados).
- Clasificacion y extraccion de informacion de documentos escaneados: combinando imagen y texto, puede etiquetar o resumir contenido visual en pipelines de preprocesado.
- Evaluacion comparativa de cuantizaciones: al existir variantes 4, 6 y 8 bits del mismo autor con metricas KL publicadas, sirve como banco de pruebas para decidir el equilibrio tamano/calidad en despliegues MLX.
- Educacion e investigacion: su tamano reducido y licencia Apache 2.0 permiten usarlo en cursos y experimentos de vision-lenguaje sin coste de infraestructura.
- Integracion en herramientas de linea de comandos: el formato MLX y el comando de generacion facilitan su inclusion en scripts y utilidades de escritorio para macOS.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion publicadas por el autor, medidas frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 0,63 GB | 0,063234 | 84,86% | 0,082466 | 84,34% | 0,076741 | 84,17% | 6/7 |
| MLX 6-bit | 0,81 GB | 0,004391 | 96,00% | 0,005776 | 95,62% | 0,005256 | 95,62% | 6/7 |
| MLX 8-bit | 1,00 GB | 0,001132 | 97,99% | 0,001239 | 98,09% | 0,001217 | 97,89% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,63 GB en disco; la memoria necesaria para inferencia sera superior al tamano de los pesos por el estado de activaciones y el vision tower en BF16, pero no se proporciona una cifra exacta.
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada; la libreria mlx esta disenada especificamente para este ecosistema.
- GPU consumer: no aplica directamente, ya que el formato es MLX y no CUDA; para GPUs NVIDIA habria que recurrir a otras cuantizaciones del modelo base.
- Despliegue: `mlx_lm.generate` es el metodo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8B | no disponible | MLX safetensors | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,8B | no disponible | MLX safetensors | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8B | no disponible | MLX safetensors | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base BF16) | 0,8B | no disponible | safetensors | apache-2.0 | Hugging Face |

Las tres variantes comparten arquitectura y modelo base; la diferencia esta en el tamano (0,63, 0,81 y 1,00 GB) y en la fidelidad frente a BF16, que mejora de forma marcada al pasar de 4 a 6 bits (KL de 0,063 a 0,004 en WikiText-2). No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia notable frente a BF16: la concordancia top-1 cae al 84-85% y la KL es de un orden de magnitud superior a la variante de 6 bits. Para tareas sensibles a la precision, conviene evaluar la version de 6 u 8 bits.
- El recuento de parametros (0,8B) procede del nombre del modelo base y no esta verificado; no debe usarse para inferir consumo de memoria.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en esta ficha; se remite a la model card de Qwen/Qwen3.5-0.8B.
- El artefacto esta limitado al ecosistema MLX (Apple Silicon); no es directamente utilizable en CUDA, ROCm ni en servidores x86 sin GPU Apple.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la equivalencia exacta con el modelo original.
- El modelo es de 0,8B parametros, por lo que su capacidad de razonamiento y conocimiento factual sera limitada en comparacion con modelos de mayor tamano; no se recomienda para tareas que exijan alta precision sin validacion posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
