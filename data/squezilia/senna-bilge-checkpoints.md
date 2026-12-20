# Squezilia/senna-bilge-checkpoints

## Resumen

Senna-Bilge-9B (checkpoints) es un repositorio de artefactos de entrenamiento publicado por el usuario Squezilia que archiva las cinco etapas intermedias de ajuste del modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros de la familia Qwen3 desarrollado por TUBITAK BILGEM. El repositorio no contiene un modelo final listo para produccion, sino los checkpoints puros en BF16 de cada fase (SFT de instrucciones en turco, SFT híbrido con razonamiento en etiquetas think, especializacion STEM y logica, SFT bilingue con tool calling y abstención, y una etapa final de RS-DPO on-policy con WiSE-FT), junto con los scripts reproducibles de entrenamiento, evaluacion y fusion de pesos.

El objetivo del proyecto es construir un asistente conversacional de alto rendimiento en turco con capacidades bilingues turco/ingles, soporte de function calling y modo de razonamiento explicito. La relevancia actual radica en que documenta de forma transparente el pipeline completo de alineacion (SFT con perdida solo en turnos del asistente, packing, DPO anclado con KL, WiSE-FT con alpha=0,05) y publica los logs de evaluacion de nueve modelos en benchmarks turcos como TurkishMMLU, Belebele-TR, INCLUDE-TR, GSM8K-TR y BFCL v3.

