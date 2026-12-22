# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen
`Xylolabs/gemma-4-12B-it-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicada por Xylolabs para su ejecucion con `mlx-lm` en hardware Apple Silicon. Se trata de la variante de pesos de solo texto del Gemma 4 12B Unified de Google DeepMind, convertida y cuantizada por un tercero, con un tamano de repositorio de 6,9 GB y una precision de alrededor de 4,5 bits por peso.

El modelo base pertenece a la familia Gemma 4, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con ventanas de contexto de hasta 256K tokens y soporte multilingue en mas de 140 idiomas. Esta ficha describe la version cuantizada MLX 4-bit, que pierde las capacidades de audio, imagen y video del modelo original al ser una conversion de solo texto.

Su relevancia practica radica en que permite ejecutar un modelo de 12B en equipos con memoria unificada limitada (portatiles Apple Silicon de 16 GB o menos), a cambio de una perdida medible de fidelidad frente a los pesos BF16, documentada por el autor con metricas de divergencia KL y acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante 12B unified; densa segun la informacion disponible) |
| Parametros totales | 12B (segun el identificador del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que la variante 12B sea MoE) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 (valor del modelo base; no se detalla si la cuantizacion lo altera) |
| Tipos de cuantizacion | 4-bit MLX (inferior a 4,5 bpw); el autor publica tambien versiones de 3, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; no se detalla la cobertura tras la cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento
El modelo base, `google/gemma-4-12B-it`, es un modelo multimodal de Google DeepMind que procesa texto, imagen, audio y video con una arquitectura sin codificadores externos (encoder-free), segun la model card upstream. La familia Gemma 4 combina arquitecturas densas y MoE y aplica tecnicas de razonamiento con modos de pensamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades mejoradas de codigo y agentes con function calling nativo.

Esta publicacion concreta es una conversion de terceros: Xylolabs transforma los pesos a formato MLX y los cuantiza a 4 bits (por debajo de 4,5 bpw) para su uso con `mlx-lm`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada. La conversion descarta las modalidades de audio, imagen y video y conserva unicamente la ruta de texto.

## Capacidades
- Generacion de texto conversacional con plantilla de chat y soporte nativo del rol `system` (heredado del modelo base).
- Razonamiento configurable mediante modos de pensamiento (etiquetas think), segun la model card upstream.
- Generacion de codigo y matematicas, con mejoras notables en benchmarks de codigo segun el autor del modelo base.
- Function calling y tool calling nativos, orientados a agentes autonomos.
- Capacidades agenticas y razonamiento multi-paso.
- Multilingue en mas de 140 idiomas (modelo base).
- En esta version MLX 4-bit: solo texto; sin vision, audio ni video.

## Casos de uso
- Asistente local en portatiles Apple Silicon: con 6,9 GB de pesos, el modelo cabe en equipos de 16 GB de memoria unificada, permitiendo un chatbot privado sin conexion con `mlx_lm.chat`.
- Generacion de codigo asistida en el editor: el modelo soporta function calling y puede integrarse en flujos de autocompletado o refactorizacion locales, aunque la cuantizacion a 4 bits reduce la fidelidad frente a BF16 (KL de 0,69 en plantilla de chat).
- Agentes de automatizacion de tareas: el soporte nativo de tool calling y el razonamiento multi-paso permiten encadenar llamadas a herramientas en scripts locales de escritorio.
- Procesamiento de documentos largos: la ventana de contexto de hasta 256K tokens del modelo base facilita resumenes y preguntas sobre documentos extensos, siempre que la memoria disponible lo permita.
- Prototipado e investigacion en MLX: util para desarrolladores que quieran evaluar el modelo en el ecosistema `mlx-lm` antes de desplegar la version BF16 o una cuantizacion mayor (6 u 8 bits).
- Clasificacion y extraccion de informacion multilingue: con soporte de mas de 140 idiomas, puede emplearse en tareas de etiquetado y extraccion en entornos con recursos limitados.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente a los pesos MLX BF16 del modelo base (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta version) | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| MLX 6-bit | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | no disponible |
| MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | no disponible |
| MLX 3-bit | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware
- VRAM/memoria unificada estimada: aproximadamente 7 GB para los pesos (6,896 GB), mas la cache KV; en la practica, 16 GB de memoria unificada permiten ejecutarlo con contexto moderado.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA ni con el stack `llama.cpp`/vLLM en su formato actual.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) con los comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it MLX 4-bit | 12B | hasta 256K (base) | MLX 4-bit | Apache 2.0 | Solo texto; 6,9 GB |
| Xylolabs gemma-4-12B-it MLX 8-bit | 12B | hasta 256K (base) | MLX 8-bit | Apache 2.0 | 12,7 GB; KL 0,18 en chat |
| Xylolabs gemma-4-12B-it MLX 6-bit | 12B | hasta 256K (base) | MLX 6-bit | Apache 2.0 | 9,7 GB; KL 0,19 en chat |
| google/gemma-4-12B-it (BF16) | 12B | hasta 256K | safetensors | Apache 2.0 | Modelo base multimodal completo |

## Limitaciones y advertencias
- La cuantizacion a 4 bits introduce una divergencia notable frente a BF16: KL de 1,145 en WikiText-2 crudo y 0,689 en plantilla de chat, con un acuerdo top-1 del 62,83% en texto crudo. El propio autor la recomienda solo para entornos con memoria limitada.
- Esta version es de solo texto: pierde las capacidades de audio, imagen y video del Gemma 4 12B Unified original.
- El recuento de parametros (12B) procede del identificador y no esta verificado; no debe usarse para inferir VRAM exacta.
- Depende del ecosistema MLX y de `mlx-lm` 0.32.2; no hay pesos GGUF ni soporte documentado para vLLM o TGI.
- El modelo base es instruction-tuned; el autor advierte que en texto crudo (fuera de la plantilla de chat) la divergencia KL es alta.
- No se detallan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de la licencia Apache 2.0 en la informacion proporcionada.
- La model card no documenta el proceso de cuantizacion (metodo, calibracion) mas alla de la mencion a `tensix-bfp-gptq` en los enlaces del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Version 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
