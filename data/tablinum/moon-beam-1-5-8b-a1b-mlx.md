# tablinum/Moon-Beam-1.5-8B-A1B-MLX

## Resumen

Moon-Beam 1.5 8B-A1B MLX es la versión para Apple Silicon de la variante Preview `GRPO-R3` de un modelo de mezcla de expertos (MoE) de código abierto con 7,89B de parámetros totales y aproximadamente 1B de parámetros activos por token. Lo publica la cuenta de Hugging Face `tablinum` y deriva de Moon-Beam 1.0 (`merged-r2`), con mejoras de razonamiento y ahorro de tokens obtenidas mediante un ciclo de entrenamiento que incluye SFT con ajuste DAPO y GRPO.

Esta build concreta, "MLX Beam Mix", ocupa 4,93 GB y se ha optimizado para Apple Silicon: los expertos enrutados se cuantizan en 4 bits (affine g64) y la atención, expertos compartidos, embeddings y `lm_head` se mantienen en 8 bits (g64). El modelo está orientado a generación de texto y conversación en inglés, aunque su interés principal es técnico: combina una arquitectura híbrida `bailing_hybrid` (capas KDA de atención lineal y MLA) con un diseño MoE de 128 expertos y modo de autocomprobación que reduce el gasto de FLOPs en tareas de razonamiento.

La relevancia actual procede de ser un checkpoint preview relativamente reciente (diciembre de 2026) con licencia MIT, disponible en múltiples formatos (BF16, GGUF, FP8 y MLX) y con mediciones internas de rendimiento publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` con MoE: 18 capas KDA (atención lineal) + 6 capas MLA, 128 expertos enrutados (top-8) + 1 experto compartido |
| Parametros totales | 7,89B (según model card) |
| Parametros activos | aproximadamente 1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit g64 (expertos enrutados) y 8-bit g64 (atención, expertos compartidos, embeddings y `lm_head`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX + safetensors (`mlx` library), tan solo 4,93 GB; otros repositorios del modelo en BF16 safetensors, GGUF y FP8 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida `bailing_hybrid` que combina 18 capas KDA (atención lineal) con 6 capas MLA (Multi-head Latent Attention), un patrón que reduce el coste de cálculo frente a la atención completa. Sobre esa base se monta un bloque MoE con 128 expertos enrutados, activación top-8 y un experto compartido adicional; el total de parámetros es de 7,89B, con una activación aproximada de 1B por token.

Moon-Beam 1.5 se construye a partir de Moon-Beam 1.0 (`merged-r2`) y su entrenamiento combina una etapa de SFT (`ScopeA` o `SFT-W2` según iteración) con ajuste DAPO y refuerzo mediante GRPO. Según la model card, la iteración `GRPO-R3` de esta preview reduce la longitud mediana de razonamiento en un 31% (de 894 a 617 tokens), disminuye los FLOPs activos en "Swarm" un 30% (de 17,22T a 12,06T) con una tasa de salida temprana del 69,2% y un promedio de 2,925 llamadas, y mejora los resultados en tareas duras (`W2-Hard`: 80,00% frente a 77,50% en R2). La model card indica que los benchmarks públicos con `RalphLoop` y `AdaptiveSwarm` (MATH-500, AIME 24/26 y GPQA Diamond) estaban pendientes de ejecución en el momento de publicación.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento matemático y de problemas complejos en tareas de competición (el modelo informa resultados en math y reasoning checkpoints).
- Modo de autocomprobación (*self-check*): el modelo puede revisar una primera respuesta; las mediciones indican que las tareas resueltas al primer intento suben del 67,5% al 76,7% en BF16 y del 66,1% al 78,6% en Q4_K_M.
- Patrones `RalphLoop` y `AdaptiveSwarm`: rutinas de razonamiento con múltiples llamadas y salida temprana, con un promedio de 2,925 llamadas y un 69,2% de salida temprana.
- Decodificación especulativa mediante un head MTP (Multi-Token Prediction) en la capa 24 incluido en el repositorio GGUF (0,55 GB de borrador).
- Uso mediante MLX para ejecución local en Apple Silicon.
- Capacidades de razonamiento en modo "etiquetas think" según el nombre de la preview ("shorter thinking" en la tarjeta).

## Casos de uso

- **Asistente de razonamiento local en Mac de sobremesa**: con 4,93 GB de pesos en MLX (4 bits en expertos y 8 bits en el resto), se puede ejecutar en un Mac con Apple Silicon y suficiente memoria unificada para tareas de razonamiento sin conexión, útil cuando no se pueden enviar datos a la nube.
- **Resolución de problemas matemáticos con autocomprobación**: el modo *self-check* eleva la tasa de éxito de un intento del 67,5% al 76,7% en BF16, por lo que resulta adecuado para scripts que envuelvan el modelo en un bucle "generar → revisar" para ejercicios de matemáticas de nivel competición.
- **Pipelines de automatización de código o revisión de pruebas**: mediante el uso programático de la librería `mlx` y la generación multi-turno, se puede integrar como paso de revisión en un flujo local de Mac para desarrollo.
- **Investigación en técnicas de enrutamiento MoE**: al ser un modelo MoE de 128 expertos con top-8 más experto compartido y con peso compacto, sirve como banco de pruebas para estudiar el comportamiento de activación de expertos y la degradación con distintas cuantizaciones (los datos de self-check permiten comparar BF16 frente a Q4_K_M o 1-bit`.
- **Despliegue en entornos Apple Silicon sin GPU NVIDIA**: los repositorios GGUF y MLX permiten ejecutar el modelo en portátiles o mini-Mac con llama.cpp o MLX, así como usar la versión FP8 (8,43 GB) con el layout de `inclusionAI/Ling-3.0-tiny-fp8` en servidores convencionales.
- **Evaluación de decodificación especulativa**: el head MTP de la capa 24 en el repositorio GGUF permite probar aceleración de inferencia en entornos con cuantización Q8_0 a 1-bit.

