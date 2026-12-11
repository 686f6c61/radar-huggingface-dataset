# SKOPION-Intelligence/skopion-verdict-27b-v21.0-omni-prover

## Resumen

SKOPION Verdict 27B v21.0 OMNI-PROVER es un modelo de clasificación de texto y evaluación automática (LLM-as-a-judge) desarrollado por SKOPION-Intelligence, una iniciativa europea centrada en seguridad digital y cumplimiento normativo. El modelo está diseñado para emitir veredictos estructurados sobre decisiones en entornos regulados, combinando clasificación de decisiones con verificación formal y atestación criptográfica.

La propuesta técnica del modelo gira en torno a tres pilares: verificación formal mediante Lean-4, Z3 y TLA+, pruebas de conocimiento cero del tipo zk-STARK para confidencialidad, y control de riesgo conformal con una tasa de error declarada de alpha = 0.00001 (99,999 % de cobertura). Se distribuye con 27 000 millones de parámetros en precisión BF16 y un peso total declarado de 54,8 GB.

El modelo se posiciona explícitamente en el ámbito del cumplimiento normativo europeo (EU AI Act, NIS2, KRITIS) y estándares de la OTAN (NATO STANAG), con soporte declarado para inglés, alemán y polaco. Su relevancia actual radica en la creciente demanda de sistemas de decisión auditables y criptográficamente verificables en sectores críticos, aunque la ausencia de resultados verificados de forma independiente exige cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); pipeline declarado de text-classification |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, "other") |
| Formato de pesos | no disponible (tamano declarado de 54,8 GB en BF16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta de pipeline `text-classification` y la referencia a un transformer de 27B parametros en BF16. El autor menciona un proceso de entrenamiento con "FP-GRPO" (presumiblemente una variante de GRPO con precision reducida) combinado con modulos de verificacion formal Lean-4/Z3/TLA+ y un esquema criptografico denominado PCVC-v21-zkSTARK. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO convencionales.

Como innovaciones tecnicas se declaran: control de riesgo conformal split-conformal con alpha = 0.00001, atestacion criptografica con zk-STARK (DEEP-FRI de 128 bits) y firmas post-cuanticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA. Tambien se cita un consumo energetico verificado de 6,65 julios por decision en un entorno HPC/edge de referencia. No se aporta informacion sobre atencion lineal, decodificacion especulativa ni detalles del tokenizador.

## Capacidades

- Clasificacion de texto y emision de veredictos estructurados en contextos de decision regulada.
- Evaluacion automatica de modelos (LLM-as-a-judge) y funcionamiento como reward model.
- Verificacion formal declarada mediante Lean-4, Z3 y TLA+ (Wave-18).
- Pruebas de conocimiento cero zk-STARK para confidencialidad de decisiones (Wave-19).
- Tolerancia a fallos bizantinos (BFT) y conformidad SLSA L4 declaradas (Wave-20).
- Control de riesgo conformal con cobertura declarada del 99,999 %.
- Atestacion criptografica post-cuantica (ML-DSA-87, SLH-DSA).
- Soporte multilingue limitado a ingles, aleman y polaco.
- No se declara soporte explicito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de decisiones en infraestructuras criticas (KRITIS): el modelo puede clasificar y emitir veredictos sobre decisiones operativas en sectores regulados por la normativa alemana KRITIS, aportando un registro de decision con control de riesgo conformal declarado.
- Cumplimiento del EU AI Act: uso como componente de evaluacion para clasificar sistemas de IA segun su nivel de riesgo, aprovechando el pipeline de text-classification y los idiomas oficiales cubiertos (en, de, pl).
- Evaluacion automatica de modelos generativos (LLM-as-a-judge): su rol declarado como reward model permite puntuar respuestas de otros modelos en pipelines de evaluacion interna.
- Verificacion formal de especificaciones: integracion con Lean-4, Z3 y TLA+ para validar propiedades de sistemas criticos antes de su despliegue, segun la Wave-18 declarada.
- Decisiones con atestacion criptografica: en entornos donde se requiere demostrar que una decision se tomo conforme a una politica sin revelar los datos subyacentes, mediante zk-STARK y firmas post-cuanticas.
- Analisis de conformidad NIS2 y NATO STANAG: clasificacion de documentacion y evidencias de cumplimiento en organizaciones europeas que operan bajo estos marcos.
- Sistemas distribuidos tolerantes a fallos bizantinos: uso del modelo como componente de consenso o validacion en arquitecturas BFT con garantias SLSA L4 declaradas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35 340 evaluaciones) | Accuracy media (%) | 99,27 | No |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential y Wave-20 Byzantine BFT (%) | Accuracy (%) | 100,00 | No |

Los datos proceden del model-index declarado por el autor y no cuentan con verificacion independiente. No se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; requeriria cuantizacion a 4 bits (no publicada) para aproximarse, con perdida de garantias declaradas.
- Opciones de despliegue: transformers es la unica libreria declarada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara 6,65 julios por decision en un entorno HPC/edge de referencia, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 27B v21.0 OMNI-PROVER | 27B | no disponible | Clasificacion y verificacion formal con atestacion criptografica | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face |
| Qwen2.5-32B-Instruct | 32B | 128K | LLM generico con buen rendimiento en evaluacion | Apache 2.0 | Hugging Face, amplia comunidad |
| Llama 3.3 70B Instruct | 70B | 128K | LLM generico de proposito general | Llama Community License | Hugging Face, amplia comunidad |
| Mistral Large 2 | 123B | 128K | LLM generico con soporte multilingue | Mistral Research License | API y pesos |

La comparacion directa es limitada: los modelos citados son LLM genericos, mientras que SKOPION Verdict se presenta como clasificador especializado con garantias formales y criptograficas. No se dispone de benchmarks comunes para contrastar rendimiento.

## Limitaciones y advertencias

- Los resultados de benchmarks (99,27 % y 100 %) estan declarados por el autor y marcados como no verificados; no deben tomarse como evidencia independiente.
- La licencia es propietaria y especifica (skopion-sovereign-kritis-audit-license-v1.0); es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Solo se declaran tres idiomas (en, de, pl); el rendimiento fuera de ellos es desconocido.
- No se publican detalles de arquitectura, contexto, tokenizador ni datos de entrenamiento, lo que dificulta la reproducibilidad.
- El modelo esta orientado a clasificacion y evaluacion, no a generacion abierta; su uso como LLM conversacional no esta respaldado por la documentacion.
- Riesgo de alucinacion en clasificaciones fuera del dominio de entrenamiento no cuantificado.
- Las afirmaciones sobre verificacion formal, zk-STARK y firmas post-cuanticas no incluyen artefactos publicos auditables en la informacion disponible.
- El consumo energetico declarado (6,65 J/decision) depende de un hardware de referencia no especificado.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v21.0-omni-prover
- DOI principal: https://doi.org/10.5281/zenodo.24009481
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envio JevBench: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
