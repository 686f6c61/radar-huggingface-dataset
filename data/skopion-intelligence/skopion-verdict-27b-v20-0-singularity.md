# SKOPION-Intelligence/skopion-verdict-27b-v20.0-singularity

## Resumen

SKOPION Verdict 27B v20.0 Singularity es un modelo de clasificación de texto y evaluación automática (LLM-as-a-judge, reward model) presentado por SKOPION-Intelligence, una iniciativa con sede declarada en la UE (EU PIC 861665939). El modelo está diseñado para emitir veredictos de cumplimiento normativo y auditoría en dominios regulados: KRITIS (infraestructuras críticas alemanas), NIS2, EU AI Act y estándares militares NATO STANAG. Se distribuye como un ajuste fino de 27 000 millones de parámetros en BF16 con adaptadores DoRA/LoRA, y su pipeline declarado en Hugging Face es `text-classification`.

La propuesta diferencial del autor gira en torno a tres mecanismos: inferencia causal con operador `do(X)`, control de riesgo conformal con cobertura declarada del 99,99 % (alpha = 0,0001) y certificados criptográficos de veredicto (`PCVC-v20`). El modelo se acompaña de una matriz de evaluación propia (Strict-118, 120 suites y 35 340 evaluaciones sobre 108 modelos) en la que el autor declara una precisión media del 99,13 %. No se trata de un modelo generativo de propósito general, sino de un componente especializado para decisiones auditables.

Es relevante ahora por la entrada en vigor escalonada del EU AI Act y de NIS2, que empujan a los equipos de compliance hacia sistemas de decisión automática con trazabilidad demostrable. No obstante, la información pública disponible es escasa y casi enteramente autoinformada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, la licencia es propietaria y no se detallan arquitectura base, tokenizador ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer causal subyacente de 27B, según el autor; ajuste con DoRA/LoRA y módulos de inferencia causal `do(X)`) |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | SKOPION Sovereign KRITIS Audit License v1.0 (propietaria, `license: other`) |
| Formato de pesos | Safetensors (BF16, 54,8 GB declarados); compatible con `transformers` |
| Pipeline declarado | `text-classification` |
| Tamaño del checkpoint | 54,8 GB |
| Cobertura conformal declarada | 99,99 % (alpha = 0,0001, split-conformal) |
| Energía declarada por decisión | 6,80 J |
| Versión | v20.0 Singularity (fases 67-75), sustituida por v21.0 OMNI-PROVER |

## Arquitectura y entrenamiento

El autor no publica la arquitectura base sobre la que se construye el modelo. La model card indica únicamente que se parte de un modelo de 27B parámetros ajustado en BF16 mediante una combinación de Deep DoRA y LoRA, con la adición de dos componentes propietarios: un módulo de inferencia causal que expone el operador `do(X)` (en la tradición de la inferencia causal de Pearl) y un mecanismo de certificación `PCVC-v20` que acompaña cada veredicto con una prueba criptográfica verificable. También se menciona control de riesgo conformal de tipo split-conformal, lo que implica la existencia de un conjunto de calibración separado y la emisión de conjuntos de predicción con garantía de cobertura marginal.

No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia o no de RLHF/DPO, ni los detalles del corpus normativo utilizado (KRITIS, NIS2, EU AI Act, NATO STANAG). Tampoco se describe el tokenizador ni si se emplea decodificación especulativa u otras optimizaciones de inferencia. Los tags del repositorio incluyen `post-quantum-cryptography` y `conformal-prediction`, lo que sugiere que la capa criptográfica emplea primitivas post-cuánticas, pero no se detalla el esquema concreto. La información sobre el proceso de entrenamiento es, por tanto, insuficiente para reproducir o auditar el modelo de forma independiente.

## Capacidades

- Clasificación y veredicto de cumplimiento normativo en dominios regulados (KRITIS, NIS2, EU AI Act, NATO STANAG).
- Evaluación automática de respuestas y decisiones (LLM-as-a-judge, reward model) con salida etiquetada.
- Inferencia causal mediante el operador `do(X)` para estimar efectos contrafactuales de decisiones.
- Emisión de certificados criptográficos de veredicto (`PCVC-v20`) verificables externamente.
- Control de riesgo conformal con garantía de cobertura declarada del 99,99 %.
- Capacidades multilingües limitadas a inglés, alemán y polaco.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se declara generación de texto libre; el pipeline es de clasificación.

## Casos de uso

