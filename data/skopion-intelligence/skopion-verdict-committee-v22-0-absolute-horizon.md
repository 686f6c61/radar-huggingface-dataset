# SKOPION-Intelligence/skopion-verdict-committee-v22.0-absolute-horizon

## Resumen

SKOPION Verdict Committee v22.0 ABSOLUTE-HORIZON es un sistema de clasificación de decisiones y emisión de veredictos desarrollado por SKOPION-Intelligence, orientado a dominios de cumplimiento normativo europeo (KRITIS, NIS2, DORA, EU AI Act) y verificación formal. Se presenta como una cascada BFT ("System 1.5 BFT-Cascade") que combina tres escalas de parámetros —4B, 9B y 27B— y un pipeline que integra pruebas formales en TLA+, Coq y Lean 4, zkML mediante EZKL y RISC Zero, y criptografía post-cuántica conforme a FIPS 203/204/205.

El modelo se evaluó sobre una matriz externa denominada Strict-148, con 150 suites y 44.340 evaluaciones repartidas entre 120 sistemas, donde el autor declara una precisión media del 99,53 % y un 100 % en las oleadas de verificación formal, zkML y PQC. Incluye además control de riesgo conformal con nivel de confianza de seis nueves (alfa = 0,000001) y atestación criptográfica mediante zk-STARK de 128 bits.

Es relevante para desarrolladores e investigadores porque plantea un patrón poco común: no un modelo generativo único, sino un comité evaluador con atestación criptográfica y verificación formal, aplicable a auditoría regulatoria. Ahora bien, la model card indica explícitamente que es un checkpoint archivado sin pesos publicados (`weights_published = false`), por lo que el interés es documental y metodológico, no de despliegue directo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada BFT ("System 1.5 BFT-Cascade") sobre modelos transformer de 4B, 9B y 27B; no se detalla la topología interna |
| Parametros totales | 40B agregados en la cascada (4B + 9B + 27B); tamaño del checkpoint: 60,4 GB |
| Parametros activos | No disponible (no se describe mecanismo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona BF16 como precisión de referencia) |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, "other") |
| Formato de pesos | No disponible; la model card indica que los pesos no están publicados |

## Arquitectura y entrenamiento

La model card describe un ensamblaje en cascada con tolerancia a fallos bizantina que agrupa modelos de 4B, 9B y 27B parámetros (40B en total, 60,4 GB en BF16) y los combina con módulos de verificación formal (TLA+, Coq, Lean 4), pruebas zkML (EZKL Halo2 y RISC Zero zkVM) y primitivas post-cuánticas FIPS 203 ML-KEM-1024, FIPS 204 ML-DSA-87 y FIPS 205 SLH-DSA. El autor menciona además FP-GRPO como método de ajuste por refuerzo. No se especifican detalles de la composición del dataset de entrenamiento, el número de tokens procesados ni la topología interna del comité (número de miembros, reglas de votación o mecanismo de agregación).

