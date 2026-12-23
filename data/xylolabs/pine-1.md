# Xylolabs/Pine-1

## Resumen

Pine-1 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs, obtenido mediante fine-tuning de Qwen/Qwen4-35B-A3B. Combina razonamiento, generacion de codigo y capacidades mejoradas en coreano, con soporte de imagenes, una ventana de contexto de 1M tokens y una cabeza MTP (multi-token prediction) nativa. Su arquitectura MoE de 35B parametros totales con 3B activos (35B-A3B) permite un coste de inferencia reducido frente a modelos densos de tamano comparable.

El modelo es relevante por su enfoque en el idioma coreano sin degradar el rendimiento en ingles: segun la model card, en 200 respuestas cotidianas en coreano Pine-1 no produjo ninguna mezcla con chino, frente a 151 de Qwen4. Ademas, compite en benchmarks de matematicas, codigo y conocimiento con modelos como Solar 4.5, Mi:dm 3.0, EXAONE-4.5 y Kanana-2 Think, y se distribuye bajo licencia Apache-2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) basada en transformer, con cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (pesos completos en el Hub); la model card lo denomina 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura 35B-A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF y MLX publicados por el autor; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Pine-1 es un fine-tune de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) con 35B parametros totales y 3B activos. La model card indica que fue entrenado para razonamiento, codigo y coreano, e incluye una cabeza MTP (multi-token prediction) nativa, tecnica que permite predecir varios tokens por paso y acelerar la decodificacion. El modelo lee imagenes y soporta un contexto de 1M tokens.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que las evaluaciones se realizaron en BF16, con decodificacion greedy y MTP desactivado, y que existe un modo de razonamiento (thinking) que puede desactivarse mediante `"reasoning_effort": "none"`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable o desactivable.
- Generacion de codigo (HumanEval+ 91.8, LiveCodeBench v6 58.9).
- Matematicas y resolucion de problemas (MATH-500 84.3, AIME 26 85.6).
- Comprension de imagenes (image-text-to-text, MMMU-Pro 69.7).
- Soporte de tool calling y function calling (BFCL 80.6), con parsers `qwen3_xml` y `qwen3` en vLLM.
- Capacidades de agente y automatizacion (AutomationBench 1.0 41.7, AutomationBench 1.5 53.3).
- Multilingue: ingles y coreano, con baja mezcla de idiomas segun la model card.
- Contexto largo de hasta 1M tokens.

## Casos de uso

- Atencion al cliente en coreano: el modelo mantiene conversaciones multi-turno con hasta 1M tokens de contexto y evita la mezcla con chino que afecta a otros modelos en respuestas cotidianas en coreano.
- Generacion de codigo en produccion: soporta tool calling y function calling con parsers especificos en vLLM, lo que permite integrarlo en pipelines de CI/CD y agentes de codigo.
- Asistentes con vision: al ser image-text-to-text, puede analizar capturas, documentos o imagenes junto con texto en flujos de soporte tecnico o extraccion de informacion.
- Automatizacion de tareas con agentes: su rendimiento en BFCL (80.6) y AutomationBench lo hace adecuado para orquestacion de herramientas y flujos multi-paso.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo extensas sin fragmentacion.
- Tutoria y resolucion de problemas matematicos: con MATH-500 de 84.3 y AIME 85.6, es util en plataformas educativas de matematicas en ingles y coreano.
- Evaluacion academica en coreano: su rendimiento en CSAT 2027 (315.5) y KMMLU-Pro (71.4) lo hace candidato para herramientas de estudio en el mercado coreano.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, greedy, MTP off):

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|
| AIME 26 / GPQA | 85.6/84.6 | 93.3/85.1 | 90.0/86.9 | 93.3/80.3 | 73.3/78.3 | 60.0/61.1 |
| MATH-500 / HLE | 84.3/16.8 | 81.0/17.8 | 79.0/31.2 | 88.2/14.0 | 86.8/11.4 | 86.4/11.0 |
| MMLU-Pro / SuperGPQA | 82.6/61.8 | 84.6/66.5 | 82.7/59.8 | 80.4/59.8 | 79.2/53.4 | 74.8/49.7 |
| LCB v6 / HumanEval+ | 58.9/91.8 | 56.6/91.8 | 71.4/94.5 | 55.4/95.1 | 59.4/89.6 | 41.7/90.2 |
| IFEval EN / IFBench | 88.4/47.7 | 89.6/45.9 | 96.3/86.9 | 86.7/81.1 | 74.8/48.0 | 83.7/48.0 |
| CLIcK / KMMLU-Pro | 82.2/71.4 | 82.7/72.2 | 90.8/75.6 | 84.9/72.5 | 81.0/68.0 | 74.2/61.4 |
| KoBALT / HAE-RAE | 60.1/66.4 | 60.1/64.0 | 65.4/68.3 | 58.9/69.0 | 48.9/63.2 | 36.1/62.0 |
| AutomationBench 1.0 / BFCL | 41.7/80.6 | 46.7/77.8 | 13.3/75.4 | 1.7/65.1 | -/78.6 | -/80.6 |
| AutomationBench 1.5 / MMMU-Pro | 53.3/69.7 | 82.2/72.3 | - | - | - | - |