## Benchmarks y rendimiento

Datos de la model card de esta preview (BF16, `T=1.0, top_p=0.95, top_k=20`):

| Checkpoint | Single (n=268) | Tok. medianos | Swarm (n=120) | Swarm FLOPs | Ralph (n=120) | W2-Hard (n=80) |
|---|---:|---:|---:|---:|---:|---:|
| Moon-Beam 1.0 (`merged-r2`) | 65,67% | 894 | 75,00% | 17,22T | — | — |
| Wave-1 SFT `ScopeA` | 71,27% | 676 | 77,50% | 13,72T | — | — |
| GRPO-R1 | 70,52% | 631 | 80,00% | 14,73T | 71,67% | 73,75% |
| GRPO-R2 | 69,78% | 620 | 76,67% | 13,74T | 75,83% | 77,50% |
| GRPO-R3 (esta preview) | 69,78% | 617 | 79,17% | 12,06T | 76,67% | 80,00% |

Resultados *self-check* (tareas resueltas al primer intento y después de la revisión):

| Cuantización | Primer intento | Tras self-check |
|---|---:|---:|
| BF16 | 67,5% | 76,7% |
| Q4_K_M | 66,1% | 78,6% |
| LB3-IQ2_XXS | 50,0% | 62,5% |
| LB3-IQ1_M-Healed | 39,3% | 51,8% |
| LB3-IQ1_S-Ultra-Healed | 32,1% | 48,2% |

Los benchmarks públicos (MATH-500, AIME 24/26, GPQA Diamond) y la prueba `LB3-IQ1_S-Ultra-Healed` aparecían como pendientes de publicación en la model card. Para Moon-Beam 1.0 se citan GSM8K 95,5%, MATH-500 86,0% y HMMT Feb 2025 52,9%; los de 1.5 no se muestran en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 4,93 GB; el tamaño de esta cuantización MLX (4 bits en expertos y 8 bits en el resto) indica que el modelo cabe en un Mac con memoria unificada superior a 6 GB, aunque se recomienda margen para el contexto.
- Versión BF16: 15,81 GB; versión MLX 8-bit: 8,88 GB; versión FP8: 8,43 GB; versión GGUF: entre 2,57 GB y 15,80 GB según cuantización.
- Ejecución en consumer GPU: no se especifica en la información disponible. Las builds GGUF permiten inferencia en CPU/GPU con llama.cpp; las builds MLX están específicamente pensadas para Apple Silicon.
- Opciones de despliegue: librería `mlx` (Apple Silicon), llama.cpp/GGUF, y la variante FP8 con el layout de `Ling-3.0-tiny-fp8` (`ue8m0`).
- Latencia y throughput: no disponibles. La model card menciona un head MTP de 0,55 GB para decodificación especulativa, pero sin cifras de rendimiento.

## Comparativa con modelos similares

No se conocen alternativas directamente comparables en la información disponible, salvo las variantes del propio Moon-Beam.

| Modelo | Formato / tamaño | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B (MLX Beam Mix) | MLX 4b/8b, 4,93 GB | 7,89B totales / ~1B activos | no disponible | MIT |
| Moon-Beam 1.5 8B-A1B (BF16) | Safetensors, 15,81 GB | 7,89B totales / ~1B activos | no disponible | MIT |
| Moon-Beam 1.5 8B-A1B-GGUF | GGUF + MTP, 2,57–15,80 GB | 7,89B totales / ~1B activos | no disponible | MIT |
| Moon-Beam 1.5 8B-A1B-FP8 | FP8 Block-128, 8,43 GB | 7,89B totales / ~1B activos | no disponible | MIT |

## Limitaciones y advertencias

- Estado "Preview Release (Private Review)": los benchmarks públicos (MATH-500, AIME, GPQA Diamond) y la prueba de retención pública de `LB3-IQ1_S-Ultra-Healed` estaban aún en ejecución según la model card; los resultados mostrados proceden de evaluaciones internas con muestras pequeñas (n=80–268).
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- La cuantización a 4 bits en expertos y a 1 bit (en las variantes GGUF) degrada apreciablemente el rendimiento: en self-check, Q4_K_M obtiene un 78,6% frente al 76,7% del BF16, pero `LB3-IQ1_S-Ultra-Healed` cae al 48,2% tras revisión.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no incluye recuperación de conocimiento externa y lastasas de error en dominios no evaluados son desconocidas.
- Longitud de contexto no publicada; no se puede garantizar el comportamiento en conversaciones muy largas.
- Licencia MIT: permite uso comercial con atribución, pero los benchmarks publicados no cubren todas las variantes de cuantización ni el uso en producción a gran escala.
- Al tratarse de una cuantización MLX, el rendimiento puede diferir del checkpoint BF16 original; la model card advierte de que las pruebas de humo (smoke-verified) se han realizado solo con la corrección de configuración `kda_*`.

## Enlaces

- Repositorio MLX: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Modelo base (Moon-Beam 1.0): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Versión BF16: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Versión GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Versión FP8: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Versión MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Referencia de layout FP8: https://huggingface.co/inclusionAI/Ling-3.0-tiny-fp8
