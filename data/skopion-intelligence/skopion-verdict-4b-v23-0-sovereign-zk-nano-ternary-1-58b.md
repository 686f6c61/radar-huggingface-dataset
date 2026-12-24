# SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-nano-ternary-1.58b

## Resumen
`skopion-verdict-4b-v23.0-sovereign-zk-nano-ternary-1.58b` es un modelo de clasificación de texto y evaluador (LLM-as-a-judge / reward model) desarrollado por SKOPION-Intelligence dentro de su línea de investigación abierta `SKOPION Verdict`, en su generación v23.0 SOVEREIGN-ZK-HORIZON. Está diseñado para emitir veredictos estructurados sobre cumplimiento normativo y seguridad (KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0, EU AI Act) y para actuar como juez o modelo de recompensa con atestación criptográfica.

El modelo declara 4B parámetros en precisión ternaria de 1,58 bits con valores en {-1, 0, +1}, con un peso total de 1,12 GB. Su propuesta diferencial es combinar el clasificador con compromisos verificables de tipo Zero-Knowledge Proof-Carrying Verdict Commitments (ZK-PCVC) sobre el campo primo Goldilocks y envolturas de seguridad basadas en Control Barrier Functions (CBF), orientadas a despliegue en hardware de borde con un consumo declarado de 0,62 julios por decisión.

Es relevante ahora porque propone un patrón poco habitual: un evaluador pequeño, cuantizado de forma extrema y orientado a despliegue en borde, con evidencias de auditoría verificables. Conviene señalar de entrada que los pesos entrenados son propietarios y que las métricas publicadas no están verificadas de forma independiente (`verified: false` en el model-index).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cuantización ternaria 1,58-bit {-1, 0, +1}; componentes declarados ZK-PCVC (campo Goldilocks) y MZI fotónico |
| Parámetros totales | 4B |
| Parámetros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria 1,58-bit; precisión nativa declarada bfloat16 / PQ2_0 en evaluación |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | `skopion-sovereign-kritis-audit-license-v1.0` (categoría `other`); pesos propietarios |
| Formato de pesos | No disponible (el model card indica que los pesos entrenados no se liberan) |

## Arquitectura y entrenamiento
Se declara un modelo de 4B parámetros con cuantización ternaria de 1,58 bits, lo que reduce el almacenamiento a 1,12 GB. Sobre el clasificador se integran dos mecanismos adicionales: ZK-PCVC, un esquema de compromisos de veredicto con pruebas de conocimiento cero mediante protocolo de Freivalds sobre el campo primo Goldilocks (p = 2^64 − 2^32 + 1), y envolturas de seguridad CBF de tiempo continuo. También se menciona un componente MZI (interferómetro Mach-Zehnder) fotónico, aunque no se detalla su papel en la inferencia.

No se publican datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, procedimiento de alineamiento (RLHF, DPO u otro) ni fases concretas de entrenamiento. La model card indica que las evaluaciones se ejecutaron de forma determinista (temperature = 0,0) en asignaciones de HPC académicas alemanas y europeas, que los pesos y la cabeza de decisión siguen siendo propietarios y que se liberan los registros de evaluación a nivel de ítem en formato JSONL con digests SHA-256 junto con los compromisos ZK-PCVC. El autor reporta 0/64 discrepancias de residuo algebraico en la verificación ZK-PCVC.

## Capacidades
- Clasificación de texto y emisión de veredictos estructurados sobre cumplimiento normativo y seguridad.
- Actuación como LLM-as-a-judge y como reward model para evaluar salidas de otros modelos.
- Evaluación orientada a marcos y estándares: KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0 y EU AI Act.
- Verificación formal declarada mediante Control Barrier Functions y compromisos criptográficos ZK-PCVC.
- Predicción conforme (conformal prediction) como técnica declarada para calibrar la incertidumbre.
- Soporte multilingüe en inglés, alemán y polaco.
- Atestación criptográfica con primitivas post-cuánticas CNSA 2.0 (ML-KEM-1024 / ML-DSA-87).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Auditoría de cumplimiento NIS2 y DORA: el modelo clasifica evidencias y documentación regulatoria y emite un veredicto trazable; los compromisos ZK-PCVC permiten que un auditor verifique la decisión sin acceso a los pesos propietarios.
- Evaluación automática de salidas de otros LLM (LLM-as-a-judge): se emplea como juez determinista con temperature = 0,0 para puntuar respuestas en pipelines de evaluación interna, reduciendo la variabilidad entre ejecuciones.
- Modelo de recompensa en bucles de entrenamiento o selección de datos: su tamaño de 1,12 GB y su perfil de consumo (0,62 J/decisión) lo hacen viable para puntuar grandes volúmenes de candidatos en entornos de HPC académico.
- Control de acceso y verificación de identidad de artefactos en infraestructuras críticas KRITIS: los compromisos ZK permiten atestar decisiones sobre configuraciones o peticiones sin exponer el modelo ni los datos de referencia.
- Despliegue en borde para enclaves OT/ICS: el consumo declarado en HP ZGX Nano AI, Jetson Orin NX o IPC de borde encaja con escenarios de seguridad industrial donde no hay conectividad ni capacidad de cómputo para modelos de mayor tamano.
- Filtrado y moderación multilingüe en alemán, inglés y polaco: clasificación de contenido sensible o no conforme en plataformas con requisitos de la EU AI Act, con predicción conforme para estimar la fiabilidad de cada etiqueta.
- Verificación de conformidad en auditoría con requisitos de evidencia: los registros JSONL con SHA-256 y los compromisos ZK permiten reconstruir la cadena de decisión y adjuntarla a un informe regulatorio.

