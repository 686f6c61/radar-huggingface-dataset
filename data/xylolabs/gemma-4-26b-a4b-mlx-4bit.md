# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-MLX-4bit` es una cuantizacion en 4 bits, en formato MLX, del modelo `google/gemma-4-26B-A4B` de Google DeepMind. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE) y esta disenada para tareas de generacion de texto, codigo, razonamiento y comprension multimodal (texto e imagen). El sufijo A4B indica que, dentro de los 26B parametros totales, se activan aproximadamente 4B por token, lo que reduce el coste computacional en inferencia.

Esta version concreta la publica Xylolabs y esta orientada a su ejecucion en Apple Silicon mediante `mlx-lm`, con un tamano de repositorio de 14.5 GB y un contexto de trabajo de 32K tokens segun la guia de hardware del autor. Es relevante porque permite ejecutar en un Mac de gama alta un modelo de 26B parametros cuantizado a 4 bits, con una fidelidad respecto al BF16 original de aproximadamente 92,5% de acuerdo top-1 medio segun las mediciones del propio autor.

La ficha se centra en la variante cuantizada de Xylolabs. Los datos de arquitectura, entrenamiento y capacidades del modelo base provienen de la model card upstream de Google DeepMind; los datos de cuantizacion, tamano y rendimiento relativo provienen de la model card de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con variante Mixture-of-Experts (MoE), segun la familia Gemma 4 |
| Parametros totales | 26B (denominacion del modelo base) |
| Parametros activos | ~4B por token (sufijo A4B) |
| Longitud de contexto | 256K en el modelo base; 32K en la configuracion recomendada por el autor para esta cuantizacion |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | Mas de 140 idiomas segun la familia Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |
| Tamano del repositorio | 14.5 GB (14.468 GB segun la tabla de precision) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B |

## Arquitectura y entrenamiento

El modelo base `gemma-4-26B-A4B` pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y de mezcla de expertos. La variante 26B A4B es MoE: dispone de 26B parametros totales pero activa aproximadamente 4B por token, lo que permite un equilibrio entre capacidad y coste de inferencia. La familia incorpora modos de razonamiento configurables ("thinking modes"), soporte nativo de prompt de sistema y capacidades multimodales de texto e imagen (con audio en los modelos E2B, E4B y 12B). El informe tecnico de la familia es `arxiv:2607.02770`.

Esta publicacion concreta es una cuantizacion a 4 bits realizada por Xylolabs sobre los pesos BF16 del modelo base, convertidos al formato MLX para ejecucion en Apple Silicon con `mlx-lm`. El autor indica que el 2026-12-02 se reemplazaron los pesos de 4 bits, reduciendo la divergencia KL en el conjunto held-out de 0.0676 a 0.0314. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y capacidades agenticas mejoradas respecto a versiones anteriores de Gemma, segun la model card upstream.
- Soporte nativo de function calling y agentes autonomos.
- Entrada multimodal de texto e imagen con soporte de relacion de aspecto y resolucion variables (en el modelo base).
- Soporte nativo de prompt de sistema (rol `system`).
- Capacidades multilingues en mas de 140 idiomas.
- En esta variante MLX 4-bit, la model card describe los pesos como "text-only MLX weights", por lo que las capacidades de imagen del modelo base pueden no estar operativas en este paquete.

## Casos de uso

- Asistente local en Mac de gama alta: ejecucion de un modelo MoE de 26B con 32K de contexto en un Mac Studio de 32 GB o mas de memoria unificada, sin depender de la nube.
- Generacion de codigo asistida en local: el modelo base soporta function calling y capacidades de codigo, lo que permite integrarlo en editores o pipelines de desarrollo ejecutados en Apple Silicon.
- Razonamiento multi-paso y agentes: el soporte nativo de prompt de sistema y de function calling permite construir agentes que planifican y llaman a herramientas.
- Procesamiento de documentos largos: con 32K de contexto en esta cuantizacion, adecuado para resumen y analisis de documentos extensos en local.
- Atencion al cliente multilingue: la familia soporta mas de 140 idiomas, util para conversaciones multi-turno en varios idiomas.
- Prototipado e investigacion: la cuantizacion 4-bit reduce el requisito de memoria a 14.5 GB, facilitando experimentos en hardware de consumo Apple.
- Evaluacion comparativa de cuantizacion: util para estudiar la degradacion de calidad frente al BF16 original mediante las metricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 de Transformers, promediando WikiText-2, chat crudo y texto held-out:

| Variante | Tamano | WikiText-2 KL | top-1 | Raw chat KL | top-1 | Held-out KL | top-1 | Mean KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 14.468 GB | 0.030878 | 92.902% | 0.026823 | 92.961% | 0.031417 | 91.686% | 0.029706 | 92.516% | 6/7 |
| Xylolabs MLX 8-bit | 26.811 GB | 0.004689 | 97.373% | 0.004118 | 97.098% | 0.003810 | 97.255% | 0.004206 | 97.242% | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: 14.5 GB de pesos en 4 bits; con contexto de 32K se recomienda al menos 36 GB de memoria unificada en Apple Silicon segun la tabla del autor.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max con GPU de 32 o 40 nucleos, Mac Studio M5 Ultra). No se indican GPU NVIDIA ni AMD en la informacion disponible.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta; no se documenta soporte para GPU de consumo NVIDIA en este formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 en el ejemplo del autor); no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 26B totales, ~4B activos | 32K recomendado (256K en base) | MLX 4-bit, 14.5 GB | Apache 2.0 | Cuantizacion 4-bit para Apple Silicon |
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 26B totales, ~4B activos | 32K recomendado | MLX 8-bit, 26.8 GB | Apache 2.0 | Mayor fidelidad (97.2% top-1 medio) |
| google/gemma-4-26B-A4B | 26B totales, ~4B activos | 256K | BF16 (Transformers) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, Llama o Qwen de tamano similar).

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: acuerdo top-1 medio de 92,5% frente al BF16, con divergencia KL media de 0.0297.
- La model card describe esta variante como "text-only MLX weights", por lo que las capacidades de imagen del modelo base pueden no estar disponibles en este paquete.
- El contexto recomendado por el autor para esta cuantizacion es de 32K, inferior a los 256K del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de fiabilidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- Dependencia de `mlx-lm` y hardware Apple Silicon; no es portable directamente a otros backends sin reconversion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub: https://github.com/google-gemma
