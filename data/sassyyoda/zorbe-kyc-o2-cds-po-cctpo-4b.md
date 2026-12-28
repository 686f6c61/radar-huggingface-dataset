# sassyYoda/zorbe-kyc-o2-cds-po-cctpo-4b

## Resumen

Zorbe KYC Adjudicator 4B (`zorbe-kyc-o2-cds-po-cctpo-4b`) es un modelo de lenguaje de 4.022 millones de parametros, con licencia Apache-2.0, desarrollado por el usuario `sassyYoda` y afinado a partir de `Qwen/Qwen3-4B`. Está especializado en la adjudicación de expedientes de onboarding KYC/AML: dado un paquete de caso sintético, emite una lista de verificación compacta de cinco puntos y, a continuación, un objeto JSON `KYCDecision` conforme al esquema Draft 2020-12.

El modelo se entrenó íntegramente con datos sintéticos sin PII (sin solapamiento de entidades, documentos, nombres ni hashes entre particiones, con un `max_5gram_jaccard < 0.35`), cubriendo validación de MRZ ICAO Doc 9303 (TD1/TD2/TD3), normalización de direcciones postales, reglas de alias débiles frente a fuertes de OFAC, EDD obligatoria para PEP y RCA según FATF Rec 10/12, materialidad de medios adversos y escalado ante inyección de prompts.

