# shiqianyan/WebNovel-JEV-35B-NVFP4

## Resumen

WebNovel-JEV-35B-NVFP4 es la versión cuantizada en NVFP4 del modelo WebNovel-JEV-35B, un modelo de decisión y evaluación especializado en la valoración de continuaciones de novelas web chinas (网文). Lo desarrolla el usuario shiqianyan y deriva de Qwen/Qwen3.5-35B-A3B y autotrust/JEV-35B-NVFP4. No es un modelo conversacional: está diseñado para realizar una única pasada hacia delante (System-1) y emitir decisiones estructuradas de calidad sobre borradores de continuación literaria.

El modelo resuelve un problema concreto de producción: filtrar y clasificar automáticamente borradores generados por otros modelos en pipelines de escritura de novelas web. Ofrece tres modos de decisión: elección entre opciones (choice, con 2-256 alternativas, incluyendo veredictos de tres niveles pass/revise/reject y ranking por pares), puerta de seguridad para borradores degenerados (noul) y puntuación continua en 12 dimensiones literarias (score, rango 0-5).

Esta release NVFP4 mantiene los 10.240 expertos MoE enrutados en formato nativo ModelOpt NVFP4, mientras que las 250 proyecciones System-1 y la cabeza de decisión de 264 slots se fusionan en BF16 tras QAT de doble precisión. El resultado es un repositorio autocontenido de unos 25 GB que permite servir el endpoint /v1/decide con vLLM en un solo comando, sin necesidad de --enable-lora, lo que simplifica el despliegue en producción respecto a la versión BF16 completa (unos 67 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención estándar + linear attention) y shared experts; tipo qwen3_5_moe |
| Parametros totales | 35.951.822.704 (aproximadamente 36B) |
| Parametros activos | no disponible (modelo MoE con 10.240 expertos enrutados; el número exacto de parámetros activos no figura en la información) |
| Longitud de contexto | no disponible (la model card no especifica la ventana; el servidor permite ajustar MAX_MODEL_LEN) |
| Tipos de cuantizacion | NVFP4 nativo (ModelOpt) para expertos MoE; BF16 para las 250 proyecciones fusionadas y la cabeza lm_head; existe versión GGUF Q4_K_M con imatrix |
| Idiomas soportados | Chino (principal) e inglés (compatible con instrucciones mixtas) |
| Licencia | Apache-2.0 (sujeta además a las licencias de los modelos base) |
| Formato de pesos | safetensors (14 fragmentos, aproximadamente 25 GB), más scripts serve_decide.py y serve.sh; también disponible GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura qwen3_5_moe con 40 capas MoE y 10.240 expertos enrutados, combinando atención estándar con linear attention y shared experts. Sobre esta base se realizó un ajuste específico para la tarea de evaluación de continuaciones de novelas web. El entrenamiento se estructuró en dos etapas de continuación consciente del estado (Stage 1 + Stage 2), con supervisión conjunta de veredictos de tres niveles, detección de degeneración, puntuación en 12 dimensiones y comparación por pares, introduciendo barajado dinámico de opciones, dropout de estado y muestras negativas degeneradas emparejadas en longitud para mitigar sesgos de posición y atajos por longitud.

Posteriormente se aplicó una cirugía espectral de pesos (Spectral Weight Surgery) para desacoplar el subespacio de la puerta de seguridad y calibración de las capas sobreajustadas, seguida de un QAT de doble precisión (BF16 + STE de 4 bits asimétrico por bloques de 32) sobre la base sin fusionar W0, con destilación de objetivo suave de doble profesor. Tras el QAT se congelaron los LoRA y se recalibró la cabeza de decisión de 264 slots mediante borrado ortogonal L1 y validación cruzada de 5 pliegues. Finalmente, los 250 módulos LoRA se fusionaron en FP32 sobre W0 y se escribieron en BF16, reemplazando las 264 filas de lm_head para eliminar la dependencia de --enable-lora en vLLM.

## Capacidades