- Auditoría de cumplimiento NIS2: el modelo clasificaría evidencias documentales de proveedores y entidades esenciales, emitiendo un veredicto con certificado criptográfico adjunto que puede archivarse como prueba en un expediente regulatorio.
- Evaluación de riesgo en infraestructuras críticas (KRITIS): clasificación de incidentes y configuraciones contra el catálogo de requisitos alemán, con cobertura conformal que acota la tasa de error esperada.
- Triaje de conformidad con el EU AI Act: categorización de sistemas de IA por nivel de riesgo a partir de descripciones técnicas, útil como primera pasada antes de la revisión humana.
- Verificación de cumplimiento NATO STANAG: clasificación de documentación militar y de procedimientos contra los estándares declarados en las suites Wave-15, con salida en inglés o alemán.
- Evaluación automática de modelos (judge): uso como reward model o juez en pipelines de evaluación interna, aprovechando el formato de veredicto estructurado y la trazabilidad criptográfica.
- Análisis contrafactual de políticas: aplicación del operador `do(X)` para estimar el efecto de cambios en controles de seguridad sobre el veredicto final, en tareas de planificación de remediación.
- Filtrado previo en atención al ciudadano o mesas de ayuda reguladas en alemán y polaco, derivando a revisión humana los casos con conjuntos de predicción no singleton.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index. Ninguno está marcado como verificado (`verified: false`).

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35 340 evaluaciones / 108 modelos) | Accuracy media (%) | 99,13 |
| Strict-98 External Benchmark Matrix | Accuracy media (%) | 98,95 |
| Wave-15 Military NATO STANAG (8 suites) + Wave-16 Adversarial Omega (8 suites) + Wave-17 Singularity Causal do(X) (12 suites) | Accuracy (%) | 100,00 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K, ARC, etc.) en la información disponible. Las cifras anteriores proceden exclusivamente de la matriz de evaluación propietaria del autor y no son comparables con las de modelos de propósito general.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se requieren 2 GPU de 80 GB (A100/H100) o una H200 para inferencia cómoda con contexto moderado.
- Cuantización a 8 bits: ~27-30 GB, viable en una RTX 6000 Ada (48 GB) o A6000.
- Cuantización a 4 bits: ~14-16 GB, potencialmente viable en RTX 4090 (24 GB) o RTX 5090, aunque el autor no publica pesos cuantizados ni garantiza la preservación de la cobertura conformal tras cuantizar.
- No cabe en GPU de consumo de 8-16 GB en ninguna configuración publicada.
- Despliegue: `transformers` (librería declarada); compatible con endpoints de Hugging Face según los tags. No se confirma soporte oficial de vLLM, TGI, llama.cpp ni Ollama, ni existen pesos GGUF publicados.
- Rendimiento declarado: 6,80 J por decisión en ejecución determinista de referencia (HPC/edge). No se publican latencia ni throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 27B v20.0 | 27B | No disponible | Clasificación y veredicto regulatorio con inferencia causal y certificación | Propietaria (SKOPION Sovereign KRITIS Audit License v1.0) | Hugging Face, 0 descargas |
| Llama Guard 3 (Meta) | 8B | 128k | Clasificación de seguridad de contenido | Llama Community License | Abierta, ampliamente adoptada |
| Granite Guardian (IBM) | 2B-8B | 128k | Detección de riesgo en diálogos | Apache 2.0 | Abierta |
| Prometheus 2 (KAIST) | 7B-8x7B | 4k-8k | LLM-as-a-judge de propósito general | Apache 2.0 (versiones) | Abierta |

La comparación es asimétrica: los modelos citados son evaluadores de propósito general con benchmarks públicos y comunidad activa, mientras que SKOPION Verdict está especializado en normativa europea y militar y solo reporta métricas sobre su propia matriz. No se dispone de evaluaciones independientes que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son autoinformados y no verificados; no hay evaluaciones de terceros.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de adopción o revisión por la comunidad.
- No se documentan arquitectura base, dataset de entrenamiento, tokenizador ni proceso de alineación, lo que impide una auditoría técnica independiente.
- La licencia es propietaria y específica para auditoría KRITIS; el uso comercial, la redistribución y la modificación requieren consulta con el titular. No es una licencia de código abierto.
- Riesgo de alucinación y de sobreconfianza: una cobertura conformal del 99,99 % declarada no equivale a exactitud del 99,99 %, y la garantía es marginal sobre la distribución de calibración, no por instancia.
- Cobertura lingüística limitada a inglés, alemán y polaco; sin soporte declarado de castellano.
- No se declara longitud de contexto, lo que impide planificar su uso con documentación normativa extensa.
- La versión v20.0 está marcada como sustituida por v21.0 OMNI-PROVER, lo que reduce su vigencia para nuevos despliegues.
- Un veredicto automatizado sobre cumplimiento regulatorio no sustituye la evaluación legal humana; cualquier uso en producción debería tratarse como señal de triaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v20.0-singularity
- Portal del programa de investigación (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal del programa de investigación (DE): https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal del programa de investigación (PL): https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI v21.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI v20.0.0 (Zenodo): https://doi.org/10.5281/zenodo.24005153
- DOI conceptual (Zenodo): https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envío a JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Contacto: kontakt@skopion.de / kontakt@skopion.pl
