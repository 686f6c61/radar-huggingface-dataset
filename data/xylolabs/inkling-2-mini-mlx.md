# Xylolabs/Inkling-2-Mini-MLX

## Resumen

Inkling-2-Mini MLX es una compilación cuantizada del modelo thinkingmachines/Inkling-2-Mini, publicada por Xylolabs para su ejecución sobre MLX, el framework de Apple Silicon. Se trata de una conversión de pesos orientada a inferencia local en hardware de Apple, en la que se conserva la arquitectura original (denominada `inkling2_loop`, de tipo mezcla de expertos) pero se sustituye el drafter MTP del modelo base por una configuración sin decodificación especulativa.

El modelo base, desarrollado por Thinking Machines Lab, es un MoE de propósito general para generación de texto. La versión MLX se distribuye en dos carpetas con estrategias de cuantización distintas: `native`, con capas NVFP4 y MXFP8 y el resto en bf16 (19,59 GB), y `q8`, que además cuantiza atención, embeddings y cabeza LM a 8 bits afín con grupo 64 (18,12 GB). Ambas incluyen la torre de visión en bf16.

La relevancia de esta ficha es doble: por un lado, documenta una ruta de despliegue concreta para MLX que requiere una rama no fusionada de mlx-lm; por otro, sirve de referencia sobre la precisión de la cuantización, con divergencia KL frente a los pesos F32 por debajo de 0,021 en todos los conjuntos evaluados. La licencia es Apache 2.0, con la salvedad de la política de uso aceptable del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (mezcla de expertos, MoE); sin drafter MTP en esta build |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), bf16 para el resto en `native`; en `q8` ademas 8-bit affine group 64 en atencion, embeddings y cabeza LM; vision en bf16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (sujeta ademas a la Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La build reproduce la arquitectura `inkling2_loop` del modelo base `thinkingmachines/Inkling-2-Mini`, una red de mezcla de expertos con atención y capas densas. La conversión de Xylolabs aplica cuantizacion por bloques de distinta precision segun la profundidad: las capas 0-19 usan NVFP4 y las capas 20-23 usan MXFP8, mientras que el resto de tensores permanece en bf16 en la variante `native`. La variante `q8` anade cuantizacion 8-bit affine con tamano de grupo 64 sobre atención, embeddings y cabeza LM, y mantiene la torre de vision en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card de esta conversion no los detalla. La innovacion tecnica destacable de esta build es la eliminacion del drafter MTP del modelo base, lo que simplifica el grafo de inferencia a costa de renunciar a la decodificacion especulativa. La evaluacion de precision reportada mide divergencia KL media y acuerdo top-1 frente a los pesos F32 sobre MLX, en fragmentos de 512 tokens de WikiText-2 (80 fragmentos), chat (40) y texto reservado (40).

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Procesamiento de vision: la build incluye torre de vision en bf16, por lo que conserva la capacidad multimodal del modelo base.
- Razonamiento multi-paso y conversacion multi-turno, heredados de la arquitectura MoE del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: la build esta pensada para ejecutarse con `mlx_lm.generate` sobre chips Apple, lo que permite desplegar un MoE multimodal en un equipo de sobremesa o portatil de gama alta sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: la variante `q8` ocupa 18,12 GB y mantiene un acuerdo top-1 del 96,94 % en chat respecto a F32, suficiente para iterar en local antes de pasar a produccion.
- Evaluacion de tecnicas de cuantizacion: los datos de divergencia KL y acuerdo top-1 por conjunto permiten comparar el impacto de NVFP4/MXFP8 frente a F32 en una arquitectura MoE real.
- Procesamiento de documentos con componente visual: al conservar la torre de vision en bf16, puede emplearse para tareas de comprension de imagen y texto en entornos locales.
- Investigacion sobre decodificacion sin drafter: al eliminar el MTP, sirve para medir el coste en latencia y throughput de prescindir de decodificacion especulativa en MLX.
- Despliegue en pipelines de generacion de texto en ingles con requisitos de licencia permisiva: Apache 2.0 facilita la integracion en productos comerciales, con la salvedad de la politica de uso aceptable del modelo base.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a los pesos F32, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `native` | 19,59 GB | 0,0025 | 97,86 % | 0,0190 | 97,34 % | 0,0022 | 98,08 % |
| `q8` | 18,12 GB | 0,0028 | 97,69 % | 0,0208 | 96,94 % | 0,0027 | 98,05 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 20 GB libres para cargar la variante `native` (19,59 GB de pesos) y al menos 19 GB para `q8` (18,12 GB), mas el espacio de activaciones y cache KV.
- Hardware objetivo: equipos Apple Silicon con memoria unificada suficiente; no se distribuye en formatos para GPU NVIDIA o AMD.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, la build es exclusiva de MLX.
- Cabe en consumer: si, en Mac con 24 GB o 32 GB de memoria unificada como minimo; en configuraciones de 16 GB no es viable.
- Despliegue: mlx-lm instalado desde la rama `inkling2-mini` del repositorio de jundot, ya que la arquitectura `inkling2_loop` aun no esta fusionada (PR 2086 de mlx-lm).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini MLX (`native`) | no disponible | no disponible | safetensors MLX (NVFP4/MXFP8/bf16) | Apache 2.0 + AUP | Hugging Face, 19,59 GB |
| Inkling-2-Mini MLX (`q8`) | no disponible | no disponible | safetensors MLX (8-bit affine) | Apache 2.0 + AUP | Hugging Face, 18,12 GB |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base, incluye drafter MTP) |

No se dispone de datos de rendimiento en tareas para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Requiere instalar mlx-lm desde una rama no fusionada (PR 2086), lo que implica riesgo de cambios incompatibles y falta de soporte estable.
- La build elimina el drafter MTP del modelo base, por lo que no se beneficia de decodificacion especulativa; el impacto en latencia no se ha cuantificado.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- Sesgos: no se documentan en la model card; deben asumirse los del modelo base y sus datos de entrenamiento.
- La licencia Apache 2.0 se complementa con la Acceptable Use Policy de Thinking Machines Lab, que puede restringir determinados usos comerciales; conviene revisarla antes de produccion.
- La cuantizacion introduce divergencia respecto a F32, mayor en el conjunto de chat (KL 0,019-0,021) que en texto generico (KL 0,002-0,003).
- No hay informacion sobre contexto maximo, parametros totales ni activos, lo que dificulta el dimensionamiento de despliegues a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pull request de mlx-lm con la arquitectura `inkling2_loop`: https://github.com/ml-explore/mlx-lm/pull/2086
- Rama de instalacion: https://github.com/jundot/mlx-lm/tree/inkling2-mini
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
