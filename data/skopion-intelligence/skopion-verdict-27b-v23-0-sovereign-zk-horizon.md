# SKOPION-Intelligence/skopion-verdict-27b-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict 27B v23.0 SOVEREIGN-ZK-HORIZON es un modelo de clasificación de texto y evaluación (llm-as-a-judge / reward model) desarrollado por SKOPION-Intelligence, orientado a veredictos de cumplimiento normativo y verificación formal en entornos regulados europeos. El checkpoint forma parte de la línea de investigación abierta SKOPION Verdict, con 27 000 millones de parámetros en precisión BF16 y un peso total de 54,8 GB.

La relevancia del modelo radica en su propuesta de verificación criptográfica de decisiones: cada veredicto se acompaña de compromisos de prueba de conocimiento cero sobre el campo primo Goldilocks (ZK-PCVC) y de envolventes de seguridad mediante funciones de barrera de control continuo (CBF), combinados con criptografía post-cuántica CNSA 2.0 (ML-KEM-1024 y ML-DSA-87). Está etiquetado para marcos como KRITIS, NATO STANAG, NIS2, DORA y el EU AI Act.

El modelo se publica como checkpoint de archivo de la generación v23.0 (fases 101-120), con los pesos entrenados declarados como propietarios. Los idiomas soportados son inglés, alemán y polaco, y la licencia es la SKOPION Sovereign KRITIS Audit License v1.0, de tipo "other" y no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia SKOPION Verdict; detalles internos no disponibles) |
| Parametros totales | 27B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona ejecución nativa en BF16 y "PQ2_0", sin detalle de formatos cuantizados) |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 ("other") |
| Formato de pesos | No disponible (el peso declarado es de 54,8 GB en BF16; no se especifican formatos tipo safetensors o GGUF) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un transformer de 27B parámetros en precisión BF16, con una cabeza de decisión dedicada (decision-head) para tareas de clasificación y evaluación. El checkpoint v23.0 incorpora dos mecanismos técnicos destacados: compromisos ZK-PCVC (Zero-Knowledge Proof-Carrying Verdict Commitments) sobre el campo primo Goldilocks (p = 2^64 − 2^32 + 1) mediante pruebas de Freivalds, con 0/64 discrepancias residuales algebraicas declaradas; y envolventes de seguridad basadas en Control Barrier Functions (CBF) en tiempo continuo.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Las evaluaciones declaradas se ejecutaron de forma determinista (temperature = 0.0, precisión bfloat16 / PQ2_0) en asignaciones HPC de investigación académica alemana y europea. Los pesos entrenados y los parámetros de la cabeza de decisión permanecen propietarios; se publican los registros de evaluación a nivel de ítem en formato .jsonl con digests SHA-256 y los compromisos ZK-PCVC para verificación independiente.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión (pipeline text-classification).
- Evaluación como juez (llm-as-a-judge) y como modelo de recompensa (reward-model).
- Verificación formal y comprobación de cumplimiento normativo (KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0, EU AI Act).
- Generación de compromisos criptográficos ZK-PCVC y envolventes de seguridad CBF.
- Predicción conforme (conformal prediction) según la etiqueta declarada.
- Multilingüe en inglés, alemán y polaco.
- No se documentan en la información disponible capacidades de generación abierta, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Auditoría de cumplimiento NIS2 y DORA: el modelo actúa como clasificador de evidencias y emite veredictos con compromisos ZK-PCVC verificables, adecuado para expedientes regulatorios que exigen trazabilidad criptográfica de cada decisión.
- Evaluación de proveedores críticos (KRITIS): permite clasificar y puntuar documentación de seguridad de operadores de infraestructuras esenciales en alemán o inglés, con envolventes CBF que acotan el riesgo de decisiones fuera de política.
- Puntuación de respuestas en pipelines llm-as-a-judge: sirve como reward model para evaluar salidas de otros modelos en programas de investigación, aportando registros .jsonl con SHA-256 reproducibles.
- Verificación de conformidad con el EU AI Act: clasificación de documentación técnica y sistemas de IA de alto riesgo en alemán, inglés y polaco, con evidencia de auditoría exportable.
- Control de acceso y autenticación post-cuántica: integración de veredictos firmados con ML-DSA-87 y ML-KEM-1024 en flujos CNSA 2.0 para validar solicitudes en entornos de defensa o administración pública.
- Evaluación reproducible en HPC académico: el modo determinista (temperature = 0.0) y la publicación de logs con digests permiten reproducir resultados en asignaciones de cómputo científico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Strict-178 External Mean Accuracy | 99,30 % | 180 suites / 53 340 evaluaciones / 126 modelos |
| Empirical Wave-21..26 JSONL Suites Mean Accuracy | 99,09 % | 60 suites / 18 000 ítems con digests SHA-256 |

El autor declara además el puesto número 3 global con un 100,00 % en las 30/30 suites JSONL de las oleadas 24 a 26, y un consumo de 6,3 julios por decisión en ejecución determinista de referencia. No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: alrededor de 55 GB para inferencia en BF16 (coincide con los 54,8 GB declarados de peso); la cuantización por debajo de BF16 no está documentada.
- GPU recomendadas: no especificadas por el autor; por tamaño, una A100 80 GB, H100 80 GB o dos GPUs de 40-48 GB en paralelo son las opciones prácticas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; no se documentan formatos cuantizados que permitan reducir la huella.
- Despliegue: la única referencia es la librería transformers con pipeline text-classification; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato energético declarado es 6,3 J por decisión en HPC/edge de referencia determinista.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Los datos del propio autor sitúan al modelo frente a 126 modelos dentro de su matriz de 180 suites, pero no se detallan los modelos comparados ni sus resultados.

## Limitaciones y advertencias

- Los pesos entrenados son propietarios y no se distribuyen; solo se publican los registros de evaluación y los compromisos ZK-PCVC.
- Los resultados del model-index figuran como no verificados y proceden de benchmarks propios del autor (SKOPION-Verdict-Bench), no de benchmarks de terceros.
- La licencia skopion-sovereign-kritis-audit-license-v1.0 no es estándar; deben revisarse sus términos antes de cualquier uso comercial o de despliegue en producción.
- No se documentan longitud de contexto, cuantizaciones soportadas, número de tokens de entrenamiento ni método de alineación, lo que limita la evaluación técnica independiente.
- Cobertura lingüística restringida a inglés, alemán y polaco; no hay datos de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- El checkpoint v23.0 está marcado como archival; la línea del autor continúa en versiones posteriores (v24.0 y v34.5.0), por lo que conviene comprobar el estado del proyecto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v23.0-sovereign-zk-horizon
- DOI v34.5.0 (Zenodo): https://doi.org/10.5281/zenodo.25422892
- DOI v24.0 (Zenodo): https://doi.org/10.5281/zenodo.24295340
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks (Kaggle): https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio de benchmarks (GitHub): https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- ORCID: https://orcid.org/0009-0002-1713-9490