- Decisión de calidad en tres niveles (pass / revise / reject) sobre borradores de continuación de novela web china.
- Puerta de seguridad noul para interceptar borradores degenerados, repetitivos o de relleno.
- Puntuación continua en 12 dimensiones literarias (0-5): consistencia de personajes, carisma, distinción de diálogos, coherencia argumental, consistencia de ambientación, ritmo, ganchos de suspense, recompensa emocional, densidad informativa, detalle visual, naturalidad del lenguaje y adecuación al género.
- Ranking por pares (Pairwise Ranking) de múltiples continuaciones candidatas mediante el modo choice con 2-256 opciones.
- Decisión de una sola pasada (System-1) que devuelve probabilidades y puntuaciones estructuradas, no texto libre de crítica.
- Procesamiento de contexto estado-aware: acepta extracto previo, resumen de personajes/esquema y borrador a evaluar.
- Compatibilidad con prefix caching y processed_logprobs en vLLM.
- Soporte de instrucciones en chino e inglés mixto.

## Casos de uso

- Filtrado automático en pipelines de generación de novelas web: el modelo actúa como juez upstream que clasifica cada borrador generado por un modelo de escritura en pass/revise/reject, permitiendo descartar automáticamente los rechazados y priorizar la revisión humana de los marcados como revise.
- Intercepción de borradores degenerados: mediante el modo noul se detectan continuaciones repetitivas, de relleno o truncadas antes de que lleguen al lector o al editor, reduciendo costes de revisión manual.
- Puntuación de calidad multidimensional: el modo score produce valores continuos en 12 dimensiones literarias que permiten construir dashboards de calidad, comparar versiones de modelos generadores o establecer umbrales por dimensión según el género de la novela.
- Selección del mejor candidato entre varias continuaciones: el ranking por pares (choice) permite ordenar N borradores generados por distintos modelos o temperaturas y quedarse con el mejor, integrándose en un sistema de best-of-N.
- Control de calidad en plataformas de publicación serializada: el modelo puede evaluar cada capítulo antes de publicarse, marcando problemas de consistencia de personajes o de ambientación cuando se dispone del resumen de estado.
- Evaluación comparativa de modelos generadores: al ser un juez automático calibrado, sirve para medir la calidad de distintos modelos de escritura creativa en chino sin necesidad de anotación humana continua.
- Moderación de contenido en comunidades de escritura colaborativa: combinado con umbrales de longitud y el veredicto de tres niveles, ayuda a priorizar la revisión de aportaciones sospechosas de baja calidad.

## Benchmarks y rendimiento

Los datos publicados corresponden a una prueba ciega sobre 22 libros no vistos en entrenamiento, con 116 muestras individuales (100 continuaciones humanas normales y 16 borradores degenerados) y 21 pares de comparación. Las métricas de la versión NVFP4 son las medidas sobre los archivos finales cuantizados.

| Version | Macro-F1裁决 | ECE裁决 | Consistencia de orden | Recall degenerados | Falsos positivos en normales | MAE 12 dim | Pearson r 12 dim | Precision ranking por pares |
|---|---|---|---|---|---|---|---|---|
| Stage 1 baseline | 0,6838 | 0,0871 | 0,9310 | 16/16 | 0/100 | 0,5192 | 0,6132 | 12/21 (57,1%) |
| Stage 2 Pre-QAT | 0,6860 | 0,0441 | 0,9224 | 16/16 | 0/100 | 0,4334 | 0,7033 | 15/21 (71,4%) |
| WebNovel-JEV-35B (BF16) | pendiente de medición | — | — | — | — | — | — | — |
| WebNovel-JEV-35B-NVFP4 | 0,7293 | 0,1464 | 0,9224 | 16/16 | 0/100 | 0,4085 | 0,7144 | 18/21 (85,7%) |
| WebNovel-JEV-35B-GGUF (Q4_K_M) | pendiente de medición | — | — | — | — | — | — | — |

