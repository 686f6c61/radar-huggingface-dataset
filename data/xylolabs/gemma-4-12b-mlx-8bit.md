# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-MLX-8bit` son los pesos cuantizados a 8 bits en formato MLX de `google/gemma-4-12B`, publicado por Xylolabs el 1 de diciembre de 2026. Está pensado para su uso con `mlx-lm` sobre Apple Silicon (frameworks MLX de Apple), no para GPU CUDA. El repo ocupa 12,7 GB, coincidiendo con el peso de los ficheros de 8 bits (12,652 GB según la tabla de precisión del autor).

El modelo base, Gemma 4 12B Unified, es un modelo multimodal de Google DeepMind dentro de la familia Gemma 4 (que incluye E2B, E4B, 12B, 26B A4B y 31B). La variante 12B Unified procesa texto, imagen, audio y vídeo de forma nativa sin codificadores separados (encoder-free), con una ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. Esta cuantización es text-only: el autor indica explícitamente "Text-only 8-bit MLX weights", por lo que las capacidades de audio y visión del modelo original no se conservan en esta versión.

La relevancia práctica de esta ficha radica en que permite ejecutar el 12B de Gemma 4 en Macs con memoria unificada, con una fidelidad del 97,6% Top-1 frente a BF16 en MLX según las mediciones del propio autor. Es una alternativa de cuantización a las versiones 3-bit, 4-bit y 6-bit del mismo autor, con un equilibrio distinto entre tamaño en disco y divergencia respecto al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador multimodal (variante "unified" del modelo base); los detalles de la arquitectura concreta de Gemma 4 no se especifican en la información disponible |
| Parámetros totales | No disponible (el autor advierte que el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible (no se indica si el 12B es denso o MoE) |
| Longitud de contexto | Hasta 256K tokens según la documentación del modelo base Gemma 4 12B |
| Tipos de cuantización | 8-bit (MLX). El propio autor publica versiones 3-bit, 4-bit y 6-bit |
| Idiomas soportados | Más de 140 según el modelo base Gemma 4; la ficha de esta cuantización no lista idiomas ("no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) según el tamaño. La variante 12B Unified se caracteriza por ser multimodal sin codificadores externos: integra directamente la comprensión de texto, imagen, audio y vídeo en el mismo modelo, lo que reduce el tamaño de despliegue y facilita la ejecución local en dispositivos de consumo. Gemma 4 incluye además modos de razonamiento configurables ("thinking modes"), soporte nativo del rol `system` en prompts y ventanas de contexto de 128K en los modelos pequeños y 256K en los medianos.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas de entrenamiento más allá de lo descrito en la documentación pública de Gemma 4. Esta cuantización 8-bit fue generada por Xylolabs a partir de los pesos originales; el proceso de cuantización concreto (algoritmo, calibración) no se detalla en la ficha, aunque el README menciona un repositorio propio de cuantización (`XylolabsInc/tensix-bfp-gptq`) y remite a `BENCHMARKS.md` para la metodología.

## Capacidades

- Generación de texto en más de 140 idiomas (según el modelo base)).
- Razonamiento con modos de pensamiento configurables (la ficha no especifica cómo se activan en la cuantización MLX).
- Capacidades nativas de imagen, audio y vídeo en el modelo base 12B Unified; **no disponibles en esta cuantización**, que es text-only.
- Soporte de function calling y capacidades agénticas, según la documentación de Gemma 4.
- Soporte nativo del rol `system` en conversaciones.
- Contexto extenso de hasta 256K tokens en el modelo base.
- Orientado a generación de texto en el pipeline (`text-generation`) y a despliegue local vía `mlx-lm`.

## Casos de uso

- **Inferencia local en Mac con Apple Silicon**: usar `mlx_lm.generate` o `mlx_lm.server` con este modelo para tareas de generación de texto sin GPU dedicada, aprovechando la memoria unificada del chip (M1/M2/M3/M4 con suficiente RAM).
- **Asistente de código en local**: el modelo base de Gemma 4 está orientado a tareas de programación y razonamiento; en esta cuantización text-only se puede integrar en flujos de autocompletado o generación de código en editores que se comuniquen con un servidor OpenAI-compatible de `mlx-lm`.
- **Procesamiento de documentos largos**: con hasta 256K tokens de contexto del modelo base, resulta adecuado para resumir o consultar documentos extensos en local, siempre que la cuantización conserve el comportamiento a esa longitud (no se han publicado mediciones específicas para 256K en 8-bit).
- **Tareas multilingües en local**: la cobertura documentada de más de 140 idiomas permite usarlo para traducción o redacción multilingüe en entornos donde los datos no deben salir del equipo.
- **Agentes con tool calling**: el soporte nativo de function calling y el rol `system` de Gemma 4 permiten construir agentes sencillos que invoquen herramientas externas, ejecutados sobre `mlx-lm`.
- **Generación por lotes de baja fricción**: el tamaño de 12,652 GB y la fidelidad del 97,6% Top-1 frente a BF16 lo hacen adecuado para pipelines de generación de texto con requisitos moderados de precisión y despliegue en hardware de consumo.

Para casos de visión, audio o vídeo no debe usarse esta versión: habría que recurrir a los pesos originales de `google/gemma-4-12B` u otras cuantizaciones que conserven el pipeline multimodal (no se indica en la información disponible que existan).

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a MLX BF16 sobre WikiText-2, chat y texto reservado, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.):

