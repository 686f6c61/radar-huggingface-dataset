# SKOPION-Intelligence/skopion-verdict-27b-v20.0-singularity

## Resumen

SKOPION Verdict 27B v20.0 Singularity es un modelo de 27.000 millones de parametros desarrollado por SKOPION-Intelligence, orientado a tareas de clasificacion de texto, evaluacion automatica (LLM-as-a-judge) y modelos de recompensa en dominios de cumplimiento normativo y seguridad. El modelo se presenta como una arquitectura transformer de tipo causal con adaptadores Deep DoRA/LoRA sobre una base de 27B en BF16, con un peso total declarado de 54,8 GB.

Su relevancia radica en el enfoque declarado por el autor: evaluacion de decisiones con garantias de cobertura conformal del 99,99% (alpha = 0,0001) y certificados criptograficos de veredicto (PCVC-v20), aplicados a marcos como NIS2, EU AI Act, KRITIS (infraestructuras criticas alemanas) y estandares OTAN STANAG. El modelo soporta ingles, aleman y polaco.

Es importante senalar que la model card indica explicitamente que se trata de un checkpoint archivado con pesos propietarios (`weights_published = false`): la ficha documenta una instantanea historica de evaluacion, no una distribucion de pesos abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con adaptadores Deep DoRA/LoRA y capa de inferencia causal do(X) |
| Parametros totales | 27B |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (peso declarado en BF16; se menciona ejecucion en HPC y edge, sin lista de formatos) |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | No disponible; pesos no publicados (`weights_published = false`) |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano declarado del checkpoint | 54,8 GB (BF16 + Deep DoRA/LoRA + Causal do(X) + PCVC-v20) |

## Arquitectura y entrenamiento

El modelo se describe como un transformer causal de 27B parametros con entrenamiento en BF16 y adaptadores Deep DoRA/LoRA. Sobre esa base se anaden dos componentes propietarios: una capa de inferencia causal denominada do(X) (con notacion de intervencion causal) y un mecanismo de certificados criptograficos de veredicto (PCVC-v20) que acompana cada decision. La model card tambien declara control de riesgo conformal partido (split-conformal) con cobertura garantizada del 99,99% (alpha = 0,0001) y un consumo energetico verificado de 6,80 julios por decision en ejecucion deterministica de referencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor tampoco detalla innovaciones adicionales como decodificacion especulativa o atencion lineal. Cabe advertir que el cifrado de cobertura conformal y los certificados criptograficos son afirmaciones del autor que no van acompanadas en la informacion disponible de verificacion independiente (los resultados del model-index figuran con `verified: false`).

## Capacidades

- Clasificacion de texto y toma de decisiones binarias o multietiqueta con salida de veredicto.
- Evaluacion automatica (LLM-as-a-judge) de respuestas y decisiones de otros modelos.
- Funcion de modelo de recompensa (reward model) para clasificacion de calidad y conformidad.
- Razonamiento de inferencia causal mediante el modulo do(X).
- Cobertura conformal declarada del 99,99% con control de riesgo alpha = 0,0001.
- Emision de certificados criptograficos de veredicto (PCVC-v20) adjuntos a cada decision.
- Capacidades orientadas a cumplimiento: NIS2, EU AI Act, KRITIS y estandares OTAN STANAG.
- Referencias declaradas a criptografia post-cuantica.
- Soporte multilingue en ingles, aleman y polaco.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Evaluacion de modelos en pipelines de IA: usar el modelo como juez para puntuar salidas de otros LLM en tareas de clasificacion o seguridad, aprovechando su rol declarado de LLM-as-a-judge.
- Auditoria de conformidad NIS2: clasificar eventos de seguridad y decisiones operativas de entidades esenciales, generando un veredicto con certificado criptografico adjunto.
- Gestion de incidentes en infraestructuras criticas (KRITIS): filtrar alertas y priorizar respuestas con un modelo entrenado sobre marcos regulatorios alemanes y europeos.
- Verificacion de cumplimiento del EU AI Act: clasificar sistemas o documentacion tecnica en categorias de riesgo y registrar el veredicto para trazabilidad.
- Triage de comunicaciones clasificadas con terminologia OTAN STANAG: clasificar mensajes o informes en ingles, aleman y polaco con criterios estandarizados.
- Investigacion causal sobre politicas de seguridad: aplicar consultas de intervencion do(X) para estimar el efecto de cambios en politicas de acceso o controles sobre resultados observados.
- Filtrado de contenido adversario: el autor declara un 100% en la suite Adversarial Omega, lo que lo hace candidato para deteccion de entradas manipuladas, siempre que se valide de forma independiente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones; 108 modelos) | Precision media externa (%) | 99,13 |
| Strict-98 External Decision & Judge Benchmark Matrix | Precision media externa (%) | 98,95 |
| Wave-15 Military STANAG, Wave-16 Adversarial Omega y Wave-17 Singularity Causal do(X) | Precision (%) | 100,00 |

