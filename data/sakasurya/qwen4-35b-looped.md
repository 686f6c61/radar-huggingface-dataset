# sakasurya/qwen4-35b-looped

## Resumen

Qwen4-35B-A3B Looped Transformer es una conversión del modelo Qwen/Qwen4-35B-A3B (un MoE de ~56B parámetros totales con ~3,8B activos por token más 20,5B de Per-Layer N-gram Embedding) en un transformer de profundidad recurrente (looped transformer). Lo desarrolla el usuario sakasurya y se publica bajo licencia Apache 2.0. La innovación principal es que añade cómputo en tiempo de inferencia mediante la repetición del bloque central de la red, sin reentrenar los pesos base.

El modelo mantiene los 55,97B de pesos BF16 congelados y añade un adaptador BF16 de solo 14 MB (7.077.904 parámetros entrenables, el 0,0126% del total) que activa LoRA en el núcleo y residuales de atención LoopRes únicamente en las pasadas recurrentes. Con `num_loops=1` el modelo es bit a bit idéntico al Qwen4-35B-A3B original; con `num_loops=2` la profundidad efectiva pasa a 64 capas (1,6x) y con `num_loops=3` a 88 capas (2,2x).

Es relevante porque permite escalar el razonamiento en tiempo de test (test-time compute) sobre un modelo ya entrenado, con un coste de almacenamiento mínimo y sin degradar las capacidades nativas del modelo base. Está pensado para entornos que ya dispongan del checkpoint BF16 o FP8 de Qwen4-35B-A3B y quieran experimentar con profundidad adaptativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con profundidad recurrente (looped transformer); patrón de 4 capas repetido (3x Gated DeltaNet + 1x Qwen Sparse Attention) sobre stream residual de 4 vías (4 x 2048 = 8192 dims) |
| Parametros totales | ~55,97B (35B de backbone MoE + 20,5B de Per-Layer N-gram Embedding) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador y base); compatible con el checkpoint FP8 del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, adaptador de ~14 MB con 135 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B consta de 40 capas decoder que repiten 10 veces un patrón híbrido de 4 capas (3x Gated DeltaNet + 1x Qwen Sparse Attention) sobre un stream residual de hyper-conexión de 4 vías (8192 dimensiones). La capa 2 contiene el Per-Layer N-gram Embedding de 20,5B parámetros. La conversión divide la pila en tres etapas: Prelude (capas 0-7, se ejecuta una vez y conserva el PLE intacto), Core (capas 8-31, 24 capas que se ejecutan L veces, divididas en 2 bloques LoopRes de 12 capas) y Coda (capas 32-39, se ejecuta una vez y proyecta al readout).

El entrenamiento del adaptador se limita a 7.077.904 parámetros (0,0126% del total): 60 adaptadores LoRA en el núcleo (r=16, alpha=32 sobre `q_proj, k_proj, v_proj, o_proj, in_proj_qkv, out_proj`) y residuales de atención LoopRes (claves de bucle aprendidas, claves de contenido, RMSNorm por stream, claves de bloque estáticas y puertas residuales por paso). En el paso 0 estos componentes están desactivados, de modo que L=1 reproduce exactamente el modelo base. En pasadas recurrentes (step >= 1) se activan en BF16 para refinar el estado oculto. La generación asigna a cada par (capa del núcleo, paso de bucle) su propio estado recurrente de Gated DeltaNet y su ranura KV de QSA mediante un `DynamicCache` expandido. No se detalla en la información disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con profundidad efectiva ajustable en inferencia (40, 64 u 88 capas).
- Razonamiento matemático y resolución de problemas paso a paso (el ejemplo de la model card es una suma de enteros impares).
- Cómputo en tiempo de test (test-time compute) mediante repetición del bloque central.
- Compatibilidad con el pipeline multimodal del modelo base (`AutoModelForMultimodalLM`), aunque no se detallan las capacidades concretas de visión.
- Soporte de plantilla de chat (`apply_chat_template`).
- Soporte de caché nativa KV y de estado recurrente DeltaNet para generación con `use_cache=True`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático con profundidad adaptativa: usar `num_loops=2` o `3` para problemas que requieran más pasos de cómputo, aprovechando el aumento de profundidad efectiva sin cambiar de modelo.
- Investigación en test-time compute: comparar el rendimiento del mismo checkpoint con L=1, 2 y 3 para estudiar la relación entre profundidad recurrente y calidad de respuesta.
- Evaluación de técnicas de bucle sobre modelos MoE híbridos: el adaptador de 14 MB permite reproducir el experimento sin reentrenar los 56B de pesos.
- Despliegue con checkpoint FP8: el adaptador es compatible con `Qwen/Qwen4-35B-A3B-FP8`, lo que reduce los requisitos de memoria en producción manteniendo la opción de bucle.
- Generación de código y pipelines de CI/CD: no verificable con la información disponible; requeriría validar el comportamiento del modelo base.
- Atención al cliente multi-turno: no verificable con la información disponible, ya que no se especifica la longitud de contexto.
- Fine-tuning ligero sobre el adaptador: al ser un adaptador pequeño y aislado, sirve como base para experimentos de ajuste sobre la porción recurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base en BF16 ocupa aproximadamente 112 GB de pesos (55,97B x 2 bytes), más el adaptador de 14 MB y la caché KV.
- GPU recomendadas: no disponible explícitamente; por tamaño del modelo base se requiere hardware de clase数据中心 (A100 80GB, H100, etc.) o el checkpoint FP8 para reducir memoria.
- GPU de consumo: el modelo base BF16 no cabe en GPUs de consumo típicas (24 GB); el checkpoint FP8 del base podría reducir el requisito, pero no se confirma en la información disponible.
- Opciones de despliegue: `transformers>=5.26.0` con `accelerate`, `safetensors`, `tiktoken`, `xgrammar` y `flash-linear-attention`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de inferencia escala con `num_loops` (L=2 ejecuta el bloque Core dos veces, L=3 tres veces).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (looped transformers o MoE híbridos con profundidad recurrente).

## Limitaciones y advertencias

- El adaptador solo es funcional junto con el checkpoint base `Qwen/Qwen4-35B-A3B` (o su variante FP8); no es un modelo autónomo.
- Con `num_loops=1` el modelo es idéntico al base, por lo que no aporta mejora alguna; el beneficio solo aparece con L>=2.
- El coste computacional crece linealmente con el número de bucles sobre el bloque Core (24 capas), lo que incrementa latencia y memoria de caché.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- No se detalla la longitud de contexto soportada, lo que impide garantizar casos de uso con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Qwen4-35B-A3B.
- El autor es un particular (sakasurya) con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni benchmarks publicados.
- El repositorio tiene solo 0,1 GB, coherente con un adaptador, no con un modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/sakasurya/qwen4-35b-looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
