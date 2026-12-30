# SKOPION-Intelligence/skopion-verdict-9b-v20.0-singularity

## Resumen

SKOPION Verdict 9B v20.0 Singularity es un modelo de 9.000 millones de parametros publicado por SKOPION-Intelligence, orientado a tareas de clasificacion de texto y evaluacion automatica (llm-as-a-judge y reward modeling) en entornos de cumplimiento regulatorio. Su pipeline declarado es `text-classification` y esta etiquetado para ambitos como KRITIS, NATO STANAG, NIS2, EU AI Act, criptografia post-cuantica e inferencia causal.

La model card lo presenta como un checkpoint archivado: las ponderaciones no se han publicado (`weights_published = false`), por lo que la ficha documenta una instantanea historica de evaluacion y no un modelo descargable en la practica. El autor declara resultados de precision en una matriz externa de 120 suites y 35.340 evaluaciones, con una media declarada del 98,99 %.

Su relevancia actual es limitada pero ilustrativa: sirve como referencia de diseno para sistemas de veredicto con garantias estadisticas (control de riesgo conformal) y certificados criptograficos de decision, un patron emergente en auditoria de IA regulada en la UE. No obstante, al no haber pesos publicos, no es reproducible ni verificable de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como transformers; se mencionan modulos Deep DoRA/LoRA y componente de inferencia causal do(X)) |
| Parametros totales | 9B (9.000 millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Se mencionan BF16 y Edge-FP8; no se detallan mas formatos |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia personalizada, `license: other`) |
| Formato de pesos | No disponible; la model card indica `weights_published = false` (tamano declarado de 18,3 GB en BF16/FP8) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `transformers` y la mencion de tecnicas de ajuste eficiente (Deep DoRA/LoRA) y de un componente de inferencia causal `do(X)`. No se especifican capa por capa, tipo de atencion, ni si emplea atencion lineal o decodificacion especulativa. Tampoco se indica el numero de tokens de entrenamiento ni la composicion del dataset.

El autor declara el uso de control de riesgo split-conformal con cobertura del 99,99 % (`alpha = 0,0001`) y certificados criptograficos de veredicto (`PCVC-v20`), asi como un coste energetico verificado de 2,08 julios por decision en ejecucion determinista. No se documenta si hubo RLHF, DPO u otro tipo de alineacion, ni se aportan detalles sobre el proceso de preentrenamiento.

## Capacidades

- Clasificacion de texto y emision de veredictos binarios o multietiqueta en dominios regulatorios y de seguridad.
- Evaluacion automatica como juez (llm-as-a-judge) y modelado de recompensa.
- Inferencia causal con operador `do(X)` segun la nomenclatura del autor.
- Garantias conformales de cobertura para las decisiones emitidas.
- Emision de certificados criptograficos de veredicto (PCVC-v20).
- Capacidades multilingues limitadas a en, de y pl.
- No se documentan capacidades de generacion abierta, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Auditoria de cumplimiento NIS2: el modelo clasificaria evidencias documentales y emitiria veredictos con certificado criptografico, util para trazabilidad ante un regulador.
- Evaluacion de proveedores bajo EU AI Act: permitiria puntuar riesgos y clasificar documentacion tecnica de sistemas de IA con garantias conformales declaradas.
- Analisis de ciberincidentes en infraestructuras criticas (KRITIS): clasificacion de informes y alertas con salida estructurada de veredicto.
- Triaje en seguridad de la informacion defensiva con criterios NATO STANAG: util si se dispone de acceso al modelo o a su API, dado el etiquetado del autor.
- Judge en pipelines de evaluacion de LLM: aunque no hay pesos publicos, el patron (veredictos con control de riesgo) sirve como diseno de referencia para sistemas de evaluacion reproducibles.
- Verificacion de decisiones en entornos de criptografia post-cuantica: el etiquetado sugiere soporte para clasificacion de conformidad criptografica, aunque no se detalla en la informacion disponible.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (todos con `verified: false`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Exactitud media (%) | 98,99 |
| Strict-98 External Mean | Exactitud media (%) | 98,78 |
| Wave-15 Military STANAG, Wave-16 Adversarial Omega, Wave-17 Singularity Causal do(X) | Exactitud (%) | 100,00 |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores no estan verificadas de forma independiente y corresponden a un checkpoint sin pesos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB para los 9B parametros mas overhead (el autor declara 18,3 GB para el checkpoint en BF16/FP8).
- En FP8: aproximadamente 10-12 GB, segun el formato Edge-FP8 mencionado.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, encaja en A100 40 GB, H100 y L40S; en consumer, seria viable en RTX 4090 (24 GB) en BF16/FP8.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles. La libreria declarada es transformers, pero al no publicarse pesos no hay despliegue posible.
- Latencia y throughput: no disponibles. El autor declara 2,08 julios por decision en ejecucion determinista de referencia, sin detallar hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables dentro de la misma categoria (clasificadores regulatorios de 9B o jueces conformales), y no se han aportado resultados frente a terceros.

## Limitaciones y advertencias

- No se han publicado los pesos (`weights_published = false`): el modelo no es descargable ni reproducible; se trata de una tarjeta de checkpoint archivado.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no existe evaluacion independiente.
- La licencia es personalizada (skopion-sovereign-kritis-audit-license-v1.0) y no se detallan las condiciones de uso comercial; debe revisarse antes de cualquier uso en produccion.
- Solo se declaran tres idiomas (en, de, pl); el rendimiento en castellano u otros idiomas no esta documentado.
- No se documentan longitud de contexto, datos de entrenamiento, sesgos ni tasas de alucinacion.
- Las cifras de cobertura conformal (99,99 %) y de coste energetico (2,08 J/decision) son declaraciones del autor sin verificacion externa.
- Al estar orientado a clasificacion y veredictos, no debe emplearse como modelo generativo general sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v20.0-singularity
- Dataset SKOPION-Verdict-Bench-56Suites: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- DOI v21.0.0: https://doi.org/10.5281/zenodo.24009481
- Record v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo SKOPION: https://zenodo.org/communities/skopion-intelligence/
- Dataset Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envio JevBench: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
