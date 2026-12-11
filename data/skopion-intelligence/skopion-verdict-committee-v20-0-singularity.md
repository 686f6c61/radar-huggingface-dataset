# SKOPION-Intelligence/skopion-verdict-committee-v20.0-singularity

## Resumen

SKOPION Verdict Committee v20.0 Singularity es un sistema de clasificación y evaluación de decisiones publicado por SKOPION-Intelligence bajo la etiqueta `text-classification` en Hugging Face. Se presenta como una cascada de tres modelos (4B + 9B + 27B parámetros, en BF16, con un total declarado de 60,4 GB) orientada a tareas de "LLM as a judge", reward modeling y auditoría de cumplimiento normativo en entornos regulados (KRITIS, NIS2, EU AI Act, STANAG de la OTAN).

El modelo se posiciona como un componente de veredicto con garantías formales: control de riesgo conformal con cobertura declarada del 99,99 % (alfa = 0,0001) y certificados criptográficos de veredicto ("PCVC-v20"). La model card lo describe como "System 1.5 Cascade" y lo marca como superseded por la versión v21.0 OMNI-PROVER.

La información técnica disponible es escasa: no se detallan la arquitectura interna de cada submodelo, el número de tokens de entrenamiento ni los formatos de pesos publicados. Los resultados declarados son responsabilidad del autor y no están verificados de forma independiente (`verified: false` en el model-index).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada de tres modelos (4B + 9B + 27B), descrita como "System 1.5 Cascade"; tipo de transformer no especificado |
| Parámetros totales | 40B agregados (4B + 9B + 27B) |
| Parámetros activos | no disponible (no es un MoE declarado; la cascada no implica activación parcial simultánea) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 en el checkpoint de referencia (60,4 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, `license: other`) |
| Formato de pesos | no disponible (librería `transformers`; formatos concretos no declarados) |

## Arquitectura y entrenamiento

La model card describe el sistema como una "cascada System 1.5" compuesta por tres modelos de 4B, 9B y 27B parámetros, ejecutados de forma secuencial con precisión BF16 y un total de 60,4 GB. No se especifica si los submodelos son transformers densos, si comparten tokenizador ni cómo se realiza el enrutamiento entre etapas. Se mencionan componentes de "Causal do(X)" (inferencia causal contrafactual), "PCVC-v20" (Proof-Carrying Cryptographic Verdict Certificates) y control de riesgo conformal split-conformal con alfa = 0,0001.

No hay información pública en la documentación proporcionada sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles de la tokenización. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal, etc.). El sistema se distribuye con la librería `transformers` y la pipeline `text-classification`, lo que sugiere una interfaz de clasificación más que de generación libre.

## Capacidades

