# SKOPION-Intelligence/skopion-verdict-micro-250m-v21.0-omniprover-tactical

## Resumen

SKOPION Verdict Micro-250M v21.0 OMNI-PROVER Tactical es un modelo de clasificación de texto de tipo veredicto o juez, desarrollado por SKOPION-Intelligence, orientado a tareas de verificación formal, criptografía de conocimiento cero (zk-STARK), consenso bizantino y cumplimiento regulatorio (KRITIS, NIS2, EU AI Act, NATO STANAG). Con escalado de 250 millones de parámetros, el autor lo posiciona para despliegue táctico en entornos de borde con un consumo declarado de 0,08 julios por decisión.

El modelo se publica como snapshot de evaluación archivado: la propia model card indica explícitamente `weights_published = false`, es decir, no se distribuyen pesos propietarios en este repositorio de Hugging Face. La tarjeta sirve como documentación histórica de una matriz de evaluación externa denominada Strict-118, compuesta por 120 suites y 35.340 evaluaciones comparadas frente a 108 modelos.

Su relevancia radica en la combinación de una tarea muy específica (decisión y veredicto automatizado con atestación conformal y criptográfica) con restricciones energéticas y de cumplimiento normativo europeo. No obstante, la ausencia de pesos publicados y de verificación independiente de los resultados limita seriamente su uso práctico por desarrolladores e investigadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; el nombre comercial indica FP-GRPO y PCVC-v21-zkSTARK, sin detalle técnico) |
| Parámetros totales | 250M |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, `license: other`) |
| Formato de pesos | no disponible (pesos no publicados: `weights_published = false`) |
| Tamaño del checkpoint | 0,48 GB (según la model card) |
| Pipeline | text-classification |
| Librería | transformers |
| Autor | SKOPION-Intelligence |
| Fecha de creación | 2026-11-06 |
| Última actualización | 2026-12-23 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del transformer (número de capas, cabezas de atención, dimensiones ocultas ni mecanismo de atención). El identificador y las etiquetas mencionan conceptos de entrenamiento y atestación como FP-GRPO (preferencia con group relative policy optimization, presumiblemente), PCVC-v21-zkSTARK y recuperación a partir de un reward model, pero no se aporta descripción técnica del preentrenamiento, del número de tokens consumidos ni de la composición del dataset.

Los únicos elementos cuantitativos disponibles sobre el proceso son los resultados de la matriz de evaluación Strict-118, que el autor declara como externa y ejecutada sobre 108 modelos, junto con una atestación conformal con riesgo controlado de cinco nueves (`alpha = 0.00001`) y un esquema criptográfico que combina DEEP-FRI de 128 bits con las firmas post-cuánticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA. Estos elementos describen el procedimiento de evaluación y atestación, no la arquitectura del modelo en sí.

## Capacidades

