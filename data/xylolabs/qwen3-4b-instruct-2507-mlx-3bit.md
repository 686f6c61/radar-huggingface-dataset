# Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo Qwen3-4B-Instruct-2507, publicada por Xylolabs. Se trata de un modelo de lenguaje causal de 4.0B parametros (3.6B sin embeddings) desarrollado originalmente por Qwen (Alibaba) y adaptado por Xylolabs para ejecutarse en Apple Silicon con el framework MLX, empleando cuantizacion OBS/GPTQ con un presupuesto de 4.05 bits por peso (2.039 GB de pesos).

El modelo base resuelve tareas de generacion de texto, razonamiento, matematicas, codigo y uso de herramientas, con una ventana de contexto nativa de 262.144 tokens y modo unico no-thinking (no genera bloques de razonamiento). La version de Xylolabs es relevante porque permite ejecutar un modelo de 4B con contexto muy largo en equipos Apple con memoria unificada limitada, a costa de una perdida de precision medible frente a BF16 (KL de 0.105–0.116 en los conjuntos evaluados).

La ficha describe tanto las caracteristicas de la cuantizacion como las del modelo base, ya que la model card incluye la informacion upstream de Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA, 36 capas, 32 cabezas Q y 8 KV |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 3 bits (grupo 64) con OBS/GPTQ; mapa de precision mixta: atencion y capas sensibles 4/3 bits, MLP 3 bits, embeddings/LM head 6 bits, RMSNorm en BF16; 4.05 bpw efectivos |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card upstream menciona mejoras en conocimiento multilingue de cola larga sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2.1 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal denso de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), 4.0B parametros totales y 3.6B no-embedding. El modelo base Qwen3-4B-Instruct-2507 se entrena en dos fases (pretraining y post-training) y es una actualizacion del modo no-thinking de Qwen3-4B, con mejoras en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de comprension de contexto largo de 256K. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de Xylolabs aplica el metodo OBS/GPTQ en formato affine MLX con un presupuesto por debajo de 4.5 bits por peso. El mapa de precision asigna 4/3 bits a atencion y capas sensibles tempranas/tardias, 3 bits a las proyecciones MLP (gate/up/down), 6 bits a embeddings y LM head (con pesos atados) y mantiene los RMSNorm en BF16, siempre con grupo de 64. El resultado son 2.039 GB de pesos (4.05 bpw) frente a los 4.274 GB de la version 8-bit del mismo autor.

## Capacidades

- Generacion de texto conversacional e instructiva en modo no-thinking (el modelo no emite etiquetas think y no requiere desactivar el modo thinking).
- Razonamiento logico y matematico mejorado respecto a Qwen3-4B original (ZebraLogic 80.2, AIME25 47.4 en el modelo base).
- Generacion de codigo multilingue (MultiPL-E 76.8, LiveCodeBench v6 35.1 en el modelo base).
- Comprension de contexto largo de hasta 262.144 tokens nativos.
- Uso de herramientas y function calling, segun las mejoras declaradas en la model card upstream.
- Conocimiento de cola larga multilingue (sin listado de idiomas disponible).
- Alineacion mejorada con preferencias del usuario en tareas subjetivas y abiertas.
- Compatible con mlx-lm para inferencia en Apple Silicon.

## Casos de uso

- Asistente de codigo local en Mac: con 2.039 GB de pesos cabe en cualquier Mac con Apple Silicon de 8 GB o mas; se usa con mlx-lm para autocompletado, explicacion de codigo y refactorizacion sin enviar datos a la nube.
- Analisis de documentos largos: la ventana de 262.144 tokens permite resumir o consultar contratos, informes o libros completos en una sola pasada, util en entornos con memoria unificada limitada gracias a la cuantizacion 3-bit.
- Atencion al cliente en dispositivo: conversaciones multi-turno con historial extenso en aplicaciones de escritorio, donde la cuantizacion reduce el uso de memoria y permite ejecucion offline.
- Prototipado de agentes con tool calling: integracion con function calling para flujos de varios pasos (busqueda, calculo, edicion) en un portatil Apple, adecuado para desarrollo y pruebas antes de migrar a un modelo mayor.
- Generacion de codigo en pipelines de desarrollo: uso como modelo auxiliar en tareas de CI o scripts locales para generar tests, documentacion o mensajes de commit, con licencia Apache-2.0 que permite uso comercial.
- Educacion y tutoria matematica: el modelo base obtiene 47.4 en AIME25 y 80.2 en ZebraLogic, por lo que sirve para resolver y explicar problemas paso a paso en aplicaciones educativas locales.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion 3-bit frente a 4/6/8-bit del mismo autor en tareas propias.