El modelo final recomendado para uso real es Squezilia/Senna-Bilge-9B; este repositorio sirve para auditoria, reproduccion e investigacion de las etapas intermedias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (derivado de BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.000 millones (segun el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en BF16 puro; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License Agreement) |
| Formato de pesos | safetensors (BF16), con config.json, generation_config.json y tokenizer |
| Tamano del repositorio | 90,3 GB (incluye 5 checkpoints completos, logs y scripts) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion por grupos (GQA) y tokenizador propio de Qwen, adaptado por TUBITAK BILGEM al turco. El repositorio documenta cinco etapas de ajuste secuenciales sobre el modelo base Bilge-9B-base:

- **Etapa 1**: SFT de parametros completos en BF16 con aproximadamente 48,9 millones de tokens, orientado a instrucciones en turco (eval_acc 68,29 %).
- **Etapa 2**: SFT de parametros completos con aproximadamente 206,7 millones de tokens, introduciendo razonamiento híbrido con etiquetas think y replay de respuestas sin razonamiento (eval_acc 64,36 %).
- **Etapa 3**: SFT de parametros completos con aproximadamente 74,3 millones de tokens, especializacion en STEM y logica en turco (eval_acc 68,52 %).
- **Etapa 4**: SFT de parametros completos con aproximadamente 40,6 millones de tokens y 159 pasos, con tool calling bilingue y comportamiento de abstención (GSM8K-TR 65,68 %, BFCL-AST 65,19 %, BFCL-Irrel 89,17 %).
- **Etapa 5**: WiSE-FT con alpha=0,05 seguido de RS-DPO anclado con KL (LoRA r=32 fusionado a BF16), con perdida de entrenamiento 0,4908 y perdida de evaluacion 0,3595; eval_rewards/chosen +0,61, margin +1,56, GSM8K-TR 70,99 %, TurkishMMLU-CoT 43,56 %, BFCL-Irrel 92,92 %.

Las innovaciones tecnicas documentadas incluyen verificacion estricta de perdida solo en turnos del asistente (assistant_only_loss), packing de secuencias, fusion WiSE-FT en FP32 antes de convertir a BF16 con bloqueo de embed_tokens y lm_head, y un pipeline RS-DPO on-policy en tres fases (merge, rollout, train).

## Capacidades

- Generacion de texto en turco e ingles con calidad de asistente conversacional.
- Modo de razonamiento explicito mediante etiquetas think, con soporte de razonamiento híbrido (respuestas con y sin cadena de pensamiento).
- Razonamiento matematico y de sentido comun en turco (GSM8K-TR, Global PIQA-TR).
- Especializacion en STEM y logica en turco (etapa 3).
- Tool calling y function calling bilingue con formato tool_call, evaluado con BFCL v3 (AST y relevancia).
- Capacidad de abstención cuando la peticion no es respondible o la herramienta no es relevante (BFCL-Irrel superior al 89 %).
- Razonamiento multi-paso en contexto de agentes, segun el entrenamiento con CoT y tool calling.
- Capacidades multilingues limitadas a turco e ingles.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede gestionar dialogos multi-turno con instrucciones en turco gracias al SFT de la etapa 1 y al refinamiento DPO de la etapa 5, manteniendo coherencia en respuestas de dominio abierto.
- Generacion de codigo y scripts con tool calling: la etapa 4 entrena el formato tool_call en turco e ingles, lo que permite integrar el modelo en pipelines que invocan funciones externas (APIs, calculadoras, bases de datos) mediante function calling.
- Razonamiento matematico asistido en turco: con GSM8K-TR en torno al 71 % tras la etapa 5, es adecuado para tutoria educativa y resolucion de problemas de primaria y secundaria en turco.
- Agentes multi-paso con abstención: el comportamiento de abstención evaluado en BFCL-Irrel (92,92 %) lo hace util en agentes que deben rechazar peticiones fuera de alcance en lugar de alucinar una llamada a herramienta.
- Investigacion sobre alineacion y reproducibilidad: el repositorio publica scripts de SFT, WiSE-FT y RS-DPO junto con logs de evaluacion de nueve modelos, lo que permite reproducir y auditar cada fase del pipeline.
- Evaluacion comparativa en benchmarks turcos: los JSON de evaluacion (benchmark_summary.json, wise_ft_sweep.json) sirven como referencia para comparar modelos en TurkishMMLU, Belebele-TR, INCLUDE-TR y TokSuite-TR.
- Destilacion o ajuste posterior: los checkpoints intermedios en BF16 permiten partir de una etapa concreta (por ejemplo, la etapa 3 especializada en STEM) para fine-tuning de dominio sin repetir todo el pipeline.
- Despliegue en entornos con requisitos de licencia especificos: al estar bajo bilge-community-1.0, encaja en proyectos que ya cumplen la politica de marca y licencia de TUBITAK Bilge.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a las metricas de cada etapa:

| Etapa | Metodo | Train loss | Eval loss | Resultado clave |
|---|---|---:|---:|---|
| stage1/final | SFT BF16 (~48,9M tokens) | 1,2497 | 1,2217 | eval_acc 68,29 % |
| stage2/final | SFT BF16 (~206,7M tokens) | 1,3658 | 1,3671 | eval_acc 64,36 % |
| stage3/final | SFT BF16 (~74,3M tokens) | 1,2629 | 1,2377 | eval_acc 68,52 % |
| stage4/final | SFT BF16 (~40,6M tokens, 159 pasos) | 1,2045 | 1,1671 | GSM8K-TR 65,68 %; BFCL-AST 65,19 %; BFCL-Irrel 89,17 % |
| stage5_rsdpo/final | WiSE-FT (alpha=0,05) + RS-DPO | 0,4908 | 0,3595 | GSM8K-TR 70,99 %; TurkishMMLU-CoT 43,56 %; BFCL-Irrel 92,92 % |

Ademas, el repositorio incluye un leaderboard de nueve modelos en eval/benchmark_summary.json con TurkishMMLU, Belebele-TR, INCLUDE-TR, TokSuite-TR, Global PIQA-TR, GSM8K-TR, BFCL v3 y Massive-TR, aunque los valores completos de esa tabla no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB para 9.000 millones de parametros, mas overhead de contexto y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-12 GB; en 4 bits, en torno a 6-8 GB (no se publican cuantizaciones oficiales, por lo que estos valores son estimaciones basadas en el tamano del modelo).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o dos RTX 4090 en paralelo; una RTX 4090 de 24 GB puede ejecutar el modelo en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con gestion cuidadosa de contexto; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers con device_map="auto" (documentado en la model card); vLLM, TGI o llama.cpp no se mencionan en la informacion disponible, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de inferencia: la model card recomienda mantener repetition_penalty=1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Senna-Bilge-9B (checkpoints) | 9B | No disponible | tr, en | bilge-community-1.0 | Derivado de Bilge-9B-base; 5 etapas SFT + RS-DPO |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | tr, en | bilge-community-1.0 | Modelo base del que derivan los checkpoints |
| Squezilia/Senna-Bilge-9B | 9B | No disponible | tr, en | bilge-community-1.0 | Version final lista para uso (etapa 5) |
| Qwen3-8B | 8B | No disponible | multilingue | Apache 2.0 (segun la familia Qwen3) | Arquitectura de referencia de la que deriva Bilge |

No se dispone de datos de benchmarks comparativos directos con modelos externos en la informacion proporcionada; el leaderboard interno de nueve modelos esta en eval/benchmark_summary.json pero sus cifras no se detallan.

## Limitaciones y advertencias

- Este repositorio contiene checkpoints intermedios de entrenamiento, no un modelo final; para uso en produccion debe utilizarse Squezilia/Senna-Bilge-9B.
- La licencia bilge-community-1.0 impone restricciones de uso comercial y una politica de marca y nomenclatura de TUBITAK Bilge; es necesario revisar https://bilge.gov.tr/license antes de desplegar.
- El soporte multilingue se limita a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar cargas de contexto largo.
- Riesgo de alucinacion inherente a modelos de 9B; la etapa 4 introduce comportamiento de abstención, pero no elimina el riesgo en dominios abiertos.
- Los checkpoints de etapas 1 a 4 no incluyen el refinamiento DPO y presentan metricas inferiores a la etapa 5 (por ejemplo, GSM8K-TR 65,68 % frente a 70,99 %).
- El repositorio ocupa 90,3 GB, lo que exige planificacion de almacenamiento y ancho de banda para su descarga.
- No se publican cuantizaciones oficiales; el uso en GPUs de consumo requiere cuantizar por cuenta propia, con la perdida de calidad asociada.
- La etapa 2 muestra un eval_acc inferior (64,36 %) que la etapa 1 (68,29 %), lo que sugiere un compromiso entre razonamiento y precision en tareas de instruccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/Squezilia/senna-bilge-checkpoints
- Modelo final recomendado: https://huggingface.co/Squezilia/Senna-Bilge-9B
- Datasets de entrenamiento: https://huggingface.co/datasets/Squezilia/senna-bilge-sft-datasets
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