- Clasificación de texto orientada a emitir veredictos o decisiones binarias/multiclase sobre entradas textuales.
- Tareas de verificación formal etiquetadas como Lean 4, Z3 y TLA+ (Wave-18, 7 suites).
- Evaluación en escenarios de criptografía de conocimiento cero zk-STARK (Wave-19, 7 suites).
- Evaluación en consenso bizantino BFT y SLSA nivel 4 (Wave-20, 6 suites).
- Función de juez o reward model (etiquetas `llm-as-a-judge` y `reward-model`).
- Cobertura multilingüe declarada: inglés, alemán y polaco.
- Soporte de control de riesgo conformal y atestación criptográfica según el autor.
- No se documentan capacidades de generación de texto abierta, tool calling, agentes, visión ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoría regulatoria automatizada: clasificar artefactos documentales frente a requisitos de KRITIS, NIS2 o EU AI Act, usando el modelo como juez de conformidad. Adecuado si se dispusiera de pesos y licencia clara, ya que la etiqueta del modelo apunta a ese dominio.
- Verificación de artefactos formales: clasificar propuestas generadas sobre Lean 4, Z3 o TLA+ como válidas o inválidas dentro de un pipeline de CI. La model card declara 100% en las suites Wave-18, pero sin verificación independiente.
- Priorización en entornos tácticos de borde: desplegar un clasificador de decisiones sobre Raspberry Pi 5, radio SDR o BMC aislado (air-gap), aprovechando el consumo declarado de 0,08 J por decisión.
- Evaluación comparativa de modelos (LLM-as-a-judge): usar el modelo como árbitro automático en pipelines internos de evaluación de respuestas, con las tres lenguas soportadas (en, de, pl).
- Clasificación de incidentes de seguridad: etiquetar informes o alertas en alemán, inglés o polaco en una cola SOC que requiera decisiones trazables con atestación criptográfica.
- Filtrado en flujos de datos con certificación: emplear el control conformal declarado para rechazar entradas con riesgo por encima de un umbral en un pipeline regulado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (marcados como `verified: false` en el model-index):

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones, 108 modelos) | Strict-118 External Mean Accuracy (%) | 98,96 | No |
| Wave-18 Lean-4/Z3/TLA+ (7 suites), Wave-19 zk-STARK Confidential (7 suites), Wave-20 Byzantine BFT & SLSA L4 (6 suites) | Accuracy (%) | 100,00 | No |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, y ninguno de los resultados aportados ha sido verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 250M de parámetros en fp16 el peso rondaría los 0,5 GB, y en int8 unos 0,25 GB, pero no se especifica el tipo de precisión ni la cuantización soportada.
- GPU recomendadas: no disponible. El autor menciona despliegue en Raspberry Pi 5, radio SDR, BMC aislado y UAV táctico, lo que sugiere CPU o aceleradores de borde, no GPU de centro de datos.
- Cabe en GPU de consumo: sí, por tamaño (250M de parámetros), siempre que se publicaran pesos; actualmente no hay pesos descargables.
- Opciones de despliegue: no disponible; la etiqueta `transformers` y `endpoints_compatible` indica compatibilidad con Inference Endpoints si hubiese pesos.
- Latencia y throughput: no disponibles. El autor declara 0,08 J por decisión, pero no aporta latencia ni tokens por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados de terceros sobre la matriz Strict-118 más allá de la referencia agregada a 108 modelos evaluados sin detalle.

## Limitaciones y advertencias

- Los pesos no están publicados (`weights_published = false`): el repositorio es un snapshot archivado y no es utilizable para inferencia directa.
- Los resultados de benchmark están marcados como no verificados (`verified: false`) y proceden del propio autor; no existe replicación independiente.
- La licencia es propietaria (`skopion-sovereign-kritis-audit-license-v1.0`) con `license: other`; las condiciones de uso comercial no son deducibles de la información disponible y remiten a un enlace externo.
- No se documentan arquitectura, contexto, cuantizaciones ni método de entrenamiento, lo que impide evaluar riesgos técnicos y reproducibilidad.
- El modelo solo cubre inglés, alemán y polaco; no hay evidencia de cobertura en castellano.
- El alcance es de clasificación y veredicto; no se documenta generación de texto ni razonamiento multi-paso, pese al nombre comercial.
- Riesgo de alucinación y sesgos: no evaluados ni reportados en la información disponible.
- Las referencias criptográficas (zk-STARK, ML-DSA-87, SLH-DSA) y conformales descritas por el autor no se acompañan de artefactos verificables en el repositorio.
- El identificador comercial (OMNI-PROVER, prefijo SKOPION Verdict) y los resultados de 100% en todas las suites wave son atípicamente altos para modelos de 250M parámetros; conviene un escrutinio independiente antes de cualquier uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-micro-250m-v21.0-omniprover-tactical
- Dataset asociado en Hugging Face: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI principal (CERN/Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI de concepto: https://doi.org/10.5281/zenodo.24005152
- DOI versión 20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI verificación v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- GitHub benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Documentación JevBench: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal en inglés: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal en alemán: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal en polaco: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
