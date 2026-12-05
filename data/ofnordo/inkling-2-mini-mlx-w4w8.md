# ofnordo/Inkling-2-Mini-MLX-W4W8

## Resumen

Inkling-2-Mini-MLX-W4W8 es una cuantización experimental del modelo multimodal Inkling-2-Mini de Thinking Machines, adaptada específicamente para ejecutarse en Apple Silicon (M1/M2) mediante la librería MLX. El autor, ofnordo, ha desarrollado kernels Metal personalizados y una estrategia de precisión mixta que replica el esquema de entrenamiento nativo del modelo base (NVFP4/MXFP8) en formato affine de MLX, logrando un checkpoint de 5.524 bits por peso y 18 GB de tamaño.

El modelo base es un transformer con arquitectura MoE y capas recurrentes (loop), con 25.790 millones de parámetros totales y 3.000 millones activos por token, 24 capas físicas que se ejecutan como 48 visitas de capa por token y una ventana de contexto máxima de 1 millón de tokens. Esta cuantización preserva las capas de lectura finales en 8 bits y mantiene atención, embeddings y cabeza de salida también en 8 bits, mientras que los expertos MoE de las capas 0-19 se comprimen a 4 bits.

La relevancia de esta ficha radica en que demuestra una vía práctica para ejecutar un modelo de 25.79B con contexto de 1M en hardware consumer de Apple, algo que las cuantizaciones uniformes de 4 bits no logran sin degradar el razonamiento de largo horizonte. El autor reporta mejoras de prefill del 33-50% y de decodificación del 11-19% frente al PR base de mlx-lm, aunque advierte que se trata de kernels experimentales sin garantía de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (loop), 24 capas físicas / 48 visitas por token |
| Parametros totales | 25.79B |
| Parametros activos | 3.0B |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | Mixta: 4-bit affine (expertos capas 0-19), 8-bit affine (expertos 20-23, atención, embeddings, lm_head), BF16 (norms, shortconv, gates), FP32 (AttnRes y router queries); 5.524 bpw efectivos |
| Idiomas soportados | Inglés (según model card); no disponible información adicional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye `mtp.safetensors` para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura híbrida que combina capas de atención completa con capas recurrentes en bucle: 24 capas físicas se ejecutan como 48 visitas por token, lo que permite profundidad efectiva sin duplicar parámetros. La componente MoE activa 3.0B de los 25.79B totales, con 8 expertos por token (top-k = 8). Incorpora mecanismos específicos como AttnRes (atención con consultas de residuales), short-convolutions causales depthwise, y un cabezal MTP (Multi-Token Prediction) denominado DSpark con 3 capas draft y un cabezal RNN de Markov que actúa como drafter para decodificación especulativa.

El entrenamiento nativo del modelo base utiliza precisión mixta NVFP4 (group_size=16, escalas FP8) para los expertos de las capas 0-19 y MXFP8 (group_size=32) para las cuatro capas de lectura finales (20-23), con atención y embeddings en BF16. Esta cuantización replica esa frontera de precisión en formato affine de MLX: 4 bits para expertos 0-19, 8 bits para expertos 20-23 y módulos de atención/embedding/head, manteniendo BF16 en norms y FP32 en las consultas de AttnRes y router. El autor señala que cuantizaciones uniformes de 4 bits (W4A16) degradan el razonamiento de largo horizonte hasta 0/12 en su test de workflow DAG de 64k, mientras que esta configuración mixta preserva la capacidad.

Los kernels Metal personalizados incluyen `short_conv` (fusión de convolución causal + residual + actualización de estado, 1.21-1.29× más rápido que nn.Conv1d), `moe_short_conv` (fusión de la reducción top-k=8 con la short-conv post-MLP), `dynamic_conv`, `qkv_post` (clipping L2 de Q/K/Rel + RMSNorm de V + escalado tau en un solo dispatch) y `relative_attention_splitk` (Split-K de dos pasadas con GQA agrupado G=3, softmax online en float32, indexación circular de ring-buffer). Además, el recasteo de BF16 a FP16 en M1/M2 (que ejecutan float16 nativamente sin emulación) aporta las mejoras de rendimiento reportadas.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento de largo horizonte con etiquetas think (modo de contenido de pensamiento) y contexto de hasta 1M tokens.
- Decodificación especulativa mediante el drafter MTP DSpark incluido en el checkpoint.
- Soporte de tool calling y function calling (heredado del modelo base; no se detalla en la información disponible).
- Capacidades de agente y razonamiento multi-paso (el autor menciona un test de workflow DAG de 64k tokens).
- Procesamiento de imágenes junto con texto (pipeline multimodal declarado).
- Capacidades multilingües limitadas: la model card declara únicamente inglés.

## Casos de uso

