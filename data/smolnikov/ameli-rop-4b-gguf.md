# smolnikov/Ameli-ROP-4B-GGUF

## Resumen

Ameli-ROP-4B v1.0 (GGUF) es un modelo especializado de auditoría de calidad de llamadas de ventas B2B en ruso, desarrollado por Smolnikov Research sobre la base de Ameli-4B v1.0.1-soup. Su función concreta es recibir la transcripción de un diálogo manager-cliente y devolver una scorecard JSON estricta con tipo de objeción, checklist con evaluación 0/1 por ítem, citas literales de evidencia, puntuación total, tier y acciones de coaching en ruso.

El modelo conserva los 15 tensores Native MTP del modelo base y se distribuye en cuantizaciones GGUF Q8_0 (4,61 GB) y Q4_K_M (2,88 GB), además de dos proyectores de visión (Q8_0 y BF16). Con 4.326.350.848 parámetros y licencia Apache-2.0, está pensado para despliegues en llama.cpp con salida estructurada JSON y bajo requisito de hardware.

Es relevante ahora porque combina una tarea de negocio muy acotada (scoring estructurado de llamadas) con métricas de fiabilidad publicadas sobre un conjunto OOD de 180 diálogos sintéticos, mostrando saltos muy grandes frente al modelo base sin ajuste (por ejemplo, 99,44 % de JSON válido frente a 96,67 %, y 99,44 % de key_recall frente a 21,48 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Native MTP (15 tensores MTP preservados); no se detalla si es densa o híbrida SSM |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el quickstart oficial; evaluado con ventana de 49.152 en benchmarks de retención general |
| Tipos de cuantizacion | GGUF Q8_0 (recomendada) y Q4_K_M (compacta) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores de visión en gguf (mmproj Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Ameli-4B v1.0.1-soup, un modelo de 4B parámetros con Native MTP (multi-token prediction) cuyos 15 tensores asociados se conservan en esta versión ajustada. La cuantización Q4_K_M emplea imatrix y mantiene embed/out/ssm en Q6_K, además de los 15 tensores Native MTP. No se especifica en la información disponible la arquitectura interna exacta (densa, MoE o híbrida SSM), aunque la mención a tensores «ssm» en la cuantización sugiere componentes tipo state space.

El ajuste se realizó exclusivamente con diálogos B2B sintéticos anonimizados: 1.019 ejemplos de entrenamiento y 180 de evaluación OOD con industrias, empresas ficticias y temáticas disjuntas. El autor declara «Dataset Auditor: ACCEPT», con 0 solapamiento entre splits y 0 llamadas reales o datos personales. No se informa del número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO. La evaluación se ejecutó en llama-server con `--reasoning-format deepseek`, temperature 0.0 y max_tokens 2048.

## Capacidades

- Auditoría estructurada de llamadas de ventas B2B en ruso con salida JSON estricta.
- Detección de tipo de objeción del cliente (`objection_type`).
- Evaluación por ítems de checklist con valores 0/1 y cita literal de evidencia (`evidence_quote`).
- Cálculo autoregresivo de `score_total`, `score_max`, `score_pct` y `tier` tras la checklist, para consistencia aritmética.
- Generación de `missed_criteria` y `coaching_actions` en ruso.
- Soporte de modo razonamiento mediante etiquetas think y `--reasoning-format deepseek`.
- Decodificación especulativa con Native MTP (`--spec-type draft-mtp`, `--spec-draft-n-max 3`).
- Retención general de instrucciones (IFEval, IFBench) y generación de código (HumanEval/HumanEval+).
- Proyectores de visión incluidos (mmproj Q8_0 y BF16), aunque la model card no documenta tareas de visión concretas.
- Soporte de etiquetas de agente y structured-output según los tags del repositorio; no se documenta tool calling explícito.

## Casos de uso

- Auditoría de calidad de llamadas de venta B2B en ruso: se pasa la transcripción y el modelo devuelve scorecard JSON con checklist y score, apta para alimentar dashboards de KPI con validación posterior.
- Control de objeciones en equipos comerciales: el campo `objection_type` permite clasificar sistemáticamente las objeciones de clientes para análisis agregado y formación.
- Coaching automatizado de comerciales: `missed_criteria` y `coaching_actions` generan recomendaciones accionables en ruso que pueden entregarse al manager o al propio comercial.
- Evaluación de formación y simulaciones: dado que se entrenó con diálogos sintéticos, encaja en entornos de práctica y certificación con rúbricas fijas.
- Procesamiento por lotes en llama.cpp: con 4,61 GB en Q8_0 y modo servidor puede servir cientos de transcripciones en paralelo (`-np 4`), integrable en pipelines de análisis post-llamada.
- Cumplimiento y trazabilidad: cada ítem de checklist incluye una cita literal del transcript, lo que facilita revisiones humanas y auditorías de las decisiones del modelo.
- Detección de incumplimientos en guiones de venta: el checklist 0/1 permite marcar de forma binaria qué pasos obligatorios se omitieron en cada conversación.

## Benchmarks y rendimiento

Evaluación OOD retenida (`n = 180`, industrias disjuntas, `temp = 0.0`) en llama-server:

| Modelo / cuantización | Tamaño | json_valid | key_recall | obj_match | checklist_acc | arith_ok | score_exact | tier_match |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ameli-ROP-4B v1.0 Q8_0 (recomendada) | 4,61 GB | 99,44 % | 99,44 % | 99,44 % | 89,58 % | 94,44 % | 81,11 % | 87,78 % |
| Ameli-ROP-4B v1.0 Q4_K_M | 2,88 GB | 98,89 % | 97,04 % | 95,00 % | 81,60 % | 80,00 % | 61,11 % | 83,33 % |
| Ameli-4B v1.0.1-soup Q4_K_M (base sin ajuste) | 2,88 GB | 96,67 % | 21,48 % | 0,00 % | 0,00 % | 0,00 % | 13,33 % | 0,00 % |

Retención general (Kaggle 2x T4, llama-server, `-c 49152 -np 4 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek`, `temperature=0.0`):

| Modelo / cuantización | IFEval prompt-strict (loose) | IFEval inst-strict (loose) | IFBench prompt-strict (loose) | IFBench inst-strict | HumanEval / HumanEval+ |
|---|---:|---:|---:|---:|---:|
| Ameli-ROP-4B v1.0 Q8_0 | 75,23 % (78,19 %) | 80,82 % (83,09 %) | 26,00 % (29,00 %) | 27,33 % | 78,0 % / 73,2 % |
| Ameli-ROP-4B v1.0 Q4_K_M | 70,98 % (73,75 %) | 77,94 % (80,22 %) | 23,67 % (26,00 %) | 24,71 % | 75,6 % / 72,6 % |
| Ameli-4B v1.0.1-soup Q4_K_M (base) | 73,01 % | no disponible | 22,33 % | no disponible | 78,7 % / 72,0 % |

## Requisitos de hardware

- VRAM estimada: ~4,61 GB para Q8_0 y ~2,88 GB para Q4_K_M, más overhead de contexto KV (con `-ctk q8_0 -ctv q8_0` y 32k de contexto el consumo adicional es moderado).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090). Con Q4_K_M y contexto reducido puede encajar en GPU de 6 GB.
- GPU recomendadas: RTX 4090 o L40S para mayor throughput; A100/H100 no son necesarias para el tamaño del modelo. La model card reporta evaluación en Kaggle con 2x T4.
- Opciones de despliegue: llama.cpp / llama-server (flujo oficial validado), Ollama y otros servidores compatibles con GGUF; el repositorio se marca como `endpoints_compatible`. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles de forma explícita; la model card menciona uso de decodificación especulativa Native MTP (`--spec-draft-n-max 3`) y `-np 4` en evaluación, y tiempo medio de razonamiento `avg_rc` de 5631,0 en Q8_0 y 5820,2 en Q4_K_M durante IFBench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Idioma | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Ameli-ROP-4B v1.0 (GGUF) | 4,33 B | hasta 32.768 en quickstart | Scoring de llamadas de venta B2B con JSON estricto | Ruso | Apache-2.0 | GGUF Q8_0 / Q4_K_M en HF |
| Ameli-4B v1.0.1-soup (Q4_K_M) | ~4 B | no disponible | Modelo base generalista | Ruso (multilingüe no documentado) | Apache-2.0 | GGUF en HF |
| Alternativas generalistas de ~4B (p. ej., Qwen, Llama) | ~4 B | variable | Chat, código, instrucciones generales | Multilingüe | variable | amplia |

No se dispone de datos de benchmarks de terceros comparables en el mismo dominio (scoring de llamadas B2B en ruso) en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: rinde de forma óptima solo como auditor de llamadas de venta B2B en ruso; su uso como modelo generalista puede ser inferior a modelos base del mismo tamaño.
- Idioma único: la model card solo declara ruso; no hay garantía de calidad en castellano, inglés u otros idiomas.
- Entrenamiento 100 % sintético: los diálogos son ficticios y pueden no cubrir la variabilidad, acentos o jergas de llamadas reales; el rendimiento en producción puede diferir del OOD reportado.
- Riesgo de alucinación en `evidence_quote`: aunque se pide cita literal, no hay métrica publicada que verifique la exactitud de la cita; conviene validarla contra la transcripción.
- Fiabilidad aritmética no perfecta: `arith_ok` es 94,44 % en Q8_0 y 80,00 % en Q4_K_M; se recomienda recalcular `score_total` en post-procesado para KPI o facturación.
- Diferencia marcada entre cuantizaciones: Q4_K_M reduce score_exact de 81,11 % a 61,11 %; para producción se recomienda Q8_0.
- Riesgo de JSON inválido residual (~0,56 % en Q8_0): debe haber validación y reintento en el pipeline.
- Licencia Apache-2.0 sin restricción comercial aparente; revisar NOTICE para atribución al autor y al modelo base.
- Sesgos no evaluados: la model card no documenta análisis de sesgo por género, edad o sector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-ROP-4B-GGUF
- Modelo base: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Ameli Model Hub: https://huggingface.co/smolnikov/ameli
- Colección Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Informe de evaluación: benchmarks_rop.json (referenciado en el repositorio del modelo)
- Sumas de verificación: sha256sums.txt (referenciado en el repositorio del modelo)
- Licencia y avisos: LICENSE y NOTICE (referenciados en el repositorio del modelo)
