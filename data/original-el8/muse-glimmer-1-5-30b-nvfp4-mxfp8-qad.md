# original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD es un checkpoint cuantizado del modelo multimodal image-text-to-text `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), publicado por el usuario `original-el8`. Se ha generado mediante destilación consciente de cuantización (QAD, del inglés quantization-aware distillation) con la herramienta `local-inference-lab/quatrain`, y combina NVFP4 para los bloques MLP densos de texto, MXFP8 para atención y torre de visión, y una caché KV en FP8.

El modelo busca preservar la fidelidad conductual del profesor en BF16 bajo ejecución nativa FP4/FP8 en Tensor Cores Blackwell, manteniendo limpio el tool calling multi-turno nativo (etiquetas `atem` de `function_calls`) y sin `W4A16` en el decodificador de texto. El repositorio ocupa 23,7 GB (22,04 GiB) y se distribuye con 2.568 tensores en un layout `MIXED_PRECISION` de ModelOpt.

Se trata de una publicación en estado de trabajo en curso: las benchmarks completas comparativas entre el modelo base BF16, la variante NVFP4 y este checkpoint todavía están en progreso según la model card. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto con 52 bloques de atención con compuerta y 50 bloques de vision tower), según el desglose de componentes de la model card |
| Parametros totales | Reparto declarado por componentes: 20,73B en MLP de texto, 4,43B en atención, 1,92B en codificador de visión, 1,35B en `lm_head`, ~1,36B en embeddings/patch/adaptadores/normas (recuento sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como cifra oficial; las evaluaciones del autor se realizaron con contexto de hasta 16K y verificaciones en vivo a 32K |
| Tipos de cuantizacion | W4A4 NVFP4 (`group_size=16`, `input_scale` estático `row-max-p99999`) en MLP densos; MXFP8 (`group_size=32`, `F8_E4M3` con escalas `U8` E8M0) en atención y visión; BF16 en `lm_head`, embeddings, adaptadores y normas; caché KV FP8 (`e4m3`) con escalas `k_scale`/`v_scale` por capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt `MIXED_PRECISION`, 2.568 tensores, 23,67 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal image-text-to-text con decodificador de texto de 52 capas, bloques de atención con compuerta (`q`, `k`, `v`, `gate`, `o`), 52 MLP densos con compuertas `gate_proj`/`up_proj`/`down_proj` y una torre de visión de 50 bloques. Sobre esa base, el checkpoint aplica QAD en dos fases con un total acumulado de 211,06M tokens de destilación (90,53M en la etapa inicial y 120,53M en la etapa mixta completa), usando Adafactor con `lr=5e-5` para matrices y `2e-5` para normas, STE W4A4 en las activaciones de los 52 MLP densos, pesos de atención congelados en MXFP8 y `lm_head` entrenable bajo STE MXFP8 (exportado finalmente en BF16).

El profesor fue la versión BF16 del modelo base, con objetivos de estados ocultos sellados sobre tres corpus disjuntos: razonamiento e instrucciones generales (32.000 documentos, 90,53M tokens), trayectorias multi-turno de tool calling con `function_calls` derivadas de `nvidia/Nemotron-Agentic-v1` (4.555 documentos, 15,00M tokens) y texto sin plantillar (35.744 documentos, 15,00M tokens). La función de pérdida combina divergencia KL analítica de vocabulario completo (peso 1,0), variación total de núcleo conjunto a `top_p=0.95` (peso 1,0), MSE de estados ocultos tras norma (peso 0,05) y log-odds de parada EOS y `<|eom|>` (peso 0,10 cada uno). La calibración de activaciones y KV usó 15,02M tokens agrupados (5M crudos, 5M de chat general y 5M de tool calling nativo), con histogramas `row-max-p99999` por etapa para las escalas de entrada NVFP4 y máximos por capa tras RoPE/QK-norm para las escalas FP8 de KV. No se indica uso de RLHF ni DPO.

## Capacidades

- Generación multimodal image-text-to-text: el pipeline declarado es image-text-to-text y el checkpoint incluye 50 bloques de torre de visión.
- Razonamiento de contexto largo: entrenado y evaluado con rollouts de razonamiento de hasta 16K tokens y verificado en vivo a 32K.
- Tool calling / function calling multi-turno nativo con etiquetas `atem` de `function_calls`, preservado explícitamente como objetivo del entrenamiento QAD.
- Uso conversacional multi-turno.
- Soporte de decodificación con muestreo por núcleo (`top_p=0.95` forma parte del objetivo de destilación).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modos especiales (modo pensamiento, audio, visión explícita adicional): no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas y contexto largo (verificado a 32K en SGLang), manteniendo la distribución de siguiente token cercana al profesor BF16.
- Agentes autónomos con herramientas: el entrenamiento con 15,00M tokens de trayectorias de tool calling (`Nemotron-Agentic-v1`) y el énfasis en no corromper argumentos ni filtrar etiquetas lo hacen adecuado para agentes que encadenan llamadas a funciones.
- Despliegue en infraestructura Blackwell con FP4/FP8: el layout NVFP4 para MLP y MXFP8 para atención está pensado para ejecutarse de forma nativa en Tensor Cores Blackwell (verificado con SGLang v0.5.23 en NVIDIA GB300), reduciendo huella frente al BF16.
- Servicio con memoria KV optimizada: la caché KV FP8 por capa (52 capas, escalas calibradas `k_scale`/`v_scale`) permite atender contextos de 32K o más con menor presión de memoria.
- Razonamiento multimodal asistido: dado el pipeline image-text-to-text y las suites de evaluación previstas (GPQA-Diamond, AIME, MATH-500, MMLU-Pro, MMMU-Pro), está orientado a tareas de razonamiento con entrada de imagen y texto.
- Integración en motores estándar ModelOpt: `lm_head` se exporta en BF16 para que SGLang y vLLM lo carguen fuera de caja; empaquetadores posteriores (por ejemplo, Flare) pueden cuantizarlo a MXFP8 al vuelo.
- Evaluación y comparación de técnicas QAD en investigación: el checkpoint documenta un protocolo completo de métricas (KLD, TV, Top-1, Hidden MSE, Stop Log-Odds) que sirve como referencia reproducible para estudiar cuantización FP4/FP8 en modelos multimodales.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar todavía (MMLU, HumanEval, GSM8K, GPQA, AIME, MATH-500, MMMU-Pro se indican como "en progreso"). Sí publica fidelidad de logits frente al profesor BF16 sobre vocabulario completo de 202.048 tokens:

| Conjunto | Checkpoint | KLD | Nucl. TV (`top_p=0.95`) | Agreement Top-1 | Hidden MSE | Stop Log-Odds | EOM Log-Odds |
|---|---|---|---|---|---|---|---|
| `eval-400` (1,10M tok) | `Muse-Glimmer-1.5-30B-NVFP4` (17,4 GB) | 0,08900 | 0,07801 (92,20%) | 91,09% | 0,6780 | 0,00370 | 0,00764 |
| `eval-400` (1,10M tok) | Este checkpoint QAD (23,67 GB) | 0,04693 (-47,3%) | 0,05874 (94,13%) | 93,35% | 0,3824 | 0,00039 | 0,00043 |
| `tools-eval-200` (649K tok) | `Muse-Glimmer-1.5-30B-NVFP4` (17,4 GB) | 0,42775 | 0,16770 (83,23%) | 82,07% | 1,5107 | 0,04328 | 0,04399 |
| `tools-eval-200` (649K tok) | Este checkpoint QAD (23,67 GB) | 0,10401 (-75,7%) | 0,07261 (92,74%) | 92,14% | 0,7643 | 0,00622 | 0,00254 |

La brecha dinámica frente a estática de `p99.999` W4A4 en KLD es de +0,00003 en `eval-400` y +0,00037 en `tools-eval-200`. Las puntuaciones offline se midieron con `lm_head` redondeado a MXFP8, mientras que el checkpoint exportado conserva `lm_head` en BF16 entrenado bajo QAD. También se incluye una verificación en vivo con `lmsysorg/sglang:v0.5.23` en NVIDIA GB300 (TP1), pero la tabla de NLL aparece truncada en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 23,67 GB (22,04 GiB); el checkpoint NVFP4 del mismo modelo ocupa 17,4 GB. La model card advierte que el recuento de parámetros está sin verificar y no debe usarse para inferir VRAM.
- VRAM estimada para inferencia: no disponible como cifra oficial; como referencia, el propio repositorio ocupa 23,7 GB, a lo que habría que sumar activaciones y la caché KV FP8.
- GPU recomendadas: NVIDIA GB300 (verificado en vivo con SGLang v0.5.23, TP1); el plan NVFP4/MXFP8 apunta a Tensor Cores FP4/FP8 de arquitectura Blackwell. Recomendaciones para otras GPU: no disponibles.
- Cabe en GPU de consumo: no confirmado; no se han publicado pruebas con RTX 4090 u otras tarjetas GeForce.
- Opciones de despliegue: SGLang (verificado con v0.5.23) y vLLM, compatibles con checkpoints ModelOpt; empaquetadores posteriores como Flare pueden cuantizar `lm_head` a MXFP8. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles (la verificación en vivo a 32K se menciona, pero sin cifras completas disponibles).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD en `eval-400`) | Licencia | Formato / tamaño |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16 base) | 30B (nominal) | No disponible | Profesor de referencia | Apache 2.0 (según checkpoint) | BF16 |
| Muse-Glimmer-1.5-30B-NVFP4 | 30B (nominal) | No disponible | 0,08900 | No disponible | NVFP4, 17,4 GB |
| Este checkpoint (NVFP4-MXFP8-QAD) | 30B (nominal) | No disponible | 0,04693 | Apache 2.0 | ModelOpt MIXED_PRECISION, 23,67 GB |

