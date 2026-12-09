# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo (track `ft-gpt-oss`). Su propósito es especializar al modelo en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): el modelo lee la documentacion de un sistema de IA, razona en su canal de analisis sobre la clasificacion de riesgo y los requisitos aplicables, y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

El metodo sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339): aprender a razonar sobre las reglas antes de responder. Se trata de un experimento marcado como superado por el propio autor; el modelo presentado a la competicion es la variante v5 Charlie. Aun asi, v7 Alpha alcanza una puntuacion de tarea de 0,881 en el split de test y 0,872 en el de evaluacion, con un kappa de 0,820 en AIReg-Bench (111 de 120 casos parseados).

El repositorio ocupa 71,9 GB e incluye pesos en safetensors con formato PEFT. La licencia declarada es Apache 2.0 y el unico idioma indicado en la model card es el ingles. No se dispone de informacion sobre la longitud de contexto efectiva del adaptador ni sobre el numero de parametros entrenados mas alla del rango LoRA (r 64, alpha 128).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer openai/gpt-oss-20b |
| Parametros totales | no disponible (modelo base gpt-oss-20b; adaptador LoRA con r 64 y alpha 128) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un transformer del que la model card no detalla la arquitectura interna mas alla de su naturaleza gpt-oss. El entrenamiento consistio en un SFT con LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion y los expertos, con el router entrenado mediante `bias_update`. La tasa de aprendizaje fue de 5e-5 y el checkpoint seleccionado fue el 280, con la menor perdida de evaluacion (0,6208). El trabajo se ejecuto en HF Jobs `6b1574a8` sobre 2 GPU H200 con la imagen estandar de Halo 1.3.0.

Los datos de entrenamiento provienen del dataset roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v7 (tag `v1.0.0`), una mezcla de la version v6 Bravo con filas de matematicas a esfuerzo de razonamiento alto y 71 filas duras adicionales. La innovacion metodologica principal es la aplicacion de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del EU AI Act en su canal de analisis antes de emitir el informe JSON final, lo que reduce respuestas directas sin justificacion normativa.

## Capacidades

- Generacion de texto y razonamiento deliberativo sobre normativa (Reglamento UE 2024/1689).
- Evaluacion de brechas de cumplimiento: clasificacion de riesgo bajo el articulo 6 y determinacion de requisitos aplicables.
- Emision de informes JSON estrictos con estados por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento matematico (se incorporaron filas de matematicas al mix de entrenamiento).
- Capacidad de responder preguntas tipo multiple-choice (evaluado en MMLU).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: canal de analisis con etiquetas think para el razonamiento previo a la respuesta.

## Casos de uso

- Auditoria interna de sistemas de IA de alto riesgo: el modelo recibe la documentacion tecnica de un sistema y devuelve un informe de brechas estructurado, identificando que requisitos del EU AI Act se cumplen y cuales no, lo que permite priorizar remediaciones antes de una evaluacion de conformidad formal.
- Triaje de cumplimiento en equipos juridicos: dado un conjunto de fichas de sistemas, el modelo clasifica cada uno segun el articulo 6 y senala los requisitos vinculantes, reduciendo el trabajo manual de primera revision.
- Generacion de checklists de conformidad: a partir de la descripcion de un sistema, el modelo produce un JSON con el estado de cada requisito, que puede integrarse en herramientas internas de seguimiento de cumplimiento.
- Deteccion de informacion insuficiente: el estado `insufficient_information` permite identificar documentacion que falta antes de iniciar una auditoria, lo que ayuda a completar expedientes tecnicos.
- Formacion y simulacion de auditorias: el modelo puede usarse en entornos de formacion para que equipos de compliance practiquen la evaluacion de casos con retroalimentacion estructurada.
- Investigacion sobre Deliberative Alignment aplicado a dominios regulatorios: sirve como referencia reproducible de un SFT con LoRA sobre gpt-oss-20b para tareas de razonamiento normativo, con splits de evaluacion y test publicados.
- Preprocesamiento en pipelines de revision documental: el informe JSON puede alimentar sistemas de gestion documental o dashboards que agreguen el estado de cumplimiento de una cartera de sistemas de IA.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | Task score | 0,881 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | Task score | 0,872 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0,835 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0,795 |

Comparativa interna de runs publicada por el autor:

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0,411 | 0,896 | 0,840 | 0,744 |
| v5 Charlie (enviado) | 300 | 0,875 | 0,887 | 0,847 | 0,794 | 0,761 |
| v6 Alpha | 260 | 0,885 | 0,891 | 0,702 | 0,670 | 0,724 |
| v6 Bravo | 260 | 0,865 | 0,875 | 0,834 | 0,785 | 0,780 |
| v7 Alpha (este modelo) | 280 | 0,872 | 0,881 | 0,835 | 0,795 | 0,820 |

El autor advierte que el split de test se uso durante la seleccion de modelos (comparacion del prompt docente y puntuacion de seis finalistas), por lo que las puntuaciones de test son algo optimistas. El task score es una metrica determinista del Examiner propio (JSON valido, estado correcto por requisito, reglas del informe), sin juez LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base gpt-oss-20b y de la cuantizacion elegida.
- GPU recomendadas: el autor entreno sobre 2 GPU H200; para inferencia del modelo base se requieren GPU de datacenter (A100, H100, H200) si se usa BF16.
- Cabe en GPU consumer: no disponible; el tamano del repositorio (71,9 GB) sugiere que el adaptador se distribuye junto con artefactos del modelo base, por lo que el despliegue en consumer requiere cuantizacion adicional del base.
- Opciones de despliegue: vLLM (usado por el autor para las ejecuciones de tarea); otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | LoRA r 64 sobre gpt-oss-20b | no disponible | Task score test 0,881; MMLU test 0,795 | apache-2.0 | Hugging Face (153 descargas) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | LoRA sobre gpt-oss-20b | no disponible | Task score test 0,887; MMLU test 0,794 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B (aproximado, segun nombre) | no disponible | Task score test 0,411; MMLU test 0,840 | no disponible | Hugging Face (openai/gpt-oss-20b) |
| v6 Alpha | LoRA sobre gpt-oss-20b | no disponible | Task score test 0,891; MMLU test 0,670 | apache-2.0 | Hugging Face |

No se dispone de comparacion con modelos de proposito general de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimento superado por el propio autor: el modelo enviado a la competicion es v5 Charlie, no esta version.
- Puntuaciones de test potencialmente optimistas: el split de test se uso durante la seleccion de modelos.
- Metricas no verificadas de forma independiente (`verified: false` en el model-index).
- Idioma limitado al ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion en la interpretacion normativa: el modelo puede emitir estados incorrectos o justificaciones erroneas sobre articulos del EU AI Act.
- Posibles sesgos derivados del dataset de entrenamiento y del proceso de seleccion de casos.
- El uso como herramienta de compliance no sustituye la revision juridica profesional; los informes generados deben validarse por expertos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b puede tener condiciones propias que deben revisarse.
- No hay informacion sobre tool calling, capacidades de agente ni longitud de contexto efectiva, lo que limita su uso en pipelines complejos sin validacion previa.
- El tamano del repositorio (71,9 GB) puede dificultar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v7
- Dataset de casos: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Writeup (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Modelo enviado a competicion (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Modelo base en BF16 del autor: https://huggingface.co/roger33303/gpt-oss-20b-BF16
