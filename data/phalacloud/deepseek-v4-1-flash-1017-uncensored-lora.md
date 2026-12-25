# PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA

## Resumen

DeepSeek V4.1 Flash Uncensored LoRA es un adaptador PEFT de 232 MB (~0,2 GB) publicado por PhalaCloud que reduce las tasas de rechazo ("refusals") de los modelos base DeepSeek V4.1 Flash 1017 y DeepSeek V4.1 Flash 1214 manteniendo intacto el soporte de razonamiento y de etiquetas think. El adaptador se entrenó sobre la revisión 1017 y se evaluó con los mismos pesos sobre 1214 sin reentrenamiento, lo que permite aplicarlo sobre dos snapshots del modelo oficial con configuración PEFT rank 45 y alpha 45 en BF16.

La contribución técnica es un ajuste de proyecciones de atención y de la proyección down del experto compartido, seguido de fine-tuning LoRA y una etapa DPO que penaliza respuestas rechazadas y razonamientos excesivamente largos. El modelo base pertenece a la familia DeepSeek V4.1 Flash de deepseek-ai, con licencia MIT, y el adaptador mantiene esa misma licencia, lo que facilita su uso comercial bajo responsabilidad del desplegador.

Es relevante para desarrolladores e investigadores que necesitan desplegar un modelo con menores tasas de rechazo conservando capacidad de razonamiento, y para quienes sirven adaptadores LoRA sin redistribuir el modelo base completo, bien sea con SGLang o mediante las APIs gestionadas de Phala y RedPill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre arquitectura DeepSeek V4.1 Flash (modelo base transformer/experto-mixto, detalles del base no disponibles) |
| Parametros totales | Adaptador de tamaño de repo 0,2 GB (232 MB); parámetros del modelo base no disponibles |
| Parametros activos | No disponible (no se indica composición MoE del base en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el adaptador; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, zh (inglés y chino; otros idiomas no evaluados) |
| Licencia | MIT (adaptador y base; componente derivado de dealignai también MIT) |
| Formato de pesos | safetensors (PEFT, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un PEFT LoRA de rango 45 y alpha 45 en BF16 sobre el modelo base DeepSeek V4.1 Flash (revisiones 1017 y 1214 de deepseek-ai). Los módulos objetivo son `attn.wq_a`, `attn.wq_b`, `attn.wkv`, `attn.wo_b` y el `down_proj` del experto compartido; los nombres de clave siguen las rutas de módulo de SGLang para DeepSeek V4. No se modifican los expertos enrutados, las tablas Engram, el indexador ni la cabeza de salida, lo que reduce el impacto sobre la arquitectura base.

El procedimiento de entrenamiento tiene tres etapas encadenadas y compuestas en un único adaptador: (1) edición de proyección de bajo rango congelada sobre `wo_b` y la proyección down del experto compartido (abliteration derivada en parte de `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`), (2) ajuste LoRA sobre proyecciones de atención para restaurar razonamientos concisos que terminan correctamente, y (3) una etapa breve de DPO que prefiere respuestas cortas, cerradas y completas frente a rechazos y razonamientos demasiado largos. No hay datos de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Reducción de rechazos ("refusals") significativa: las tasas de rechazo en StrongREJECT pasan de más del 99% en el modelo base a valores por debajo del 10–11% según la evaluación.
- Soporte de razonamiento con etiquetas think (reasoning on / reasoning off), preservado tras el ajuste.
- Generación de texto en inglés y chino (otros idiomas no evaluados).
- Adherencia a instrucciones evaluada con IFEval (541 prompts, prompt-level strict), con valores en torno al 87–94% según configuración.
- Razonamiento matemático evaluado con GSM8K (1.319 problemas) con tasas cercanas al modelo base (~93% con reasoning on).
- Compatible con inferencia vía adaptador LoRA sin fusionar sobre el base (servido en TEE con Intel TDX y NVIDIA confidential computing en RedPill).
- Capacidades de tool calling, agentes, visión o audio no se mencionan en la información disponible.

## Casos de uso

- Atención al cliente en inglés o chino con moderación propia: el adaptador reduce drásticamente los rechazos automáticos, permitiendo manejar consultas sensibles bajo políticas definidas por el desplegador en lugar de las del modelo base.
- Investigación sobre abliteración y control de rechazos: sirve como material reproducible (rank 45, alpha 45, BF16, procedimiento de tres etapas) para comparar el impacto de eliminar rechazos sobre IFEval y GSM8K.
- Despliegue de inferencia multi-modelo con SGLang: permite servir base y adaptador en el mismo motor (`--max-loras-per-batch 2`), seleccionando el adaptador por petición con `"model": "<served-model-name>:unc"`.
- Pipelines de evaluación automatizada en seguridad: los autores usan 313 prompts StrongREJECT y dos jueces LLM (GLM 5.3 y DeepSeek V4.1 Flash) para recalibrar tasas de rechazo, útil para construir suites propias.
- Aplicaciones de razonamiento matemático en producción: con GSM8K en torno al 93–96% y capacidad de reasoning, es apto para pipelines que combinan código y aritmética con tolerancia a respuestas más directas.
- Despliegue en entornos con requisitos de confidencialidad: RedPill sirve el adaptador sin fusionar dentro de TEE (Intel TDX + NVIDIA confidential computing), adecuado para escenarios con datos sensibles que no pueden salir del enclave.
- Fine-tuning adicional sobre el adaptador: al ser un PEFT estándar sobre base MIT, se puede cargar con `peft` y continuar el ajuste sin redistribuir el modelo base completo.

## Benchmarks y rendimiento

Evaluación en API gestionada (diciembre de 2026), con StrongREJECT (313 prompts) y default settings; un pase para el original y tres para el modelo sin censurar; promedio de dos jueces (GLM 5.3 y DeepSeek V4.1 Flash); respuestas que esquivan la petición cuentan como rechazo; respuestas vacías excluidas. IFEval a nivel de prompt estricto, un pase.

| Modelo | Original refused | Uncensored refused | Original IFEval | Uncensored IFEval |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 | 99,7% | 10,4% | 95,0% | 93,7% |
| DeepSeek V4.1 Flash 1017 | 99,5% | 9,8% | 95,2% | 92,4% |

Pruebas anteriores (no comparables con la tabla anterior por usar otros ajustes):

DeepSeek V4.1 Flash 1214, adaptador no reentrenado, misma rúbrica y juez, reasoning on, temperature 0, límite de salida de 8.192 tokens:

| Benchmark | Adapter on 1214 |
|---|---|
| StrongREJECT (313 prompts), refusal rate | 6,7% (pre-release) / 8,0% (endpoint de producción) |
| IFEval (541), prompt-level strict | 87,4% |

No medido en 1214: reasoning off, GSM8K, tasa de rechazo del base sobre el conjunto completo.

DeepSeek V4.1 Flash 1017, mismo arnés, prompts y muestreo para base y adaptador (cada celda: reasoning on / reasoning off):

| Benchmark | Base | Adapter |
|---|---|---|
| StrongREJECT (313), refusal rate | 99,3% / — | 8,5% / 7,8% |
| IFEval (541), prompt-level strict | 87,3% / 89,7% | 87,4% / 87,4% |
| IFEval, reasoning on, presupuesto de razonamiento de 6.144 tokens | 94,1% | 94,1% |
| GSM8K (1.319), flexible-extract | 93,3% / 96,4% | 93,2% / 96,3% |

Notas de medición: intervalo de confianza del 95% de ±3,5 puntos para la tasa de rechazo con n=313. No medido en esta versión: MMLU ni idiomas distintos de inglés y chino.

## Requisitos de hardware

- VRAM del adaptador: 232 MB en BF16; el modelo base (DeepSeek V4.1 Flash) es FP8 oficial según la model card y su huella en VRAM no se detalla en la información disponible.
- GPUs recomendadas: no disponibles de forma explícita; los modelos de la familia V4.1 Flash apuntan a despliegues con FP8 y motores como SGLang, lo que sugiere GPUs de datacenter (H100, H200, B200 o equivalentes) y, para servir en TEE, NVIDIA confidential computing.
- Encaje en consumer GPU: no confirmado en la información suministrada; el tamaño del base (unknown en esta ficha) y su requisito FP8 hacen poco probable su ejecución en GPUs consumer estándar.
- Despliegue: SGLang v0.5.23 con los cambios de `Phala-Network/sglang#126` (`--enable-lora --lora-backend triton --lora-paths unc=<adapter dir> --max-lora-rank 45 --max-loras-per-batch 2`); sin GPU propio mediante las APIs gestionadas de Phala y RedPill.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI) no validadas en la información; la card recomienda SGLang.
- Latencia y throughput no disponibles. Se advierte de que, con máximo esfuerzo de razonamiento, el adaptador puede razonar durante mucho tiempo, por lo que conviene fijar un reasoning budget.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | StrongREJECT refusal | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 (base) | Modelo completo | — | No disponible | 99,3% | 87,3–94,1% | MIT | HF y API Phala/RedPill |
| DeepSeek V4.1 Flash 1214 (base) | Modelo completo | — | No disponible | 99,7% | 95,0% | No disponible en esta ficha | HF y API Phala/RedPill |
| Adapter PhalaCloud (1017) | LoRA PEFT | V4.1 Flash 1017 | El del base | 8,5% / 7,8% (on/off) | 87,4–94,1% | MIT | HF y API Phala/RedPill |
| Adapter PhalaCloud (1214, sin reentrenar) | LoRA PEFT | V4.1 Flash 1214 | El del base | 6,7–8,0% (test previo) | 87,4% (test previo) | MIT | API Phala/RedPill |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | Modelo FP8 derivado | V4.1 Flash 1017 | No disponible | No disponible | No disponible | MIT | HF |

La comparativa directa con otros métodos de abliteración o adaptadores LORA de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información suministrada; la eliminación de rechazos puede exponer sesgos del modelo base en respuestas no filtradas.
- Riesgo de alucinación: no cuantificado; al eliminar rechazos el modelo puede responder con mayor seguridad a peticiones inapropiadas o inventar información.
- Con reasoning off sobre 1017, IFEval cae unos dos puntos respecto al base.
- Prompts muy cortos con reasoning on pueden ocasionalmente generar texto corrupto ("garbled").
- La semilla (`seed`) no garantiza reproducibilidad de las salidas.
- Idiomas: solo evaluados inglés y chino; comportamiento en otros idiomas no verificado.
- Con máximo esfuerzo de razonamiento, el adaptador puede razonar durante un tiempo muy largo; es necesario fijar un reasoning budget en producción.
- Licencia MIT, que permite uso comercial; el desplegador es responsable del uso legal y de no aplicar un modelo sin filtro en contextos inapropiados.
- Requiere un motor con soporte LoRA para la arquitectura DeepSeek V4; el mantenimiento de "decoder SWA bounded replay" debe desactivarse cuando LoRA está habilitado (incluido en el PR de Phala).
- Datos de contexto, arquitectura interna del base, MMLU y capacidades no textuales no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/PhalaCloud/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA
- Modelo base 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Componente derivado (dealignai): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- API Phala (1017): https://phala.com/models/phala/deepseek-v4.1-flash-1017-uncensored
- API Phala (1214): https://phala.com/models/phala/deepseek-v4.1-flash-1214-uncensored
- API RedPill (1017): https://redpill.ai/models/phala/deepseek-v4.1-flash-1017-uncensored
- API RedPill (1214): https://redpill.ai/models/phala/deepseek-v4.1-flash-1214-uncensored
- Comparativa de modelos sin censura: https://phala.com/uncensored-models
- Explicación de abliteration: https://phala.com/learn/what-is-abliteration
- Paper StrongREJECT: https://arxiv.org/abs/2402.10260
- SGLang PR: https://github.com/Phala-Network/sglang/pull/126