- Clasificación y veredicto de decisiones en dominios regulados (KRITIS, NIS2, EU AI Act, STANAG militar).
- Evaluación tipo "LLM as a judge" y reward modeling sobre respuestas o decisiones de otros sistemas.
- Inferencia causal contrafactual `do(X)` declarada para escenarios de análisis de impacto.
- Control de riesgo conformal con cobertura objetivo del 99,99 % (alfa = 0,0001).
- Emisión de certificados criptográficos de veredicto (PCVC-v20) para trazabilidad y auditoría.
- Capacidades multilingües limitadas a inglés, alemán y polaco.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking", visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de cumplimiento NIS2: el sistema puede clasificar decisiones y evidencias de seguridad de operadores de infraestructuras críticas, emitiendo un veredicto con certificado criptográfico que sirve como prueba auditable ante un regulador.
- Evaluación de riesgos de sistemas de IA conforme al EU AI Act: uso como juez automático que clasifica si una decisión de un sistema de alto riesgo cumple los requisitos documentales, aprovechando la cobertura conformal declarada para acotar el riesgo de error.
- Triaje de incidentes en entornos KRITIS: clasificación de eventos de ciberseguridad en categorías de severidad, con trazabilidad criptográfica de cada veredicto para su incorporación a un registro de incidentes.
- Validación de decisiones en contextos militares/OTAN: aplicación a la clasificación de informes conforme a STANAG, donde el autor declara un 100 % en las suites Wave-15; útil en pipelines de inteligencia que requieran justificación formal de la clasificación.
- Evaluación de modelos y agentes (LLM as a judge): uso como reward model o evaluador en pipelines de RLHF y en la selección de respuestas de otros LLM, con la ventaja de producir una puntuación acompañada de certificado.
- Análisis contrafactual en política pública o seguros: aplicación del operador `do(X)` para estimar el efecto de una intervención sobre una decisión clasificada, con garantías conformales sobre la cobertura del intervalo.
- Verificación documental multilingüe en la UE: clasificación de documentación regulatoria en inglés, alemán y polaco dentro de un mismo flujo de auditoría para empresas con operaciones en esos mercados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones / 108 modelos) | Exactitud media (%) | 99,13 |
| Strict-98 External Mean Accuracy | Exactitud media (%) | 98,95 |
| Wave-15 Military STANAG (8 suites) + Wave-16 Adversarial Omega (8 suites) + Wave-17 Singularity Causal do(X) (12 suites) | Exactitud (%) | 100,00 |

El autor declara además un consumo verificado de 9,10 julios por decisión en ejecución determinista de referencia (HPC/edge). No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de referencia en BF16 ocupa 60,4 GB, por lo que se necesitan al menos 64 GB de VRAM para cargar el sistema completo sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2 × RTX 4090 de 24 GB o 2 × L40S de 48 GB) para repartir los submodelos de la cascada.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo: los 60,4 GB en BF16 exceden los 24 GB de una RTX 4090. Sería necesario cuantizar (no se documentan cuantizaciones oficiales) o usar varias GPU.
- Opciones de despliegue: la librería declarada es `transformers`; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor declara 9,10 J por decisión en hardware de referencia, pero no se especifica la plataforma concreta ni la latencia.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría. La propuesta (cascada de 40B agregados para clasificación y veredicto con garantías conformales y certificados criptográficos) no tiene equivalentes directos documentados en la información proporcionada. Como referencia cualitativa:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SKOPION Verdict Committee v20.0 | 40B (cascada 4B + 9B + 27B) | no disponible | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face |
| Alternativas de clasificación/judge | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks (99,13 %, 98,95 %, 100 %) están declarados por el autor con `verified: false`; no han sido contrastados de forma independiente.
- La model card está marcada como "superseded" por la v21.0 OMNI-PROVER, lo que sugiere que esta versión no recibirá mantenimiento.
- No se documentan sesgos conocidos, pero la orientación a normativa europea y OTAN puede introducir sesgos de dominio en contextos ajenos a la seguridad y el cumplimiento.
- Riesgo de alucinación: no evaluable en la información disponible; el sistema se presenta como clasificador, no como generador libre, pero la cascada de LLM subyacente podría producir veredictos no fundamentados.
- Idiomas limitados a inglés, alemán y polaco; no se declara soporte para castellano.
- Licencia propietaria (`skopion-sovereign-kritis-audit-license-v1.0`) con condiciones no detalladas en la información proporcionada; es imprescindible revisar el enlace de licencia antes de cualquier uso comercial.
- El autor declara garantías conformales del 99,99 %, pero estas dependen del supuesto de intercambiabilidad del split-conformal y no pueden asumirse sin validación sobre la distribución objetivo.
- No se documentan formatos de pesos alternativos (GGUF, AWQ, GPTQ) ni herramientas de despliegue estándar, lo que dificulta la integración en producción.
- El tamaño del checkpoint (60,4 GB) y la falta de cuantizaciones oficiales limitan su uso en infraestructura convencional.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v20.0-singularity
- DOI v21.0.0: https://doi.org/10.5281/zenodo.24009481
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI concepto: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envío a JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
