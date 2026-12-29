# Xylolabs/gemma-4-12B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-3bit` es una cuantizacion a 3 bits en formato MLX de `google/gemma-4-12B-it`, el modelo instructivo de 12B de la familia Gemma 4 de Google DeepMind. Lo publica Xylolabs, un tercero que aplica su propio pipeline de cuantizacion con OBS (Optimization-based quantization) para reducir el peso en disco hasta 5,071 GB, pensado para ejecucion local en hardware Apple con `mlx-lm`.

El modelo base es multimodal (texto, imagen, audio y video) y cuenta con una ventana de contexto de hasta 256K tokens en los modelos medianos de la familia, con soporte de mas de 140 idiomas y modos de razonamiento configurables. Esta version cuantizada conserva la arquitectura del modelo original pero degrada la precision de las capas de atencion y MLP a 3 bits con grupos de 64 y 128 respectivamente, manteniendo los embeddings en 4 bits y las normalizaciones en BF16.

Su relevancia practica reside en que permite ejecutar un modelo de 12B con capacidades multimodales en equipos con memoria unificada limitada, a costa de una perdida de calidad significativa en la prediccion de la distribucion de tokens (KL de 2,34 en WikiText-2 y 46,72% de acuerdo top-1 frente al BF16). Es, por tanto, una opcion de ultimo recurso para entornos con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 12B de Google DeepMind); cuantizado con MLX |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (modelo denso) |
| Longitud de contexto | Hasta 256K tokens segun la documentacion de Gemma 4 (los modelos medianos soportan 256K; los pequenos 128K) |
| Tipos de cuantizacion | 3-bit affine, group_size=64 en `self_attn.{q,k,v,o}_proj`; 3-bit affine, group_size=128 en `mlp.{gate,up,down}_proj`; embeddings 4-bit affine, group_size=64; RMSNorm y `layer_scalar` en BF16 |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4; no se detallan idiomas concretos en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (pesos cuantizados compatibles con `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y Mixture-of-Experts en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). La 12B es de las variantes de tamano medio, disenada para ejecucion local con soporte multimodal nativo (texto, imagen, audio y video) y sin codificador externo para audio y vision. Incluye modos de razonamiento configurables. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion publicada por Xylolabs aplica OBS (Optimization-based quantization) sobre el checkpoint `43c9d014b231` del modelo original. La precision se reparte por grupos de capas: atencion y MLP a 3 bits, embeddings (con lm_head ligado) a 4 bits, y normalizaciones en BF16. No se documenta en la model card si se aplico RLHF, DPO u otra fase de alineacion en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo.
- Razonamiento con modos de pensamiento configurables segun la documentacion de Gemma 4.
- Procesamiento multimodal nativo del modelo base: texto, imagen (con aspect ratio y resolucion variables), audio y video, sin codificadores externos.
- Multilingue: mas de 140 idiomas segun la documentacion de la familia.
- Generacion de codigo y tareas matematicas del modelo base (sin datos especificos para esta cuantizacion).
- No se documenta soporte de tool calling ni de agentes en la informacion proporcionada.
- La cuantizacion a 3 bits degrada sustancialmente la calidad: acuerdo top-1 del 46,72% en WikiText-2, 60,41% en chat y 53,67% en texto held-out frente a BF16.

## Casos de uso

- Ejecucion local en Mac con memoria unificada limitada: el objetivo declarado por el autor es ofrecer un checkpoint de menos de 4,5 bits por peso para entornos con poca memoria (5,071 GB de repo), ejecutable con `mlx-lm` en Apple Silicon.
- Pruebas de concepto de chat multimodal en portatiles: el modelo base admite texto, imagen, audio y video, por lo que permite prototipar asistentes conversacionales locales sin codificadores separados.
- Generacion de texto borrador en aplicaciones offline: util cuando la restriccion de memoria impide cargar un modelo de 4 o 6 bits, asumiendo la perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el autor publica BENCHMARKS.md con KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite medir el impacto de la cuantizacion en una tarea concreta.
- Flujos de experimentacion con `mlx-lm`: integracion en scripts de generacion y pipelines de investigacion en MLX sin dependencias CUDA.
- Aplicaciones en las que el coste de memoria es critico y la fidelidad exacta no lo es, como resumenes orientativos, borradores de codigo o exploracion de prompts.

## Benchmarks y rendimiento

La model card publica mediciones de divergencia KL y acuerdo top-1 frente a BF16, tomadas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% |
| Xylolabs MLX 4-bit | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% |
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,1 GB de pesos en disco a 3 bits; el runtime de MLX requiere ademas memoria para KV cache, que crece con la longitud de contexto (hasta 256K tokens en el modelo base). No se han publicado estimaciones de memoria total de inferencia.
- Hardware objetivo: Apple Silicon con memoria unificada; la medicion de referencia se hizo en NVIDIA H200 con `mlx-lm`, pero el despliegue previsto es local en Mac.
- Compatibilidad con GPU de consumo: el checkpoint esta en formato MLX, por lo que el despliegue natural es en equipos Apple con memoria unificada; no se documenta soporte CUDA ni de RTX 4090, A100 o H100.
- Opciones de despliegue: `mlx-lm` (`pip install -U mlx-lm`, `mlx_lm.generate --model Xylolabs/gemma-4-12B-it-MLX-3bit --prompt "Hello"`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad frente a BF16 | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-3bit | 5,071 GB | Hasta 256K (base) | WikiText-2 top-1 46,72% | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-12B-it-MLX-4bit | 6,896 GB | Hasta 256K (base) | WikiText-2 top-1 62,83% | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-12B-it-MLX-6bit | 9,676 GB | Hasta 256K (base) | WikiText-2 top-1 81,03% | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12,652 GB | Hasta 256K (base) | WikiText-2 top-1 84,32% | Apache 2.0 | MLX safetensors |

La comparativa se limita a las cuantizaciones del mismo autor publicadas en la model card; no se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits produce una perdida muy alta de fidelidad: KL de 2,35 en WikiText-2 y acuerdo top-1 del 46,72% frente a BF16, el peor de la serie de cuantizaciones del autor. El propio autor la recomienda solo para uso con memoria limitada.
- Riesgo elevado de alucinacion y de degradacion en tareas de codigo, matematicas y razonamiento frente al modelo base, no medido en esta ficha.
- No se han publicado evaluaciones de sesgo ni de seguridad especificas para esta cuantizacion.
- La longitud de contexto efectiva puede verse reducida por limitaciones de memoria del entorno, aunque el modelo base declare hasta 256K tokens.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir el tamano de los pesos.
- Licencia Apache 2.0 segun la model card; se debe verificar tambien la licencia del modelo base `google/gemma-4-12B-it`.
- El checkpoint esta en formato MLX y no se documenta compatibilidad con otros runtimes (vLLM, llama.cpp, TGI); el uso en produccion fuera de Apple Silicon no esta soportado segun la informacion disponible.
- El modelo base es multimodal, pero la model card de esta cuantizacion no documenta pruebas especificas de calidad en audio, imagen o video tras la cuantizacion.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-12B-it-MLX-3bit](https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit)
- [Modelo base: google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- [Coleccion Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [Repositorio google-gemma en GitHub](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/)
- [Documentacion de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe tecnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Pagina de Gemma en Google DeepMind](https://deepmind.google/models/gemma/)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-3bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Xylolabs MLX 8-bit](https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit)
- [Xylolabs MLX 6-bit](https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit)
- [Xylolabs MLX 4-bit](https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit)