| Pesos | Tamaño (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,978 | 0,1692 | 85,2% |
| Xylolabs MLX 4-bit | 6,896 | 0,0553 | 91,0% |
| Xylolabs MLX 6-bit | 10,107 | 0,0060 | 96,9% |
| **Xylolabs MLX 8-bit** | **12,652** | **0,0046** | **97,6%** |

KL mide la divergencia respecto a MLX BF16 (menor es mejor) y Top-1 la coincidencia de token predicho. No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: el repo ocupa 12,7 GB (12,652 GB de pesos). Para cargar en memoria hay que añadir la sobrecarga del runtime MLX y la caché KV, que crece con la longitud de contexto; se recomienda al menos 16 GB de memoria unificada para uso con contexto moderado y más (por ejemplo, 24-32 GB) para aprovechar ventanas largas cercanas a 256K.
- **GPU recomendadas**: hardware de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no es compatible con CUDA (A100, H100, RTX) sin reconvertir los pesos a otro formato.
- **¿Cabe en consumer GPU?** No aplica a GPUs de consumo convencionales por el formato MLX; sí cabe en equipos Mac con memoria unificada suficiente.
- **Despliegue**: `mlx-lm==0.32.2` (requisito explícito del README), con `mlx_lm.generate` y, presumiblemente, `mlx_lm.server`; no se mencionan vLLM, llama.cpp, Ollama o TGI (no compatibles con MLX directamente).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | KL media | Top-1 media | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs gemma-4-12B MLX 3-bit | 5,978 GB | 3-bit | 0,1692 | 85,2% | Apache 2.0 |
| Xylolabs gemma-4-12B MLX 4-bit | 6,896 GB | 4-bit | 0,0553 | 91,0% | Apache 2.0 |
| Xylolabs gemma-4-12B MLX 6-bit | 10,107 GB | 6-bit | 0,0060 | 96,9% | Apache 2.0 |
| **Xylolabs gemma-4-12B MLX 8-bit** | **12,652 GB** | **8-bit** | **0,0046** | **97,6%** | **Apache 2.0** |

Frente al modelo base `google/gemma-4-12B` en BF16, esta cuantización reduce el tamaño a 12,652 GB con una divergencia KL de 0,0046 y un 97,6% de acuerdo Top-1, a cambio de perder las capacidades multimodales de audio y visión. No se dispone en la información proporcionada de comparativas con cuantizaciones GGUF o de terceros del mismo modelo, ni con modelos de otras familias (por ejemplo, Llama o Qwen de tamaño similar); por tanto, esa comparación figura como no disponible.

## Limitaciones y advertencias

- **Solo texto**: el README indica "Text-only 8-bit MLX weights"; no soporta imagen, audio ni vídeo, a diferencia del modelo base `google/gemma-4-12B`.
- **Compatibilidad restringida**: formato MLX pensado para Apple Silicon y `mlx-lm==0.32.2`; no se puede usar directamente con vLLM, TensorRT-LLM, llama.cpp ni GPUs CUDA.
- **Precisión reducida**: aunque la fidelidad Top-1 es alta (97,6%), hay divergencia KL de 0,0046 respecto a BF16 y riesgo de degradación en tareas sensibles.
- **Recuento de parámetros no verificado**: la propia ficha advierte que el recuento de parámetros del repo no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- **Riesgo de alucinación y sesgos**: no se han publicado análisis de sesgos ni evaluaciones de alucinación para esta cuantización; el modelo base hereda los sesgos de Gemma 4, no documentados en la información disponible.
- **Licencia**: Apache 2.0 en esta cuantización y en el modelo base según la ficha, lo que permite uso comercial; conviene revisar el fichero `NOTICE` del repo, que el autor menciona para documentar cambios.
- **Contexto largo**: no hay mediciones específicas de calidad a 256K tokens en la versión 8-bit; el comportamiento puede degradarse respecto a BF16 en ventanas muy largas.
- **Idiomas**: la ficha de la cuantización no declara idiomas; la cobertura de más de 140 idiomas proviene de la documentación del modelo base y no está verificada en esta versión.
- **Repositorio con muy poca tracción**: 414 descargas y 0 likes; conviene validar el comportamiento antes de llevarlo a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodología de benchmarks: `BENCHMARKS.md` en el propio repositorio
- Nota de licencia: `LICENSE` y `NOTICE` en el propio repositorio
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
