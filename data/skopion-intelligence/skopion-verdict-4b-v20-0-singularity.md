# SKOPION-Intelligence/skopion-verdict-4b-v20.0-singularity

## Resumen

SKOPION Verdict 4B v20.0 SINGULARITY es un modelo de clasificación de texto y evaluación (judge/reward model) de 4.000 millones de parámetros en BF16, desarrollado por SKOPION-Intelligence. Está diseñado para emitir veredictos de decisión en contextos de auditoría y cumplimiento normativo europeo (KRITIS, NIS2, EU AI Act) y de estándares militares NATO STANAG, con soporte declarado de inferencia causal (do(X)), predicción conforme y certificados criptográficos de veredicto (PCVC-v20).

El modelo se presenta como un checkpoint archivado: la model card indica explícitamente que los pesos no se publican (`weights_published = false`) y que la generación v20.0 ha sido sustituida por v21.0 OMNI-PROVER. La evaluación declarada por el autor reporta un 98,92 % de precisión media en la matriz externa Strict-118 (120 suites, 35.340 evaluaciones) y un 100 % en las olas 15, 16 y 17, con una garantía de cobertura conforme del 99,99 % (α = 0,0001).

Es relevante ahora porque el pipeline `text-classification` y la licencia soberana propietaria lo orientan a despliegues de auditoría regulada, no a uso generalista. La ausencia de pesos descargables limita su aplicabilidad práctica a la reproducción de resultados mediante los artefactos de benchmark publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (no se detalla variante concreta); ajuste con Deep DoRA/LoRA y módulo de inferencia causal do(X) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 como precisión de referencia (8,04 GB de pesos); no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria "other") |
| Formato de pesos | No disponible (checkpoint archivado con `weights_published = false`; la librería declarada es `transformers`) |

## Arquitectura y entrenamiento

La model card describe un modelo de 4B parámetros en BF16 (8,04 GB) ajustado mediante Deep DoRA/LoRA sobre una base transformer causal, con un componente específico de inferencia causal do(X) que se evalúa en la Wave-17 Singularity Causal (12 suites). El pipeline declarado es `text-classification`, con tags de `llm-as-a-judge` y `reward-model`, lo que indica un uso como evaluador de decisiones más que como generador conversacional.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Sí se mencionan mecanismos de riesgo conforme split-conformal con α = 0,0001 (cobertura del 99,99 %) y certificados criptográficos de veredicto PCVC-v20, junto con una referencia a criptografía post-cuántica en los tags. El consumo energético declarado es de 0,92 julios por decisión en ejecución determinista de referencia sobre HPC o edge.

## Capacidades

- Clasificación de texto y emisión de veredictos binarios o categóricos orientados a auditoría y cumplimiento.
- Función de juez (LLM-as-a-judge) y de reward model para evaluar salidas de otros modelos.
- Inferencia causal con operador do(X) para análisis contrafactual de decisiones.
- Predicción conforme con garantía de cobertura del 99,99 % (α = 0,0001).
- Generación de certificados criptográficos de veredicto (PCVC-v20) verificables.
- Soporte multilingüe restringido a inglés, alemán y polaco.
- Capacidades alineadas con marcos normativos: KRITIS, NIS2, EU AI Act y NATO STANAG (según tags y evaluación declarada).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Auditoría de cumplimiento NIS2: el modelo clasifica evidencias y emite veredictos con certificado criptográfico PCVC-v20, lo que permite trazar cada decisión en un expediente regulatorio verificable.
- Evaluación de operadores críticos KRITIS: se usa como juez para puntuar configuraciones y políticas de seguridad de infraestructuras esenciales, aprovechando la cobertura conforme del 99,99 % para acotar el riesgo de falsos negativos.
- Validación de sistemas de IA bajo el EU AI Act: actúa como clasificador de riesgo y evaluador de conformidad de documentación técnica, con salida estructurada apta para informes de auditoría.
- Control de calidad de modelos en producción: como reward model, puntúa las respuestas de un LLM generador en pipelines de evaluación continua, sustituyendo revisiones humanas en dominios regulados.
- Análisis causal de incidentes: el operador do(X) permite estimar el efecto contrafactual de una decisión (por ejemplo, un cambio de política de acceso) sobre el resultado de seguridad observado.
- Verificación en entornos militares NATO STANAG: clasificación de documentos y decisiones conforme a estándares de la alianza, en los tres idiomas soportados (en, de, pl).
- Despliegue en edge con presupuesto energético ajustado: con 0,92 J por decisión y pesos BF16 de 8,04 GB, es viable en nodos de auditoría con GPU de gama media, siempre que se obtenga acceso a los pesos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados externamente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones, 108 modelos) | Mean Accuracy (%) | 98,92 |
| Strict-98 External | Mean Accuracy (%) | 98,70 |
| Wave-15 Military STANAG, Wave-16 Adversarial Omega, Wave-17 Singularity Causal do(X) | Accuracy (%) | 100,00 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de referencia del sector.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-10 GB solo para pesos, más overhead de activaciones y contexto; el tamaño de contexto no está documentado, por lo que el pico de memoria no puede acotarse con precisión.
- GPU recomendadas: A100, H100 o L40S para despliegue de referencia en HPC; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16 para batch pequeño.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), siempre que se disponga de los pesos.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos publicados impide desplegarlo actualmente.
- Latencia y throughput: no disponibles; el único dato energético es 0,92 J por decisión en ejecución determinista de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v20.0 Singularity | 4B | No disponible | 98,92 % Strict-118 (autor, no verificado) | Propietaria skopion-sovereign-kritis-audit-license-v1.0 | No publicados (`weights_published = false`) |
| SKOPION Verdict v21.0 OMNI-PROVER | No disponible | No disponible | No disponible | Propietaria (misma familia) | No disponible en la información |
| Modelos judge/reward de propósito general | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de alternativas comparables con datos verificables de parámetros, contexto o rendimiento, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Los pesos no están publicados: el checkpoint es un registro histórico de evaluación y no puede ejecutarse ni reproducirse localmente sin acceso concedido por el autor.
- Todos los resultados de benchmark están marcados como no verificados (`verified: false`) y proceden de una matriz de evaluación propia del autor; deben tratarse como declaraciones, no como evidencia independiente.
- La licencia skopion-sovereign-kritis-audit-license-v1.0 es propietaria y "other": las condiciones de uso comercial, redistribución y auditoría deben consultarse en el enlace oficial antes de cualquier despliegue.
- Cobertura lingüística limitada a inglés, alemán y polaco; no hay soporte declarado de castellano.
- No se documentan longitud de contexto, datos de entrenamiento ni método de cuantización, lo que dificulta estimar el comportamiento en entradas largas.
- El pipeline es `text-classification`, no de generación conversacional: no debe emplearse como asistente generalista.
- El modelo está superseded por v21.0; se recomienda consultar la documentación de la versión vigente.
- No hay evidencia en la información disponible sobre sesgos, tasas de alucinación o comportamiento adversario fuera de las suites declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v20.0-singularity
- Dataset de benchmark: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI v21.0.0: https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Registro Zenodo: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Banner oficial: https://raw.githubusercontent.com/SKOPION-Intelligence/.github/main/profile/skopion-official-banner.png