No se han publicado en la informacion disponible resultados estandares como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El checkpoint declarado ocupa 54,8 GB en BF16, lo que sugiere, como estimacion generica para un modelo de 27B, del orden de 54-60 GB en BF16 antes de cache de contexto. Al no haber cuantizaciones publicadas ni pesos descargables, no se puede confirmar ninguna configuracion.
- GPU recomendadas (estimacion por tamano, no indicada por el autor): A100 80 GB, H100 80 GB o H200 para ejecucion completa en BF16.
- GPU de consumo: la model card menciona ejecucion en "HPC / edge" pero no especifica modelos de GPU. En BF16 un 27B no cabe en RTX 4090 (24 GB); seria necesario cuantizar a 4 bits (aproximadamente 14-16 GB) para caber, pero no hay pesos publicados que lo permitan.
- Opciones de despliegue: el modelo se etiqueta como `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Con pesos no publicados, el despliegue real no es posible con la informacion disponible.
- Latencia y throughput: no disponibles. Solo se declara un consumo verificado de 6,80 julios por decision en ejecucion deterministica de referencia, sin especificar hardware ni lotes.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La benchmark propia se ejecuta, segun el autor, sobre 108 modelos, pero no se detallan los modelos concretos ni sus puntuaciones individuales, por lo que no es posible construir una comparativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| SKOPION Verdict 27B v20.0 Singularity | 27B | No disponible | 99,13% (Strict-118, autor) | skopion-sovereign-kritis-audit-license-v1.0 | No |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pesos no publicados: la propia model card indica `weights_published = false`. El repositorio documenta una instantanea archivada de evaluacion; no es un modelo descargable ni desplegable directamente.
- Resultados no verificados: las metricas del model-index figuran con `verified: false` y proceden de benchmarks declarados por el autor (Strict-118, Strict-98, Wave-15/16/17). Un 100% en las suites declaradas debe tratarse con cautela hasta contar con replicacion independiente.
- Licencia propietaria y restringida: `skopion-sovereign-kritis-audit-license-v1.0` con enlace a la web del autor. No se detallan en la informacion disponible las condiciones de uso comercial; hay que consultar el texto de la licencia antes de cualquier uso en produccion.
- Cobertura conformal y certificados criptograficos: son afirmaciones del autor sin evidencia de terceros en la documentacion disponible.
- Idiomas limitados: solo ingles, aleman y polaco; no se area soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Al tratarse de un clasificador/juez, el riesgo se desplaza a falsos positivos y falsos negativos de clasificacion, no a contenido inventado.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Contexto desconocido: no se declara la longitud maxima de contexto, lo que impide valorar el uso en documentos largos (informes regulatorios, expedientes de auditoria extensos).
- Version superada: el autor indica que v20.0 esta sustituido por v21.0 OMNI-PROVER; la documentacion recomienda el paquete empirico v34.5.0 para la verificacion mas reciente.
- Dependencia de infraestructura propietaria: la capa do(X) y PCVC-v20 no se describen en detalle publico en la informacion disponible, lo que dificulta la auditoria independiente del pipeline.
- Sin soporte documentado de tool calling, agentes o razonamiento multietapa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v20.0-singularity
- Pagina del programa de investigacion (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Pagina del programa de investigacion (DE): https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Pagina del programa de investigacion (PL): https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI concepto: https://doi.org/10.5281/zenodo.24005152
- DOI v21.0.0: https://doi.org/10.5281/zenodo.24009481
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI paquete empirico v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset en Hugging Face: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Documento de envio JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Repositorio de perfil de organizacion: https://github.com/SKOPION-Intelligence/.github
