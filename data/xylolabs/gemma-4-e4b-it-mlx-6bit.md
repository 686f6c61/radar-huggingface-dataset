# Xylolabs/gemma-4-E4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-6bit` es una cuantizacion en 6 bits, en formato MLX, del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind. Lo publica Xylolabs y esta pensado para ejecutar Gemma 4 E4B en hardware Apple Silicon mediante la libreria `mlx` y `mlx-lm`, con un tamano de pesos de 6,28 GB frente a los 7,93 GB de la variante de 8 bits y los 5,28 GB de la de 4 bits del mismo autor.

El modelo base es la variante instruction-tuned E4B de la familia Gemma 4, una familia multimodal que acepta texto e imagen (y audio en los tamanos E2B, E4B y 12B) y genera texto. La ficha del modelo base indica que la familia cubre desde dispositivos moviles hasta servidores, con soporte de mas de 140 idiomas, ventana de contexto de hasta 128K tokens en los modelos pequenos y 256K en los medianos, y capacidades de razonamiento con modos de pensamiento configurables, function calling nativo y soporte nativo del rol `system`.

La relevancia de esta publicacion concreta no esta en la arquitectura del modelo base, sino en la cuantizacion: Xylolabs documenta la degradacion frente a la referencia BF16 con metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, chat y un conjunto held-out, lo que permite decidir entre las variantes de 4, 6 y 8 bits con datos objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 E4B (atencion hibrida con ventanas deslizantes locales y atencion global, p-RoPE en capas globales); no se detalla la configuracion exacta en esta ficha |
| Parametros totales | no disponible (el recuento de parametros del repo no se ha verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens segun la documentacion de la familia Gemma 4 para los modelos pequenos (valor de la familia, no verificado en este repo) |
| Tipos de cuantizacion | 6 bits (este repo); el autor ofrece tambien variantes de 4 y 8 bits |
| Idiomas soportados | no disponibles en la ficha del repo; la familia Gemma 4 declara mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Metadatos adicionales: pipeline `image-text-to-text`, tamano del repositorio 6,3 GB, 309 descargas, 0 likes, creado el 2026-12-08 y actualizado el 2026-12-28. Modelo base: `google/gemma-4-E4B-it`, relacion `quantized`.

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Gemma 4 E4B de Google DeepMind. La documentacion de la familia describe una atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales emplean Keys y Values unificados y aplican Proportional RoPE (p-RoPE). La familia combina variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B); la ficha disponible no detalla a que configuracion interna corresponde exactamente E4B.

El modelo base es multimodal: procesa texto e imagen con soporte de relaciones de aspecto y resoluciones variables en todos los tamanos, y audio de forma nativa en E2B, E4B y 12B. Segun la documentacion de la familia, los modelos se disenan como razonadores con modos de pensamiento configurables y soporte nativo del rol `system`. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras.

