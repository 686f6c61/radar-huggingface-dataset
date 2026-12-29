# Xylolabs/gemma-4-12B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-6bit` es una cuantizacion en 6 bits del modelo multimodal `google/gemma-4-12B`, publicada por Xylolabs en formato MLX (safetensors) para ejecucion local en hardware Apple Silicon mediante `mlx-lm`. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) y esta disenada para despliegue en dispositivos de consumo.

La relevancia de esta variante radica en el equilibrio entre tamano y fidelidad numerica: el repo ocupa 10,1 GB y, segun la model card, conserva un 96,69% de top-1 agreement frente a BF16 en WikiText-2 y un 97,55% en chat, con una divergencia KL de 0,005160 y 0,003740 respectivamente. Frente a las variantes de 4 y 3 bits del mismo autor (92,49% y 87,04% de top-1 en chat), la cuantizacion de 6 bits reduce drasticamente el error de cuantizacion con un incremento moderado de peso.

La pipeline declarada es `image-text-to-text` y el modelo base soporta entradas de texto, imagen, video y audio, con una ventana de contexto de hasta 256K tokens en los modelos medianos y soporte de mas de 140 idiomas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Unified, encoder-free multimodal (procesa texto, imagen, video y audio sin encoders separados); el modelo base ofrece variantes densas y MoE, pero la model card de esta cuantizacion no especifica cual corresponde a 12B |
| Parametros totales | 12B (segun el identificador del modelo base); el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens en el modelo base (los modelos pequenos de la familia tienen 128K) |
| Tipos de cuantizacion | 6 bits (formato MLX); el autor publica tambien variantes de 3, 4 y 8 bits |
| Idiomas soportados | mas de 140 idiomas segun la model card del modelo base; el campo de idiomas del repo figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados para la libreria MLX (repo de 10,1 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Gemma 4 Unified, un diseno multimodal sin encoders separados que integra de forma nativa la comprension de audio e imagen junto con texto y video. Segun la model card de Google DeepMind, la familia combina variantes densas y Mixture-of-Experts, incluye modos de razonamiento configurables, soporte nativo del rol `system` en el prompt y ventanas de contexto de 128K en los modelos pequenos y 256K en los medianos. La entrada admite imagenes con relacion de aspecto y resolucion variables. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible.

La contribucion de esta cuantizacion es metodologica: Xylolabs convierte los pesos de `google/gemma-4-12B` (revision `1a2c77293925`) a MLX y los cuantiza a 6 bits. La evaluacion publicada mide la divergencia KL y el top-1 agreement frente a BF16 sobre WikiText-2, un conjunto de chat y texto held-out, ejecutando `mlx-lm` sobre NVIDIA H200. El repositorio referencia una tecnica propietaria del autor (`tensix-bfp-gptq`), aunque la model card no describe el algoritmo de cuantizacion en detalle.

## Capacidades

- Generacion de texto, razonamiento con modos de thinking configurables (etiquetas think) y tareas de codigo y matematicas, segun las mejoras de la familia Gemma 4.
- Comprension multimodal nativa: entrada de imagen con relacion de aspecto y resolucion variables, video y audio en los modelos E2B, E4B y 12B.
- Soporte nativo de function calling para construccion de agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingue: mas de 140 idiomas segun el modelo base.
- Razonamiento multi-paso y flujos agenticos, con mejoras declaradas en benchmarks de programacion.
- Inferencia local en Apple Silicon gracias al formato MLX, sin necesidad de servidores GPU dedicados.

## Casos de uso

- Asistente de programacion en local para desarrolladores con Mac: el modelo puede ejecutarse con `mlx-lm` sin enviar codigo a la nube y aprovechar el soporte de function calling para invocar herramientas del entorno.
- Atencion al cliente multimodal: admite conversaciones multi-turno con imagenes (capturas de pantalla, fotos de productos) y un contexto de hasta 256K tokens, adecuado para historiales largos de soporte.
- Analisis de video y audio en dispositivo: la arquitectura encoder-free permite transcribir y describir contenido audiovisual en portatiles, util en reuniones, accesibilidad y edicion de medios.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling y el rol `system` facilitan integrar el modelo como agente que revisa pulls requests, propone parches y ejecuta herramientas de build.
- Prototipado agentico sin infraestructura GPU: el formato MLX y el tamano de 10,1 GB permiten desarrollar agentes multi-paso en MacBook antes de escalar a servidores.
- Razonamiento y analisis documental multilingue: con mas de 140 idiomas y modo thinking, es apto para resumen y extraccion sobre documentos en idiomas distintos del ingles, incluyendo imagenes de paginas escaneadas.
- Investigacion de cuantizacion: la tabla comparativa de KL y top-1 de 3, 4, 6 y 8 bits frente a BF16 sirve de referencia reproducible para estudiar el impacto de la precision reducida en modelos multimodales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad numerica de la cuantizacion frente a BF16 (medidas con `mlx-lm` sobre NVIDIA H200, no benchmarks de capacidades como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (este modelo) | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% |
| MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% |
| MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% |
| MLX 3-bit | 5,978 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 10,1 GB solo para los pesos en 6 bits; con overhead de KV cache y activaciones, se recomienda un minimo de 14-16 GB de memoria unificada para contextos moderados. La model card no cuantifica el KV cache.
- Hardware objetivo: Apple Silicon mediante MLX (`mlx-lm`). Un Mac con 16 GB puede cargar el modelo con margen ajustado; 24 GB o mas es comodo para contextos largos.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) por tamano de pesos, pero el formato MLX esta pensado para Apple Silicon; no se documenta despliegue CUDA de esta variante en concreto.
- No cabe en GPUs de 8-12 GB sin cuantizacion adicional (la variante 4-bit del autor, de 6,90 GB, es la opcion para 10-12 GB).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-6bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles. Las mediciones publicadas corresponden a fidelidad numerica, no a velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento / notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-MLX-6bit | 12B | hasta 256K | Apache 2.0 | MLX safetensors, 10,11 GB | 96,69% top-1 WikiText-2, 97,55% chat frente a BF16 |
| Xylolabs gemma-4-12B-MLX-8bit | 12B | hasta 256K | Apache 2.0 | MLX safetensors, 12,65 GB | 97,52% top-1 WikiText-2, 98,00% chat; mayor fidelidad, +2,5 GB |
| Xylolabs gemma-4-12B-MLX-4bit | 12B | hasta 256K | Apache 2.0 | MLX safetensors, 6,90 GB | 91,54% top-1 WikiText-2, 92,49% chat; IDR para GPUs de menor memoria |
| google/gemma-4-12B (base) | 12B | hasta 256K | Apache 2.0 | pesos sin cuantizar | Referencia BF16 de la comparativa |

No se dispone de datos de modelos comparables de otros fabricantes (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de fidelidad frente a BF16 (top-1 agreement del 96,69% en WikiText-2 y 96,33% en held-out); en tareas sensibles a errores exactos conviene la variante de 8 bits.
- La evaluacion publicada se realizo sobre H200 con `mlx-lm`; no hay datos de rendimiento en el hardware objetivo final (Mac), por lo que la latencia real en un portatil es una incognita.
- El repo indica que el recuento de parametros no esta verificado; el tamano de 12B procede del identificador del modelo base, no del repo cuantizado.
- No se detallan sesgos del modelo base ni tasas de alucinacion en la informacion disponible.
- La model card del modelo base se trunca en la seccion "Models Overview"; los datos de entrenamiento y las restricciones adicionales de uso explicadas en la documentacion de Gemma 4 pueden no estar recogidos aqui.
- Aunque la licencia declarada es Apache 2.0, debe verificarse la compatibilidad con los terminos del modelo original de Google antes de uso comercial.
- La ventana de 256K tokens corresponde a los modelos medianos de la familia; no se confirma en la ficha la longitud efectiva de esta variante cuantizada.
- El soporte de audio y video depende de que la implementacion de MLX y la pipeline de `mlx-lm` lo expongan; la model card solo muestra un ejemplo de generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Benchmark completo de cuantizaciones: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit/blob/main/BENCHMARKS.md
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
