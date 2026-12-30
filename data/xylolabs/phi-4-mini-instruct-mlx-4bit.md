# Xylolabs/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon MLX del modelo microsoft/Phi-4-mini-instruct (revision `cfbefacb`), publicada por Xylolabs. Su proposito es ofrecer una version compacta y ejecutable en memoria unificada de Apple (MacBook, Mac mini, Mac Studio) sin salir del ecosistema mlx-lm, reduciendo el peso a 2,6 GB de repositorio y 2,55 GB de pesos efectivos.

Es relevante porque la cuantizacion no es uniforme: emplea precision mixta 4-bit/6-bit/8-bit con cuantizacion estilo OBS (saliencia), agrupacion affine con `group_size=64` y normas, escalas y sesgos en BF16. El autor reporta una divergencia KL media frente a la referencia BF16 de 0,10626 en WikiText-2 y 0,13925 en prosa reservada, con una tasa de coincidencia top-1 del 83,59% y 81,32% respectivamente.

El modelo base es un transformer de la familia Phi-4-mini orientado a generacion de texto conversacional e instrucciones. La ventana de contexto reportada en la tabla de hardware del autor es de 32K tokens. La licencia es MIT, lo que facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia phi3, modelo base microsoft/Phi-4-mini-instruct) |
| Parametros totales | no disponible (el recuento de parametros del indice de Hugging Face no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits con precision mixta 4-bit/6-bit/8-bit, cuantizacion OBS, agrupacion affine g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-instruct, es un transformer de la familia phi3 entrenado para instrucciones y conversacion. Esta ficha cubre una cuantizacion post-entrenamiento realizada por Xylolabs sobre la revision `cfbefacb` del modelo original: no se reentrena ningun parametro, se comprime con precision mixta de 4, 6 y 8 bits y se preservan en BF16 las normas, las escalas y los sesgos para limitar la degradacion.

La innovacion destacable de esta publicacion es el esquema de cuantizacion OBS (basado en importancia de pesos o segundos orden) con asignacion mixta de bits y grupo affine de tamano 64. El autor publica metricas de fidelidad frente a BF16, no de downstream benchmarks: divergencia KL media y coincidencia top-1 sobre WikiText-2 y prosa reservada. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada por instrucciones en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Phi-4-mini-instruct.
- Inferencia local en Apple Silicon mediante `mlx-lm` (biblioteca MLX).
- Ejecucion en memoria unificada desde 16 GB con contexto de hasta 32K tokens.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling, function calling o modo thinking: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistente local en MacBook Air o Mac mini de 16 GB: el modelo cabe en memoria unificada con contexto de 32K, lo que permite mantener conversaciones multi-turno en local sin depender de servicios en la nube.
- Desarrollo de aplicaciones Apple Silicon con `mlx-lm`: el quickstart (`mlx_lm.generate --model Xylolabs/Phi-4-mini-instruct-MLX-4bit`) permite integrar el modelo en scripts Python y flujos de trabajo locales en pocos minutos.
- Prototipado de agentes de codigo en local: el autor documenta un prompt de arranque rapido para agentes y enlaza la guia de Model Zoo, pensado para agentes de programacion que orquestan modelos locales.
- Clasificacion y resumen de documentos con contexto de 32K: adecuado para lotes de texto de longitud media en equipos de escritorio Mac sin GPU dedicada.
- Experimentacion academica con cuantizacion: la publicacion incluye metricas de fidelidad frente a BF16 (KL media y top-1) y un fichero BENCHMARKS.md, lo que facilita comparar el efecto de la cuantizacion 4-bit frente a la variante 8-bit del mismo autor.
- Evaluacion de calidad de cuantizaciones: el repositorio sirve como referencia reproducible para medir el coste de precision a cambio de memoria en modelos Phi-4-mini, comparando 4-bit (2,55 GB) frente a 8-bit (4,08 GB).
- Integracion en pipelines de extraccion de informacion y generacion de borradores en entorno macOS, donde la latencia de carga del modelo (2,6 GB en disco) es baja comparada con variantes BF16.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Variante | Tamano de pesos | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, affine g=64, BF16 normas/escalas/sesgos) | 2,55 GB | 0,10626 | 83,59% | 0,13925 | 81,32% |
| Xylolabs MLX 8-bit | 4,08 GB | 0,07758 | 86,05% | 0,11291 | 83,14% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en Apple Silicon (MacBook Air o Mac mini), con contexto de hasta 32K tokens segun la tabla del autor. La variante de 8 bits necesita 4,08 GB de pesos, por lo que 16 GB tambien la admiten con menos margen de contexto.
- Hardware soportado segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, con configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- GPU dedicadas de NVIDIA o AMD: no aplica; la cuantizacion esta en formato MLX, especifico de Apple Silicon. No es compatible directamente con CUDA.
- Entorno de despliegue: `mlx-lm` (instalacion via `pip install -U mlx-lm`). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para este artefacto, y el formato MLX no es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano de pesos | Contexto | Licencia | Fidelidad / benchmark |
|---|---|---:|---:|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | MLX 4-bit OBS precision mixta | 2,55 GB | 32K | MIT | WikiText-2 KL 0,10626, top-1 83,59% |
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | MLX 8-bit | 4,08 GB | 32K | MIT | WikiText-2 KL 0,07758, top-1 86,05% |
| microsoft/Phi-4-mini-instruct | BF16 (referencia) | no disponible | no disponible | MIT | Referencia frente a la que se miden las KL |

No se dispone en la informacion proporcionada de comparativas frente a otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo ni de modelos de tamano equivalente.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: KL media de 0,10626 en WikiText-2 y 0,13925 en prosa reservada, con una coincidencia top-1 del 83,59% y 81,32% frente a BF16. Aceptable para aplicaciones generales, pero puede afectar tareas de razonamiento o codigo sensibles a errores.
- Si se requiere mayor fidelidad, el autor proporciona una variante 8-bit (4,08 GB) con KL de 0,07758 y 0,11291, a cambio de un 60% mas de peso en disco.
- Restriccion de plataforma: el formato MLX solo se ejecuta de forma nativa en Apple Silicon via `mlx-lm`. No hay pesos GGUF, safetensors estandar ni compatibilidad con CUDA en este repositorio.
- Riesgo de alucinacion heredado del modelo base; esta cuantizacion no incorpora mitigacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada para esta cuantizacion; deben asumirse los del modelo base microsoft/Phi-4-mini-instruct.
- Idiomas soportados: no se declaran en la model card. La informacion sobre cobertura multilingue es no disponible.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; deben respetarse los terminos MIT del modelo base.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que la evaluacion de capacidades se basa en la fidelidad frente a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