- Razonamiento sobre documentos largos: con 1M de contexto, el modelo puede procesar libros completos, expedientes o repositorios de código en una sola pasada, adecuado para análisis jurídico, auditoría documental o investigación.
- Agentes autónomos con planificación multi-paso: el modo de pensamiento y la ventana de 1M permiten mantener trazas de razonamiento extensas y ejecutar workflows tipo DAG (el autor valida con un test de 64k), útil para automatización de tareas complejas.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite generar informes, descripciones o respuestas sobre capturas, diagramas o documentos escaneados.
- Asistencia de código en local: 3.0B parámetros activos y tool calling permiten integrarlo en editores o pipelines de CI/CD en un Mac, sin depender de la nube.
- Prototipado e investigación en Apple Silicon: sirve como banco de pruebas para kernels Metal, cuantización mixta y decodificación especulativa en M1/M2, con benchmarks reproducibles en el repositorio GitHub.
- Generación de documentación técnica con contexto largo: puede ingerir manuales o especificaciones extensas y producir resúmenes o guías coherentes gracias a la ventana de 1M tokens.
- Evaluación comparativa de cuantizaciones: el checkpoint y los kernels permiten medir el impacto de distintas estrategias de precisión (4-bit uniforme vs mixta 4/8-bit) sobre tareas de razonamiento largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas internas de rendimiento:

| Métrica | Resultado reportado |
|---|---|
| Prefill (M2 Max, hasta 32k) | 501–603 tok/s (+33% a +50% vs PR #2086) |
| Decodificación (M2 Max) | +11% a +19% vs PR #2086 |
| `short_conv` vs nn.Conv1d | 1.21×–1.29× más rápido (B=1..16) |
| `relative_attention_splitk` (MTP verify, L=2..8) | 1.85×–3.02× más rápido |
| `relative_attention_splitk` (decode batched, B>1) | 1.50×–2.16× más rápido |
| Test workflow DAG 64k (W4W8 mixto) | 12/12 (vs 0/12 con W4A16 uniforme, 10/12 con oQ4e) |

## Requisitos de hardware

- VRAM/unified memory estimada: 18 GB de pesos en disco; en inferencia se requiere espacio adicional para caché KV (contexto de 1M tokens puede consumir decenas de GB adicionales según batch y longitud).
- GPU recomendadas: Apple Silicon M1/M2 (Apple GPU Family 7/8, G13/G14), con kernels Metal personalizados; el autor también menciona M3/M4/M5 como compatibles con MLX nativo pero sin las optimizaciones específicas.
- Cabe en consumer GPU de Apple: sí, en configuraciones con suficiente memoria unificada (≥ 32 GB recomendable para contexto largo; 18 GB de pesos dejan margen limitado en equipos de 24 GB).
- Opciones de despliegue: MLX (librería `mlx`), con el PR `ml-explore/mlx-lm#2086` (rama `jundot/mlx-lm` `inkling2-mini` @ `e2b5bbd`) y los parches del repositorio GitHub del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 501–603 tok/s hasta 32k y decodificación con mejoras del 11-19% sobre el PR base en M2 Max; no se proporcionan cifras absolutas de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-W4W8 | 25.79B totales / 3.0B activos | 1M | Apache 2.0 | Hugging Face (MLX) | Cuantización mixta 4/8-bit para M1/M2; kernels Metal propios |
| Inkling-2-Mini (base) | 25.79B totales / 3.0B activos | 1M | Apache 2.0 | Hugging Face | Pesos nativos NVFP4/MXFP8; requiere hardware con soporte de esas precisiones |
| Cuantizaciones uniformes 4-bit del mismo base (p. ej. oQ4e) | 25.79B totales / 3.0B activos | 1M | Apache 2.0 | Hugging Face | Menor tamaño (~4.91 bpw) pero degradan razonamiento largo (10/12 en test DAG) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoint y kernels experimentales: el autor declara explícitamente "vibe-coded", sin garantía ni SLA de producción.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta cuantización.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental de los kernels y la falta de benchmarks estándar desaconsejan producción sin validación propia.
- Contexto de 1M tokens: el consumo de memoria para caché KV puede exceder la memoria unificada disponible en equipos de gama baja.
- Dependencia de hardware Apple Silicon M1/M2 para las optimizaciones; en otras plataformas el rendimiento no está caracterizado.
- El drafter MTP incluido (`mtp.safetensors`) se cuantiza en tiempo de ejecución (8-bit capas draft, 4-bit cabeza), lo que añade overhead de carga.
- No se han publicado evaluaciones de sesgos ni de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ofnordo/Inkling-2-Mini-MLX-W4W8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub (código, kernels, CLI y benchmarks): https://github.com/ofnordo/inkling-2-mini-mlx-m1-2
- PR base de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- Parches de kernels: https://github.com/ofnordo/inkling-2-mini-mlx-m1-2/tree/main/mlx_lm_patch/mlx_lm/models/inkling2
- Diff unificado del PR: https://github.com/ofnordo/inkling-2-mini-mlx-m1-2/blob/main/mlx_lm_patch/inkling2_pr2086_diff.patch
