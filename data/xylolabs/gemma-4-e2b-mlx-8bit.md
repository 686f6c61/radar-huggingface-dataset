# Xylolabs/gemma-4-E2B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-8bit` es una cuantización a 8 bits en formato MLX de `google/gemma-4-E2B`, el modelo multimodal pequeño de la familia Gemma 4 desarrollada por Google DeepMind. Xylolabs convierte los pesos originales a MLX y los cuantiza para su uso con la librería `mlx-lm` en hardware Apple Silicon, manteniendo el pipeline de generación de texto y una licencia Apache 2.0.

El modelo base E2B pertenece a la gama de modelos "eficientes" de Gemma 4, diseñados para ejecución local en portátiles y dispositivos móviles. Según la model card upstream, Gemma 4 emplea una arquitectura híbrida con atención de ventana deslizante local intercalada con atención global, soporte multimodal (texto, imagen, vídeo y audio en los modelos E2B, E4B y 12B), ventana de contexto de 128K tokens en los modelos pequeños y más de 140 idiomas.

La relevancia de esta ficha radica en que ofrece una variante cuantizada concreta (8 bits, 4,918 GB) con métricas de fidelidad frente a los pesos BF16 originales (KL de 0,002460 en WikiText-2 y 97,44 % de acuerdo top-1), lo que permite evaluar el compromiso entre tamaño y precisión antes de desplegar el modelo en producción local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención de ventana deslizante local intercalada con atención global (última capa siempre global); base Google Gemma 4 E2B |
| Parametros totales | No disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (según model card upstream para modelos pequeños de Gemma 4) |
| Tipos de cuantizacion | 8-bit (esta variante); el autor publica también 6-bit, 4-bit y 3-bit |
| Idiomas soportados | Más de 140 idiomas según la model card upstream; no se detallan en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 5,0 GB; el archivo 8-bit ocupa 4,918 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` emplea una arquitectura transformer híbrida que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados para reducir el consumo de memoria en contextos largos. La familia Gemma 4 incluye variantes densas y Mixture-of-Experts; E2B es una de las variantes pequeñas orientadas a ejecución en dispositivo.

La model card upstream menciona que Gemma 4 se distribuye en versiones preentrenadas y ajustadas por instrucciones, con modos de razonamiento configurables y soporte nativo del rol `system`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La cuantización de Xylolabs se realizó sobre los pesos MLX BF16 del modelo base; el autor reporta métricas de fidelidad (KL y acuerdo top-1) frente a esos pesos BF16 en WikiText-2, conversación y un conjunto held-out.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think según la model card upstream).
- Capacidades multimodales en el modelo base: texto e imagen con soporte de relación de aspecto y resolución variables; vídeo; audio nativo en E2B, E4B y 12B. Esta variante MLX se publica como text-only.
- Soporte nativo de function calling y capacidades agénticas mejoradas según la model card upstream.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe: más de 140 idiomas según la model card upstream.
- Ejecución local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente local en portátil Apple Silicon: el modelo 8-bit ocupa 4,918 GB y se ejecuta con `mlx-lm`, permitiendo un asistente conversacional sin conexión con contexto de 128K tokens.
- Generación de código en editor local: al soportar function calling y modo de razonamiento, puede integrarse en flujos de autocompletado y refactorización en IDE sobre macOS.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir y consultar contratos, informes o bases de código extensas en una sola pasada.
- Agentes multi-paso en local: el soporte nativo de rol `system` y function calling facilita orquestar herramientas (ficheros, shell, APIs) en un entorno de escritorio.
- Atención al cliente multilingüe: con más de 140 idiomas y conversaciones multi-turno, es adecuado para prototipos de soporte en varios idiomas sin depender de la nube.
- Clasificación y extracción de información estructurada: tareas de etiquetado, resumen y extracción JSON sobre lotes de texto en pipelines locales.
- Evaluación comparativa de cuantizaciones: el autor publica variantes 3/4/6/8-bit con métricas KL y top-1, útil para elegir el punto de equilibrio tamaño/precisión en un despliegue concreto.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo base, publicadas por el autor:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| Xylolabs MLX 6-bit | 3,886 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| Xylolabs MLX 3-bit | 2,542 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta variante ni para el modelo base.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el archivo 8-bit ocupa 4,918 GB, por lo que se necesita al menos ~6 GB de memoria unificada libre para inferencia con overhead de contexto y KV cache; con contexto de 128K el consumo crece de forma significativa.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; `mlx-lm` no está pensado para GPUs NVIDIA.
- Cabe en consumer hardware: sí, en Mac con al menos 8 GB de memoria unificada para contextos cortos; 16 GB o más para contextos largos.
- Opciones de despliegue: `mlx-lm==0.32.2` (comando `mlx_lm.generate`), y en general el ecosistema MLX de Apple. No se distribuye en GGUF ni se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | No disponible | 128K (base) | 8-bit | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-E2B-MLX-6bit | No disponible | 128K (base) | 6-bit | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-E2B-MLX-4bit | No disponible | 128K (base) | 4-bit | Apache 2.0 | MLX safetensors |
| google/gemma-4-E2B (base) | No disponible | 128K | BF16 | Apache 2.0 | safetensors |

La comparativa más directa es con las otras cuantizaciones del mismo autor y con el modelo base BF16: la variante 8-bit reduce el tamaño a 4,918 GB manteniendo un 97,44 % de acuerdo top-1, mientras que la 4-bit baja a 3,160 GB con un 92,80 % y la 3-bit a 2,542 GB con un 80,97 %. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Esta variante es text-only: aunque el modelo base Gemma 4 E2B es multimodal (texto, imagen, vídeo y audio), la model card indica que esta conversión MLX contiene únicamente pesos de texto.
- Requiere hardware Apple Silicon y la librería `mlx-lm`; no es portable a GPUs NVIDIA ni a entornos CUDA sin reconversión.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar tamaño de pesos ni VRAM.
- La cuantización introduce degradación medible: el KL de 0,002460 y el 97,44 % de top-1 implican que un pequeño porcentaje de predicciones difiere del BF16 original; el answer check de 6/7 frente a 7/7 del 6-bit sugiere que la 8-bit no siempre es superior en todas las pruebas.
- Riesgo de alucinación inherente a modelos de lenguaje pequeños; sin benchmarks de tareas publicados no se puede acotar su fiabilidad en dominios concretos.
- La model card upstream no detalla sesgos conocidos ni composición del dataset; se recomienda evaluación propia antes de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio para las condiciones de atribución de la conversión.
- El contexto de 128K es el del modelo base; el consumo de memoria con contextos largos en MLX puede superar ampliamente el tamaño del archivo de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
