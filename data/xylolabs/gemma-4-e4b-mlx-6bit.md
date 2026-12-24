# Xylolabs/gemma-4-E4B-MLX-6bit

## Resumen

Gemma 4 E4B MLX 6bit es una conversión cuantizada del modelo google/gemma-4-E4B de Google DeepMind, publicada por Xylolabs y optimizada para la librería MLX de Apple. Se trata de una versión de 6 bits generada mediante cuantización OBS/GPTQ sobre los pesos originales en BF16, pensada para ejecutar el modelo en silicio de Apple (macOS/iOS) con una huella de memoria de 6,4 GB. El modelo base pertenece a la familia Gemma 4, que incluye variantes densas y MoE, soporte multimodal (texto, imagen, vídeo y audio en los modelos E2B, E4B y 12B), una ventana de contexto de 128K para los modelos pequeños y más de 140 idiomas.

La relevancia de esta publicación reside en que facilita el despliegue local del modelo E4B en portátiles y equipos de escritorio con chip Apple mediante un único comando de `mlx_lm`, manteniendo una alta fidelidad respecto al modelo BF16 de referencia: la cuantización de 6 bits alcanza 95,50% de coincidencia top-1 en WikiText-2 con una KL media de 0,008834, frente a 92,34% de la variante de 4 bits. El modelo conserva las capacidades del base: razonamiento con modos de pensamiento configurables, llamada a funciones, agentes y entrada multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base declara atención híbrida con ventana deslizante local y atención global, texto e imagen y audio nativo en E4B) |
| Parámetros totales | no disponible (el nombre indica E4B, pero no se confirma el recuento) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K en el modelo base (los modelos pequeños de Gemma 4) |
| Tipos de cuantización | 6 bits (OBS/GPTQ) con mapa de precisión mixto: embeddings y proyecciones de atención en 8 bits, FFN en 6 bits, RMSNorm en BF16, group_size=64 |
| Idiomas soportados | más de 140 idiomas según el modelo base (no se detallan en la tarjeta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura híbrida que intercala atención local de ventana deslizante con atención global, y en las variantes E2B, E4B y 12B incluye además entrada de audio nativa. Los modelos pequeños de la familia tienen 128K de contexto, mientras que los medianos llegan a 256K. El E4B se encuadra en el grupo de modelos ligeros orientados a ejecución local en portátiles y dispositivos móviles. La familia incorpora razonamiento con modos de pensamiento configurables (etiquetas think), soporte nativo del rol `system`, y capacidades de llamada a funciones y agentes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización realizada por Xylolabs parte de los pesos BF16 del commit `11b8250ef59e` de google/gemma-4-E4B. Se aplica un mapa de precisión por grupos de capas: `embed_tokens` y `lm_head` (atados) en 8 bits affine con group_size=64; `embed_tokens_per_layer` en 6 bits con clipping L2-MSE y ALS; las proyecciones por capa (`per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`) y las proyecciones de autoatención (`q`, `k`, `v`, `o`) en 8 bits; las proyecciones MLP (`gate`, `up`, `down`) en 6 bits; y los pesos de RMSNorm y `layer_scalar` en BF16 sin cuantizar. El método combina OBS/GPTQ con optimización de los pesos cuantizados.

## Capacidades

- Generación de texto con soporte de razonamiento y modos de pensamiento configurables.
- Entrada multimodal: texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio nativo en la variante E4B.
- Generación de código y tareas de razonamiento matemático.
- Llamada a funciones y herramientas de forma nativa (function calling) orientada a flujos agénticos.
- Ejecución de agentes autónomos con razonamiento en varios pasos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidad de ejecución local en entornos MLX (macOS e iOS).

## Casos de uso

- Asistente en portátil con chip Apple: ejecución local mediante `mlx_lm.generate` con pesos de 6,4 GB, sin necesidad de GPU dedicada ni conexión a la nube.
- Atención al cliente multilingüe: el modelo base soporta más de 140 idiomas y el rol `system` permite definir instrucciones y guías de conversación de forma estructurada.
- Automatización de tareas agénticas: el soporte nativo de function calling permite que el modelo encadene llamadas a herramientas en flujos multi-paso, con razonamiento previo configurable.
- Análisis multimodal en el dispositivo: al heredar la entrada de imagen y audio del E4B, puede procesar capturas, fotografías o transcripciones sin salir del entorno local.
- Asistente de programación integrado en el editor: la cuantización de 6 bits reduce la huella a 6,4 GB manteniendo 95,50% de coincidencia top-1, suficiente para autocompletado y explicación de código en el portátil.
- Prototipado y experimentación en investigación: al licenciarse bajo Apache 2.0 y cargar con `mlx-lm`, sirve como base para probar técnicas de cuantización o pipelines agénticos locales sin coste de infraestructura.
- Procesamiento de documentos extensos: la ventana de 128K tokens del E4B permite resumir o extraer información de documentos largos, aunque la cuantización mixta puede penalizar tareas de recuperación muy precisa.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a métricas de fidelidad de la cuantización frente a BF16, no a benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamaño (GB) | KL WikiText-2 (80x512) | top-1 WikiText-2 | KL held-out (40x512) | top-1 held-out | Comprobación de respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | no disponible en tabla |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |

La comprobación de respuestas se realizó con decodificación greedy en `mlx-lm`, con BF16 como referencia (7/7).

## Requisitos de hardware

- Huella de pesos de 6,4 GB en 6 bits; se necesita memoria unificada o VRAM suficiente para los pesos más la caché KV y el contexto.
- Entorno objetivo: Apple Silicon (MLX); la ejecución en GPU NVIDIA se realizaría con la variante BF16 original, no con estos pesos MLX.
- Cabe en portátiles y equipos con Apple Silicon de 16 GB o más de memoria unificada; con 8 GB la holgura para contexto es reducida.
- Despliegue con `mlx_lm.generate --model Xylolabs/gemma-4-E4B-MLX-6bit` y la librería `mlx-lm`.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación entre las propias variantes de cuantización publicadas por el mismo autor:

| Modelo | Bits | Tamaño | KL WikiText-2 | top-1 WikiText-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Xylolabs MLX 6-bit | 6 | 6,400 GB | 0,008834 | 95,50% | Apache 2.0 | HF (448 descargas) |
| Xylolabs MLX 8-bit | 8 | 7,930 GB | 0,007998 | 95,64% | Apache 2.0 | HF |
| Xylolabs MLX 4-bit | 4 | 5,282 GB | 0,029642 | 92,34% | Apache 2.0 | HF |

Frente a modelos de otros entornos de cuantización (GGUF, AWQ) no hay datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks de capacidades del E4B ni de esta cuantización, por lo que el rendimiento real en tareas (código, matemáticas, razonamiento) no puede verificarse.
- La cuantización mixta puede degradar tareas sensibles a la precisión (recuperación de datos exactos, matemáticas de precisión) respecto a BF16, aunque la fidelidad top-1 es de 95,50%.
- Los pesos están en formato MLX: no son directamente portables a vLLM, TGI, llama.cpp ni Ollama sin convertir a otro formato.
- La tarjeta no detalla sesgos conocidos; como modelo entrenado con datos web, hereda sesgos habituales y riesgo de alucinación.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene revisar los términos del modelo original google/gemma-4-E4B y sus avisos antes de usarlo comercialmente.
- Solo los modelos pequeños (E2B, E4B) tienen 128K de contexto; el audio y el vídeo dependen de que la librería MLX de carga lo soporte, lo que no se detalla.
- El recuento de parámetros no está verificado en los identificadores; no se debe inferir memoria a partir del nombre E4B.

## Enlaces

- Página del modelo: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
- Benchmark completo: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit/blob/main/BENCHMARKS.md
