# SKOPION-Intelligence/skopion-verdict-9b-v20.0-singularity

## Resumen

SKOPION Verdict 9B v20.0 Singularity es un modelo de 9.000 millones de parámetros desarrollado por SKOPION-Intelligence, orientado a la clasificación de texto y a la evaluación automática de decisiones (llm-as-a-judge y reward model) en contextos de cumplimiento normativo europeo y de seguridad. Se distribuye a través de Hugging Face con la librería transformers y el pipeline `text-classification`, y está diseñado específicamente para tareas de auditoría de conformidad con marcos como KRITIS (infraestructuras críticas alemanas), NIS2, el Reglamento europeo de IA (EU AI Act) y estándares militares NATO STANAG.

El modelo se presenta como un evaluador determinista que emite veredictos clasificatorios acompañados de certificados criptográficos de veredicto (PCVC-v20) y control de riesgo conformal con una cobertura declarada del 99,99 % (alfa = 0,0001). Incorpora además conceptos de inferencia causal mediante operadores do(X) y referencias a criptografía post-cuántica, lo que lo sitúa en un nicho muy específico de auditoría y gobernanza de IA más que en el de generación de texto general.

La información pública disponible es escasa: el modelo declara resultados de benchmarks propios (Strict-118, con 98,99 % de precisión media sobre 120 suites y 35.340 evaluaciones) pero no especifica detalles de arquitectura interna, datos de entrenamiento ni tokenizador. Está etiquetado en inglés, alemán y polaco, y cuenta con una licencia propietaria denominada `skopion-sovereign-kritis-audit-license-v1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (no se detalla la variante exacta); se mencionan adaptadores Deep DoRA/LoRA y mecanismos de inferencia causal do(X) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Edge-FP8 (según model card); no se detallan otras cuantizaciones |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, `license: other`) |
| Formato de pesos | no disponible (se indica tamaño de 18,3 GB en BF16/Edge-FP8, pero no el formato de fichero) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema de 9B parámetros en precisión BF16 con soporte para Edge-FP8, afinado mediante adaptadores Deep DoRA/LoRA y con un componente de inferencia causal basado en operadores do(X). El pipeline declarado es `text-classification`, lo que sugiere que el modelo se utiliza para emitir etiquetas o veredictos sobre entradas de texto, más que para generación abierta. Se mencionan también mecanismos de control de riesgo conformal (split-conformal risk control) con una garantía de cobertura del 99,99 % y certificados criptográficos de veredicto (PCVC-v20).

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni detalles del tokenizador. Las referencias a "Wave-15 Military/NATO STANAG", "Wave-16 Adversarial Omega" y "Wave-17 Singularity Causal do(X)" parecen corresponder a conjuntos de evaluación internos del autor más que a fases de entrenamiento documentadas. Tampoco se especifica la arquitectura base (si es un transformer denso estándar, una variante con atención lineal u otra), por lo que este dato debe considerarse no disponible.

## Capacidades

- Clasificación de texto y emisión de veredictos binarios o multiclase orientados a tareas de auditoría y cumplimiento normativo.
- Evaluación automática de decisiones (llm-as-a-judge) y función de reward model para pipelines de alineamiento o filtrado.
- Razonamiento causal declarado mediante operadores do(X), orientado a análisis contrafactuales en entornos de evaluación controlados.
- Soporte declarado de marcos normativos: KRITIS, NIS2, EU AI Act y NATO STANAG.
- Generación de certificados criptográficos de veredicto (PCVC-v20) y control de riesgo conformal con cobertura del 99,99 %.
- Capacidades multilingües limitadas a inglés, alemán y polaco.
- Integración con la librería transformers y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso en agente.

## Casos de uso

- Auditoría de conformidad NIS2: el modelo puede clasificar evidencias documentales y emitir veredictos de cumplimiento con certificados criptográficos asociados, lo que facilita la trazabilidad en auditorías regulatorias.
- Evaluación de infraestructuras críticas (KRITIS): uso como clasificador de riesgo sobre informes operativos en alemán, aprovechando el soporte nativo de ese idioma y los marcos regulatorios alemanes.
- Judge automático en pipelines de evaluación de LLM: el modelo puede actuar como evaluador de respuestas generadas por otros modelos, emitiendo etiquetas de calidad o seguridad con control de riesgo conformal.
- Reward model en procesos de alineamiento: integración en bucles de RLHF o DPO para puntuar respuestas candidatas en inglés, alemán o polaco.
- Análisis de escenarios militares y NATO STANAG: clasificación de documentos o comunicaciones conforme a estándares aliados, según los conjuntos de evaluación declarados por el autor.
- Verificación de cumplimiento del EU AI Act: uso como componente de clasificación de sistemas de IA por nivel de riesgo, con veredictos acompañados de certificados verificables.
- Análisis causal en entornos controlados: aplicación de operadores do(X) para estimar el efecto de intervenciones en datos de auditoría, siempre que se validen previamente los supuestos causales.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor y no han sido verificados de forma independiente (`verified: false` en todos los casos).

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites, 35.340 evaluaciones) | Mean accuracy (%) | 98,99 |
| Strict-98 External | Mean accuracy (%) | 98,78 |
| Wave-15 Military STANAG, Wave-16 Adversarial Omega y Wave-17 Singularity Causal do(X) | Accuracy (%) | 100,00 |

No se han publicado resultados en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,3 GB en BF16 (según el tamaño declarado en la model card); en FP8 se reduciría previsiblemente a unos 9-10 GB, aunque el autor no detalla la huella exacta.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en BF16; una RTX 4090 (24 GB) podría alojar el modelo en BF16 al límite, y con más holgura en FP8.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en BF16 ajustado o FP8; en GPUs de 16 GB requeriría cuantizaciones adicionales no documentadas.
- Opciones de despliegue: transformers (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: el autor declara 2,08 julios por decisión en ejecución determinista de referencia HPC/edge, pero no se publican latencias ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 9B v20.0 Singularity | 9B | no disponible | Clasificación y judge con cumplimiento normativo | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face |
| Llama Guard 3 (Meta) | 8B | 128k (según versión) | Clasificación de seguridad de contenido | Llama Community License | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128k | Generación e instrucciones generales | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | 7B | 32k | Generación e instrucciones generales | Apache 2.0 | Hugging Face |

La comparación con Llama Guard 3 es la más cercana en propósito (clasificación de seguridad), aunque SKOPION Verdict se orienta a cumplimiento normativo europeo y auditoría, un nicho no cubierto directamente por los modelos citados. No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineamiento, lo que dificulta evaluar riesgos de sesgo.
- El riesgo de alucinación en tareas de clasificación es menor que en generación abierta, pero no se han publicado evaluaciones específicas de calibración.
- La cobertura lingüística se limita a inglés, alemán y polaco; no hay soporte declarado de español ni de otros idiomas.
- La licencia es propietaria (`skopion-sovereign-kritis-audit-license-v1.0`) y restringe el uso; es imprescindible revisar los términos antes de cualquier despliegue comercial.
- No se especifican la longitud de contexto ni el tokenizador, lo que limita la planificación de despliegues en producción.
- El modelo está marcado como superseded por v21.0 OMNI-PROVER según la propia model card, por lo que podría no recibir mantenimiento.
- Las afirmaciones sobre criptografía post-cuántica, certificados PCVC-v20 y control conformal no cuentan con validación externa publicada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v20.0-singularity
- DOI v21.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI v20.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24005153
- DOI concepto (Zenodo): https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envío a JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal oficial (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal oficial (DE): https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal oficial (PL): https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
