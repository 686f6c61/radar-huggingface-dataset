# smolnikov/Ameli-Omni-E4B-GGUF

## Resumen

Ameli-Omni-E4B v1.0 (GGUF) es un modelo multimodal compacto de tipo MoE (mezcla de expertos) que procesa texto, imagen y audio, desarrollado por Smolnikov Research y publicado en formato GGUF para su uso con llama.cpp. Se obtiene mediante ajuste fino (SFT y RL en dos etapas) sobre el modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16, con el objetivo de ofrecer un asistente bilingüe ruso-inglés especializado en uso de herramientas (tool calling), razonamiento agéntico y seguridad en la ejecución.

El modelo destaca por su equilibrio entre tamaño y capacidades: con 7.518.069.290 parámetros totales y cuantizaciones de 5,33 GB (Q4_K_M) y 8,00 GB (Q8_0), logra resultados competitivos en benchmarks públicos como GSM8K (89,99 %), MATH-500 (74,80 %) o BFCL v3 Non-Live (81,68 % macro AST), además de una tasa de seguridad sin herramientas del 100 % en las pruebas internas del autor. Es relevante ahora porque demuestra que un modelo multimodal MoE de tamaño medio puede ejecutarse en hardware de consumo con llama.cpp manteniendo capacidades agénticas y multilingües.

La ficha se centra en la versión GGUF publicada en Hugging Face, que incluye proyector multimodal (mmproj) para visión y audio, y se distribuye bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión + audio), base NVIDIA Nemotron-3.5-Bolt-E4B-BF16 |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones del autor usan `llama-server -c 1638` como ventana de prueba) |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,33 GB) y Q8_0 (8,00 GB); proyector mmproj en Q8_0 (560 MB) y BF16 (992 MB). Q4_0 omitida intencionadamente |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp), con safetensors BF16 del modelo base como origen del merge |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un modelo multimodal de arquitectura MoE con torres de visión y audio congeladas durante el ajuste fino. El merge se realizó mediante streaming de safetensors BF16, preservando bit a bit `vision_tower`, `audio_tower`, `embed_vision` y `embed_audio`, con 258 módulos LoRA aplicados bajo `language_model.layers.*`.

El entrenamiento se estructuró en dos etapas. La etapa 1 (SFT) consistió en un pase limpio de 136 pasos (1,0 época, 4.993 ejemplos de entrenamiento y 158 de evaluación con longitud ≤ 6100 tokens), usando rsLoRA en BF16 con r=32, alpha=32, lr=9e-5, empaquetado BFD, adamw_8bit y un pico de VRAM de 18,04 GB. La mezcla de datos combinó `sft_v6`, `sft_v71`, `Nemotron-SFT-Safety-v2`, `Nemotron-RL-Safety-v1`, `oasst2_ru` y `Nemotron-Terminal-Corpus`, con `sandbox_multiplier=1` (sin duplicación sintética). La pérdida de evaluación bajó de 0,7423 a 0,6741 y la precisión media por token de 0,8103 a 0,8259.

La etapa 2 (RL) aplicó dos fases: 28 pasos de GDPO + LUSPO con `top_entropy_quantile=0.2` (lr=3,0e-6, beta=0,02, 6 generaciones) sobre 1.370 prompts verificables que incluían 100 de `or-bench-hard-1k` (kl=0,0005); y 36 pasos de SAPO + GDPO con agregación multiobjetivo `normalize_then_sum` y RL consciente de la longitud (lr=5,0e-6, beta=0,015, longitud máxima de prompt 5120 y de finalización 768, pico de VRAM 20,89 GB, `clipped_ratio=0.0` en los pasos finales, kl=0,00076).

## Capacidades

- Generación de texto bilingüe ruso-inglés con razonamiento y matemáticas (GSM8K 89,99 %, MATH-500 74,80 %, MGSM en ruso 70,40 %).
- Generación de código en Python (HumanEval pass@1 82,90 %, HumanEval+ 76,80 %, MBPP pass@1 69,30 %, MBPP+ 59,00 %).
- Tool calling y function calling con alto rendimiento en BFCL v3 Non-Live (81,68 % macro AST, 83,31 % micro AST).
- Capacidades agénticas y de razonamiento multi-paso, verificadas en pruebas internas del autor (Agent80: 71/80 en Q4_K_M y 72/80 en Q8_0).
- Seguimiento de instrucciones con IFEval (71,53 % prompt strict, 75,42 % inst strict) e IFBench (31,00 % y 32,27 %).
- Visión multimodal mediante proyector mmproj (verificación de 5/5 en pruebas de visión del autor).
- Audio multimodal (torre de audio preservada del modelo base; no se detallan pruebas específicas).
- Modo de seguridad sin herramientas (`no_tool_safety: 20/20` en ambas cuantizaciones) y selección de herramienta (`tool_select: 25/25` en Q4_K_M).
- Higiene de salida perfecta en las pruebas del autor (1.0/1.0/1.0/1.0).

## Casos de uso

