# SKOPION-Intelligence/skopion-verdict-4b-v20.0-singularity

## Resumen

SKOPION Verdict 4B v20.0 Singularity es un modelo de 4.000 millones de parámetros desarrollado por SKOPION-Intelligence, orientado a la clasificación de decisiones y a la evaluación automática (llm-as-a-judge y reward model) en entornos de cumplimiento normativo crítico. El modelo se presenta como una herramienta de veredicto determinista para dominios regulados: directiva NIS2, EU AI Act, requisitos KRITIS (infraestructuras críticas alemanas) y estándares militares NATO STANAG, con soporte declarado para criptografía post-cuántica y predicción conformal.

La propuesta técnica combina un transformer causal de 4B parámetros afinado con DoRA/LoRA y un módulo de inferencia causal do(X), empaquetado en BF16 (8,04 GB). El autor declara una precisión media del 98,92 % en su matriz externa Strict-118 (120 suites, 35.340 evaluaciones sobre 108 modelos) y una cobertura conformal del 99,99 % con alpha = 0,0001, además de certificados criptográficos de veredicto (PCVC-v20) y un consumo declarado de 0,92 julios por decisión.

Es relevante ahora porque cubre un hueco poco atendido: modelos pequeños y desplegables en edge/HPC que actúan como árbitros auditables en pipelines de gobernanza de IA, en lugar de generadores de texto generalistas. La versión v20.0 ha sido marcada por el autor como superada por v21.0 OMNI-PROVER, lo que conviene tener en cuenta para nuevas integraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con adaptadores Deep DoRA/LoRA y módulo de inferencia causal do(X) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en 8,04 GB); no se detallan otras cuantizaciones |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | safetensors (librería transformers); no se confirma GGUF |
| Pipeline | text-classification |
| Precisión de pesos | BF16 |
| Cobertura conformal | 99,99 % (alpha = 0,0001, split-conformal) |
| Energía declarada | 0,92 J por decisión (referencia determinista HPC/edge) |

## Arquitectura y entrenamiento

El modelo se describe como un transformer causal de 4B parámetros afinado mediante Deep DoRA/LoRA sobre una base no especificada, con un componente adicional de inferencia causal do(X) que el autor asocia a la ola "Singularity" del benchmark. La model card menciona fases de entrenamiento 67–75 y una generación de release v20.0, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifica la ventana de contexto nativa.

Las innovaciones declaradas se centran en la capa de veredicto más que en la arquitectura del transformer: control de riesgo split-conformal con garantía de cobertura del 99,99 %, certificados criptográficos Proof-Carrying Verdict Certificates (PCVC-v20) y un adaptador para JevBench / Decision Index 0.4. El autor reporta una ejecución determinista con 0,92 J por decisión, lo que sugiere un diseño orientado a despliegues de auditoría repetibles más que a generación abierta.

## Capacidades

- Clasificación de decisiones y veredictos en dominios regulados (NIS2, EU AI Act, KRITIS, NATO STANAG).
- Actuación como llm-as-a-judge y reward model en pipelines de evaluación.
- Inferencia causal con notación do(X) para análisis contrafactual declarado.
- Predicción conformal con garantía de cobertura estadística (alpha = 0,0001).
- Emisión de certificados de veredicto criptográficos (PCVC-v20).
- Soporte multilingüe limitado a inglés, alemán y polaco.
- Integración declarada con JevBench / Decision Index 0.4.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Auditoría de cumplimiento NIS2: el modelo puede clasificar evidencias y emitir veredictos con certificado criptográfico, lo que facilita la trazabilidad ante un regulador que exija justificar cada decisión.
- Evaluación automática de respuestas de otros LLM (llm-as-a-judge): su pipeline de text-classification y su calibración conformal permiten puntuar salidas de modelos generativos con umbrales de riesgo controlados.
- Triaje de incidentes en infraestructuras críticas (KRITIS): clasificación determinista de eventos con coste energético declarado de 0,92 J por decisión, adecuado para despliegues en edge con presupuesto térmico limitado.
- Verificación de conformidad con EU AI Act: uso como componente de arbitraje en pipelines de gobernanza que requieran registrar la decisión y su justificación.
- Clasificación de documentación multilingüe en inglés, alemán y polaco: útil en organizaciones centroeuropeas con documentación regulatoria en esos tres idiomas.
- Análisis contrafactual en investigación de incidentes: el módulo do(X) permite plantear escenarios "qué habría pasado si" sobre registros de decisión, siempre que se validen sus resultados fuera del benchmark del autor.
- Evaluación de riesgo en cadenas de suministro militar (STANAG): clasificación de informes con criterios estandarizados, sujeta a validación independiente antes de uso operativo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Accuracy media (%) | 98,92 |
| Strict-98 External Mean | Accuracy media (%) | 98,70 |
| Wave-15 Military STANAG + Wave-16 Adversarial Omega + Wave-17 Singularity Causal do(X) | Accuracy (%) | 100,00 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden del benchmark propietario del autor (SKOPION-Verdict-Bench-120Suites) y no han sido verificadas por terceros.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,04 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB según longitud de secuencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegues de auditoría concurrente; RTX 4090 (24 GB) y RTX 3090 (24 GB) para instancias individuales.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16; con cuantización a 8 bits podría ajustarse a 8 GB, aunque el autor no publica variantes GGUF.
- Opciones de despliegue: transformers (soporte nativo), TGI y vLLM para servir como clasificador; llama.cpp/Ollama no están confirmados al no publicarse GGUF.
- Latencia y throughput: no disponibles de forma independiente; el autor declara 0,92 J por decisión en ejecución determinista de referencia HPC/edge, sin cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v20.0 | 4B | no disponible | Clasificación/veredicto regulatorio | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face |
| Llama Guard 3 (8B) | 8B | 128k (no confirmado en la información) | Clasificación de seguridad de contenido | Llama Community License | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128k | Generación generalista y judge | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | 7B | 32k | Generación generalista y judge | Apache 2.0 | Hugging Face |

Los datos de los modelos comparativos no provienen de la información proporcionada y deben contrastarse con sus model cards oficiales. La comparación directa de rendimiento no es posible porque SKOPION Verdict reporta únicamente sobre su propio benchmark.

## Limitaciones y advertencias

- Los resultados de benchmarks (98,92 % y 100 %) proceden del benchmark propietario del autor y no están verificados de forma independiente; el campo "verified" del model-index es false.
- La licencia skopion-sovereign-kritis-audit-license-v1.0 es propietaria y no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial o despliegue en producción.
- El modelo solo declara soporte para inglés, alemán y polaco; no hay evidencia de robustez en castellano u otros idiomas.
- No se documenta la longitud de contexto, lo que impide planificar su uso en documentos regulatorios extensos sin pruebas previas.
- No se detallan datos de entrenamiento, composición del dataset ni proceso de alineación, lo que dificulta evaluar sesgos y riesgos de alucinación en dominios sensibles.
- El uso en contextos militares (NATO STANAG) y de infraestructuras críticas exige validación humana y auditoría externa; un clasificador no sustituye la responsabilidad legal del operador.
- La versión v20.0 está marcada como superada por v21.0 OMNI-PROVER; para nuevos proyectos conviene evaluar la versión más reciente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopción ni de validación por la comunidad.
- Los certificados PCVC-v20 y la garantía conformal dependen de supuestos estadísticos (intercambiabilidad) que pueden no cumplirse en distribuciones de datos distintas a las del benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v20.0-singularity
- Portal EN del programa: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI v21.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI v20.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24005153
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Contacto: kontakt@skopion.de / kontakt@skopion.pl