Alternativas de terceros de la misma categoría y tamaño: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Estado "work in progress": las benchmarks completas en tres vías (BF16, NVFP4 y QAD) sobre Astrolabe y suites de razonamiento/multimodal están pendientes; algunos datos de la card aparecen truncados.
- El recuento de parámetros está sin verificar y no debe emplearse para dimensionar hardware.
- El objetivo de fidelidad (KLD sub-0,05, TV de núcleo y acuerdo en `top_p=0,95`) se mide frente al profesor BF16; las métricas de calidad downstream (MMLU-Pro, GPQA, AIME, MMMU-Pro) no están publicadas todavía.
- La ejecución nativa de NVFP4/MXFP8 está orientada a Tensor Cores Blackwell; el comportamiento en hardware anterior solo sería posible mediante emulación o conversión, sin datos publicados.
- En tool calling, aunque la fidelidad mejora mucho frente a la variante NVFP4 (KLD 0,10401 frente a 0,42775), aún persiste deriva respecto al profesor y debe validarse en producción por sí misma.
- Idiomas soportados: no disponibles; el control multilingüe no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia Apache 2.0: no se documentan restricciones comerciales; verificar los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si difieren.
- `lm_head` se exporta en BF16 y solo se entrenó bajo STE MXFP8; la cuantización opcional a MXFP8 al vuelo por terceros puede introducir pérdida adicional no cuantificada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4 (referenciado en la model card)
- Herramienta de entrenamiento QAD: https://github.com/local-inference-lab/quatrain
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1 (referenciado en la model card)
- Motor de inferencia SGLang: https://github.com/sgl-project/sglang (referenciado como `lmsysorg/sglang:v0.5.23`)
