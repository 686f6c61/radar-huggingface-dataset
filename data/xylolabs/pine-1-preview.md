# Xylolabs/Pine-1-Preview

## Resumen

Pine-1-Preview es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs, obtenido mediante ajuste fino supervisado y aprendizaje por refuerzo verificable sobre el modelo base Qwen/Qwen4-35B-A3B. Su especializacion principal es el razonamiento, la generacion de codigo y el uso de herramientas en ingles y coreano, manteniendo intacto el codificador de vision del modelo original.

La arquitectura es hibrida: combina capas de Gated DeltaNet con atencion dispersa (sparse attention) y una cabeza nativa de Multi-Token Prediction (MTP), lo que permite decodificacion especulativa con tasas de aceptacion del 82,0 % (K=1), 74,1 % (K=2) y 66,4 % (K=3). El modelo declara 35B de parametros totales con 3B activos por token, mas un embedding n-gram de 20B, y una ventana de contexto maxima de 1.048.576 posiciones.

Su relevancia radica en que ofrece un rendimiento competitivo en benchmarks de razonamiento y conocimiento (MMLU-Pro 83,6 %, GPQA Diamond 86,4 %, SuperGPQA 64,8 %) y en coreano (CLIcK 79,8 %, KMMLU-Pro 70,2 %) bajo licencia Apache-2.0, lo que facilita su adopcion comercial. El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parametros en pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Sparse Attention + codificador de vision + MTP nativo |
| Parametros totales | 35B (mas 20B de embedding n-gram); metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 posiciones (max_position_embeddings) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: 40 capas (10 bloques de 3 x Gated DeltaNet + 1 x Sparse Attention), dimension oculta 2.048, 32 cabezas V / 16 QK en Gated DeltaNet (head dim 128), 16 cabezas Q / 2 KV en Sparse Attention (head dim 256), 256 expertos enrutados (8 enrutados + 1 compartido activos, dim 512), vocabulario de 248.320 tokens con LM head no atada.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B-A3B que incluye un embedding n-gram de 20B y un codificador de vision, ambos conservados en el ajuste fino. La arquitectura combina capas recurrentes lineales (Gated DeltaNet) con capas de atencion dispersa en un patron de 3 a 1, lo que reduce el coste de atencion frente a un transformer denso clasico y hace viable el contexto de un millon de posiciones. El vocabulario de 248.320 tokens se mantiene sin cambios respecto al base.

El post-entrenamiento consiste en ajuste fino supervisado en coreano e ingles seguido de aprendizaje por refuerzo verificable. Se entreno una cabeza nativa de Multi-Token Prediction (MTP) con 31 tensores para K=1..3 manteniendo congelados los pesos del modelo base, con una deriva de logits declarada de 0,000000. Las tasas de aceptacion de tokens de la MTP son del 82,0 % para K=1, 74,1 % para K=2 y 66,4 % para K=3, lo que permite acelerar la inferencia mediante decodificacion especulativa sin modificar el modelo principal.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento extendido (la model card distingue variantes "Full" y "Std").
- Generacion de codigo: HumanEval+ 78,7 % pass@1 y MBPP+ 80,2 % pass@1.
- Matematicas y razonamiento cientifico: AIME 2026 83,3 %, MATH-500 84,8 %, GPQA Diamond 86,4 %.
- Vision: entrada image-text-to-text con codificador de vision intacto; MMMU-Pro (10 opciones) 70,7 %.
- Seguimiento de instrucciones: IFEval 90,4 % (instrucciones) / 85,6 % (prompt) e IFBench 50,9 % / 48,7 %.
- Uso de herramientas y agentes: BFCL v4 (Micro) 73,0 % y AutomationBench (Zapier, 60 preguntas) 26,7 % pass / 59,9 % parcial.
- Contexto largo: AA-LCR 29,0 % sobre ventanas de hasta 1.048.576 tokens.
- Multilingue limitado a ingles y coreano, con buen rendimiento en conocimiento coreano (CLIcK 79,8 %, KMMLU-Pro 2026 70,2 %, KoBALT-700 55,1 %).
- Decodificacion especulativa nativa mediante la cabeza MTP entrenada.

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite incluir historiales largos, politicas internas y documentacion de producto sin truncar, y mantiene un buen seguimiento de instrucciones (IFEval 90,4 %).
- Generacion de codigo en produccion: con HumanEval+ 78,7 % y MBPP+ 80,2 %, puede integrarse en pipelines de revision o generacion de parches; la MTP nativa acelera la decodificacion en entornos con requisitos de latencia.
- Agentes con uso de herramientas: BFCL v4 73,0 % y AutomationBench 26,7 % pass / 59,9 % parcial lo hacen adecuado para flujos de automatizacion con llamadas a funciones, aunque conviene validar los pasos criticos por su tasa de exito parcial.
- Analisis de documentos largos: la ventana de un millon de tokens y AA-LCR 29,0 % permiten resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Razonamiento cientifico y matematico asistido: con GPQA Diamond 86,4 % y AIME 2026 83,3 %, es util para tutoria, generacion de problemas resueltos o verificacion de derivaciones en entornos educativos.
- Procesamiento de imagenes con texto (OCR, descripcion, VQA): el codificador de vision conservado y MMMU-Pro 70,7 % permiten extraer informacion de capturas, formularios o graficos y combinarla con razonamiento textual.
- Localizacion de contenidos para el mercado coreano: los resultados en CLIcK (79,8 %) y KMMLU-Pro (70,2 %) lo hacen apto para tareas de conocimiento local, aunque el soporte multilingue se limita a en y ko.

