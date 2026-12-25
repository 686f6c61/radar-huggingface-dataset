# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-31B-it-MLX-3bit` es una cuantización de 3 bits en formato MLX (3,84 bits por peso) del modelo multimodal `google/gemma-4-31B-it` de Google DeepMind, publicada por Xylolabs para su ejecución con `mlx-lm` en Apple Silicon. Su objetivo es reducir el peso en disco a 14,7 GB para hacer viable un modelo de 31B parámetros en equipos con memoria unificada limitada (desde 24 GB), a costa de una pérdida medible de fidelidad frente al original en BF16.

El modelo hereda del original la naturaleza multimodal (entrada de texto e imagen, salida de texto), una ventana de contexto configurable de hasta 256K tokens en la familia Gemma 4 y capacidades de razonamiento con modos de pensamiento configurables y llamadas a funciones nativas. Esta variante concreta, según su model card, proporciona pesos *solo de texto*: la parte visual del modelo original no está incluida en la conversión.

Su relevancia práctica es la de una opción de despliegue local en macOS: frente a la versión de 4 bits (17,97 GB) y la de 8 bits (32,6 GB) del mismo autor, esta build rebaja el consumo de memoria lo suficiente para un Mac con 24 GB de memoria unificada, manteniendo un 84,78 % de acuerdo top-1 con BF16 y un 7/7 en la comprobación de respuestas de 7 ítems que documenta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante densa de 31B según la model card del modelo base; detalles de capas y atención no disponibles) |
| Parametros totales | 31B (según el nombre del modelo base `google/gemma-4-31B-it`; el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No disponible (no es una variante MoE) |
| Longitud de contexto | Hasta 256K en la familia Gemma 4; el autor indica 32K de contexto práctico en Mac con 24 GB para esta build de 3 bits (73K con 4 bits, 96K con 6 bits, 128K-256K con 8 bits en equipos de 64 GB o más) |
| Tipos de cuantizacion | 3 bits en formato MLX, 3,84 bits por peso (bpw); cuantización con OBS y reconstrucción por bloques según el autor |
| Idiomas soportados | No disponible para esta build (el modelo base declara más de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca `mlx`, `mlx-lm==0.32.2`); repositorio de 14,8 GB |

## Arquitectura y entrenamiento

Esta build es una conversión y cuantización de `google/gemma-4-31B-it` (revisión `@842da3794eaa`), no un entrenamiento propio. La cuantización se realizó con OBS y reconstrucción por bloques, según se detalla en el archivo `NOTICE` del repositorio. El peso resultante es de 14,726 GB, equivalente a 3,84 bits por peso. La model card de Gemma 4 describe arquitecturas densas y MoE en la familia, con ventana de contexto ampliada y modos de pensamiento configurables.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO del modelo base. Tampoco hay detalles de innovaciones técnicas del modelo base más allá de las mencionadas en su model card (razonamiento configurable, multimodalidad extendida, soporte nativo de `system` prompt, *function calling* nativo). Sí hay una métrica de fidelidad de esta cuantización: medido con `mlx-lm` en una NVIDIA H200 frente a BF16, sobre WikiText-2, chat y texto reservado, la build de 3 bits obtiene una divergencia KL de plantilla de chat de 0,215754 (frente a 0,061549 en 4 bits, 0,007726 en 6 bits y 0,003032 en 8 bits) y un 84,779 % de coincidencia top-1. El autor indica que esta cifra de KL es aproximadamente la mitad que la de la cuantización a 3 bits estándar de `mlx-lm` (0,436248).

## Capacidades

- Generación de texto y razonamiento, con modos de pensamiento configurables heredados de Gemma 4 (etiquetas think), aunque no se detallan en la información de esta build.
- Codificación y capacidades agenticas mejoradas según la model card de la familia, con soporte nativo de *function calling*.
- Multilingüismo: el modelo base declara más de 140 idiomas; no obstante, esta build no documenta qué conjunto de idiomas se conserva tras la cuantización.
- Multimodalidad: el *pipeline tag* del repositorio es `image-text-to-text`, pero la propia model card aclara que los pesos son *text-only*. Conviene por tanto no asumir capacidad de visión en esta build.
- Compatibilidad con `mlx-lm` (ejecución e interfaz de chat mediante `mlx_lm.generate` y `mlx_lm.chat`).
- No hay datos sobre capacidades de audio, vídeo, *tool calling* específico de esta build ni sobre calidad de salida en tareas concretas.

## Casos de uso

- Asistente de chat local en un Mac con 24 GB de memoria unificada: la build de 3 bits (14,7 GB) cabe en equipos donde las de 4 y 6 bits no; el autor indica un contexto práctico de 32K tokens en este escenario.
- Análisis de documentos en local con contexto largo: el modelo base admite hasta 256K tokens; esta variante se limita en la práctica a 32K en hardware de 24 GB y admite más (128K-256K) en equipos de 64 GB o más, por lo que sirve para resumir y consultar documentos extensos en flujos privados sin envío a la nube.
- Generación de código asistida sin conexión en entorno macOS para desarrolladores: el modelo base destaca en codificación y llamadas a funciones nativas; esta build permite ejecutarlo desde la línea de comandos con `mlx_lm`.
- Prototipado de agentes con *function calling* en local: la familia Gemma 4 incorpora soporte nativo de llamadas a funciones y el modelo base se orienta a flujos agenticos; útil para experimentar antes de desplegar en servidor.
- Evaluación y comparación de cuantizaciones: el repositorio publica `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que convierte esta build en una referencia práctica para medir la pérdida de calidad de 3 bits frente a 4, 6 y 8 bits en el mismo modelo.
- Escenarios de investigación con límites de memoria: el autor indica explícitamente que se use «para uso limitado por memoria»; encaja en experimentos de inferencia local en portátiles o estaciones con 24 GB, con calidad inferior a otras cuantizaciones.
- Uso industrial con licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos propietarios sin obligaciones de copyleft, siempre que el modelo base original también lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16:

| Cuantizacion | Tamano | KL de plantilla de chat | Top-1 | Respuestas (7 items) |
|---|---:|---:|---:|---:|
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % | 7/7 |
| MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % | 7/7 |
| MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % | 7/7 |
| MLX 3-bit (esta build) | 14,726 GB | 0,215754 | 84,779 % | 7/7 |

Medición realizada en una NVIDIA H200 con `mlx-lm`, comparando frente a BF16 en WikiText-2, chat y texto reservado. Comparación adicional del autor: la KL de 0,215754 es aproximadamente la mitad de los 0,436248 de la cuantización a 3 bits estándar de `mlx-lm`.

## Requisitos de hardware

- VRAM o memoria unificada: 14,7 GB solo para los pesos; con overhead de ejecución, el autor indica que esta build funciona en un Mac con 24 GB de memoria unificada (contexto práctico de 32K). Para 4 bits (18,0 GB) recomienda 36 GB, para 6 bits (24,9 GB) 48 GB y para 8 bits (32,6 GB) 64-512 GB.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Max de 32 o 40 núcleos GPU, M5 Max/Ultra con 64-512 GB para las build de 6 y 8 bits). La medición de fidelidad se realizó en una NVIDIA H200, aunque la ejecución objetivo es MLX (Apple Silicon).
- Cabe en GPU de consumo: en Apple Silicon con 24 GB de memoria unificada; no hay datos de ejecución en GPU NVIDIA de consumo (RTX 4090, etc.) porque MLX está diseñado para Apple Silicon.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y `mlx_lm.chat`; el autor enlaza una guía en el Model Zoo de Xylolabs. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (metricas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 3-bit | 31B (3,84 bpw) | 32K practico en 24 GB | 84,779 % top-1, KL 0,215754 | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs gemma-4-31B-it MLX 4-bit | 31B | 73K en 36 GB | 92,135 % top-1, KL 0,061549 | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs gemma-4-31B-it MLX 6-bit | 31B | 96K en 48 GB | 97,676 % top-1, KL 0,007726 | Apache 2.0 | Hugging Face, `mlx-lm` |
| Google gemma-4-31B-it (BF16) | 31B | Hasta 256K | Referencia BF16 | Apache 2.0 | Hugging Face |

No se han encontrado en la información disponible comparaciones directas con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Pérdida de calidad apreciable: el acuerdo top-1 con BF16 cae al 84,779 % y la KL de plantilla de chat sube a 0,215754, un orden de magnitud peor que la build de 4 bits (0,061549) y dos veces peor que la cuantización estándar a 3 bits de `mlx-lm`. El autor advierte que está pensada «para uso limitado por memoria».
- Solo texto: aunque el pipeline tag es `image-text-to-text`, los pesos son *text-only*; no se debe esperar capacidad de visión.
- Contexto reducido en la práctica: la ventana de 256K del modelo base no es alcanzable con 24 GB; el autor indica 32K para esta build en ese equipamiento.
- Riesgo de alucinación: no hay datos específicos para esta cuantización; las cuantizaciones agresivas suelen ampliar este riesgo, por lo que conviene validar salidas.
- Idiomas: no se documenta el conjunto de idiomas conservado tras la cuantización; el modelo base declara más de 140.
- Restricciones de licencia: Apache 2.0 es permisiva, pero conviene revisar las condiciones del modelo base (`google/gemma-4-31B-it`) y de la conversión indicadas en el `NOTICE` del repositorio.
- Formato exclusivo: los pesos están en MLX, por lo que no se pueden cargar directamente en frameworks basados en PyTorch/CUDA.
- Repositorio con 568 descargas y 0 «likes», sin madurez ni feedback público; conviene verificar la calidad de las salidas en el dominio de uso antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Repositorio de la cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección de Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