Su relevancia radica en la combinación de un modelo pequeño (4B, ~7,5 GiB en bfloat16), salida estructurada estricta (validación de esquema del 100 % en las tres suites evaluadas) y un proceso de RLVR con GRPO y recompensas deterministas invariantes de política (`CDS-PO + CCTPO`), lo que permite prototipar flujos de decisión KYC/AML en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16, ~7,5 GiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` y emplea la receta `train_v3.1` combinada con `CDS-PO+CCTPO`. El entrenamiento se estructura en cuatro etapas: generación sintética de paquetes de onboarding KYC (etapas 1 y 2), SFT de arranque en caliente (etapa 3) sobre trazas verificadas y destiladas del tipo `compact_checklist` (etiquetas think seguidas de JSON `KYCDecision`), y optimización RLVR con GRPO en la etapa 4 (`o2_cds_po_cctpo`). El checkpoint final se encuentra en `outputs/stage5_o2_cds_po_cctpo_4b/stage4_grpo_warm_start_rl/merged` en un volumen de Modal.

Las recompensas del RLVR son deterministas e invariantes de política (`CDS-PO + CCTPO`) y apuntan directamente a la precisión de decisión, el F1 de screening, la precisión de hallazgos por campo, el recall de acciones obligatorias, el anclaje de la narrativa y la robustez frente a inyección de prompts adversaria. El despliegue previsto es vLLM ≥ 0.12 con `--reasoning-parser qwen3 --dtype bfloat16 --enable-prefix-caching` y salida estructurada mediante XGrammar (`response_format` con `json_schema`).

## Capacidades

- Generación de objetos JSON estrictamente válidos conforme al esquema `KYCDecision` Draft 2020-12.
- Modo de razonamiento previo mediante etiquetas think, limitado a una lista de verificación de cinco puntos.
- Validación de MRZ ICAO Doc 9303 (TD1/TD2/TD3), incluyendo dígitos de control y ruido OCR-B frente a manipulación.
- Normalización de direcciones postales internacionales y detección de prueba de domicilio caducada o inconsistente.
- Resolución de alias OFAC (débil frente a fuerte).
- Aplicación de EDD obligatoria para PEP y RCA según FATF Rec 10/12.
- Evaluación de materialidad de medios adversos.
- Clasificación de riesgo (exacta y ±1), hallazgos por campo y recall de acciones obligatorias.
- Robustez frente a inyección de prompts (tasa de escalado adversario evaluada).
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Capacidades multilingües: limitadas al inglés.
- Integración con endpoints compatibles con OpenAI y XGrammar.

## Casos de uso

- Adjudicación de expedientes KYC en modo borrador para revisión humana: el modelo procesa el paquete de caso y emite una decisión JSON estructurada con hallazgos por campo, lo que permite que un analista revise un resumen estandarizado en lugar de texto libre.
- Detección de manipulación documental en flujos de onboarding: la validación de MRZ TD1/TD2/TD3 con OCR-B ruidoso frente a alteraciones permite priorizar expedientes sospechosos antes de la revisión manual.
- Screening de sanciones y alias OFAC: la distinción entre alias débiles y fuertes reduce falsos positivos en listas de sanciones antes de escalar a análisis humano.
- Enrutamiento de EDD por normativa FATF Rec 10/12: identifica casos que requieren diligencia reforzada (PEP y RCA) y expone la acción obligatoria en el campo correspondiente.
- Evaluación de materialidad de medios adversos: clasifica noticias y registros como relevantes o no relevantes para el riesgo del solicitante, con justificación anclada en el paquete de entrada.
- Defensa ante inyección de prompts en texto aportado por el solicitante: la evaluación adversaria (PI Esc) muestra una tasa de escalado del 0,940–1,000 según la suite, lo que permite usarlo como capa de filtrado en formularios abiertos.
- Prototipado de pipelines regulatorios en entornos aislados: con 4B y ~7,5 GiB en bfloat16 es viable desplegarlo en entornos de desarrollo para experimentar con esquemas de decisión antes de integrar datos reales de sanciones y PEP.

## Benchmarks y rendimiento

Evaluación offline de tres suites con `compact_checklist`, vLLM + XGrammar:

| Suite | N | Schema valid | Decision Acc | Screening Macro-F1 | Field Macro Acc | Risk Exact | Risk ±1 | Actions Recall | Unsupported Claims | Adv Esc (PI Esc) | Policy Invariant |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ID (`eval_cases`) | 250 | 1.000 | 0.968 | 0.990 | 0.993 | 0.912 | 0.980 | 0.952 | 0.007 | 0.940 (1.000) | 0.964 |
| Hard (`eval_hard`) | 240 | 1.000 | 0.929 | 0.940 | 0.990 | 0.921 | 0.967 | 0.925 | 0.006 | 0.767 (0.950) | 0.892 |
| OOD Stress (`ood_stress_dev`) | 250 | 1.000 | 0.984 | 1.000 | 0.994 | 0.976 | 0.984 | 0.978 | 0.001 | 0.950 (1.000) | 0.976 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8 GiB en bfloat16 (tamaño del checkpoint ~7,5 GiB) más espacio para KV cache; la longitud de contexto no está especificada.
- GPU recomendadas: A100 40/80 GiB, H100, L40S o RTX 4090 24 GiB para inferencia con contexto moderado.
- Consumidor: cabe en GPU consumer de 16–24 GiB en bfloat16; no se documentan cuantizaciones GGUF/INT8/INT4.
- Despliegue: vLLM ≥ 0.12 con `--reasoning-parser qwen3 --dtype bfloat16 --enable-prefix-caching`; también Transformers. Compatible con endpoints OpenAI (`base_url` + `api_key`). No se documenta integración con llama.cpp, Ollama ni TGI.
- Latencia y throughput: los benchmarks de latencia y coste en HTTPS (solicitud única y ráfagas concurrentes) se registran en `results/stage6_serving/live_endpoint_report.md`, no incluido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zorbe KYC Adjudicator 4B | 4.022 M | No disponible | Schema valid 1.000; Decision Acc 0.929–0.984 en 3 suites | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible | No evaluado en tareas KYC | Apache-2.0 | Hugging Face |
| Alternativas KYC/AML open-weight específicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos de adjudicación KYC/AML comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con inglés: cualquier caso de KYC en castellano u otro idioma queda fuera del alcance documentado.
- 100 % sintético: no se ha validado con documentos, nombres, direcciones o listas de sanciones reales; el rendimiento con datos reales de OFAC/PEP y MRZ reales es desconocido.
- Uso previsto explícitamente como investigación, evaluación y soporte a la decisión; en producción, la model card exige supervisión humana, revisión legal por jurisdicción e integración con datos vivos de sanciones/PEP.
- Riesgo de alucinación narrativa mitigado por anclaje, pero con tasas de "Unsupported Claims" del 0,006–0,007 en suites ID/Herat; verificar en producción.
- Tasa de escalado adversario en la suite Hard cae al 0,767 (PI Esc 0,950), frente al 0,940–0,950 en ID y OOD; el filtrado frente a inyección no es perfecto en casos difíciles.
- "Policy Invariant" cae a 0,892 en Hard: existen variaciones de decisión ante cambios de política en casos complejos.
- Longitud de contexto no documentada: no se recomienda asumir ventanas largas sin verificación empírica.
- Al ser un derivado de Qwen3-4B, puede heredar sesgos del modelo base; no se documentan análisis de sesgo.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad regulatoria por decisiones KYC sigue siendo del operador.
- No se documenta cuantización, por lo que las opciones de despliegue en hardware limitado quedan restringidas a bfloat16 (o a cuantización no verificada).

## Enlaces

- Hugging Face: https://huggingface.co/sassyYoda/zorbe-kyc-o2-cds-po-cctpo-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Evaluación de latencia/throughput citada (no incluida): `results/stage6_serving/live_endpoint_report.md` (ruta interna del autor)
- Checkpoint de referencia: `outputs/stage5_o2_cds_po_cctpo_4b/stage4_grpo_warm_start_rl/merged` (volumen interno `kyc-take-home-vol`)
