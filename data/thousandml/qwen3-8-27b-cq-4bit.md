# thousandml/Qwen3.8-27B-CQ-4bit

## Resumen

Qwen3.8-27B-CQ-4bit es una versión cuantizada a 4 bits del modelo Qwen3.8-27B de Alibaba Qwen, publicada por thousandml mediante su técnica propietaria CQ (Calibration-free Quantization). El checkpoint reduce el peso de unos 56 GB en BF16 a 18 GB manteniendo, según el autor, un comportamiento estadísticamente indistinguible del modelo completo en los nueve benchmarks evaluados. La relevancia inmediata está en que permite servir un modelo de 27.000 millones de parámetros en hardware mucho más modesto sin la degradación típica de las cuantizaciones de 4 bits convencionales.

La model card reporta una comparación directa frente a NF4 (bitsandbytes, checkpoint pre-cuantizado de Unsloth) usando lm-evaluation-harness con decodificación greedy y modo thinking desactivado. CQ supera a NF4 en GSM8K (+8,7 puntos, p = 0,0005) y BoolQ (+2,8 puntos, p = 0,02), y no muestra diferencias significativas frente a BF16 en ninguno de los nueve benchmarks con tests de McNemar emparejados.

Junto con la cuantización, el autor introduce GCMP, un sustituto de LoRA para adaptadores de bajo rango (2,9M parámetros entrenables, ~5,8 MB por adaptador frente a 159M/~319 MB de LoRA r=32), con fine-tuning que cabe en una GPU de 24 GB y capacidad de servir cientos de adaptadores sobre la misma base compartiendo lote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.000 millones (el Hub muestra ~2,59 mil millones porque cuenta los tensores empaquetados a 4 bits) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con CQ (Calibration-free Quantization); sin datos de calibración |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado 4-bit) |
| Tamano del checkpoint | 18 GB (frente a ~56 GB en BF16) |
| Modelo base | Qwen/Qwen3.8-27B |
| Fine-tuning | GCMP (adaptadores de ~5,8 MB) |
| Servido | vLLM con `--quantization cq`; pipeline parallelism sí, tensor parallelism no |

## Arquitectura y entrenamiento

La información disponible describe el proceso de cuantización, no el entrenamiento del modelo base. El checkpoint parte de Qwen3.8-27B en BF16 y se comprime a 4 bits mediante CQ, una técnica que, según el autor, no requiere datos de calibración (a diferencia de GPTQ o AWQ, que necesitan un conjunto de calibración). El resultado se empaqueta en tensores de almacenamiento 4-bit dentro de safetensors, lo que explica la discrepancia entre el recuento de parámetros que muestra el Hub (~2,59B) y el tamaño real del modelo (27B).

