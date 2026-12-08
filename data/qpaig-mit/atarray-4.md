# qpaig-mit/AtArray-4

## Resumen

AtArray-4 es un adaptador LoRA de razonamiento científico multimodal publicado por el grupo QPAIG del MIT (qpaig-mit) sobre el modelo base thinkingmachines/Inkling-2-Mini. Está especializado en computación cuántica de átomos neutros, física AMO (atomic, molecular and optical), control óptimo de Rydberg, arrays de qubits dinámicamente programables por zonas (DPQA) y uso de herramientas verificables en múltiples turnos. Se distribuye con licencia Apache-2.0 y pesos en formato safetensors compatibles con PEFT.

El modelo no es un LLM completo, sino un adaptador que modifica el comportamiento del modelo base para tareas de física experimental y razonamiento cuantitativo. El repositorio ocupa 0,6 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo base. Está entrenado exclusivamente en inglés y su pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto.

Su relevancia radica en el protocolo de evaluación: selección de checkpoint bloqueada en el split de desarrollo antes de una evaluación ciega única sobre un locked_test, con métricas reportadas por suite y análisis de significación estadística (McNemar). Esto lo convierte en un caso poco habitual de adaptador científico con trazabilidad metodológica completa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

AtArray-4 es un adaptador LoRA entrenado sobre el checkpoint `b85c3cfa615fc413cc9af3379f491b963f3b586a` de thinkingmachines/Inkling-2-Mini, un modelo multimodal image-text-to-text. El adaptador añade capacidades de razonamiento científico especializado sin reentrenar el modelo base completo, lo que reduce el coste computacional y permite distribuir únicamente los pesos del adaptador (0,6 GB).

El entrenamiento se organiza en varias etapas: Stage 2A de SFT (v4_sft_warm_v3_r128, 560 pasos), Stage 2B de GRPO multimodal (75 pasos, KL=0,08) combinado con QR-SVD SWA sobre los checkpoints 40, 50 y 60, Stage 2C de SFT-Heal (v4_sft_v2_heal, paso 80) y Stage 2C de GRPO multimodal (v4_mm_grpo_kl08_v2_p2, paso acumulado 50, KL=0,08). El checkpoint final seleccionado es `v4c_s45`. Se evaluaron 8 candidatos estrictamente sobre el split `dev`, con una puntuación Macro-16 de 42,60 % de precisión y 0,478 de recompensa media. La innovación metodológica destacable es el protocolo de selección ciega: la elección de checkpoint se congeló en `dev` antes de ejecutar una única evaluación `locked_test`, y los diagnósticos del piloto RealVision-30 se marcaron como PILOT_UNVERIFIED y se excluyeron de los agregados oficiales.

## Capacidades

- Razonamiento científico multimodal: procesa entradas de imagen y texto para resolver problemas de física y computación cuántica.
- Computación cuántica de átomos neutros: preguntas sobre arrays de átomos, pinzas ópticas y arquitecturas DPQA.
- Física AMO y control óptimo de Rydberg: diseño de pulsos y sistemas abiertos.
- Uso de herramientas verificables en múltiples turnos: `run_python`, `search_arxiv_bm25` e `inspect_figure_crop`.
- Razonamiento agéntico de hasta 6 turnos con llamadas a herramientas encadenadas.
- Inspección de figuras científicas mediante recorte y análisis de imágenes.
- Capacidades multilingües: limitadas al inglés.
- No se documentan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de investigación en computación cuántica de átomos neutros: el adaptador responde preguntas sobre arquitecturas DPQA y control de arrays, apoyándose en `search_arxiv_bm25` para recuperar literatura y en `run_python` para verificar cálculos numéricos.
- Verificación de cálculos de control óptimo de Rydberg: el modelo puede ejecutar código Python para comprobar soluciones de pulsos y comparar resultados con los valores esperados en el suite `pulse_opensys_v2`.
- Análisis de figuras de artículos científicos: mediante `inspect_figure_crop`, el adaptador recorta y examina regiones de figuras para extraer datos experimentales o diagramas de niveles.
- Revisión de problemas de física a nivel de posgrado: los suites `gpqa_hard_v2`, `v3` y `v4` muestran mejoras de entre 13 y 30 puntos porcentuales frente al modelo base, lo que lo hace útil como tutor o evaluador en entornos académicos.
- Automatización de flujos agénticos de laboratorio: con razonamiento de 6 turnos y tool calling, puede encadenar consultas a arXiv, ejecución de código y análisis de imágenes en un solo pipeline.
- Filtrado y clasificación de literatura científica: el suite `retention_60` alcanza el 100 % de precisión, lo que sugiere utilidad para tareas de retención y selección de información en dominios especializados.
- Generación de hipótesis en sistemas cuánticos abiertos: el suite `novelsim_24` pasa de 0 % a 33,3 % de precisión en modo single-shot, indicando capacidad para razonar sobre simulaciones novedosas.

## Benchmarks y rendimiento

Resultados del `locked_test` ciego comparando el modelo base con AtArray-4:

| Split / agregado | Suites | Prec. base | Prec. AtArray-4 | Delta prec. | Rew. base | Rew. AtArray-4 | Delta rew. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Macro-10 single-shot | 10 | 29,43 % | 42,70 % | +13,27 pp | 0,308 | 0,474 | +0,165 |
| Macro-6 agéntico 6 turnos | 6 | 48,61 % | 45,56 % | -3,06 pp | 0,561 | 0,516 | -0,046 |
| Macro-16 combinado | 16 | 36,62 % | 43,77 % | +7,15 pp | 0,403 | 0,489 | +0,086 |