## Benchmarks y rendimiento
Resultados declarados por el autor (marcados como no verificados de forma independiente en el model-index):

| Benchmark | Métrica | Valor |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones, 126 modelos) | Strict-178 External Mean Accuracy (%) | 98,64 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 ítems con digests SHA-256) | Mean Accuracy (%) | 97,62 |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de terceros en la información disponible. Las cifras anteriores corresponden a conjuntos de evaluación propios del autor y deben interpretarse como tales.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,12 GB en pesos ternarios 1,58-bit; el consumo real dependerá del soporte de kernels ternarios, del estado de la clave KV (longitud de contexto no disponible) y de los mecanismos ZK-PCVC.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 en adelante) siempre que el runtime admita cuantización ternaria; sin soporte nativo, la inferencia puede requerir descomprimir a mayor precisión y multiplicar la huella de memoria.
- GPU recomendadas por el autor: entorno de borde HP ZGX Nano AI y Jetson Orin NX. Para servidor no se especifican modelos.
- Opciones de despliegue: la model card declara `transformers` como librería y `endpoints_compatible`. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, formatos GGUF no disponibles.
- Latencia y throughput: no disponibles. El único dato energético es 0,62 julios por decisión en el hardware de borde indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v23.0 nano-ternary | 4B (1,58-bit ternario) | No disponible | 98,64 % en Strict-178 (autor, no verificado) | skopion-sovereign-kritis-audit-license-v1.0 | Propietarios; no se liberan |
| Alternativas de clasificación pequeño (0,5B–4B) | 0,5B–4B | 4k–32k típicamente | No comparable en el mismo benchmark | Apache 2.0 / MIT / otras | Públicas en su mayoría |
| Alternativas de reward model / juez | 3B–8B | Variable | No comparable en el mismo benchmark | Variable | Variable |

No se dispone de alternativas directamente comparables dentro de la información proporcionada: el conjunto de evaluación Strict-178 es propio del autor y no hay resultados de modelos externos en su misma matrix más allá de la nota de que se evaluaron 126 modelos.

## Limitaciones y advertencias
- Los pesos entrenados y la cabeza de decisión son propietarios; el modelo no puede descargarse ni ejecutarse localmente a pesar de estar alojado en Hugging Face, donde no hay ficheros de pesos disponibles.
- Las métricas publicadas (98,64 % y 97,62 %) no están verificadas de forma independiente (`verified: false`) y proceden de benchmarks propios del autor.
- La model card se declara archivística y remite a versiones posteriores (v24.0, v34.5.0) con identificadores DOI distintos; conviene confirmar que esta es la versión de interés antes de citarla.
- Licencia `skopion-sovereign-kritis-audit-license-v1.0` de categoría `other`: las condiciones de uso comercial no están detalladas en la información disponible y remiten a una página externa; es obligatorio leerla antes de cualquier despliegue en producción.
- Solo se declaran tres idiomas (inglés, alemán y polaco); no hay información sobre el comportamiento fuera de ellos.
- No hay datos sobre longitud de contexto, sesgos, tasa de alucinación en modo generativo ni rendimiento en tareas distintas de la clasificación.
- Las afirmaciones sobre ZK-PCVC, CBF y el componente MZI fotónico no vienen acompañadas de especificaciones reproducibles en la información disponible; deben tratarse como afirmaciones del autor.
- El autor declara 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es posterior al resto de referencias del ecosistema, lo que refuerza la necesidad de validación independiente.

## Enlaces
- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-nano-ternary-1.58b
- DOI versión (Zenodo): https://doi.org/10.5281/zenodo.25422892
- DOI de concepto: https://doi.org/10.5281/zenodo.24005152
- DOI baseline v24.0: https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio de benchmarks en GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Organización en GitHub: https://github.com/SKOPION-Intelligence
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
