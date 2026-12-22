# tencent/Youtu-VL-A4B-Base

## Resumen

Youtu-VL-A4B-Base es el checkpoint base de la familia Youtu-VL 2.0 de modelos multimodales nativos con arquitectura MoE, desarrollado por Tencent. El repositorio de Hugging Face se identifica como `tencent/Youtu-VL-A4B-Base`, aunque la model card lo denomina internamente `Youtu-VL2.0-32B-A4B-Base`: un modelo de 32B parámetros totales con aproximadamente 4B parámetros activados por token, preentrenado sobre 15,2 billones de tokens con un currículo de contexto que se extiende hasta 256K.

El modelo combina un decodificador de 48 capas con atención híbrida (3 KDA por cada 1 gated DSA), un encoder de visión basado en Qwen3-VL ViT con un patch merger 2x2 y una memoria paramétrica de tipo Engram selectiva para texto con unos 8B valores de lookup. Está pensado para continuación de texto y evaluación few-shot en modo base, no como modelo de chat afinado.

Su relevancia radica en que ofrece capacidades multimodales y de contexto largo (262.144 tokens) con un coste de inferencia correspondiente a ~4B parámetros activos por token, lo que lo sitúa en una categoría de eficiencia interesante frente a modelos densos de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YoutuVLMoEForConditionalGeneration (MoE multimodal, decoder de 48 capas, hidden size 2.048, atención 3 KDA : 1 gated DSA, four-stream Gated Residual) |
| Parametros totales | 32B (metadatos del Hub: 40.452.449.392 pesos) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 262.144 (256K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (youtu-vl) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE multimodal con 48 capas de decodificador y tamaño oculto de 2.048. La atención combina tres capas KDA (kernelized linear attention) por cada capa de gated DSA (dense sparse attention), junto con un four-stream Gated Residual. La primera capa usa un FFN denso; las capas posteriores enrutan cada token a 8 de 128 expertos y seleccionan expertos compartidos según la modalidad. El encoder de visión es un ViT preentrenado de Qwen3-VL con un patch merger 2x2. El vocabulario es de 129.280 tokens.

El preentrenamiento se realizó sobre 15,2 billones de tokens con un currículo multi-etapa que alcanza 256K de contexto. Destacan tres innovaciones técnicas: MMoE, que mantiene el pool de expertos enrutados compartido entre modalidades pero particiona los expertos compartidos siempre activos por modalidad; Modality-aware Quantile Balancing, que mantiene estados de bias e histogramas separados para texto y visión en el balanceo de carga sin pérdidas auxiliares; y Text-selective Engram, una memoria de n-gramas hasheada de unos 8B valores de lookup que solo se activa en posiciones de texto y pone a cero su residuo en posiciones visuales. No se especifica en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y continuación few-shot en modo base (el modelo no está afinado para chat; se incluye `chat_template.jinja` para usos concretos).
- Comprensión multimodal imagen-texto: razonamiento visual, matemáticas visuales, gráficos, OCR y preguntas sobre imágenes.
- Razonamiento de contexto largo: evaluado hasta 256K tokens en RULER, LongBench v2 y MRCR v2.
- Capacidades de código: evaluado en HumanEval+, MBPP+, LiveCodeBench v6, CRUXEval, MultiPL-E y RepoBench.
- Razonamiento matemático: GSM8K, MGSM, MATH.
- Capacidades multilingües: existen evaluaciones en chino (MMLU, MMBench-CN, OCRBench v2 CN, ChineseSimpleVQA), aunque la lista oficial de idiomas soportados no está disponible.
- Memoria paramétrica selectiva de texto (Engram) para modelado de n-gramas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes intercaladas: el modelo puede procesar hasta 256K tokens de contexto combinando texto y visión, lo que permite ingerir informes extensos con gráficos y tablas sin truncar.
- Extracción estructurada de información de formularios y facturas: su rendimiento en OCRBench v2 (50,48 EN / 59,33 CN) y ChartQA (87,44) lo hace adecuado para pipelines de digitalización documental.
- Razonamiento visual sobre gráficos y diagramas: con resultados de 87,44 en ChartQA y 88,89 en AI2D, puede usarse para responder preguntas sobre visualizaciones científicas y esquemas técnicos.
- Asistencia a la generación de código en modo few-shot: con 71,34 en HumanEval+ y 88,10 en MBPP+, es útil para completar código en entornos con ejemplos de contexto y sin necesidad de chat.
- Recuperación aumentada de contexto largo (RAG): su rendimiento en RULER (94,55 hasta 32K, 83,94 a 256K) y LongBench v2 lo hacen apto para resumir y responder sobre corpus extensos.
- Evaluación comparativa de modelos base: al ser un checkpoint base preentrenado, sirve como punto de partida para fine-tuning o para benchmarking en tareas de continuación.
- Investigación en arquitecturas MoE multimodales: las innovaciones MMoE, Modality-aware Quantile Balancing y Text-selective Engram lo convierten en un objeto de estudio para quienes investigan routing multimodal y memoria paramétrica.

## Benchmarks y rendimiento

Los resultados provienen del informe técnico de Youtu-VL 2.0 y comparan checkpoints base bajo el mismo protocolo de evaluación.

### Texto

| Benchmark | Shots | Qwen3.5 35B-A3B | MiMo-V2.5 310B-A15B | DeepSeek-V4-Pro 1.6T-A49B | Youtu-VL 2.0 32B-A4B |
| --- | ---: | ---: | ---: | ---: | ---: |
| MMLU-Pro | 5 | 65,01 | 66,26 | 67,11 | 72,06 |
| MMLU-Redux | 5 | 87,90 | 91,31 | 93,21 | 89,36 |
| MMMLU | 5 | 74,54 | 79,09 | 86,48 | 77,16 |
| MMLU | 5 | 82,83 | 86,22 | 90,06 | 84,93 |
| SimpleQA-Verified | 3 | 14,80 | 12,10 | 34,10 | 10,80 |
| SimpleQA (in-house) | 3 | 21,00 | 33,75 | 45,25 | 25,25 |
| INCLUDE | 5 | 76,29 | 77,70 | 85,52 | 74,99 |
| AGIEval | 0 | 65,06 | 70,45 | 72,46 | 60,30 |
| SuperGPQA | 5 | 42,66 | 42,67 | 54,20 | 34,58 |
| GPQA | 5 | 47,10 | 47,99 | 55,36 | 47,32 |
| GSM8K | 8 | 86,13 | 91,74 | 91,96 | 86,50 |
| MGSM | 8 | 81,60 | 73,70 | 79,90 | 82,30 |
| MATH | 4 | 52,18 | 53,98 | 63,22 | 56,32 |
| BBH | 3 | 86,85 | 88,82 | 88,36 | 84,99 |
| MBPP+ | 3 | 80,95 | 83,07 | 84,13 | 88,10 |
| HumanEval+ | 0 | 54,88 | 26,83 | 61,00 | 71,34 |
| LiveCodeBench v6 | 3 | 11,43 | 10,29 | 12,00 | 14,86 |
| CRUXEval | 1 | 71,94 | 72,63 | 69,88 | 77,13 |
| MultiPL-E | 0 | 66,64 | 56,41 | 63,41 | 70,00 |
| RepoBench | 3 | 28,42 | 35,57 | 32,72 | 30,98 |
| Media (20 benchmarks) | | 59,91 | 60,03 | 66,52 | 61,96 |

### Multimodal

| Benchmark | Qwen3.5 35B-A3B | InternVL3.5 241B-A28B | MiMo-V2.5 310B-A15B | Youtu-VL 2.0 32B-A4B |
| --- | ---: | ---: | ---: | ---: |
| AI2D (test) | 88,08 | 86,69 | 85,23 | 88,89 |
| LogicVista | 46,53 | 45,86 | 47,20 | 44,97 |
| WeMath | 41,33 | 39,81 | 45,14 | 50,00 |
| MMMU (val) | 64,06 | 59,56 | 65,56 | 60,06 |
| MMMU-Pro (10-option) | 50,06 | 48,44 | 50,12 | 43,64 |
| MathVista (testmini) | 69,50 | 71,60 | 70,00 | 68,20 |
| MMBench-EN (v1.1 dev) | 87,85 | 87,00 | 85,14 | 87,38 |
| MMBench-CN (v1.1 dev) | 87,31 | 84,75 | 86,15 | 84,44 |
| SimpleVQA | 51,01 | 45,73 | 49,38 | 48,05 |
| ChineseSimpleVQA | 48,55 | 39,55 | 47,27 | 47,45 |
| WorldVQA | 14,23 | 10,20 | 13,53 | 14,17 |
| BabyVision | 16,49 | 14,18 | 18,56 | 16,49 |
| PerceptionBench | 31,63 | 27,13 | 32,57 | 31,00 |
| RealWorldQA | 77,12 | 74,77 | 78,56 | 79,61 |
| MMStar | 70,07 | 67,67 | 68,07 | 69,40 |
| ChartQA (test) | 86,96 | 73,88 | 87,80 | 87,44 |
| CharXiv-RQ | 58,10 | 43,90 | 65,40 | 58,30 |
| OCRBench v2 (EN) | 50,74 | 55,13 | 52,00 | 50,48 |
| OCRBench v2 (CN) | 62,48 | 58,62 | 59,84 | 59,33 |
| CRPE (existence) | 97,06 | 95,78 | 94,14 | 97,04 |
| CRPE (relation) | 71,86 | 73,44 | 64,84 | 72,86 |
| HallusionBench | 61,16 | 54,49 | 57,65 | 60,08 |
| EmbSpatial-Bench | 82,06 | 75,41 | 80,00 | 82,69 |
| CountBenchQA | 89,53 | 78,85 | 95,48 | 94,87 |
| RefCOCO | 90,42 | 90,12 | 83,67 | 82,17 |
| Media | 63,77 | 60,10 | 63,33 | 63,16 |

### Contexto largo

| Benchmark | Grupo | Qwen3.5 35B-A3B | DeepSeek-V4-Pro 1.6T-A49B | Kimi-K2 1T-A32B | Youtu-VL 2.0 32B-A4B |
| --- | --- | ---: | ---: | ---: | ---: |
| RULER | <=32K | 88,33 | 93,04 | 95,53 | 94,55 |
| RULER | 64K | 87,94 | 92,90 | 93,86 | 92,30 |
| RULER | 128K | 87,53 | 93,91 | 90,63 | 88,58 |
| RULER | 256K | 84,70 | 92,78 | 89,76 | 83,94 |
| LongBench v2 | Short | 41,11 | 51,67 | 50,00 | 43,89 |
| LongBench v2 | Medium | 32,56 | 40,93 | 38,14 | 43,72 |
| MRCR v2 | <=32K | 32,04 | 38,45 | 42,57 | 41,69 |
| MRCR v2 | 32K-128K | 25,69 | 26,55 | 35,08 | 35,90 |
| MRCR v2 | 128K-256K | 15,94 | 22,77 | 25,02 | 28,58 |
| Media (9 grupos) | | 55,09 | 61,44 | 62,29 | 61,46 |

Adicionalmente, la model card menciona una tabla BPBench con resultados parciales (papeles arXiv de noviembre, código de noviembre, texto parlamentario de julio), pero los datos están truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32B parámetros totales en bfloat16, los pesos ocupan aproximadamente 64 GB; en cuantización de 8 bits, unos 32 GB; en 4 bits, unos 16-18 GB. No se especifican cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos en bfloat16, se requerirían GPUs con al menos 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- Cabe en consumer GPU: en bfloat16 no cabe en GPUs de consumo típicas (RTX 4090 24 GB); en cuantizaciones de 4 bits podría caber en GPUs de 24 GB, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la model card indica que el código de modelado personalizado debe cargarse con `trust_remote_code=True` en transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Youtu-VL 2.0 32B-A4B (este) | 32B / ~4B | 256K | youtu-vl (other) | Hugging Face |
| Qwen3.5 35B-A3B | 35B / ~3B | no disponible | no disponible | no disponible |
| MiMo-V2.5 310B-A15B | 310B / 15B | no disponible | no disponible | no disponible |
| InternVL3.5 241B-A28B | 241B / 28B | no disponible | no disponible | no disponible |
| Kimi-K2 1T-A32B | 1T / 32B | no disponible | no disponible | no disponible |

En la comparativa de benchmarks, Youtu-VL 2.0 32B-A4B obtiene una media de 61,96 en 20 benchmarks de texto (frente a 59,91 de Qwen3.5 35B-A3B, 60,03 de MiMo-V2.5 310B-A15B y 66,52 de DeepSeek-V4-Pro 1.6T-A49B), una media de 63,16 en multimodal (frente a 63,77, 60,10 y 63,33 respectivamente) y una media de 61,46 en contexto largo (frente a 55,09, 61,44 y 62,29). Destaca especialmente en código (HumanEval+ 71,34, MBPP+ 88,10) y en matemáticas visuales (WeMath 50,00), mientras queda por detrás en SuperGPQA (34,58) y AGIEval (60,30).

## Limitaciones y advertencias

- Es un modelo base, no afinado para chat: está diseñado para continuación de texto y evaluación few-shot; el uso conversacional requiere plantilla o ajuste adicional.
- Requiere `trust_remote_code=True` para cargar el código de modelado personalizado, lo que implica ejecutar código del repositorio.
- Licencia `youtu-vl` (other): es necesario revisar el archivo LICENSE.txt del repositorio para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- Riesgo de alucinación: los resultados en SimpleQA-Verified (10,80) y SimpleQA in-house (25,25) son bajos en comparación con modelos de mayor tamaño, lo que sugiere limitaciones en conocimiento factual.
- Rendimiento inferior en tareas de conocimiento avanzado: SuperGPQA (34,58) y AGIEval (60,30) quedan por debajo de los modelos comparados.
- Contexto largo: aunque soporta 256K, el rendimiento en RULER a 256K cae a 83,94 y en MRCR v2 128K-256K a 28,58, lo que indica degradación con contextos muy extensos.
- Idiomas soportados: no se proporciona una lista oficial; hay evaluaciones en inglés y chino, pero no se confirma cobertura de otros idiomas.
- No se dispone de información sobre sesgos conocidos ni sobre latencia/throughput en producción.
- El tamaño del repositorio (73,7 GB) y los pesos en bfloat16 (40,45 mil millones de parámetros según metadatos del Hub) implican requisitos de almacenamiento y memoria considerables.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Youtu-VL-A4B-Base
- Licencia: https://huggingface.co/tencent/Youtu-VL-A4B-Base/blob/main/LICENSE.txt
- Informe técnico (arXiv): https://arxiv.org/abs/2611.40926
- Tencent: https://www.tencent.com/
- Tencent Cloud: https://www.tencentcloud.com/
