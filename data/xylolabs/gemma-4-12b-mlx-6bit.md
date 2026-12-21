# Xylolabs/gemma-4-12B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-6bit` es una version cuantizada a 6 bits del modelo multimodal `google/gemma-4-12B` de Google DeepMind, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens y soporte multimodal nativo (texto, imagen, video y audio en los tamanos E2B, E4B y 12B) sin encoders separados.

La relevancia de esta release concreta reside en que reduce el peso del modelo a 10,11 GB en disco (frente a los 12,65 GB de la variante 8-bit y los 6,90 GB de la 4-bit), manteniendo una fidelidad alta respecto a BF16: KL de 0,005160 en WikiText-2 con un 96,69% de coincidencia top-1, y 7/7 en la comprobacion de respuestas. Esto permite desplegar un modelo de 12B con capacidades de razonamiento configurable, function calling y vision/audio en equipos con memoria unificada moderada.

El repo tiene 151 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (encoder-free), familia Gemma 4; el 12B es denso segun la documentacion de la familia |
| Parametros totales | 12B (segun nombre del modelo base `google/gemma-4-12B`; recuento no verificado) |
| Parametros activos | No aplica (variante densa; la familia incluye tambien MoE en 26B A4B) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | 6-bit (esta release); el autor publica tambien 8-bit, 4-bit y 3-bit |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de Gemma 4); no se detalla lista en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`), 10,1 GB de repo |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B` es un transformer multimodal de la familia Gemma 4 de Google DeepMind. La familia introduce un enfoque "unificado" de multimodalidad en el que el modelo procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio de forma nativa, sin encoders externos separados. El 12B es la variante densa de tamano medio, con ventana de contexto de hasta 256K tokens y soporte nativo del rol `system` en las conversaciones.

La familia Gemma 4 se entrena en variantes pre-entrenada e instruction-tuned, e incorpora modos de razonamiento configurables (thinking modes). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, por lo que esos datos figuran como no disponibles.

La release de Xylolabs no reentrena el modelo: convierte y cuantiza los pesos de `google/gemma-4-12B` (revision `1a2c77293925`) a 6 bits en formato MLX. Las mediciones de fidelidad se realizaron en una NVIDIA H200 con `mlx-lm` comparando contra BF16.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable.
- Comprension de video y audio de forma nativa (sin encoders separados) en los modelos E2B, E4B y 12B.
- Generacion de codigo y matematicas, con mejoras notables en benchmarks de codigo segun la documentacion de la familia.
- Function calling / tool calling nativo.
- Capacidades agenticas y razonamiento multi-paso para agentes autonomos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Salida exclusivamente de texto (pipeline `image-text-to-text`).

## Casos de uso

- Asistente local multimodal en Mac: ejecucion via `mlx_lm.generate` en Apple Silicon para tareas de texto e imagen sin conexion, aprovechando el formato MLX y el peso reducido de 10,11 GB.
- Atencion al cliente multilingue: conversaciones multi-turno en mas de 140 idiomas con hasta 256K tokens de contexto, suficiente para historiales largos e integracion de documentacion.
- Agentes autonomos con herramientas: el soporte nativo de function calling y el rol `system` permiten construir agentes que invocan APIs y encadenan pasos de razonamiento.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, formularios o graficos combinando entrada de imagen y texto.
- Generacion y revision de codigo en pipelines de desarrollo: el modelo base mejora en benchmarks de codigo y admite tool calling para integrarse en flujos de CI/CD o asistentes de IDE.
- Transcripcion y analisis de audio local: al soportar audio de forma nativa, puede procesar notas de voz o reuniones sin un modelo de transcripcion separado.
- Prototipado de investigacion en multimodalidad: la cuantizacion 6-bit con fidelidad alta (96,69% top-1 en WikiText-2) permite experimentar con el modelo en un portatil sin renunciar a calidad.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion medida en NVIDIA H200 con `mlx-lm` frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| Xylolabs MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | no disponible |
| Xylolabs MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | no disponible |
| Xylolabs MLX 3-bit | 5,978 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 10,1 GB en disco; la inferencia en MLX requiere memoria unificada suficiente para los pesos mas la cache KV, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M-series) es el objetivo del formato MLX. Para la medicion de fidelidad se uso una NVIDIA H200, pero la inferencia MLX esta orientada a Apple.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; la variante 4-bit (6,90 GB) reduce el requisito a equipos de 8-12 GB.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-12B-MLX-6bit --prompt "Hello"`), y la guia de ejecucion de Model Zoo de Xylolabs. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Formato |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-MLX-6bit | 12B (base) | 256K | 6-bit | 10,11 GB | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-12B-MLX-8bit | 12B (base) | 256K | 8-bit | 12,65 GB | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-12B-MLX-4bit | 12B (base) | 256K | 4-bit | 6,90 GB | Apache 2.0 | MLX safetensors |
| google/gemma-4-12B (BF16) | 12B | 256K | BF16 | no disponible | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor y al modelo original, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: la 6-bit tiene KL de 0,005160 en WikiText-2 y 0,008998 en held-out, mayor que la 8-bit pero muy inferior a la 4-bit (0,054240) y 3-bit (0,179380).
- El recuento de parametros de 12B proviene del nombre del modelo base y no ha sido verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion propio de modelos de lenguaje; no se documentan tasas especificas.
- La model card no detalla sesgos conocidos ni limitaciones por idioma dentro de los mas de 140 soportados.
- El formato MLX limita el despliegue a entornos Apple Silicon o a herramientas compatibles con MLX; no hay pesos GGUF ni safetensors estandar en este repo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `google/gemma-4-12B` enlazada en la model card.
- El repo tiene muy poca adopcion (151 descargas, 0 likes), por lo que la validacion comunitaria es escasa.
- No se han publicado benchmarks de tareas en la informacion disponible, solo metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
