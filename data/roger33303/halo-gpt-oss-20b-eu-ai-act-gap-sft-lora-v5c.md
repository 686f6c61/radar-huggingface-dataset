# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo abierto openai/gpt-oss-20b. Lo desarrolla el usuario roger33303 como participacion en la competicion White Circle Halo (pista `ft-gpt-oss`), y su proposito concreto es auditar documentacion de sistemas de IA frente al Reglamento (UE) 2024/1689 (EU AI Act): determinar si un sistema es de alto riesgo segun el articulo 6, identificar que requisitos le aplican y emitir un informe JSON estricto con el estado de cada requisito (cumplido, laguna, informacion insuficiente, no aplicable o no evaluable).

El modelo no es un modelo base nuevo, sino un adaptador PEFT (LoRA con r 64 y alpha 128 sobre atencion y expertos, con router entrenado) que se carga sobre gpt-oss-20b, un transformer de mezcla de expertos (MoE) de OpenAI publicado con licencia Apache 2.0. La relevancia actual radica en que demuestra una mejora sustancial en una tarea de cumplimiento normativo muy especifica: el score de tarea pasa de 0,411 en el modelo base a 0,887 en el conjunto de test, con una reduccion de la "falsa garantia" (declarar cumplido un requisito que en realidad presenta laguna) de 0,354 a 0,120.

El metodo sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339): el modelo aprende a razonar sobre las reglas en su canal de analisis antes de responder, usando etiquetas think. El checkpoint elegido es checkpoint-300, seleccionado por score de tarea en el split de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE gpt-oss-20b |
| Parametros totales | no disponible (el adaptador LoRA; el base gpt-oss-20b no detalla cifra en la informacion) |
| Parametros activos | no disponible (modelo base MoE; cifra no aportada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16; el adaptador es compatible con el base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un modelo de mezcla de expertos. El LoRA usa rango 64 y alpha 128 sobre las capas de atencion y de expertos, y ademas entrena el router mediante `bias_update`. El entrenamiento es SFT puro (sin etapa RLHF/DPO documentada) con tasa de aprendizaje 5e-5, ejecutado en HF Jobs `6b14f590` sobre 2x H200 con la imagen estandar Halo 1.3.0. El dataset de entrenamiento es roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag v1.0.0).

La innovacion tecnica principal es la aplicacion de Deliberative Alignment: el modelo aprende a razonar explicitamente sobre el articulado del Reglamento (UE) 2024/1689 en su canal de analisis (etiquetas think) antes de emitir el informe JSON. El checkpoint seleccionado es el 300 (por score de tarea en eval), con perdida de evaluacion minima de 0,625 en el checkpoint 240. La evaluacion se realizo con vLLM 0.32.0 sobre 1x H200.

## Capacidades

- Generacion de informes de evaluacion de lagunas (gap assessment) frente al EU AI Act en formato JSON estricto.
- Razonamiento deliberativo sobre normativa: clasifica el nivel de riesgo (articulo 6) e identifica requisitos aplicables antes de responder.
- Clasificacion por requisito con cinco estados: `met`, `gap`, `insufficient_information`, `not_applicable` y `not_assessable`.
- Razonamiento juridico y de cumplimiento normativo (legal-reasoning, compliance).
- Generacion de texto conversacional en ingles.
- Capacidades de conocimiento general heredadas del base (MMLU test 0,794).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Auditoria interna de sistemas de IA de alto riesgo: el modelo recibe la documentacion tecnica de un sistema y devuelve un informe JSON con el estado de cada requisito del Reglamento, lo que permite a equipos de compliance priorizar lagunas antes de una evaluacion formal.
- Pre-evaluacion de conformidad antes de comercializar: dado que distingue entre `gap`, `insufficient_information` y `not_applicable`, sirve para detectar que documentacion falta antes de presentar un expediente.
- Triaje de proveedores y terceros: procesar la documentacion de modelos o servicios de terceros para clasificar su nivel de riesgo y los requisitos que les aplican.
- Generacion de checklists de cumplimiento: a partir de la descripcion de un sistema, producir una lista estructurada de requisitos aplicables y su estado, reutilizable por equipos juridicos.
- Investigacion en alineamiento deliberativo: el adaptador sirve como caso de estudio reproducible de SFT con razonamiento previo sobre reglas, con checkpoints y metricas publicadas por version.
- Formacion y prototipado en entornos de investigacion: al ser un adaptador Apache 2.0 sobre un base abierto, permite experimentar con evaluacion normativa sin depender de APIs propietarias.
- Reduccion de falsa garantia en revisiones: con una tasa de falsa garantia de 0,120 frente a 0,354 del base, es util como segunda opinion automatizada en revisiones donde declarar cumplimiento erroneamente es costoso.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Conjunto de test de gap cases (102 casos), 3 semillas por lado, mismo servidor y ajustes:

| Medida | gpt-oss-20b base | v5 Charlie |
|---|---|---|
| Score de tarea (media de 3 semillas) | 0,411 | 0,887 |
| Informes validos | 74,5% | 99,7% |
| Falsa garantia (laguna real declarada como cumplida) | 0,354 | 0,120 |
| Macro-F1 sobre estados | no disponible | 0,882 |
| MMLU validacion | 0,896 | 0,847 |
| MMLU test (14.042 preguntas) | 0,840 | 0,794 |
| AIReg-Bench kappa (parseo laxo, 120 items) | 0,744 | 0,761 |

Resultados del model-index (declarados por el autor, `verified: false`):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | task_score (media de 3 semillas) | 0,887 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | task_score | 0,875 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | accuracy | 0,847 |
| MMLU (Halo exam_qa) | cais/mmlu, test | accuracy | 0,794 |

## Requisitos de hardware

- El adaptador LoRA es ligero, pero requiere cargar el modelo base gpt-oss-20b completo para inferencia.
- Entrenamiento realizado en 2x H200; evaluacion con vLLM 0.32.0 sobre 1x H200.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion; depende del base y de la cuantizacion elegida.
- Despliegue recomendado: vLLM (version usada en la evaluacion, 0.32.0) sobre GPU de datacenter (H200, H100, A100).
- Compatibilidad con llama.cpp, Ollama o TGI: no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea EU AI Act (test) | MMLU test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| v5 Charlie (este) | LoRA sobre gpt-oss-20b | no disponible | 0,887 | 0,794 | apache-2.0 | Hugging Face |
| gpt-oss-20b base | MoE (cifra no disponible) | no disponible | 0,411 | 0,840 | apache-2.0 | Hugging Face |
| v4 (mismo autor) | LoRA sobre gpt-oss-20b | no disponible | 0,855 | 0,760 | apache-2.0 | Hugging Face |
| v6 Alpha (mismo autor) | LoRA sobre gpt-oss-20b | no disponible | 0,891 | 0,670 | apache-2.0 | Hugging Face |

No se dispone de comparacion con modelos de otros autores para esta tarea especifica en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se documenta soporte multilingue.
- Especializado en una unica tarea (gap assessment del EU AI Act); su uso fuera de ese dominio no esta validado.
- El score de tarea es una metrica propia del autor (Examiner determinista), no un benchmark estandar de terceros; los resultados no estan verificados de forma independiente.
- Riesgo de alucinacion juridica: aunque la falsa garantia baja a 0,120, sigue existiendo; no debe usarse como unica fuente para decisiones de cumplimiento.
- Perdida de rendimiento general respecto al base en MMLU (0,840 a 0,794 en test), lo que sugiere cierto olvido catastrofico en conocimiento general.
- Requiere cargar el modelo base gpt-oss-20b; el repositorio ocupa 152 GB, lo que implica requisitos de almacenamiento y computo considerables.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad juridica de las salidas.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de las metricas de tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Export BF16 del base usado en evaluacion: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos de evaluacion: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Writeup / demo (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Version v4: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Version v6 Alpha: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Version v7 Alpha: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