La innovación técnica destacable es GCMP, presentada como reemplazo de LoRA. Los adaptadores GCMP tienen 2,9M parámetros entrenables (~5,8 MB en BF16) frente a los 159M (~319 MB) de LoRA r=32, y se entrenan sobre la base cuantizada con el trainer Training Factory. El sistema de servido permite cargar varios adaptadores con nombre y agrupar en un mismo lote peticiones dirigidas a adaptadores distintos, manteniendo el mismo rendimiento que con un único adaptador. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, evaluados en MMLU (84,0), ARC-Challenge (59,8), HellaSwag (73,5) y WinoGrande (78,0).
- Razonamiento matemático: GSM8K 65,0 en la base cuantizada, que sube a 82,7 tras fine-tuning con GCMP.
- Seguimiento de instrucciones: IFEval 82,0.
- Comprensión lectora y respuesta a preguntas: SQuAD 74,6, BoolQ 88,0.
- Veracidad: TruthfulQA MC2 53,7.
- Modo thinking: la evaluación se hizo con thinking desactivado, lo que implica que el modelo base expone un modo de razonamiento extendido (etiquetas think), aunque no se detallan sus parámetros.
- Fine-tuning eficiente en parámetros con GCMP sobre la base cuantizada.
- Servido multi-adaptador con enrutado por nombre y batching compartido.
- API compatible con OpenAI en vLLM.
- Soporte de tool calling, capacidades de agente y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un LLM de 27B en infraestructura limitada: el checkpoint de 18 GB permite servir el modelo en una sola GPU de 24 GB o en dos de 16 GB con pipeline parallelism, algo inviable con el BF16 de 56 GB.
- Fine-tuning por dominio en una única GPU de 24 GB: con GCMP el pico de memoria es de 22 GiB, de modo que un equipo con una RTX 4090 puede entrenar adaptadores especializados (soporte, SQL, documentación interna) sin clúster.
- Servicio multi-tenant con adaptadores por cliente: la posibilidad de cargar cientos de adaptadores sobre la misma base y agrupar peticiones de distintos adaptadores en un mismo lote permite ofrecer modelos personalizados por cliente sin multiplicar el coste de GPU.
- Asistente de atención al cliente con contexto largo: la ventana de contexto no está documentada, pero un modelo de 27B con MMLU de 84 es adecuado para conversaciones multi-turno y consulta de documentación; conviene verificar la longitud de contexto real antes de diseñar el pipeline.
- Generación y revisión de código en pipelines internos: el modelo mantiene IFEval en 82,0 y puede servirse tras una API compatible con OpenAI para integrarse en herramientas de CI o asistentes de IDE.
- Razonamiento matemático y análisis cuantitativo: con GSM8K en 65,0 en la base y 82,7 tras fine-tuning con GCMP, es viable para resolución de problemas aritméticos y extracción de datos estructurados.
- Investigación sobre cuantización: el checkpoint sirve como referencia reproducible para comparar CQ frente a NF4 y BF16 con el mismo harness y la misma configuración de decodificación.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness, decodificación greedy, thinking off. Tamaños de muestra: GSM8K 300, IFEval 200, SQuAD/ARC-C/WinoGrande/BoolQ 500, HellaSwag 1.000, MMLU 1.140, TruthfulQA MC2 817.

| Benchmark | BF16 | CQ 4-bit (este) | NF4 4-bit |
|---|---:|---:|---:|
| GSM8K | 68,3 | 65,0 | 56,3 |
| IFEval | 80,5 | 82,0 | 82,5 |
| SQuAD | 74,6 | 74,6 | 71,6 |
| ARC-Challenge | 58,8 | 59,8 | 58,2 |
| BoolQ | 87,4 | 88,0 | 85,2 |
| MMLU | 83,9 | 84,0 | 83,9 |
| HellaSwag | 73,7 | 73,5 | 73,6 |
| WinoGrande | 75,8 | 78,0 | 77,0 |
| TruthfulQA MC2 | 54,2 | 53,7 | 55,0 |

Fidelidad respecto a BF16 en WikiText-2:

| Métrica | CQ 4-bit | NF4 |
|---|---:|---:|
| Tamano del checkpoint | 18 GB | 22,4 GB |
| Divergencia KL media (menor mejor) | 0,0282 | 0,0330 |
| Divergencia KL percentil 99 (menor mejor) | 0,976 | 1,181 |
| Acuerdo top-1 con BF16 (mayor mejor) | 92,42% | 91,95% |

Resultados tras fine-tuning con GCMP (Alpaca, 500 pasos, batch 2 × acumulación 4, longitud 512, LR 2e-5, seed 42):

| Benchmark | CQ base | CQ + GCMP | NF4 + GCMP | BF16 + GCMP |
|---|---:|---:|---:|---:|
| GSM8K | 65,0 | 82,7 | 83,3 | 89,0 |
| IFEval | 82,0 | 79,0 | 84,0 | 81,5 |
| SQuAD | 74,6 | 75,6 | 75,6 | 76,0 |
| ARC-Challenge | 59,8 | 62,0 | 61,8 | 61,8 |
| HellaSwag | 73,5 | 73,1 | 73,3 | 73,8 |
| WinoGrande | 78,0 | 77,2 | 76,8 | 76,0 |
| BoolQ | 88,0 | 90,4 | 87,8 | 89,2 |
| MMLU | 84,0 | 84,0 | 83,7 | 84,6 |
| TruthfulQA MC2 | 53,7 | 52,7 | 52,2 | 51,4 |
| Held-out answer loss (menor mejor) | 1,669 | 1,503 | 1,458 | 1,471 |

