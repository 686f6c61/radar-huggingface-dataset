# Xylolabs/Tess-4.5-26B-A3B-MLX

## Resumen
Tess-4.5-26B-A3B-MLX es una cuantizacion para el framework MLX del modelo Tess-4.5-26B-A3B de migtissera, publicada por Xylolabs el 29 de noviembre de 2026 y actualizada el 22 de diciembre del mismo ano. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 26.000 millones de parametros totales y 3.000 millones activos, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text) y optimizado para ejecucion en hardware de Apple mediante MLX.

La contribucion principal de esta version es la cuantizacion mixta: las capas de expertos usan NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23, mientras que atencion, embeddings y LM head se mantienen en bf16 o en 8 bits afines segun variante. El resultado son pesos de entre 18,12 GB y 19,59 GB que, segun el autor, conservan una divergencia KL media inferior a 0,003 frente a los pesos F32 en WikiText-2, con mas del 97 % de acuerdo top-1.

Es relevante porque permite ejecutar un MoE multimodal de 26B en equipos con memoria unificada de Apple Silicon, algo que en bf16 requeriria alrededor del doble de espacio. La arquitectura subyacente es `inkling2_loop`, de thinkingmachines/Inkling-2-Mini, y su soporte en mlx-lm depende de un pull request aun no fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE `inkling2_loop` (26B-A3B), multimodal imagen-texto-a-texto |
| Parametros totales | ~26.000 millones (segun nombre del modelo) |
| Parametros activos | ~3.000 millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 + MXFP8 en expertos; bf16 o 8-bit affine (group size 64) en atencion, embeddings y LM head; vision en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`) |
| Variantes | `native`: 19,59 GB (expertos NVFP4/MXFP8, resto bf16). `q8`: 18,12 GB (resto en 8-bit affine, vision bf16) |
| Tamano del repositorio | 37,7 GB |
| Modelo base | migtissera/Tess-4.5-26B-A3B |

## Arquitectura y entrenamiento
La arquitectura declarada en la model card es `inkling2_loop`, heredada de thinkingmachines/Inkling-2-Mini, y se corresponde con un modelo Mixture of Experts: de 26.000 millones de parametros totales, alrededor de 3.000 millones se activan por token. El pipeline es image-text-to-text, lo que implica un codificador visual combinado con un decodificador de lenguaje; la model card indica que el modulo de vision se mantiene en bf16 en ambas variantes.

No se proporcionan datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO). La informacion tecnica disponible se centra en el proceso de cuantizacion, no en el entrenamiento. Xylolabs aplica un esquema escalonado de cuantizacion: las 20 primeras capas de expertos en NVFP4 (4 bits de coma flotante) y las 4 ultimas en MXFP8 (8 bits de coma flotante), mientras que las componentes sensibles (atencion, embeddings, LM head) permanecen en bf16 en la variante `native` o en 8-bit affine con grupo de 64 en la variante `q8`. El autor reporta que esta combinacion minimiza la perdida de calidad frente a los pesos F32.

## Capacidades
- Generacion de texto y comprension multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y conversacion en ingles.
- Funcionamiento como modelo base de 26B con activacion dispersa de ~3B parametros, lo que reduce el coste computacional por token.
- Compatible con el runtime MLX y con `mlx-lm` (rama que incorpora la arquitectura `inkling2_loop`).
- Soporte de vision mediante torre visual en bf16.
- No hay informacion disponible sobre tool calling, function calling, uso como agente, modo de razonamiento explicito ni capacidades de audio en la documentacion proporcionada.

## Casos de uso
- Asistencia conversacional local en Mac: el modelo puede ejecutarse en Apple Silicon con memoria unificada de ~24-32 GB en la variante `q8`, lo que permite ofrecer un chatbot privado sin conexion a APIs externas.
- Analisis de imagenes con descripcion textual sobre portatiles: al incluir entrada imagen-texto, es adecuado para tareas de captioning, preguntas sobre imagenes y extraccion de informacion visual en entornos donde no se quiere enviar datos a la nube.
- Prototipado de productos sobre MLX: equipos que desarrollan aplicaciones nativas para macOS pueden integrar el modelo con la libreria `mlx` y `mlx-lm` sin salir del ecosistema Apple.
- Investigacion academica sobre cuantizacion: la model card incluye metricas KL y top-1 frente a F32, lo que permite usar esta ficha como referencia para evaluar esquemas NVFP4/MXFP8 frente a bf16.
- Inferencia offline con requisitos de privacidad: al ser Apache-2.0 y ejecutable en local, encaja en entornos con politicas que prohiben el envio de prompts a servicios gestionados.
- Fine-tuning experimental en Apple Silicon: el modelo base migtissera/Tess-4.5-26B-A3B puede servir como punto de partida para adaptaciones en ingles, aunque no hay scripts de fine-tuning en el repositorio.
- Demos y evaluaciones comparativas de calidad de cuantizacion: las variantes `native` y `q8` permiten comparar en el mismo hardware la perdida de calidad entre bf16 y 8-bit affine.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente a los pesos F32 en MLX, sobre chunks de 512 tokens:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs native | 19,59 GB | 0,0025 | 97,98 % | 0,0102 | 97,51 % | 0,0024 | 98,07 % |
| Xylolabs Q8 | 18,12 GB | 0,0030 | 97,73 % | 0,0131 | 97,30 % | 0,0027 | 97,87 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a un archivo BENCHMARKS.md y a dos graficas (`mean-kl-by-size` y `top1-by-size`) del repositorio para el detalle completo.

## Requisitos de hardware
- Memoria necesaria: 18,12 GB (variante `q8`) y 19,59 GB (variante `native`) solo para los pesos; a ello hay que sumar el cache KV y buffers de ejecucion. Se recomienda al menos 24 GB de memoria unificada y 32 GB para margen de contexto largo.
- Hardware objetivo: equipos Apple Silicon con memoria unificada, ya que el paquete usa la libreria `mlx`. No se ofrecen pesos GGUF ni versiones para CUDA en esta publicacion.
- GPU NVIDIA/A100/H100: no aplicable a esta variante MLX; para CUDA habria que usar el modelo base `migtissera/Tess-4.5-26B-A3B` u otra cuantizacion.
- Despliegue: `mlx_lm.generate` o `mlx_lm.server` con `mlx-lm` instalado desde la rama `inkling2-mini` del PR 2086. No hay soporte documentado en vLLM, llama.cpp ni Ollama para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Tess-4.5-26B-A3B-MLX | 26B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 | MLX, safetensors |
| migtissera/Tess-4.5-26B-A3B | 26B totales / 3B activos | no disponible | Apache-2.0 (segun ficha) | safetensors, modelo base sin cuantizar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo de referencia de la arquitectura `inkling2_loop` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la unica comparacion objetiva es la de cuantizacion frente a F32 reflejada en la tabla de benchmarks.

## Limitaciones y advertencias
- Idioma: la ficha declara unicamente ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Dependencia experimental: la arquitectura `inkling2_loop` requiere instalar `mlx-lm` desde un pull request no fusionado (`ml-explore/mlx-lm#2086`), por lo que la API puede cambiar y el repositorio no es compatible todavia con instalaciones estables.
- Plataforma: solo funciona en Apple Silicon via MLX; no hay versiones para CUDA, ROCm ni CPU generica en este repositorio.
- Contexto: la longitud de contexto no esta documentada; planificar despliegues asumiendo un contexto limitado y validar en produccion.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de seguridad; como todo modelo de lenguaje, puede generar contenido incorrecto.
- Sesgos: no hay informacion sobre sesgos demograficos o culturales del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del componente Inkling-2-Mini antes de redistribuir.
- Cuantizacion: las capas de expertos en NVFP4 pueden degradar tareas sensibles a precision numerica; la model card reporta KL creciente en dominio de chat (0,0102 y 0,0131) frente a WikiText-2 (~0,0025-0,0030).
- Soporte comunitario: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion en produccion.

## Enlaces
- [Xylolabs/Tess-4.5-26B-A3B-MLX en Hugging Face](https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-MLX)
- [Modelo base migtissera/Tess-4.5-26B-A3B](https://huggingface.co/migtissera/Tess-4.5-26B-A3B)
- [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Guia de ejecucion en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/tess-4.5-26b-a3b-mlx/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Pull request 2086 de mlx-lm (arquitectura inkling2_loop)](https://github.com/ml-explore/mlx-lm/pull/2086)
- [Rama inkling2-mini de jundot/mlx-lm](https://github.com/jundot/mlx-lm/tree/inkling2-mini)
- [Repositorio de assets de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
