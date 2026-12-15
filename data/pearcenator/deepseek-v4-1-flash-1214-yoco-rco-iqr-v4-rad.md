# Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD

## Resumen
DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD es un contenedor de inferencia cuantizado en formato Radiance (`.rad`, 251,94 GiB) derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Pearcenator. No es un modelo entrenado desde cero ni un fine-tune convencional: es una redistribución empaquetada y cuantizada en múltiples tasas (IQR-V4) del modelo original, pensada para ejecutarse en el motor de inferencia Radiance (C++/HIP) sobre GPUs AMD RDNA4 (gfx1201).

El modelo subyacente es un transformer MoE de 763B parámetros totales y aproximadamente 32B activos, con 40 capas YOCO-RCO de atención MLA dispersa, 384 expertos por capa (top-8 más uno compartido), una tabla PLE Engram de dos capas y un drafter DSpark de tres etapas, además de una torre de visión ViT nativa de 32 capas. El contenedor aplica cuantización GPTQ multi-tasa con trellis sobre los expertos enrutados (u4/u3/u2 según sensibilidad KLD), INT8 rotado en los módulos de atención y proyecciones compartidas, F32 en routers y normas, y BF16 en la torre de visión.

Su relevancia es acotada pero específica: demuestra una ruta de despliegue de un modelo frontera de ~763B en hardware AMD de consumo profesional (4× Radeon AI PRO R9700 de 32 GB, 128 GiB de VRAM totales) con ventana de contexto de 400.000 tokens, mediante tiering de expertos entre VRAM, RAM fijada y NVMe. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pesados pueden no estar alojados o indexados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA dispersa YOCO-RCO (40 capas: 20 de self-attention y 20 de reutilización de KV), tabla PLE Engram de 2 capas, drafter DSpark de 3 etapas y torre de visión ViT de 32 capas |
| Parametros totales | 763B (modelo base) |
| Parametros activos | ~32B |
| Longitud de contexto | Hasta 400.000 tokens en configuración TP4 (4×32 GB); 131.072 en TP2; 65.536 en TP1 |
| Tipos de cuantizacion | Expertos MoE en Trellis GPTQ multi-tasa (u4/u3/u2, fwht128, escalas f32 por fila); atención y proyecciones compartidas en INT8 rotado (i8a8h, fwht128); routers y normas en F32; torre ViT en BF16; tabla Engram en ggml iq4_nl; embeddings y lm_head en ggml q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor Radiance `.rad` (251,94 GiB / 270.517.260.288 bytes); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura MoE de 40 capas con atención MLA dispersa YOCO-RCO: 20 capas de self-attention y 20 capas de reutilización de KV, con 384 expertos enrutados por capa (top-8 más un experto compartido). Incorpora además una tabla PLE Engram de dos capas (blk.1 y blk.14) de aproximadamente 103 GiB en el contenedor, un drafter de bloques DSpark de tres etapas (blk.40..42 más dspark.fc y matrices Markov) para decodificación especulativa, y una torre de visión ViT nativa de 32 capas con proyector. Los coeficientes residuales mHC de cuatro flujos, los routers y las normas se mantienen en F32.

El contenedor cuantiza los expertos enrutados en tres cohortes según sensibilidad KLD, calibradas con 1214 Hessianos: las filas más sensibles en u4 (tcq=16, ganancia 1,12), las intermedias en u3 (tcq=16, ganancia 1,08) y la cola fría en u2 (tcq=15, ganancia 1,04). Los módulos de atención (attn_q_a, attn_q_b, attn_kv, attn_output_a/b, attn_compressor_kv, indexer.attn_k, indexer.attn_q_b), el experto compartido y engram_kv usan INT8 rotado con fwht128 y escalas bf16 de grupo 128. La colocación en tiempo de ejecución reparte los expertos entre VRAM (128 GiB), RAM fijada (80 GiB) y NVMe, con una tasa de acierto en VRAM del 95,3–96,1 %. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en esta ficha.

## Capacidades
- Generación de texto y razonamiento en modo extendido mediante etiquetas think, activables desde la plantilla de chat Minja incluida.
- Generación y edición de código, matemáticas y resúmenes, con tasas de decodificación medidas por dominio en el contenedor.
- Capacidad multimodal de imagen a texto mediante la torre ViT de 32 capas (pipeline image-text-to-text), con carga bajo demanda y 0,91 s de TTFT multimodal.
- Soporte de tool calling y function calling mediante el formato DSML (`<｜DSML｜function_calls>`), documentado en la plantilla de chat.
- Decodificación especulativa con drafter DSpark de tres etapas y lista corta Markov de 32 candidatos, con 2,29 tokens aceptados por paso.
- Ventana de contexto muy larga: hasta 400.000 tokens en configuración TP4.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).

