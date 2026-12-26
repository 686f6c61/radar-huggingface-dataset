# SKOPION-Intelligence/skopion-verdict-micro-250m-v23.0-sovereign-zk-tactical

## Resumen

SKOPION Verdict Micro-250M v23.0 SOVEREIGN-ZK-HORIZON Tactical es un modelo de clasificación de texto de 250 millones de parámetros desarrollado por SKOPION-Intelligence, orientado a tareas de veredicto y evaluación (LLM-as-a-judge, reward modeling) en entornos con requisitos de cumplimiento normativo europeo y aliado (KRITIS, NIS2, DORA, NATO STANAG, CNSA 2.0, EU AI Act). El checkpoint pertenece a una línea de investigación archivada dentro del programa SKOPION Verdict y se distribuye con la licencia propietaria `skopion-sovereign-kritis-audit-license-v1.0`, mientras que sus pesos entrenados permanecen al 100 % bajo propiedad de SKOPION Intelligence.

El modelo destaca por su enfoque en verificación formal y seguridad criptográfica: incorpora compromisos de veredicto con pruebas de conocimiento cero sobre el campo primo Goldilocks (ZK-PCVC, mediante protocolo de Freivalds) y envolventes de seguridad mediante funciones barrera continuas (CBF). Según la model card, declara una precisión media del 98,34 % en el benchmark externo Strict-178 (180 suites, 53.340 evaluaciones) y del 96,65 % en las suites empíricas Wave-21..26 en formato JSONL.

Su relevancia actual radica en la combinación de tamaño reducido (0,48 GB), consumo energético declarado de 0,072 julios por decisión en hardware táctico (Raspberry Pi 5, UAV, radio SDR, BMC en air-gap) y trazabilidad criptográfica de las decisiones, lo que lo posiciona para auditorías de IA en infraestructuras críticas reguladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor solo indica que es un modelo de transformers para clasificación de texto; se mencionan ZK-PCVC y funciones barrera como componentes de seguridad, no de arquitectura del backbone) |
| Parametros totales | 250M |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona precisión nativa `bfloat16` / `PQ2_0` en la metodología de evaluación) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (`license: other`, propietaria) |
| Formato de pesos | no disponible (pesos propietarios no distribuidos públicamente; logs de evaluación en `.jsonl` con digests SHA-256 y compromisos ZK) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del backbone (tipo de transformer, número de capas, dimensiones, mecanismo de atención). Sí especifica que el modelo se presenta como un clasificador de veredicto de 250M de parámetros con precisión nativa `bfloat16` / `PQ2_0` y un tamaño de checkpoint de 0,48 GB. El entrenamiento se realizó según el autor en asignaciones de HPC académico alemán y europeo aprobadas, con evaluaciones deterministas (`temperature = 0.0`).

La innovación técnica destacada en la ficha del autor no reside en el backbone, sino en los mecanismos de atestación que acompañan a la decisión: pruebas ZK-PCVC sobre el campo primo Goldilocks (p = 2^64 - 2^32 + 1) con protocolo de Freivalds, con 0/64 discrepancias de residuo algebraico declaradas, envolventes CBF para restricción de seguridad en tiempo continuo, y perfil criptográfico CNSA 2.0 con ML-KEM-1024 y ML-DSA-87. No se indican número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Clasificación de texto y emisión de veredictos estructurados para tareas de evaluación automática (LLM-as-a-judge y reward modeling).
- Verificación formal de decisiones con compromisos de conocimiento cero ZK-PCVC sobre el campo Goldilocks.
- Aplicación de envolventes de seguridad mediante funciones barrera continuas (CBF) para restringir decisiones fuera de umbrales.
- Alineación declarada con marcos normativos KRITIS, NIS2, DORA, NATO STANAG, CNSA 2.0 y EU AI Act.
- Predicción conforme con intervalos de cobertura (tag `conformal-prediction`).
- Soporte multilingüe en inglés, alemán y polaco.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Auditoría de decisiones de IA en infraestructuras críticas (KRITIS): el modelo actúa como verificador que emite un veredicto acompañado de un compromiso ZK-PCVC, permitiendo demostrar a posteriori que la decisión se calculó conforme a las reglas sin exponer los pesos propietarios.
- Cumplimiento NIS2 y DORA en entidades financieras: clasificación automática de eventos y casos de uso de IA con registro criptográfico verificable para auditoría regulatoria.
- Shield de seguridad en sistemas autónomos tácticos (UAV, radio SDR): con 0,072 J/decisión declarados y 0,48 GB de huella, el modelo puede ejecutarse en Raspberry Pi 5 o BMC en air-gap aplicando envolventes CBF para vetar acciones inseguras.
- Evaluación automática de respuestas de LLM (LLM-as-a-judge) en pipelines internos, con veredictos trazables criptográficamente para cumplimiento del EU AI Act en sistemas de alto riesgo.
- Filtrado conforme (conformal prediction) en clasificación documental multilingüe (en/de/pl) para entornos regulados donde se requiere garantía de cobertura estadística.
- Detección de contenido normativo o contractual en alemán y polaco dentro de flujos de compliance bancario o industrial, aprovechando los idiomas soportados y el pipeline de clasificación.