## Benchmarks y rendimiento

| Categoria | Benchmark | Pine-1-Preview (Full) | Pine-1-Preview (Std) | Qwen4-35B-A3B | Raon-1-mini | Kanana-2-30B-Inst | A.X-3.1 | Gravity-30B-A5B |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Razonamiento | AIME 2026 | 83,3 % | 53,3 % | 50,0 % | 30,0 % | 23,3 % | 6,7 % | 16,7 % |
| Razonamiento | HMMT Feb 2026 | 51,5 % | - | 27,3 % | 18,2 % | 15,2 % | 6,1 % | 0,0 % |
| Razonamiento | MATH-500 | 84,8 % | - | 78,4 % | 74,4 % | 83,6 % | 73,0 % | 82,8 % |
| Razonamiento | GPQA Diamond | 86,4 % | 71,7 % | 70,7 % | 54,6 % | 49,5 % | 41,4 % | 44,4 % |
| Razonamiento | HLE (Text) | 18,6 % | 10,4 % | 11,4 % | 13,8 % | 7,2 % | 8,2 % | 6,4 % |
| Codigo | LiveCodeBench v6 | 57,7 % | 36,6 % | 36,6 % | 58,9 % | 29,7 % | 24,0 % | 32,6 % |
| Codigo | HumanEval+ (pass@1) | 78,7 % | 73,2 % | 76,2 % | 63,4 % | 66,5 % | 64,0 % | 57,9 % |
| Codigo | MBPP+ (pass@1) | 80,2 % | - | 76,2 % | 75,1 % | 61,4 % | 71,7 % | 63,8 % |
| Instrucciones | IFEval (EN, Inst / Prompt) | 90,4 % / 85,6 % | - | 74,3 % / 69,0 % | 81,7 % / 82,3 % | 91,6 % / 87,8 % | 89,7 % / 85,2 % | 83,3 % / 77,3 % |
| Instrucciones | IFBench (Inst / Prompt) | 50,9 % / 48,7 % | 33,4 % / 30,7 % | 22,1 % / 22,0 % | 36,6 % / 38,0 % | 50,6 % / 46,7 % | 23,5 % / 21,7 % | 40,7 % / 38,0 % |
| Instrucciones | IFEval-Ko (Inst / Prompt) | 67,3 % / 54,7 % | - | 79,7 % / 72,7 % | 63,1 % / 54,0 % | 65,4 % / 54,7 % | 64,5 % / 52,7 % | 51,6 % / 41,3 % |
| Contexto largo | AA-LCR | 29,0 % | - | 13,0 % | 31,0 % | 17,0 % | 12,0 % | 24,0 % |
| Factualidad | AA-Omniscience Index | -9,33 | -8,67 | -21,67 | -21,33 | -1,67 | -63,67 | -32,33 |
| Agentes y herramientas | BFCL v4 (Micro) | 73,0 % | - | 70,3 % | 80,6 % | 80,2 % | 53,2 % | 78,2 % |
| Agentes y herramientas | AutomationBench (Zapier 60Q, Pass / Partial) | 26,7 % / 59,9 % | - | 46,7 % / 76,8 % | 10,0 % / 39,3 % | 0,0 % / 1,4 % | 0,0 % / 0,0 % | 0,0 % / 7,7 % |
| Conocimiento | MMLU-Pro | 83,6 % | - | 64,7 % | 78,9 % | 49,6 % | 52,8 % | 70,9 % |
| Conocimiento | SuperGPQA | 64,8 % | - | 41,3 % | 58,8 % | 29,3 % | 28,1 % | 40,1 % |
| Vision | MMMU-Pro (10-opt) | 70,7 % | - | 72,3 % | - | - | - | - |
| Conocimiento coreano | CLIcK (Micro) | 79,8 % | - | 78,4 % | 74,7 % | 71,2 % | 73,2 % | 62,6 % |
| Conocimiento coreano | KMMLU-Pro 2026 (Micro) | 70,2 % | - | 65,9 % | 59,7 % | 57,3 % | 53,0 % | 42,1 % |
| Conocimiento coreano | KoBALT-700 | 55,1 % | - | 50,7 % | 36,7 % | 32,1 % | 37,0 % | 26,4 % |
| Conocimiento coreano | HAE-RAE 1.1 (Micro) | - | 64,6 % | 64,3 % | 66,3 % | 67,9 % | 65,8 % | 64,3 % |
| Conocimiento coreano | KoBEST (Macro) | - | 84,9 % | 85,4 % | 80,8 % | 85,1 % | 88,0 % | 81,5 % |
| Conocimiento coreano | KMMLU (Micro) | - | 55,6 % | 54,5 % | 54,1 % | 47,7 % | 48,1 % | 50,3 % |
| Conocimiento coreano | 2027 CSAT (Text 358Q) | 283,2 / 352,5 | - | 247,3 / 352,5 | 161,1 / 352,5 | 116,6 / 352,5 | 196,5 / 352,5 | 124,9 / 352,5 |
| Conocimiento coreano | 2027 CSAT (Standard /450) | 383,3 / 450 | - | 395,0 / 450 | - | - | - | - |
| Multilingue | C-Eval (Val) | - | 86,8 % | 87,4 % | 65,7 % | 67,6 % | 53,1 % | 52,5 % |

