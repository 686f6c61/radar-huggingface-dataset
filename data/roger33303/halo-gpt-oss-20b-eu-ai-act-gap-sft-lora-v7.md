# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el marco de la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo esta especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentacion de un sistema de IA, razona sobre la regulacion y devuelve un informe JSON estricto con el estado de cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

Tecnicamente es un adaptador PEFT con rango 64 y alpha 128 aplicado sobre atencion y expertos del modelo base, con el router tambien entrenado. El ajuste sigue la metodologia de la etapa SFT de Deliberative Alignment (arXiv 2412.16339), es decir, aprender a razonar sobre las reglas antes de responder. Se entreno sobre el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v7 con 2x H200.

Es relevante porque aborda un nicho regulatorio concreto con un formato de salida verificable y determinista, y porque la model card documenta de forma transparente toda la serie de experimentos (v1 a v7) con sus puntuaciones. No obstante, el propio autor lo etiqueta como "superseded experiment": el modelo enviado a la competicion fue v5 Charlie, y v7 Alpha quedo por detras de este en los splits de seleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con mezcla de expertos (gpt-oss-20b) |
| Parametros totales | no disponible (adaptador LoRA sobre base de 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion y los expertos del modelo base gpt-oss-20b, que es un transformer con mezcla de expertos. El router tambien se entrena mediante `bias_update`. El checkpoint elegido es el 280, seleccionado por tener la menor perdida de evaluacion (0.6208). La tasa de aprendizaje fue 5e-5 y el trabajo de SFT se ejecuto en HF Jobs con 2 GPU H200 usando la imagen estandar Halo 1.3.0.

El entrenamiento sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del EU AI Act en su canal de analisis antes de emitir la respuesta final. Los datos provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v7 (tag v1.0.0), que combina el mix v6 Bravo con filas de matematicas a alto esfuerzo de razonamiento y 71 filas adicionales dificiles. La salida se estructura como un informe JSON estricto con un estado por requisito.

## Capacidades

- Evaluacion de brechas de cumplimiento del EU AI Act: analiza documentacion de sistemas de IA y determina si son de alto riesgo bajo el Articulo 6 y que requisitos aplican.
- Razonamiento deliberativo sobre normativa: usa un canal de analisis interno (etiquetas think) para razonar sobre el Reglamento (UE) 2024/1689 antes de responder.
- Generacion de informes JSON estrictos con estados por requisito: `met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`.
- Razonamiento matematico (se incluyeron filas de matematicas en el dataset de entrenamiento a alto esfuerzo).
- Generacion de texto y respuesta conversacional (pipeline text-generation).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria interna de cumplimiento del EU AI Act: el modelo recibe la documentacion tecnica de un sistema de IA y devuelve un informe JSON con el estado de cada requisito regulatorio, lo que permite a los equipos de compliance priorizar brechas antes de una auditoria formal.
- Triaje de sistemas de alto riesgo: dado un inventario de sistemas de IA, se puede usar para clasificar cuales caen bajo el Articulo 6 y que obligaciones les aplican, gracias a su razonamiento deliberativo sobre la normativa.
- Generacion de checklists de cumplimiento: a partir de la descripcion de un sistema, el modelo produce la lista de requisitos aplicables con su estado, util para preparar documentacion regulatoria.
- Pre-evaluacion de proveedores: evaluar la documentacion de terceros (proveedores de IA) frente a los requisitos del reglamento antes de contratar o desplegar sus sistemas.
- Formacion y soporte a equipos legales: el modelo puede explicar, razonando paso a paso, por que un requisito se marca como brecha o como informacion insuficiente, sirviendo de apoyo a analistas juridicos.
- Integracion en pipelines de revision documental: al emitir JSON estricto y verificable, su salida puede parsearse automaticamente en herramientas de gestion de cumplimiento, siempre que se valide el formato.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment (EU AI Act Gap Cases) | test | Task score | 0.881 |
| EU AI Act gap assessment (EU AI Act Gap Cases) | eval | Task score | 0.872 |
| MMLU (Halo exam_qa) | validation | Accuracy | 0.835 |
| MMLU (Halo exam_qa) | test | Accuracy | 0.795 |

Comparativa interna de la serie de experimentos del autor (task score y MMLU):

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v5 Charlie (enviado) | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v6 Bravo | 260 | 0.865 | 0.875 | 0.834 | 0.785 | 0.780 |
| v7 Alpha (este modelo) | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 (111/120 parseados) |

Nota: el task score es una puntuacion determinista del "Examiner" del autor (JSON valido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM. Los splits eval y test tienen 102 casos cada uno; el test no se uso en entrenamiento pero si durante la seleccion de modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este adaptador; al cargarse sobre gpt-oss-20b en BF16 se requiere el espacio del modelo base mas el del adaptador (el repo ocupa 71.9 GB, lo que sugiere pesos en precision alta).
- GPU recomendadas: el entrenamiento se realizo en 2x H200; para inferencia se recomienda al menos una GPU con suficiente memoria para el modelo base de 20B en BF16 (A100 80GB, H100, H200).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; dependeria de la cuantizacion del modelo base, que no se documenta.
- Opciones de despliegue: no se especifican en la model card; al ser un adaptador PEFT sobre gpt-oss-20b, seria desplegable con las herramientas compatibles con el modelo base (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (test) | MMLU test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-...-v7 (este) | LoRA sobre 20B | no disponible | 0.881 | 0.795 | apache-2.0 | Hugging Face |
| halo-...-v5 Charlie (enviado) | LoRA sobre 20B | no disponible | 0.887 | 0.794 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | 0.411 | 0.840 | no disponible en esta ficha | Hugging Face |
| v6 Alpha | LoRA sobre 20B | no disponible | 0.891 | 0.670 | apache-2.0 | Hugging Face |

No se dispone de comparacion con modelos de otros autores especializados en EU AI Act en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "superseded experiment" por el propio autor: el modelo enviado a la competicion fue v5 Charlie, que supera a v7 en los splits de seleccion (0.887 frente a 0.881 en test).
- El test split se uso durante la seleccion de modelos (comparacion de prompts, puntuacion de finalistas y cambio de envio), por lo que las puntuaciones de test no son una medida completamente limpia de generalizacion.
- Resultados no verificados de forma independiente: el task score es una metrica propia del autor, determinista pero disenada por el mismo equipo.
- Riesgo de alucinacion en materia legal: el modelo puede emitir estados de requisitos incorrectos o inventar referencias regulatorias; no sustituye asesoramiento juridico profesional.
- Idioma limitado al ingles segun la model card.
- Formato de salida estricto: requiere validacion del JSON en produccion; en la propia serie experimental se documentan casos de bucles (v2) y de salidas no parseables (v2 y v7 con 111/120 parseados en AIReg-Bench).
- Licencia apache-2.0 en el adaptador; conviene verificar la licencia del modelo base gpt-oss-20b para uso comercial.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Longitud de contexto y requisitos de cuantizacion no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v7
- Dataset de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Repositorio Halo: https://github.com/whitecircle/halo
- Space del writeup: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
