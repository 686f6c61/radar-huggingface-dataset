# Xylolabs/gemma-4-12B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-6bit` es una cuantizacion a 6 bits en formato MLX del modelo multimodal `google/gemma-4-12B`, desarrollado por Google DeepMind y redistribuido por Xylolabs. El modelo base pertenece a la familia Gemma 4, que procesa texto, imagen, video y audio de forma nativa —sin codificadores externos— y genera texto; la version 12B esta disenada para ejecucion local en dispositivos de consumo, con soporte multimodal y una ventana de contexto de hasta 256K tokens segun la documentacion del modelo base.

La relevancia de esta ficha concreta radica en la cuantizacion: reduce el peso de los pesos a 10,11 GB (frente a 12,65 GB en 8 bits), lo que permite ejecutar un modelo de razonamiento multimodal de 12B en ordenadores Apple Silicon con MLX, manteniendo una fidelidad alta respecto al BF16 (KL de 0,005160 en WikiText-2 y 96,69% de acuerdo top-1). El modelo incluye modos de pensamiento configurables, soporte nativo de funcion calling y soporte del rol `system`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificada (texto, imagen, video y audio nativos, sin codificadores externos) |
| Parametros totales | 12B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (segun la documentacion de Gemma 4 para modelos medios) |
| Tipos de cuantizacion | 6-bit (esta version); el autor publica tambien 3-bit, 4-bit y 8-bit |
| Idiomas soportados | Mas de 140 idiomas (segun el modelo base); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B` es un modelo multimodal unificado de Google DeepMind que integra procesamiento de texto, imagen con relacion de aspecto y resolucion variables, video y audio de forma nativa, prescindiendo de encoders separados. La familia Gemma 4 combina arquitecturas Dense y Mixture-of-Experts; la variante 12B pertenece a los modelos de tamano medio con ventana de contexto de hasta 256K tokens. El modelo base se publica en variantes pre-entrenada e instruction-tuned, con modos de pensamiento configurables y soporte nativo del rol `system`.

Esta version concreta es una conversion y cuantizacion de Xylolabs sobre el commit `1a2c77293925` del modelo base, con cuantizacion a 6 bits en MLX. La evaluacion de fidelidad se realizo en una NVIDIA H200 con `mlx-lm` frente al modelo BF16, midiendo divergencia KL y acuerdo top-1 en WikiText-2, chat y texto retenido; los resultados se recogen en la seccion de benchmarks. No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento configurable mediante modos de pensamiento (etiquetas think).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de video y audio de forma nativa en la variante 12B.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilinguismo en mas de 140 idiomas.
- Ejecucion local optimizada en dispositivos de consumo mediante MLX en Apple Silicon.

## Casos de uso

- **Asistente multimodal en portatil Apple Silicon**: ejecucion local con `mlx-lm` de un modelo que entiende texto, imagen, audio y video sin dependencias de red, adecuado para prototipos de investigacion y demos privadas.
- **Analisis de documentos con imagenes**: extraccion de informacion de capturas, diagramas o PDFs renderizados combinando vision y generacion de texto en una unica llamada.
- **Transcripcion y comprension de audio**: procesamiento de notas de voz o grabaciones junto con texto de contexto, gracias a la comprension de audio nativa de la variante 12B.
- **Agentes con function calling**: integracion en pipelines automatizados donde el modelo decide llamadas a herramientas mediante el soporte nativo de tool calling y el rol `system`.
- **Asistente de programacion local**: generacion y revision de codigo en entornos sin GPU dedicada, aprovechando la ventana de contexto de hasta 256K tokens para ficheros y repositorios extensos.
- **Razonamiento multi-paso con modo thinking**: tareas de analisis que requieren cadena de razonamiento explícita, activando los modos de pensamiento configurables.
- **Evaluacion comparativa de cuantizaciones**: el propio repositorio actua como caso de uso para medir el impacto de la cuantizacion 6-bit frente a 4, 8 y 3 bits en tareas de generacion.

## Benchmarks y rendimiento

Evaluacion de fidelidad de la cuantizacion realizada por el autor en NVIDIA H200 con `mlx-lm` frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| Xylolabs MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | — |
| Xylolabs MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | — |
| Xylolabs MLX 3-bit | 5,978 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: los pesos en 6-bit ocupan 10,11 GB, por lo que se recomienda al menos ~12 GB de memoria unificada o VRAM para ejecucion con margen para KV cache.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (SoC M-series); la evaluacion de fidelidad del autor se hizo en NVIDIA H200 con `mlx-lm`.
- Cabe en GPU de consumo Apple Silicon con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA de consumo via MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-6bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Cuantizacion | Contexto | Licencia |
|---|---:|---:|---|---:|---|
| Xylolabs gemma-4-12B-MLX-6bit | 12B | 10,11 GB | 6-bit | Hasta 256K | Apache 2.0 |
| Xylolabs gemma-4-12B-MLX-8bit | 12B | 12,65 GB | 8-bit | Hasta 256K | Apache 2.0 |
| Xylolabs gemma-4-12B-MLX-4bit | 12B | 6,90 GB | 4-bit | Hasta 256K | Apache 2.0 |
| Xylolabs gemma-4-12B-MLX-3bit | 12B | 5,978 GB | 3-bit | Hasta 256K | Apache 2.0 |
| google/gemma-4-12B (BF16) | 12B | no disponible | BF16 | Hasta 256K | Apache 2.0 |

La comparativa con modelos de otras familias o cuantizaciones ajenas a este repositorio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros y el tamano del modelo base no estan verificados; la documentacion de Hugging Face indica explicitamente que no se debe inferir el tamano de pesos ni VRAM a partir del recuento.
- La lista de idiomas concretos no esta publicada en la ficha, solo la referencia genérica a mas de 140 idiomas del modelo base.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de mitigacion para esta cuantizacion.
- Los sesgos conocidos del modelo no estan documentados en la informacion disponible.
- El formato MLX limita el despliegue a entornos Apple Silicon o a herramientas compatibles; no se ofrece GGUF ni safetensors para transformers en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base `google/gemma-4-12B` referenciados en la model card original.
- Las metricas reportadas miden fidelidad frente al BF16, no calidad absoluta frente a otros modelos; un KL bajo no garantiza comportamiento equivalente en todas las tareas.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-12B-MLX-6bit](https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit)
- [Modelo base: google/gemma-4-12B](https://huggingface.co/google/gemma-4-12B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-6bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Informe tecnico de Gemma 4 (arXiv)](https://arxiv.org/abs/2607.02770)
- [Blog de lanzamiento de Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/)
- [Documentacion de Gemma](https://ai.google.dev/gemma/docs/core)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Coleccion Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [Repositorio GitHub de Google Gemma](https://github.com/google-gemma)
- [Pagina de modelos Gemma de Google DeepMind](https://deepmind.google/models/gemma/)
- [Variante 8-bit](https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit)
- [Variante 4-bit](https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit)
- [Variante 3-bit](https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit)
