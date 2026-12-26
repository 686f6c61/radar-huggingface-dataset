# SKOPION-Intelligence/skopion-verdict-micro-250m-v20.0-singularity-tactical

## Resumen
SKOPION Verdict Micro-250M v20.0 SINGULARITY Tactical es un modelo de 250 millones de parametros especializado en clasificacion de texto y evaluacion automatica de decisiones (LLM-as-a-judge / reward model), desarrollado por SKOPION-Intelligence (Alemania) dentro de su programa de investigacion Verdict, orientado a entornos regulados (KRITIS, NIS2, EU AI Act) y de defensa (NATO STANAG).

El modelo se presenta como un checkpoint "archivado" de la generacion v20.0 (fases 67-75), ya superado por la version v21.0 OMNI-PROVER, con pesos no publicados (`weights_published = false`). Su propuesta tecnica combina inferencia causal `do(X)`, control de riesgo conformal con cobertura del 99,99% (`alpha = 0.0001`) y certificados criptograficos de veredicto de tipo proof-carrying (`PCVC-v20`), con un consumo declarado de 0,09 julios por decision en hardware de borde.

Es relevante como referencia para quienes disenan pipelines de auditoria, evaluacion automatica o deteccion de cumplimiento normativo en hardware muy restringido (UAV tactico, radio SDR, Raspberry Pi 5), aunque la ausencia de pesos publicados limita su uso real a la replicacion de la metodologia y al estudio de sus benchmarks declarados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se etiqueta como `transformers` causal; detalles internos no publicados) |
| Parametros totales | 250M (~250 millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria "other") |
| Formato de pesos | no disponible (no se publican pesos: `weights_published = false`) |

## Arquitectura y entrenamiento
La model card describe un modelo de 250 millones de parametros etiquetado como `skopion-verdict` con pipeline `text-classification`, orientado a tareas de evaluacion de decisiones, razonamiento causal `do(X)` y verificacion adversarial. No se aportan detalles publicos sobre la arquitectura interna (tipo de transformer, atencion, capas, dimension oculta) ni sobre la composicion exacta del conjunto de entrenamiento (numero de tokens, mezcla de datos, presencia de RLHF/DPO).

Las innovaciones tecnicas destacadas por el autor son: (1) inferencia causal con operadores `do(X)` para evaluar contrafactuales; (2) control de riesgo conformal split-conformal con garantia de cobertura 99,99% (`alpha = 0.0001`); (3) certificados criptograficos proof-carrying `PCVC-v20` asociados a cada veredicto; y (4) una huella energetica declarada de 0,09 J por decision en dispositivos de borde. El modelo se enmarca en la generacion v20.0 SINGULARITY (fases 67-75) y esta formalmente superado por la version v21.0 OMNI-PROVER. Dado que los pesos no estan publicados, no es posible reproducir ni auditar el entrenamiento a partir del repositorio.

## Capacidades
- Clasificacion de texto y emision de veredictos binarios/multiclase orientados a juicio automatico (LLM-as-a-judge, reward model).
- Evaluacion de cumplimiento normativo en dominios KRITIS, NIS2 y EU AI Act (segun etiquetas declaradas por el autor).
- Razonamiento causal `do(X)` y evaluacion contrafactual (Wave-17 Singularity Causal).
- Deteccion adversarial (Wave-16 Adversarial Omega) y conformidad con estandares militares NATO STANAG (Wave-15 Military).
- Salida con garantias conformales de cobertura (99,99%) y certificados criptograficos proof-carrying (PCVC-v20).
- Soporte multilingue limitado a ingles, aleman y polaco.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo "thinking".

## Casos de uso
- Auditoria de cumplimiento NIS2/KRITIS: el modelo puede clasificar evidencias documentales y emitir un veredicto con certificado PCVC que acredita la decision, util en informes regulatorios que exigen trazabilidad.
- Evaluacion automatica de respuestas de otros LLM: actua como juez con garantia conformal de cobertura, reduciendo el riesgo de falsos positivos en pipelines de evaluacion continua.
- Analisis adversarial en ciberseguridad: la Wave-16 Adversarial Omega sugiere uso en deteccion de intentos de manipulacion o evasion en clasificadores previos antes de derivar a un analista humano.
- Alertas en hardware de borde con presupuesto energetico minimo: 0,09 J/decision y ~0,48 GB permiten desplegarlo en Raspberry Pi 5, radios SDR o sistemas BMC en air-gap, donde un LLM de mayor tamano no cabe.
- Clasificacion de mensajes en entornos tacticos multilingues (en/de/pl): util en comunicaciones NATO STANAG o en operaciones multinacionales donde se requiere triaje rapido de texto.
- Verificacion de politicas en pipelines CI/CD: como clasificador ligero de pull requests o artefactos contra reglas regulatorias, con salida verificable criptograficamente.
- Investigacion academica en conformal prediction: referencia metodologica para replicar control de riesgo con `alpha = 0.0001` sobre tareas de clasificacion (los pesos no son accesibles, por lo que la replicacion es metodologica y no directa).

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (metricas en porcentaje de accuracy, no verificadas externamente, `verified: false`):

