# SKOPION-Intelligence/skopion-verdict-9b-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict 9B v23.0 SOVEREIGN-ZK-HORIZON es un modelo de clasificación de texto de 9.000 millones de parámetros desarrollado por SKOPION Intelligence, orientado a la evaluación automatizada de decisiones (llm-as-a-judge y reward modeling) en entornos regulados. Se presenta como un componente de verificación formal para flujos de auditoría en materia de ciberseguridad y cumplimiento normativo europeo, con etiquetas declaradas para KRITIS, NIS2, DORA, EU AI Act, NATO STANAG y CNSA 2.0.

El checkpoint pertenece a la línea de investigación abierta SKOPION Verdict y se distribuye como un artefacto archivístico de la generación v23.0 (fases 101-120). Según la model card, los pesos entrenados son 100% propietarios, mientras que los registros de evaluación a nivel de ítem y los compromisos criptográficos se publican para verificación independiente.

La relevancia del modelo reside en su propuesta de combinar evaluación de decisiones con atestación criptográfica (ZK-PCVC sobre el campo primo Goldilocks) y envolventes de seguridad basadas en funciones de barrera de control (CBF). No obstante, la información pública disponible es limitada: no se detalla la arquitectura interna, la composición del dataset de entrenamiento ni el proceso de alineamiento, y los resultados declarados no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de clasificación de texto según pipeline; detalles internos no publicados) |
| Parametros totales | 9B |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Edge-FP8, PQ2_0 (precisión nativa declarada) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | no disponible (pesos propietarios; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de su encuadre como modelo de clasificación de texto de 9B parámetros en precisión BF16/Edge-FP8, con un tamaño de checkpoint declarado de 18,3 GB. Se mencionan componentes adicionales acoplados al modelo: compromisos ZK-PCVC basados en pruebas de Freivalds sobre el campo primo Goldilocks (p = 2^64 - 2^32 + 1), envolventes de seguridad mediante funciones de barrera de control (CBF) y primitivas post-cuánticas CNSA 2.0 (ML-KEM-1024 y ML-DSA-87).

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Las evaluaciones declaradas se ejecutaron de forma determinista (temperature = 0.0, precisión bfloat16 / PQ2_0) en asignaciones de HPC académicas alemanas y europeas. Los pesos y los parámetros de la cabeza de decisión permanecen propietarios; solo se publican los registros de evaluación a nivel de ítem con digests SHA-256 y los compromisos ZK.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión en dominios de cumplimiento normativo y seguridad.
- Evaluación automatizada tipo llm-as-a-judge y reward modeling sobre salidas de otros modelos.
- Verificación formal con atestación criptográfica ZK-PCVC (compromisos verificables de la decisión).
- Aplicación de envolventes de seguridad CBF para acotar decisiones fuera de rango.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- Alineamiento declarado con marcos regulatorios KRITIS, NIS2, DORA, EU AI Act, NATO STANAG y CNSA 2.0.
- Predicción conforme (conformal prediction) según las etiquetas del modelo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Auditoría de cumplimiento NIS2 y DORA: el modelo puede clasificar decisiones y evidencias documentales de proveedores críticos, emitiendo un veredicto con compromiso ZK verificable por un tercero.
- Evaluación de salidas de otros modelos (llm-as-a-judge) en pipelines de control de calidad, usando la cabeza de clasificación para aceptar o rechazar respuestas según criterios regulatorios.
- Verificación de decisiones en infraestructuras KRITIS: las envolventes CBF permiten acotar y marcar decisiones que caen fuera de los límites de seguridad definidos.
- Reward modeling en entrenamiento por refuerzo: el modelo puede puntuar trayectorias de agentes en entornos simulados de ciberseguridad, con registros SHA-256 auditables.
- Triaje documental multilingüe en alemán y polaco para equipos de cumplimiento en la UE, aprovechando los tres idiomas soportados.
- Atestación post-cuántica de registros de auditoría: el uso declarado de ML-KEM-1024 y ML-DSA-87 encaja en flujos que requieren firmas resistentes a ataques cuánticos.
- Validación de configuraciones NATO STANAG en entornos de defensa que exigen trazabilidad criptográfica de las decisiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones / 126 modelos) | Accuracy media (%) | 99,59 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 ítems con digests SHA-256) | Accuracy media (%) | 100,00 |

Además, la model card declara un consumo energético verificado de 1,85 julios por decisión en ejecución determinista de referencia HPC/edge, y 0/64 desajustes residuales algebraicos en la verificación ZK-PCVC. No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 9B en BF16 serían necesarios aproximadamente 18 GB solo para pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajaría en A100 40/80 GB, H100 y L40S.
- GPU de consumo: un modelo de 9B en BF16 no cabe en GPUs de 8-12 GB; en FP8 o cuantizaciones de 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090, aunque no se documentan formatos GGUF ni soporte de llama.cpp.
- Opciones de despliegue: no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama; la librería declarada es transformers.
- Latencia y throughput: no disponibles; solo se declara el consumo energético de 1,85 J por decisión en la configuración de referencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con modelos de la misma categoría (evaluadores o reward models de 7-9B) ni datos de rendimiento en benchmarks estándar que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Pesos propietarios: aunque el modelo se publica en Hugging Face, los pesos entrenados y la cabeza de decisión no son abiertos, lo que impide reproducir el entrenamiento o auditar internamente el modelo.
- Licencia restrictiva: skopion-sovereign-kritis-audit-license-v1.0 (license: other); es necesario revisar los términos antes de cualquier uso comercial.
- Resultados no verificados: los benchmarks del model-index están marcados como verified: false y se basan en suites propias del autor, no en benchmarks estándar de la comunidad.
- Cobertura lingüística limitada a inglés, alemán y polaco; no se declara soporte de castellano.
- No se documentan la longitud de contexto, el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar sesgos y riesgo de alucinación.
- El uso de etiquetas regulatorias (EU AI Act, NIS2, DORA) no implica certificación oficial; el modelo no sustituye una auditoría legal o de cumplimiento.
- El pipeline declarado es text-classification, no generación de texto; no debe asumirse capacidad conversacional o de razonamiento abierto.
- No se documentan salvaguardas frente a prompt injection ni robustez adversarial, aspecto crítico en contextos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v23.0-sovereign-zk-horizon
- DOI del checkpoint v23.0: https://doi.org/10.5281/zenodo.24591232
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v24.0 OMNI-SENTINEL: https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
