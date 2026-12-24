# Xylolabs/Spark-X2.6-4B-MLX-4bit

## Resumen

Spark-X2.6-4B-MLX-4bit es una cuantizacion a 4 bits del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs el 3 de diciembre de 2026 y actualizada el 23 de diciembre de 2026. Se distribuye en formato MLX (Apple Silicon) con safetensors y codigo personalizado, por lo que esta pensada para ejecutarse en Mac mediante mlx-lm. El pipeline declarado es text-generation, con enfoque conversacional.

La relevancia de esta ficha radica en que reduce el modelo base (4B parametros nominales segun el nombre del repositorio) a 2,40 GB en disco mediante una mezcla de cuantizacion affine de 4, 6 y 8 bits con group size 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta una divergencia KL media de 0,125648 y un acuerdo top-1 del 84,17 % frente a la referencia BF16 en WikiText-2, y de 0,061266 y 87,44 % respectivamente en prosa reservada.

La informacion publicada se centra en el procedimiento de cuantizacion, las metricas de fidelidad y la compatibilidad de hardware (MacBook Air/Mini desde 16 GB de memoria unificada hasta Mac Studio Ultra de 256 GB). No se detalla la composicion del dataset de entrenamiento del modelo base, los idiomas soportados ni el rendimiento en benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; el modelo base usa `spark2_5` y codigo personalizado) |
| Parametros totales | no disponible (el ID indica 4B, pero el recuento no esta verificado y no se debe inferir del tamano de pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit MLX con mezcla 4/6/8-bit affine, group size 64, normas/escalas/sesgos en BF16; existe una variante MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato y libreria MLX, con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base XHToken/Spark-X2.6-4B (revision `3460bfa8`). No se publica informacion sobre la arquitectura interna del base (atencion, capas, atencion lineal, decodificacion especulativa, etc.), ni sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. La etiqueta `spark2_5` sugiere una familia de modelos propia del autor del base, pero no se aportan detalles tecnicos adicionales.

La innovacion destacable documentada es el esquema de cuantizacion: un reparto mixto de precision (4-bit/6-bit/8-bit) con cuantizacion affine y group size 64, manteniendo las normas, escalas y sesgos en BF16. El autor denomina a este esquema "OBS" (posiblemente Observed/ Obiettivo, no se aclara en la model card) y publica metricas de fidelidad frente a la referencia BF16. No se describe si hubo optimizacion tipo GPTQ/AWQ o ajuste de pesos tras cuantizar, aunque los repositorios enlazados (`tensix-bfp-gptq`) apuntan a una pipeline de cuantizacion propia.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Uso en Apple Silicon mediante mlx-lm (`mlx_lm.generate`), con soporte de codigo personalizado cargado desde el repositorio.
- Encaje en contextos de hasta 32K tokens segun la tabla de hardware del autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, thinking mode, vision, audio ni capacidades multilingues especificas.
- No se publican capacidades verificadas de codigo, matematicas o tareas de razonamiento con benchmarks; no se puede afirmar que las soporte mas alla de lo que un modelo de generacion de texto de proposito general puede ofrecer.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se carga con `mlx_lm.generate` en Apple Silicon y ofrece un tamano en disco de 2,40 GB, adecuado para prototipos privados sin salida a red en equipos con 16 GB de memoria unificada.
- Generacion de texto en contexto largo en escritorio: los 32K tokens de contexto permiten resumir o reescribir documentos extensos dentro de una sola pasada en MacBook Pro o Mac Studio.
- Prototipado rapido de aplicaciones LLM: al estar cuantizado a 4-bit, la carga y la generacion son rapidas en hardware Apple; es util para iterar sobre prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Evaluacion comparativa de cuantizacion: los datos de KL y top-1 del autor permiten usarlo como referencia empirica para medir la perdida de calidad al pasar de BF16 a 4-bit en tareas de generacion.
- Aplicaciones de baja latencia en local para Mac mini/MacBook Air: el modelo cabe en 16 GB de memoria unificada, lo que habilita inferencia en equipos consumer de gama media sin GPU dedicada.
- Integracion en herramientas MLX: el repositorio usa codigo personalizado y safetensors, por lo que se puede cargar con `mlx_lm` en pipelines de texto ya existentes en macOS y ejecutar задач de generacion y conversacion en bucle.

## Benchmarks y rendimiento

El autor publica fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1) en WikiText-2 y prosa reservada. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad.

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Spark-X2.6-4B-MLX-4bit (este) | 2,40 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |
| Xylolabs MLX 8-bit | 4,37 GB | 0,008918976025112695 | 96,30392156862744 % | 0,0027538514000498343 | 97,6078431372549 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,40 GB de peso en disco; en Apple Silicon se usa memoria unificada, con 16 GB de RAM total segun la tabla del autor como configuracion minima recomendada para 32K de contexto.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra). No se contemplan GPU NVIDIA; el formato MLX no es compatible con CUDA.
- Cabe en consumer: si, en cualquier Mac con al menos 16 GB de memoria unificada (MacBook Air/Mini).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), biblioteca MLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-4bit | no disponible (ID: 4B) | 32K | KL 0,125648 / top-1 84,17 % en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs Spark-X2.6-4B-MLX-8bit | no disponible (ID: 4B) | no disponible | KL 0,0089 / top-1 96,30 % en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| XHToken/Spark-X2.6-4B (base) | no disponible (ID: 4B) | no disponible | referencia BF16 | no disponible | Hugging Face (MLX) |

No se han encontrado en la informacion disponible otros modelos comparables de la misma familia o con las mismas metricas.

## Limitaciones y advertencias

- Sesgos: no se publica informacion sobre sesgos; al ser un modelo base sin documentacion de alineamiento, es probable que reproduzca sesgos presentes en sus datos de entrenamiento.
- Alucinacion: no se documenta; un modelo de 4B sin benchmarks de capacidad publicos ni datos de alineamiento (RLHF/DPO) presenta riesgo de alucinacion no cuantificado.
- Contexto: 32K segun la tabla de hardware, pero no se aporta evidencia de calidad en contextos largos.
- Idiomas: no disponibles; no se puede asumir soporte de castellano ni multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (no se describe su licencia de forma distinta a la del derivado).
- Caveat de cuantizacion: la perdida frente a BF16 es notable (top-1 del 84,17 % frente al 96,30 % de la variante 8-bit); para tareas sensibles a la precision es preferible la version 8-bit.
- Hardware: los pesos en formato MLX con codigo personalizado solo se ejecutan en Apple Silicon con mlx-lm; no son directamente utilizables en CUDA ni en frameworks estandar.
- Recuento de parametros: el tamano de pesos no debe usarse para inferir el numero de parametros ni la VRAM; no hay recuento verificado.
- Datos incompletos: faltan arquitectura del base, dataset de entrenamiento, benchmarks de capacidad, throughput y latencia; cualquier despliegue en produccion deberia validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion (BFP/GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el repositorio del modelo): ./BENCHMARKS.md