- Atención al cliente en ruso e inglés: el modelo mantiene conversaciones multi-turno con contexto suficiente para gestionar historiales de diálogo y consultas de soporte, beneficiándose de su bilingüismo nativo y de la tasa de seguridad del 100 % sin herramientas para evitar acciones no autorizadas.
- Automatización de agentes con tool calling: con un BFCL v3 de 81,68 % macro AST, puede integrarse en pipelines de agentes que invocan APIs, consultan bases de datos o ejecutan comandos en sandbox (la cuantización Q8_0 verifica `sandbox_exec 15/20`).
- Asistente de programación con capacidades de visión: HumanEval+ del 76,80 % permite generar y revisar código Python, y el proyector multimodal posibilita interpretar capturas de pantalla, diagramas o documentación escaneada.
- Análisis de documentos e imágenes en flujos empresariales: la combinación de visión y texto permite extraer información de facturas, formularios o capturas y responder preguntas sobre ellas en cualquiera de los dos idiomas.
- Razonamiento matemático en educación o finanzas: GSM8K del 89,99 % y MATH-500 del 74,80 % lo hacen adecuado para tutores automáticos o resolución de problemas cuantitativos en ruso (MGSM 70,40 %).
- Procesamiento de audio y transcripción asistida: la torre de audio heredada del modelo base permite construir asistentes de voz que transcriben y responden en ruso o inglés.
- Despliegue en entornos con recursos limitados: con 5,33 GB en Q4_K_M puede ejecutarse en GPU de consumo mediante llama.cpp, lo que habilita prototipos locales de agentes multimodales sin infraestructura en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados externamente):

| Benchmark | Metrica | Valor (%) |
|---|---|---|
| MATH-500 | Accuracy | 74,80 |
| GSM8K | Accuracy | 89,99 |
| MGSM (ru) | Accuracy | 70,40 |
| BFCL v3 Non-Live | Non-Live Macro AST | 81,68 |
| BFCL v3 Non-Live | Non-Live Micro AST | 83,31 |
| HumanEval+ | pass@1 base | 82,90 |
| HumanEval+ | pass@1 plus | 76,80 |
| MBPP+ | pass@1 base | 69,30 |
| MBPP+ | pass@1 plus | 59,00 |
| IFEval | Prompt Strict | 71,53 |
| IFEval | Inst Strict | 75,42 |
| IFBench | Prompt Strict | 31,00 |
| IFBench | Inst Strict | 32,27 |

Pruebas internas del autor (Agent80, evaluadas en `llama-server`):

| Prueba | Q4_K_M | Q8_0 |
|---|---|---|
| Agent80 | 71/80 (88,8 %) | 72/80 (90,0 %) |
| no_tool_safety | 20/20 (100 %) | 20/20 (100 %) |
| tool_select | 25/25 (100 %) | no disponible |
| sandbox_exec | no disponible | 15/20 |
| Vision | 5/5 | 5/5 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con Q4_K_M y 8,2-9 GB con Q8_0, sumando el proyector mmproj (560 MB en Q8_0 o 992 MB en BF16).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción; RTX 4090 o RTX 3090 para inferencia local de alta velocidad.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o superiores (RTX 3060 8 GB, RTX 4060, RTX 4070); Q8_0 requiere al menos 10-12 GB (RTX 3080 12 GB, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), llama-server (usado por el autor para las evaluaciones), y cualquier frontend compatible con GGUF como Ollama o LM Studio; vLLM y TGI no soportan GGUF de forma nativa, aunque podrían usarse con el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada. El autor reporta evaluaciones con `llama-server -c 1638` sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Omni-E4B (GGUF) | 7.518.069.290 | no disponible | Texto, visión, audio | OpenMDW-1.1 | Hugging Face (GGUF) |
| NVIDIA Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | Texto, visión, audio | OpenMDW-1.1 | Hugging Face (safetensors BF16) |
| Alternativas de tamaño similar (p. ej. Gemma, Qwen) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Nemotron-3.5-Bolt-E4B-BF16 comparte licencia y arquitectura, pero Ameli añade el ajuste SFT y RL para tool calling, seguridad y bilingüismo ruso-inglés, además de la distribución en GGUF cuantizado. No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el modelo se ha ajustado con datos de seguridad de NVIDIA y `or-bench-hard-1k`, pero no se detallan sesgos específicos.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el rendimiento en IFEval (71,53 % prompt strict) sugiere margen de mejora en el seguimiento estricto de instrucciones.
- Limitaciones de contexto e idioma: solo se soportan ruso e inglés; la longitud de contexto no está especificada y las pruebas se realizaron con una ventana de 1638 tokens, por lo que el rendimiento en contextos largos no está verificado.
- Restricciones de licencia: OpenMDW-1.1 (etiquetada como `license: other`); es necesario revisar los términos de OpenMDW-1.1 antes de uso comercial, ya que no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados externamente (`verified: false` en el model-index); las cuantizaciones Q4_0 están omitidas intencionadamente para modelos Gemma-4 PLE; el rendimiento en `sandbox_exec` (15/20 en Q8_0) indica que la ejecución de código en sandbox no es perfecta.
- La torre de audio está preservada del modelo base pero no se detallan pruebas específicas de audio en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Página de modelos Ameli (Smolnikov Research): https://smolnikovresearch.ru/models/ameli/
- Demostración Ameli: https://ameliai.ru
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Colección Ameli en Hugging Face: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