| Benchmark / Metrica | Valor declarado |
|---|---|
| Strict-118 External Mean Accuracy (120 suites / 35.340 evaluaciones / 108 modelos) | 98,79% |
| Strict-98 External Mean Accuracy | 98,54% |
| Wave-15 Military STANAG + Wave-16 Adversarial Omega + Wave-17 Singularity Causal do(X) | 100,00% |

Dataset asociado: `SKOPION-Intelligence/SKOPION-Verdict-Bench-120Suites` (tipo referenciado como `SKOPION-Verdict-Bench-56Suites`). No se han publicado en la informacion disponible resultados de benchmarks estandar del sector (MMLU, HumanEval, GSM8K, etc.) comparables con modelos publicos.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,48 GB en el formato distribuido segun la model card (compatible con cuantizacion adicional; tipos concretos no disponibles).
- GPU recomendadas: el autor cita despliegue en Raspberry Pi 5, radios SDR, UAV tactico y BMC air-gap, lo que implica que funciona en CPU ARM y hardware embebido. En GPU, cualquier tarjeta consumer reciente (RTX 3060 o superior) es sobrada para 250M.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (e incluso en iGPU/CPU).
- Opciones de despliegue: al estar en `transformers` y llevar la etiqueta `endpoints_compatible`, deberia poder servirse con TGI, vLLM, Ollama o llama.cpp, aunque **los pesos no estan publicados**, por lo que solo aplica si el usuario tiene acceso al checkpoint propietario.
- Latencia y throughput: no disponibles. El autor declara 0,09 J por decision en hardware de borde, pero no datos de latencia ni tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|---|
| SKOPION Verdict Micro-250M v20.0 | 250M | no disponible | Clasificador / judge causal con conformal | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | No publicados | Benchmarks internos ~98,8% declarados |
| Qwen2.5-0.5B-Instruct | ~500M | 32K | LLM causal generalista | Apache 2.0 | Publicos | Puede actuar como judge, sin garantias conformales |
| SmolLM2-360M-Instruct | 360M | 8K | LLM causal generalista | Apache 2.0 | Publicos | Alternativa abierta para clasificacion ligera |
| DeBERTa-v3-small | ~44M | 512 | Clasificador encoder | MIT | Publicos | Especializado en clasificacion, mas ligero |

No hay una comparativa directa 1:1 en la informacion disponible, ya que SKOPION es propietario y su pipeline (conformal + PCVC) no aparece en los modelos abiertos listados.

## Limitaciones y advertencias
- **Pesos no publicados**: la model card indica explicitamente `weights_published = false`. El modelo no es descargable ni desplegable por terceros; es un checkpoint archivado.
- **Benchmarks no verificados**: las cifras 98,79% y 100% provienen del model-index del autor con `verified: false`; no se han replicado de forma independiente.
- **Version obsoleta**: declarado superado por v21.0 OMNI-PROVER; conviene consultar la version vigente si el interes es operativo.
- **Cobertura idiomatica limitada**: solo ingles, aleman y polaco; no hay soporte declarado para castellano.
- **Licencia restrictiva**: `skopion-sovereign-kritis-audit-license-v1.0` es propietaria; el uso comercial esta sujeto a los terminos del autor y no se detallan en el repositorio.
- **Riesgo de alucinacion y sesgos**: no se documentan evaluaciones de sesgo ni tasas de alucinacion; al ser un clasificador, el error se manifiesta como falsos positivos/negativos en veredictos.
- **Sin documentacion de arquitectura**: no se puede auditar la arquitectura, la composicion del dataset ni el proceso de entrenamiento.
- **Etiquetas normativas**: el modelo se promociona para NIS2, KRITIS, EU AI Act y NATO STANAG, pero no se aportan certificaciones externas que respalden esas afirmaciones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-micro-250m-v20.0-singularity-tactical
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI v21.0.0: https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- DOI v34.5.0 (verificacion empirica): https://doi.org/10.5281/zenodo.25422892
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- GitHub del programa: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envio a JevBench Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