El proceso propio de esta publicacion es una conversion y cuantizacion a 6 bits en formato MLX a partir de `google/gemma-4-E4B-it` (commit `4ecc2ba63bca`), midiendo la perdida de precision frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con soporte de relaciones de aspecto y resoluciones variables segun la documentacion de la familia.
- Soporte de audio nativo en el modelo base E4B, segun la documentacion de la familia Gemma 4.
- Razonamiento con modos de pensamiento configurables (etiquetas think) segun la documentacion de la familia.
- Function calling nativo y capacidades agenticas descritas por Google para la familia Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: la familia declara mas de 140 idiomas; la ficha del repo no enumera idiomas concretos.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx-lm` sobre Apple Silicon y permite mantener conversaciones multi-turno sin salida a la nube, con el rol `system` nativo para fijar el comportamiento.
- Descripcion y analisis de imagenes en flujos de trabajo de escritorio: al aceptar imagen y texto, puede resumir capturas, extraer informacion de documentos escaneados o describir imagenes dentro de una aplicacion local.
- Agentes de codigo en el portatil: el soporte de function calling nativo y el modo de pensamiento configurable permiten encadenar pasos de razonamiento y llamadas a herramientas en un asistente de programacion local.
- Prototipado rapido de aplicaciones multimodales: la cuantizacion de 6 bits reduce el peso a 6,28 GB, lo que facilita iterar sobre prompts y evaluaciones en un Mac antes de desplegar en servidor.
- Procesamiento de audio en local (transcripcion o comprension de voz) gracias al soporte nativo de audio del modelo base E4B; la calidad concreta tras la cuantizacion no esta documentada.
- Clasificacion y extraccion de informacion sobre textos e imagenes en lotes: al caber en memoria de un equipo de sobremesa, se pueden procesar lotes sin coste de API, aceptando la perdida de precision documentada frente a BF16.
- Evaluacion comparativa de cuantizaciones: util para equipos que quieran medir el compromiso entre tamano (4, 6 u 8 bits) y fidelidad usando las metricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (este repo) | 6,28 GB | 0,012042 | 95,60% | 0,006540 | 96,78% | 0,009959 | 95,45% |
| Xylolabs MLX 8-bit | 7,93 GB | 0,007859 | 96,41% | 0,007557 | 97,24% | 0,006249 | 96,75% |
| Xylolabs MLX 4-bit | 5,28 GB | 0,040110 | 91,70% | 0,029162 | 93,96% | 0,036326 | 91,98% |

Lectura: la variante de 6 bits queda entre la de 4 y la de 8 bits en todas las metricas, con un acuerdo top-1 de entre el 95,45% y el 96,78% frente a BF16 y una KL entre 0,0065 y 0,0120. Frente a 4 bits, la mejora en top-1 es de entre 3,5 y 3,9 puntos porcentuales con un coste de 1 GB adicional; frente a 8 bits, la perdida es de entre 0,46 y 1,3 puntos con un ahorro de 1,65 GB.

## Requisitos de hardware

- Peso de los archivos: 6,28 GB en 6 bits (frente a 5,28 GB en 4 bits y 7,93 GB en 8 bits).
- VRAM/unified memory estimada: no disponible de forma oficial; como referencia, el tamano de pesos de 6,28 GB supera la memoria unificada de muchos equipos de 8 GB una vez anadidos KV cache, vision encoder y overhead del runtime. Se recomienda un minimo de 16 GB de memoria unificada para contextos moderados.
- Hardware objetivo: Apple Silicon (chips M-series) con `mlx` y `mlx-lm`; el formato MLX no esta pensado para GPU NVIDIA.
- GPU recomendadas: no aplica directamente por el formato; para el modelo base en otros formatos (GGUF, safetensors BF16) seria necesario consultar la ficha de Google, no incluida aqui.
- Despliegue: `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/gemma-4-E4B-it-MLX-6bit --prompt "Hello"`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Fidelidad frente a BF16 |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-it-MLX-6bit | no disponible en la ficha | 128K (familia) | MLX safetensors, 6,28 GB | apache-2.0 | KL 0,0120 / top-1 95,60% (WikiText-2) |
| Xylolabs gemma-4-E4B-it-MLX-8bit | no disponible en la ficha | 128K (familia) | MLX safetensors, 7,93 GB | apache-2.0 | KL 0,0079 / top-1 96,41% (WikiText-2) |
| Xylolabs gemma-4-E4B-it-MLX-4bit | no disponible en la ficha | 128K (familia) | MLX safetensors, 5,28 GB | apache-2.0 | KL 0,0401 / top-1 91,70% (WikiText-2) |
| google/gemma-4-E4B-it (BF16) | no disponible en la ficha | 128K (familia) | safetensors | apache-2.0 | referencia |

No se dispone de datos para comparar con modelos de otros autores de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible: un acuerdo top-1 de entre el 95,45% y el 96,78% frente a BF16 implica que entre un 3,2% y un 4,5% de las predicciones de token difieren de la referencia, con mayor impacto en tareas sensibles a tokens exactos (codigo, numeros, nombres propios).
- El formato MLX limita el despliegue a ecosistema Apple; no es directamente utilizable en servidores con GPU NVIDIA sin reconvertir o volver al modelo base.
- La ficha del repo no documenta idiomas, numero de parametros reales, ni detalles de entrenamiento; estos datos solo pueden contrastarse con la documentacion del modelo base.
- La documentacion de la familia advierte de un soporte multilingue amplio, pero no hay evaluacion publicada de calidad por idioma en este repo, ni del impacto de la cuantizacion en idiomas distintos del ingles.
- Riesgo de alucinacion estandar en modelos de este tamano; la cuantizacion puede agravarlo en dominios de baja frecuencia.
- Restricciones de licencia: la ficha del repo indica apache-2.0, mientras que la documentacion de Google enlaza la licencia especifica de Gemma 4. Conviene verificar ambas antes de uso comercial, porque el repo cita apache-2.0 de forma explicita pero el texto de la licencia del modelo base es la referencia autorizada.
- Advertencia sobre el recuento de parametros: la plataforma indica que el recuento no esta verificado y no debe usarse para inferir el tamano de los pesos ni el requisito de VRAM; en esta ficha se usa el tamano de archivos publicado por el autor.
- Se ha creado el 2026-12-08 y actualizado el 2026-12-28; el modelo base citado (commit `4ecc2ba63bca`) debe comprobarse si Google publica revisiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Benchmark detallado del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit/blob/main/BENCHMARKS.md
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