Significación estadística reportada: CQ frente a BF16 sin diferencias significativas en ningún benchmark; NF4 frente a BF16 con -12,0 en GSM8K (p = 3e-6) y -3,0 en SQuAD (p = 0,049); CQ frente a NF4 con +8,7 en GSM8K (p = 0,0005) y +2,8 en BoolQ (p = 0,02). Con estos tamaños de muestra se detectan diferencias de ~5 puntos, no de 1 punto. Tras fine-tuning, ambas bases de 4 bits quedan ~6 puntos por debajo de BF16 + GCMP en GSM8K (p ≈ 0,01), de modo que la ventaja de CQ sobre NF4 como base no se mantiene después del ajuste.

## Requisitos de hardware

- VRAM de inferencia: el checkpoint ocupa 18 GB en disco; se necesita margen adicional para caché KV y activaciones. Como referencia, el fine-tuning con GCMP alcanza un pico de 22 GiB.
- GPU recomendadas: A100 40/80 GB y H100 para producción con concurrencia alta; L40S 48 GB como alternativa equilibrada.
- Consumer GPU: cabe en una RTX 4090 (24 GB) para inferencia y también para fine-tuning con GCMP; en GPUs de 16 GB requiere reparto entre varias tarjetas con pipeline parallelism.
- Despliegue: vLLM con `--quantization cq` (imagen Docker `thousandml/cq:4bit-main` o Training Factory instalado). Soporta pipeline parallelism, no tensor parallelism.
- Windows: con WSL2 debe añadirse `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Multi-adaptador: `CQ_GCMP_ADAPTERS` permite servir varios adaptadores con el mismo rendimiento que uno solo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | GSM8K | MMLU | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen3.8-27B-CQ-4bit | 27B | CQ 4-bit | 18 GB | 65,0 | 84,0 | Apache 2.0 |
| Qwen3.8-27B NF4 (Unsloth) | 27B | NF4 4-bit | 22,4 GB | 56,3 | 83,9 | Apache 2.0 (base) |
| Qwen3.8-27B BF16 | 27B | ninguna | ~56 GB | 68,3 | 83,9 | Apache 2.0 |

Frente a alternativas de otros fabricantes en el rango de 24-32B (por ejemplo, variantes cuantizadas de Llama o Mistral de tamaño comparable), no hay datos en la información proporcionada para establecer una comparación de rendimiento. La ventaja documentada de CQ se limita a la comparación interna con NF4 y BF16 sobre el mismo modelo base.

## Limitaciones y advertencias

- La ventaja de CQ sobre NF4 desaparece tras el fine-tuning con GCMP: ambas bases de 4 bits quedan ~6 puntos por debajo de BF16 en GSM8K. Para flujos que requieran ajuste fino intensivo, valorar BF16.
- El recuento de parámetros del Hub (~2,59B) es engañoso; herramientas que lo lean automáticamente pueden dimensionar mal la infraestructura.
- No hay tensor parallelism en vLLM para CQ: el escalado horizontal se limita a pipeline parallelism o a réplicas.
- La evaluación se hizo con thinking desactivado y decodificación greedy; el rendimiento en modo thinking o con sampling no está documentado.
- Los benchmarks tienen tamaños de muestra moderados (300-1.140 preguntas); diferencias por debajo de ~5 puntos no son detectables.
- No se documentan sesgos conocidos, comportamiento multilingüe, riesgo de alucinación específico ni longitud de contexto. TruthfulQA MC2 de 53,7 indica margen de mejora en veracidad.
- El ajuste con GCMP se entrenó sobre Alpaca durante 500 pasos; los resultados pueden no generalizar a otros datasets o hiperparámetros.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los términos del modelo original de Qwen para uso comercial a gran escala.
- La técnica CQ y el formato GCMP son propietarios de thousandml; la dependencia de su plugin de vLLM y de Training Factory introduce riesgo de proveedor.
- El modelo se publicó en agosto de 2026 y se actualizó en diciembre de 2026; con 454 descargas y 2 likes, la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen3.8-27B-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Resultados de GCMP en Training Factory: https://github.com/thousandml/training-factory#results
- Imagen Docker: docker.io/thousandml/cq:4bit-main