Resultados por suite single-shot:

| Suite | N | Prec. base | Prec. AtArray-4 | Delta prec. (IC 95 %) | McNemar (p) | Rew. base | Rew. AtArray-4 |
|---|---:|---:|---:|---|---:|---:|---:|
| dpqa_hard_v2 | 20 | 0,0 % | 0,0 % | +0,0 | +0/-0 (1,000) | 0,000 | 0,261 |
| gpqa_hard_v2 | 20 | 15,0 % | 45,0 % | +30,0 [+5,0, +55,0] | +7/-1 (0,070) | 0,150 | 0,450 |
| gpqa_hard_v3 | 10 | 50,0 % | 70,0 % | +20,0 [-30,0, +60,0] | +4/-2 (0,688) | 0,500 | 0,700 |
| gpqa_hard_v4 | 30 | 53,3 % | 66,7 % | +13,3 [+3,3, +26,7] | +4/-0 (0,125) | 0,533 | 0,667 |
| hard_30 | 15 | 13,3 % | 20,0 % | +6,7 [+0,0, +20,0] | +1/-0 (1,000) | 0,133 | 0,236 |
| hard_stresstest_40 | 40 | 0,0 % | 0,0 % | +0,0 | +0/-0 (1,000) | 0,000 | 0,020 |
| novelsim_24 | 12 | 0,0 % | 33,3 % | +33,3 [+8,3, +58,3] | +4/-0 (0,125) | 0,000 | 0,333 |
| pulse_opensys_v2 | 20 | 20,0 % | 20,0 % | +0,0 | +0/-0 (1,000) | 0,279 | 0,308 |
| retention_60 | 30 | 96,7 % | 100,0 % | +3,3 [+0,0, +10,0] | +1/-0 (1,000) | 0,967 | 1,000 |
| vision_100 | 50 | 46,0 % | 72,0 % | +26,0 [+8,0, +44,0] | +19/-6 (0,015) | 0,519 | 0,760 |

Resultados por suite agéntica de 6 turnos:

| Suite | N | Prec. base | Prec. AtArray-4 | Delta prec. (IC 95 %) | Rew. base | Rew. AtArray-4 |
|---|---:|---:|---:|---|---:|---:|
| agentic_skills_40 | 20 | 65,0 % | 70,0 % | +5,0 [-10,0, +20,0] | 0,748 | 0,738 |
| dpqa_hard_v2 | 20 | 0,0 % | 0,0 % | +0,0 | 0,150 | 0,258 |
| hard_30 | 15 | 20,0 % | 13,3 % | -6,7 [-26,7, +13,3] | 0,200 | 0,146 |
| novelsim_24 | 12 | 91,7 % | 75,0 % | -16,7 [-41,7, +0,0] | 0,917 | 0,750 |
| pulse_opensys_v2 | 20 | 15,0 % | 15,0 % | +0,0 | 0,354 | 0,203 |
| twin_bench_12 | 6 | 100,0 % | 100,0 % | +0,0 | 1,000 | 1,000 |

Agregado a nivel de ítem (N=340): delta de precisión +8,53 pp [+4,4, +12,9] con McNemar +43/-14 (p=0,0002); delta de recompensa +0,0981 [+0,056, +0,141].

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base Inkling-2-Mini, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible. Al ser un adaptador LoRA multimodal, requiere cargar el modelo base completo además del adaptador.
- Cabe en GPU de consumo: no disponible; depende del tamaño del modelo base.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), vLLM y TGI si el modelo base lo soporta; llama.cpp/Ollama solo si existe conversión GGUF del modelo base, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| AtArray-4 | no disponible (LoRA sobre Inkling-2-Mini) | no disponible | Apache-2.0 | Física cuántica de átomos neutros, multimodal | Hugging Face (qpaig-mit) |
| atarray-3 (versión previa) | no disponible | no disponible | Apache-2.0 (presumible) | Misma familia, Macro-16 41,35 % en dev | Hugging Face (qpaig-mit) |
| inkling-2-mini-base | no disponible | no disponible | no disponible | Modelo base multimodal | Hugging Face (thinkingmachines) |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada. La comparativa se limita a la familia AtArray y al modelo base.

## Limitaciones y advertencias

- El adaptador solo está entrenado en inglés; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- El rendimiento en el modo agéntico de 6 turnos es inferior al del modelo base en el agregado Macro-6 (-3,06 pp), con retrocesos notables en `novelsim_24` (-16,7 pp) y `pulse_opensys_v2` (recompensa -0,151).
- Los suites `dpqa_hard_v2` y `hard_stresstest_40` mantienen 0 % de precisión en single-shot: el adaptador mejora la recompensa parcial pero no resuelve estos problemas.
- Varias mejoras por suite no alcanzan significación estadística (p > 0,05), por lo que deben interpretarse con cautela; solo `vision_100` y el agregado a nivel de ítem son significativos.
- Riesgo de alucinación en dominios científicos especializados: el adaptador no incluye verificación externa salvo que se invoquen las herramientas `run_python` o `search_arxiv_bm25`.
- El repositorio contiene únicamente los pesos del adaptador (0,6 GB); es necesario descargar el modelo base por separado y respetar su licencia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la información.
- El diagnóstico RealVision-30 está marcado como PILOT_UNVERIFIED y no debe usarse como evidencia de rendimiento.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qpaig-mit/AtArray-4
- Colección atom-array-models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Informe de evaluación locked_test: `eval_reports/locked_test_master_report.json` (referenciado en la model card, no enlazado directamente)