La model card incluye ademas una tabla comparativa con modelos coreanos (Solar Mini 4.5, Mi:dm K 3.0 Pro, SEED-32B-Think, Tri-21B-Think, SEED-14B-Think, Motif-2-12.7B, Mi:dm K 2.0) cuyos valores no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un MoE de 35B con 3B activos y pesos en safetensors de 113,7 GB requiere cuantizacion o paralelismo multi-GPU para caber en memoria; no se indican cifras oficiales de VRAM.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: la model card indica compatibilidad con transformers y con endpoints (tag endpoints_compatible); no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la unica cifra relacionada es la tasa de aceptacion de tokens de la MTP nativa (82,0 % K=1, 74,1 % K=2, 66,4 % K=3), que afecta a la velocidad de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Pine-1-Preview | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | MMLU-Pro 83,6 %, GPQA Diamond 86,4 %, AIME 2026 83,3 %, CLIcK 79,8 % |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | MMLU-Pro 64,7 %, GPQA Diamond 70,7 %, AIME 2026 50,0 %, AA-LCR 13,0 % |
| Raon-1-mini | no disponible | no disponible | no disponible | MMLU-Pro 78,9 %, LiveCodeBench v6 58,9 %, BFCL v4 80,6 % |
| Kanana-2-30B-Inst | 30B (segun nombre) | no disponible | no disponible | IFEval 91,6 %, BFCL v4 80,2 %, AA-Omniscience -1,67 |
| Gravity-30B-A5B | 30B totales / 5B activos | no disponible | no disponible | MMLU-Pro 70,9 %, BFCL v4 78,2 %, AA-LCR 24,0 % |

Frente a su modelo base, Pine-1-Preview mejora de forma clara en razonamiento (GPQA Diamond +15,7 puntos, AIME 2026 +33,3 puntos) y en conocimiento (MMLU-Pro +18,9 puntos). Sus debilidades relativas aparecen en IFEval-Ko (67,3 % frente a 79,7 % del base), AutomationBench (26,7 % frente a 46,7 %) y LiveCodeBench v6 (57,7 % frente a 58,9 % de Raon-1-mini). Los datos de licencia y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y coreano de forma declarada; el rendimiento en otros idiomas no esta documentado y C-Eval (chino) se reporta unicamente en la variante Std (86,8 %), por debajo del base (87,4 %).
- La variante "Full" obtiene mejores resultados que la "Std" en casi todos los benchmarks (por ejemplo, AIME 2026 83,3 % frente a 53,3 %), lo que sugiere un coste computacional de razonamiento mayor que debe tenerse en cuenta en produccion.
- Riesgo de alucinacion: el indice AA-Omniscience es negativo (-9,33), lo que indica una tasa de respuestas incorrectas superior a la de aciertos en conocimiento factual; conviene aplicar verificacion externa.
- AutomationBench (Zapier) muestra un 26,7 % de exito completo y un 59,9 % parcial, por debajo del modelo base (46,7 % / 76,8 %); los flujos de agentes con herramientas requieren validacion humana en pasos criticos.
- MMMU-Pro (70,7 %) queda ligeramente por debajo del base (72,3 %), por lo que el ajuste fino no mejoro las capacidades de vision.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene revisar la licencia del base antes de desplegar.
- El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56,8B parametros en pesos completos, cifra que no coincide con los 35B declarados en la model card; el despliegue en memoria puede ser mas exigente de lo que sugiere el nombre.
- No se publican datos de cuantizacion, hardware recomendado ni latencia, lo que dificulta planificar un despliegue en produccion sin pruebas propias.
- Modelo en estado "Preview" con 126 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del autor: https://xylolabs.com/en/
- Perfil en Hugging Face: https://huggingface.co/Xylolabs
- GitHub: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