## Casos de uso
- Inferencia de modelos frontera en hardware AMD: el contenedor está diseñado para el motor Radiance sobre GPUs RDNA4 (gfx1201), lo que permite ejecutar un MoE de 763B en 4× Radeon AI PRO R9700 de 32 GB con tiering de expertos entre VRAM, RAM y NVMe.
- Procesamiento de documentos extensos: la ventana de 400.000 tokens en TP4 permite analizar contratos, informes o bases de código completas en una sola pasada, con prefill en frío medido de 3.399 tok/s a 16K y 3.175 tok/s a 64K.
- Edición de ficheros y generación de código asistida: el perfil de rendimiento reporta 130,7 tok/s en edición de ficheros y 100,7 tok/s en código, adecuado para asistentes de programación integrados en editores o pipelines.
- Razonamiento matemático y analítico: 101,5 tok/s en matemáticas y 81,1 tok/s en razonamiento con el modo think activado, útil para resolución de problemas paso a paso.
- Atención al cliente y resúmenes de conversaciones largas: 109,9 tok/s en resumen y 139,3 tok/s en salida JSON estructurada, con soporte de tool calling para integración con sistemas de ticketing.
- Análisis de imágenes con texto asociado: la torre ViT permite consultas sobre capturas, diagramas o documentos escaneados con un TTFT multimodal de 0,91 s.
- Investigación en cuantización y despliegue: el repositorio incluye la receta exacta de cuantización multi-tasa (`rad-convert`) y los informes de KLD y BetterBench, útiles para reproducir o auditar el proceso de compresión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificación ponderada de un solo flujo (TP4, 4×32 GB) | 101,1 tok/s |
| Salida JSON | 139,3 tok/s |
| Edición de ficheros | 130,7 tok/s |
| Resumen | 109,9 tok/s |
| Matemáticas | 101,5 tok/s |
| Código | 100,7 tok/s |
| Razonamiento | 81,1 tok/s |
| Mejor paso de decodificación y verificación | 23,80 ms (2,29 tok/paso aceptados) |
| Prefill en frío a 16K | 3.399 tok/s |
| Prefill en frío a 64K | 3.175 tok/s |
| Tasa de acierto en VRAM (expertos) | 95,3–96,1 % |
| TTFT multimodal | 0,91 s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio referencia un informe BetterBench 0.6.1 de 5 pasadas y un recibo de evaluación KLD en `benchmarks/`, pero sus cifras no están incluidas en la información proporcionada.

## Requisitos de hardware
- VRAM: 128 GiB en configuración TP4 (4× 32 GB), 64 GiB en TP2 (2× 32 GB) y 32 GiB en TP1 (1× 32 GB).
- RAM del sistema: 192–256 GiB recomendados en todas las configuraciones, más almacenamiento NVMe para el contenedor de 251,94 GiB y la tabla Engram de ~103 GiB.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 32 GB (gfx1201, RDNA4), con límite de 210 W por tarjeta en las pruebas reportadas.
- No cabe en GPUs de consumo convencionales: el contenedor completo requiere tiering entre VRAM, RAM y NVMe; no hay soporte documentado para RTX 4090, A100 ni H100 en esta ficha.
- Opciones de despliegue: motor Radiance (C++/HIP) con el parche `radiance-v2.9.0-deepseek41-1214-tp4-wave4.patch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,80 ms por paso de decodificación y verificación en TP4; 101,1 tok/s ponderados de decodificación de un solo flujo; 3.175–3.399 tok/s de prefill en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD (este) | 763B totales / ~32B activos | Hasta 400.000 (TP4) | MIT | Contenedor `.rad` de 251,94 GiB para Radiance en AMD RDNA4 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 763B totales / ~32B activos | no disponible | no disponible en esta ficha | Pesos originales del modelo base; no se detalla formato |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se incluye comparación de benchmarks.

## Limitaciones y advertencias
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB: los artefactos de 251,94 GiB pueden no estar alojados en Hugging Face, por lo que la disponibilidad real del contenedor no está confirmada.
- El despliegue exige hardware AMD RDNA4 (gfx1201) y el motor Radiance con un parche específico sobre la versión v2.9.0; no hay ruta documentada para CUDA, vLLM, llama.cpp, Ollama o TGI.
- La cuantización multi-tasa u4/u3/u2 introduce pérdida de precisión en los expertos enrutados; el autor reporta evaluación KLD, pero las cifras no están en la información disponible.
- La tabla Engram de ~103 GiB se lee desde NVMe en tiempo de ejecución, lo que exige almacenamiento NVMe de alta velocidad y puede degradar el rendimiento si el disco no mantiene el ancho de banda.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar cobertura multilingüe.
- La licencia MIT se aplica al contenedor, pero no se detalla la licencia del modelo base en esta ficha; conviene verificar las condiciones del modelo original antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El modo de razonamiento con etiquetas think y el tool calling DSML dependen de la plantilla de chat Minja incluida; su comportamiento fuera de ese formato no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-YOCO-RCO-IQR-V4-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Configuración TP4 (4×32 GB, 400K): configs/tp4-4x32gb-400k.yaml (en el repositorio)
- Configuración TP2 (2×32 GB, 131K): configs/tp2-2x32gb-131k.yaml (en el repositorio)
- Configuración TP1 (1×32 GB, 65K): configs/tp1-1x32gb-65k.yaml (en el repositorio)
- Parche Radiance v2.9.0: patches/radiance-v2.9.0-deepseek41-1214-tp4-wave4.patch (en el repositorio)
- Receta de cuantización: recipes/deepseek41-1214-yoco-rco-w3-f0.40.recipe (en el repositorio)
- Informe BetterBench TP4: benchmarks/ds41-1214-yoco-rco-tp4-opt4-c16-5p-bb.json (en el repositorio)
- Recibo de evaluación KLD: benchmarks/kld-wave3.json (en el repositorio)