CSAT 2027 (preguntas de texto, /352.5): Solar 327.7, Pine-1 315.5, Qwen4 304.4, Mi:dm 303.7, EXAONE 263.5, Kanana 217.8.

Segun la model card, en limites iguales Pine-1 supera a Qwen4 en 3 puntos en MATH-500 pero queda por detras en AIME, HMMT, SuperGPQA, MMMU-Pro y, especialmente, AutomationBench; el resto de diferencias estan dentro de 4 puntos. Solar 4.5 destaca en IFBench y LiveCodeBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56.8B parametros en BF16 se requiere aproximadamente 114 GB, y las versiones cuantizadas GGUF/MLX reducen sustancialmente el requisito.
- GPU recomendadas: no especificadas en la model card; por tamano, se orienta a GPUs de centro de datos (A100, H100) para BF16, y a GPUs consumer de gama alta mediante cuantizacion.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion elegida (GGUF/MLX publicados).
- Opciones de despliegue: vLLM 0.36.0 o nightly (recomendado por el autor, con `--trust-remote-code`, `--enable-auto-tool-choice`, parser `qwen3_xml` y `qwen3`); tambien disponibles builds GGUF y MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pine-1 | 35B-A3B (56.8B pesos) | 1M | Apache-2.0 | Fine-tune de Qwen4-35B-A3B, vision y coreano |
| Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Modelo base; mejor en AIME, SuperGPQA, AutomationBench |
| Solar 4.5 | no disponible | no disponible | no disponible | Mejor en IFBench, LiveCodeBench y CSAT |
| Mi:dm 3.0 | no disponible | no disponible | no disponible | Mejor en MATH-500 y HAE-RAE |
| EXAONE-4.5 | no disponible | no disponible | no disponible | Menor rendimiento general en la tabla |
| Kanana-2 Think | no disponible | no disponible | no disponible | Menor rendimiento en la mayoria de benchmarks |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; HLE de 16.8 sugiere margen de mejora en tareas de conocimiento avanzado.
- Limitaciones de contexto o idioma: solo ingles y coreano; el contexto de 1M tokens puede degradar la calidad en usos muy largos si no se gestiona.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; incluye copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Caveats para produccion: requiere vLLM 0.36.0 o nightly y `--trust-remote-code`; el rendimiento en AutomationBench 1.5 (53.3) queda muy por detras de Qwen4 (82.2), lo que limita su uso en automatizacion compleja; los benchmarks son ejecuciones unicas salvo indicacion de rango.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- GGUF: https://huggingface.co/Xylolabs/Pine-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://xylolabs.com/en/
- BENCHMARKS.md (referenciado en la model card, ruta relativa en el repo): https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