La innovación técnica declarada se concentra en la capa de atestación: control de riesgo conformal partido con alfa = 0,000001 (99,9999 % de cobertura), prueba zk-STARK PCVC-v22 con DEEP-FRI de 128 bits para atestiguar la decisión, y una métrica de eficiencia declarada de 8,50 julios por decisión en un entorno HPC o de borde de referencia. Conviene subrayar que estas cifras proceden exclusivamente de la documentación del autor y no cuentan con verificación independiente en la información disponible.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión (pipeline `text-classification`), con etiquetas orientadas a conformidad normativa.
- Verificación formal de propiedades: síntesis y comprobación en TLA+, Coq y Lean 4 según las oleadas Wave-21 declaradas.
- Pruebas criptográficas zkML mediante EZKL Halo2 y RISC Zero zkVM (Wave-22).
- Evaluación de criptografía post-cuántica conforme a FIPS 203, 204 y 205 (Wave-23).
- Actuación como juez o modelo de recompensa (etiquetas `llm-as-a-judge`, `reward-model`).
- Mapeo a marcos regulatorios: KRITIS, NATO STANAG, NIS2, DORA y EU AI Act.
- Control de riesgo conformal con garantía estadística declarada de seis nueves.
- Atestación de decisiones mediante zk-STARK con relleno DEEP-FRI de 128 bits.
- Multilingüe limitado a inglés, alemán y polaco.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría de cumplimiento NIS2 y DORA: el modelo clasifica evidencias y emite veredictos etiquetados por requisito regulatorio, con una atestación zk-STARK adjunta que permite demostrar a un regulador que la decisión se produjo conforme al procedimiento sin revelar los datos internos.
- Evaluación de proveedores y terceros bajo EU AI Act: se usaría como juez automático sobre documentación técnica de sistemas de IA, clasificando el nivel de riesgo y registrando el veredicto con prueba criptográfica de integridad.
- Validación de infraestructuras críticas (KRITIS): clasificación de hallazgos de auditoría en entornos OT con requisitos de trazabilidad, aprovechando la capa de verificación formal para propiedades de seguridad expresadas en TLA+.
- Verificación de contratos y protocolos criptográficos post-cuánticos: las oleadas FIPS 203/204/205 permiten comprobar conformidad de implementaciones ML-KEM, ML-DSA y SLH-DSA antes de un despliegue, reduciendo el trabajo manual de revisión.
- Aseguramiento de pipelines de decisión automatizada: el control conformal con alfa = 0,000001 sirve para envolver clasificadores existentes y acotar empíricamente la tasa de error antes de automatizar una decisión sensible.
- Evaluación comparativa de modelos (LLM-as-a-judge): el sistema puede puntuar salidas de otros modelos en tareas de verificación, con la ventaja de que el veredicto va acompañado de una prueba zkML que acredita el cómputo realizado.
- Investigación reproducible en verificación formal: los conjuntos de evaluación publicados en Zenodo y Kaggle permiten replicar la matriz de 150 suites y 44.340 evaluaciones como referencia metodológica.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones, 120 modelos) | Strict-148 External Mean Accuracy (%) | 99,53 |
| Wave-21 TLA+/Coq/Lean 4, Wave-22 EZKL/RISC Zero zkML y Wave-23 FIPS 203/204 PQC | Accuracy (%) | 100,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desagregada. El checkpoint completo ocupa 60,4 GB, lo que en BF16 exigiría al menos ~65-70 GB de memoria agregada si se sirviera la cascada completa.
- GPU recomendadas: no especificadas por el autor. Por volumen de pesos, la cascada completa encajaría en configuraciones tipo H100 80 GB o A100 80 GB; los componentes de 4B y 9B podrían ejecutarse en GPU de consumo de gama alta con cuantización, aunque no se publican cuantizaciones.
- GPU de consumo: no confirmado; los pesos no están publicados, por lo que no es posible desplegar el modelo.
- Opciones de despliegue: la librería declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor declara un consumo de 8,50 julios por decisión en un entorno HPC o de borde de referencia, sin detallar la plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| SKOPION Verdict Committee v22.0 | 40B agregados (4B + 9B + 27B) | No disponible | Comité BFT + verificación formal + zkML | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | No |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos equivalentes en la misma categoría (comités evaluadores con atestación zkML y verificación formal) en el material proporcionado.

## Limitaciones y advertencias

- Los pesos no están publicados (`weights_published = false`): el checkpoint es un registro histórico de evaluación y no puede desplegarse ni reproducirse localmente.
- Todos los resultados de benchmark están marcados como `verified: false` y proceden únicamente del autor; no hay evaluación independiente en la información disponible.
- Las cifras de precisión del 99,53 % y del 100 % se miden sobre conjuntos propios (SKOPION-Verdict-Bench), lo que introduce riesgo de sobreajuste al banco de pruebas.
- La licencia es propietaria y específica ("skopion-sovereign-kritis-audit-license-v1.0"); no se detallan en la información disponible los términos de uso comercial, por lo que cualquier uso en producción requiere revisión legal directa.
- Cobertura lingüística restringida a inglés, alemán y polaco; no hay datos sobre rendimiento en castellano.
- No se documentan la longitud de contexto, la cuantización ni el proceso de entrenamiento, lo que impide evaluar la robustez fuera de los dominios declarados.
- El término "juez" aplicado a un clasificador de texto puede inducir a error: no se especifica si el sistema genera texto libre o únicamente etiquetas.
- El uso en decisiones regulatorias reales exige validación humana: la garantía conformal declarada depende de supuestos de intercambiabilidad no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v22.0-absolute-horizon
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI (registro oficial): https://doi.org/10.5281/zenodo.24009481
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- Registro Zenodo v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
