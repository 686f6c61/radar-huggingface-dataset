# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-8bit` es una cuantizacion a 8 bits en formato MLX del modelo `google/gemma-4-12B`, publicada por Xylolabs el 1 de diciembre de 2026 y orientada a la ejecucion local en hardware Apple Silicon mediante la libreria `mlx-lm`. El modelo base, desarrollado por Google DeepMind, pertenece a la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts (MoE) en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B).

Se trata de una variante "unified" (etiqueta `gemma4_unified`) del modelo de 12 000 millones de parametros, con capacidades multimodales nativas (texto, imagen y audio) sin codificadores externos, pensada para despliegues reducidos en dispositivos de consumo. Segun la model card del autor original, la familia Gemma 4 anuncia una ventana de contexto de hasta 256 000 tokens, soporte multilingue en mas de 140 idiomas y modo de razonamiento configurable.

La relevancia de esta ficha concreta es la cuantizacion: el autor reporta una divergencia KL de 0,004251 frente a los pesos MLX BF16 en WikiText-2, con un 97,52 % de coincidencia top-1, lo que permite ejecutar una calidad cercana al BF16 en un repo de 12,7 GB compatible con Mac equipados con Apple Silicon. La licencia declarada es Apache 2.0, tanto en el modelo base como en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "gemma4_unified" (familia Gemma 4, la card base menciona variantes densas y MoE sin especificar la del 12B) |
| Parametros totales | No disponible verificada (el identificador indica 12B; el recuento oficial no esta disponible en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256 000 tokens segun la card del modelo base (no confirmado en la ficha del modelo cuantizado) |
| Tipos de cuantizacion | 8-bit MLX (existen variantes 6-bit, 4-bit y 3-bit del mismo autor) |
| Idiomas soportados | Mas de 140 idiomas segun la card del modelo base; el campo `idiomas` del repo esta marcado como "no disponibles" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (biblioteca `mlx`) |

## Arquitectura y entrenamiento

La arquitectura proviene del modelo `google/gemma-4-12B`, una variante multimodal nativa ("unified") de la familia Gemma 4 que integra procesamiento de texto, imagen y audio sin codificadores separados. La model card del base menciona que la familia combina arquitecturas densas y MoE y que todos los modelos incorporan modo de razonamiento configurable, soporte nativo del rol `system` y function calling. No se especifica en la informacion disponible si la variante de 12B es densa o MoE, ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF/DPO.

El trabajo realizado por Xylolabs consiste exclusivamente en la conversion de los pesos del modelo base a MLX y en la cuantizacion a 8 bits. Se conserva el hash de commit `1a2c77293925` del modelo original como referencia. La model card del cuantizado reporta datos de fidelidad frente al BF16 (WikiText-2 y un conjunto held-out) que se recogen en la seccion de rendimiento.

## Capacidades

- Generacion de texto con modo de razonamiento configurable.
- Procesamiento multimodal nativo (texto, imagen y audio) heredado del modelo base; el repo cuantizado se marca como `text-only`.
- Codigo y matematicas dentro de las capacidades de la familia Gemma 4, sin datos de evaluacion publicados en la ficha.
- Soporte de function calling nativo segun la model card base.
- Soporte del rol `system` para conversaciones estructuradas.
- Multilingue en mas de 140 idiomas (segun la card base).
- Longitud de contexto de hasta 256 000 tokens (segun la card base).
- Compatible con `mlx-lm` (version recomendada 0.32.2 en la model card) para inferencia en Apple Silicon.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar el modelo con `mlx_lm.generate` y usarlo como asistente en portatiles o equipos de escritorio con GPU integrada de Apple. El tamano de 12,7 GB hace que quepa en Macs con 16-24 GB de memoria unificada.
- Asistente personal sin conexion: la ausencia de dependencia de nube y la licencia Apache 2.0 permiten desplegar un asistente sobre datos privados sin salida a Internet.
- Prototipado rapido de agentes con tool calling: la model card base indica soporte nativo de function calling y rol `system`, util para disenar flujos multi-paso en local antes de migrar a servidores.
- Evaluacion de cuantizacion en pipelines de investigacion: Xylolabs publica KL y top-1 frente a BF16, lo que permite usar este modelo como referencia de calidad cuantizada en estudios comparativos de perdida de precision.
- Generacion de codigo asistida integrada en editores sobre macOS: mediante el backend MLX y la API de `mlx-lm` puede exponerse como servidor local compatible con asistentes de codigo.
- Procesado local de documentos multilingues: los 140+ idiomas anunciados por el modelo base y la ventana de hasta 256 000 tokens permiten resumir o extraer informacion de documentos extensos sin fragmentacion agresiva.
- Pruebas de pipelines multimodales en hardware de consumo: aunque este repo es text-only, sirve como base de comparacion frente a pasos multimodales en arquitecturas sin codificadores dedicados.

## Benchmarks y rendimiento

La model card del autor del cuantizado reporta resultados de fidelidad frente a los pesos MLX BF16 del modelo base. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Version | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 | 0,004251 | 97,52 % | 0,002580 | 98,00 % | 0,006829 | 97,16 % | no disponible |
| Xylolabs MLX 6-bit | 10,107 | 0,005160 | 96,69 % | 0,003740 | 97,55 % | 0,008998 | 96,33 % | 7/7 |
| Xylolabs MLX 4-bit | 6,896 | 0,054240 | 91,54 % | 0,036347 | 92,49 % | 0,075444 | 88,82 % | no disponible |
| Xylolabs MLX 3-bit | 5,978 | 0,179380 | 85,35 % | 0,119189 | 87,04 % | 0,208921 | 83,25 % | 7/7 |

## Requisitos de hardware

- VRAM (memoria unificada en Apple Silicon): el repo ocupa 12,7 GB; para inferencia realista se recomienda un minimo de 16 GB de memoria unificada, y 24 GB o mas para margen comodo con prompts largos.
- GPUs compatibles: chips Apple M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 y superiores. El formato MLX no ejecuta en GPUs NVIDIA.
- No cabe en GPU de consumo NVIDIA por el formato MLX; para esas plataformas habria que recurrir a otras cuantizaciones (GGUF, AWQ, etc.) del modelo original.
- Despliegue: `mlx-lm` (version 0.32.2 recomendada en la model card) sobre macOS. El modelo no esta preparado para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-MLX-8bit` (esta ficha) | 12B segun identificador | Hasta 256K (card base) | MLX safetensors 8-bit | Apache 2.0 | Requiere `mlx-lm` y hardware Apple |
| `Xylolabs/gemma-4-12B-MLX-6bit` | 12B | Idem | MLX safetensors 6-bit | Apache 2.0 | 10,1 GB; KL 0,005160 en WikiText-2 |
| `Xylolabs/gemma-4-12B-MLX-4bit` | 12B | Idem | MLX safetensors 4-bit | Apache 2.0 | 6,9 GB; KL 0,054240, apto para equipos con poca memoria |
| `google/gemma-4-12B` (base) | No disponible | Hasta 256K | safetensors BF16 | Apache 2.0 | Modelo original; referencia de calidad, sin cuantizar |

No se dispone de informacion sobre otros modelos de 12B en formato MLX para comparar directamente.

## Limitaciones y advertencias

- Es una redistribucion cuantizada por un tercero (Xylolabs) sobre el modelo `google/gemma-4-12B`; la calidad depende de la fidelidad de la cuantizacion, que el autor reporta con KL bajo pero no con benchmarks estandar.
- El modelo base es multimodal pero este repo es text-only, por lo que no se puede usar para imagen ni audio sin recurrir al modelo original.
- La etiqueta `gemma4_unified` sugiere una variante especifica del modelo base; se recomienda verificar compatibilidad con la version de `mlx-lm` indicada (0.32.2) para evitar errores de carga.
- Riesgo de alucinacion: no disponible informacion espesifica en la ficha; es un riesgo general en modelos generativos sin datos de evaluacion publicados.
- No se han publicado detalles sobre sesgos, idiomas realmente soportados en este cuantizado ni restricciones adicionales.
- Las vigencias de la ventana de contexto de 256 000 tokens se recogen de la card base; no hay verificacion independiente en el cuantizado.
- El hardware de destino es exclusivamente Apple Silicon; no cabe esperar ejecucion en GPUs NVIDIA o AMD con `mlx-lm`.
- El campo de idiomas del repo esta marcado como "no disponibles", aunque la card base anuncia 140+ idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` en el repo por si existen avisos de atribucion adicionales que afecten a distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Commit de referencia de la card base: https://huggingface.co/google/gemma-4-12B/blob/1a2c7729392586f5ecddae8807ee2ef741eabb9a/README.md
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-8bit/
- Repositorio del autor que aloja assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Google AI: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4 (referencia card base): https://ai.google.dev/gemma/docs/gemma_4_license