## Benchmarks y rendimiento

Datos declarados por el autor (métricas `verified: false` según el model-index):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones, 126 modelos) | Precisión media (%) | 98,34 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 items con SHA-256) | Precisión media (%) | 96,65 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en `bfloat16` (checkpoint de 0,48 GB declarado); no se especifican formatos cuantizados alternativos.
- GPU recomendadas: no se especifican; el autor enfatiza despliegue en hardware táctico (Raspberry Pi 5, UAV, radio SDR, BMC en air-gap).
- Cabe en cualquier GPU de consumo actual y también en CPU/edge (el consumo declarado es de 0,072 J por decisión).
- Opciones de despliegue: `transformers` (pipeline `text-classification`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor reporta únicamente el consumo energético por decisión en el hardware táctico citado.

## Comparativa con modelos similares

No se han proporcionado comparativas con modelos concretos de la misma categoría (clasificadores/reward models de ~250M orientados a verificación de seguridad). Las alternativas típicas de tamaño similar (por ejemplo, clasificadores BERT-base o DeBERTa-v3-small) no aparecen evaluadas en el benchmark declarado del autor. Además, el benchmark Strict-178 se define sobre 126 modelos, pero la información disponible no detalla cuáles ni sus resultados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| skopion-verdict-micro-250m-v23.0-sovereign-zk-tactical | 250M | no disponible | 98,34 % Strict-178 (declarado, no verificado) | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | No (pesos propietarios; solo logs y compromisos ZK) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pesos no distribuidos: el autor declara explícitamente que los pesos entrenados y los parámetros de la cabeza de decisión son propietarios, por lo que el modelo no puede reproducirse ni verificarse localmente.
- Métricas no verificadas: el model-index marca `verified: false` en las dos métricas de precisión; no hay evaluación independiente publicada.
- Sesgos conocidos: no se documentan, si bien el entrenamiento se limita a en/de/pl y a dominios regulatorios europeos, lo que puede introducir sesgo hacia contextos normativos concretos.
- Riesgo de alucinación: al ser un clasificador de veredicto con salida restringida, el riesgo de generación libre es bajo, pero la calibración de confianza en dominios fuera de las suite de evaluación no está documentada.
- Limitación de contexto: no se especifica la ventana máxima, lo que impide planificar integraciones que requieran documentos largos.
- Licencia restrictiva: `skopion-sovereign-kritis-audit-license-v1.0` no es una licencia open source; el uso comercial y la auditoría deben revisarse en los términos del programa del autor.
- Caveats de producción: aunque el autor declara atestaciones criptográficas (ZK-PCVC, CBF, CNSA 2.0), estas dependen de implementaciones y verificadores propios; su valor probatorio en auditorías externas dependerá de la revisión independiente de los compromisos publicados.
- El checkpoint v23.0 es archivado dentro de la línea del autor; versiones posteriores (v24.0, v34.5.0 con licencia Apache-2.0) están referenciadas, lo que puede afectar el mantenimiento de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-micro-250m-v23.0-sovereign-zk-tactical
- DOI del registro v34.5.0: https://doi.org/10.5281/zenodo.25422892
- DOI v24.0: https://doi.org/10.5281/zenodo.24295340
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