La versión NVFP4 mejora el Macro-F1 de veredicto respecto a las etapas previas (0,7293 frente a 0,6860), mejora el MAE de las 12 dimensiones (0,4085) y el ranking por pares (18/21, 85,7%), aunque su ECE empeora (0,1464 frente a 0,0441 del Stage 2 Pre-QAT), lo que indica una calibración de probabilidades menos precisa en esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa aproximadamente 25 GB en NVFP4, por lo que se necesita al menos esa cantidad más el espacio para caché KV y overhead de vLLM; se recomienda un mínimo de 32 GB de VRAM.
- GPU recomendadas: la validación se realizó en Google Colab G4 con RTX PRO 6000 Blackwell de 96 GB; GPUs profesionales como A100 (80 GB) o H100 son adecuadas; una RTX 4090 (24 GB) queda justa para esta versión NVFP4 y probablemente insuficiente, siendo más apropiada la versión GGUF Q4_K_M (21,7 GB) para GPUs de consumo.
- Cabe en GPU de consumo: la versión NVFP4 no está pensada para GPUs de consumo de 24 GB; para ese escenario el autor recomienda la versión GGUF Q4_K_M con llama.cpp, que ocupa unos 21,7 GB.
- Opciones de despliegue: vLLM es el entorno de referencia, con el script serve.sh incluido (activa --enable-prefix-caching, --mamba-cache-mode align y --logprobs-mode processed_logprobs); llama.cpp/Ollama mediante la versión GGUF; no se mencionan TGI ni otras opciones.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (jueces o reward models especializados en narrativa china) en la información proporcionada. La comparación más directa disponible es entre las propias variantes del mismo modelo:

| Modelo | Parametros | Contexto | Formato | Licencia | Precision ranking por pares |
|---|---|---|---|---|---|
| WebNovel-JEV-35B (BF16) | 35,95B | no disponible | safetensors BF16 (~67 GB) | Apache-2.0 | pendiente |
| WebNovel-JEV-35B-NVFP4 | 35,95B | no disponible | safetensors NVFP4 (~25 GB) | Apache-2.0 | 18/21 (85,7%) |
| WebNovel-JEV-35B-GGUF (Q4_K_M) | 35,95B | no disponible | GGUF (~21,7 GB) | Apache-2.0 | pendiente |

No se han identificado en la información disponible modelos externos comparables con datos verificables.

## Limitaciones y advertencias

- El modelo está optimizado para la evaluación de continuaciones de novelas web chinas; la generalización a inglés o a textos de otros géneros no se ha validado sistemáticamente.
- Solo realiza decisiones de una pasada (System-1) y devuelve probabilidades y puntuaciones estructuradas, no explicaciones en lenguaje natural; para obtener críticas legibles debe combinarse con un modelo generador.
- La recall de noul en muestras degeneradas extremadamente truncadas (fragmentos muy cortos) es inferior a la de borradores degenerados completos; en producción se recomienda combinar con umbrales de longitud y el veredicto de tres niveles.
- Cuando falta contexto previo suficiente o el resumen de estado de personajes, la capacidad discriminativa en las dimensiones de consistencia de ambientación y de personajes disminuye.
- La calibración de probabilidades de la versión NVFP4 (ECE 0,1464) es peor que la del Stage 2 Pre-QAT (0,0441); si se usan probabilidades como umbrales de decisión, conviene recalibrar o usar las puntuaciones relativas.
- Licencia Apache-2.0 para los pesos y scripts, pero sujeta además a las licencias de los modelos base Qwen/Qwen3.5-35B-A3B y autotrust/JEV-35B, que deben respetarse en uso comercial.
- No debe usarse para chat general, preguntas abiertas, generación de código ni evaluación literaria no china.
- Riesgo de alucinación en las puntuaciones si el texto de entrada es atípico o muy alejado del dominio de entrenamiento; no se documentan sesgos específicos más allá de los derivados del corpus de novelas web chinas.

## Enlaces

- Repositorio Hugging Face (NVFP4): https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4
- Modelo base BF16: https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Versión GGUF: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base JEV: https://huggingface.co/autotrust/JEV-35B-NVFP4
- Licencia Apache-2.0: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4/blob/main/LICENSE