## Benchmarks y rendimiento

Precision de la cuantizacion frente a Qwen3-4B-Instruct-2507 BF16 (step=1024), datos de la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.274 | 0.000614 | 98.63 | 0.000708 | 98.69 | 0.000567 | 98.96 | 7/7 |
| Xylolabs MLX 6-bit | 3.366 | 0.002537 | 97.09 | 0.002420 | 97.57 | 0.002365 | 97.41 | 7/7 |
| Xylolabs MLX 4-bit | 2.318 | 0.061853 | 87.95 | 0.051801 | 88.94 | 0.055271 | 88.92 | 7/7 |
| Xylolabs MLX 3-bit | 2.039 | 0.115213 | 85.83 | 0.116386 | 85.57 | 0.104573 | 86.02 | 6/7 |

Benchmarks del modelo base Qwen3-4B-Instruct-2507 (upstream):

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 (25.02-25.05) | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas completas para la version 3-bit de Xylolabs; solo las metricas de divergencia KL y acuerdo top-1 mostradas.

## Requisitos de hardware

- Pesos: 2.039 GB en 3-bit MLX; el repositorio ocupa 2.1 GB.
- Inferencia en Apple Silicon exclusivamente: requiere GPU con soporte Metal y MLX. No funciona en GPU NVIDIA ni CPU sin MLX.
- Memoria unificada recomendada: al menos 6-8 GB para modelo mas ventana de contexto moderada; el contexto de 262.144 tokens necesita mucha mas memoria por la cache KV (no se proporcionan cifras exactas en la model card).
- Equipos compatibles: Mac con chip M1, M2, M3, M4 o superiores (incluidas variantes Pro, Max y Ultra). Cabe holgadamente en configuraciones de 8 GB de memoria unificada.
- Despliegue: mlx-lm (`mlx_lm.generate` y `mlx_lm.server`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que el formato MLX es especifico de Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-MLX-3bit | 4.0B | 262.144 | MLX 3-bit (4.05 bpw) | Apache-2.0 | Hugging Face, 906 descargas |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-4bit | 4.0B | 262.144 | MLX 4-bit | Apache-2.0 | Hugging Face (2.318 GB, top-1 87.95-88.94 %) |
| Xylolabs Qwen3-4B-Instruct-2507-MLX-6bit | 4.0B | 262.144 | MLX 6-bit | Apache-2.0 | Hugging Face (3.366 GB, top-1 97.09-97.57 %) |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4.0B | 262.144 | safetensors BF16 | Apache-2.0 | Hugging Face (referencia de precision) |

Frente a las versiones 4/6/8-bit del mismo autor, la 3-bit es la que menos memoria ocupa pero tambien la que mas degrada la precision: KL de 0.105-0.116 frente a 0.052-0.062 en 4-bit y 0.002 en 6-bit, con un answer check de 6/7 frente a 7/7 en las otras tres.

## Limitaciones y advertencias

- La cuantizacion 3-bit degrada notablemente la precision: acuerdo top-1 del 85.57-86.02 % frente a BF16, y falla 1 de 7 comprobaciones de respuesta (6/7), por lo que no es adecuada para tareas donde la precision exacta sea critica.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: como todo modelo de 4B, puede inventar hechos, cifras o referencias, especialmente en conocimiento de cola larga.
- Idioma: no hay lista oficial de idiomas soportados en la informacion proporcionada; la model card upstream solo menciona mejoras multilingues generales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se han declarado restricciones adicionales.
- Portabilidad: al estar en formato MLX, no es ejecutable en CUDA ni en entornos Linux/Windows sin Apple Silicon; para otros entornos habria que usar el modelo base o cuantizaciones GGUF.
- Contexto largo: aunque soporta 262.144 tokens, la memoria necesaria para la cache KV con contextos extremos puede superar la disponible en equipos de 8 GB.
- Modo unico no-thinking: no genera bloques de razonamiento, por lo que no sirve para tareas que requieran razonamiento extendido explicito.
- No se proporcionan datos de latencia, throughput ni evaluacion de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versiones MLX del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit , https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit , https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
