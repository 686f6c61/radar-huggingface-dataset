# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 (vinculado al espacio charlie-halo) en el marco de la competicion White Circle Halo, en la pista `ft-gpt-oss`. El modelo esta especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): lee la documentacion de un sistema de IA, razona sobre la regulacion en su canal de analisis y devuelve un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia del modelo es doble. Por un lado, demuestra una aplicacion concreta de la tecnica Deliberative Alignment (arxiv:2412.16339) al dominio del cumplimiento normativo: el modelo aprende a razonar sobre las reglas antes de responder. Por otro, es un experimento de la familia v5 que el propio autor marca como "superseded": el modelo presentado a la competicion fue v5 Charlie, y v5 Bravo queda como una de las diez ejecuciones SFT de exploracion, con un rendimiento en la tarea (0.828 en eval) inferior al de v4 (0.880) y al de v5 Charlie (0.875).

El adaptador se distribuye como repositorio PEFT sobre el modelo base de 20 mil millones de parametros de OpenAI, con licencia Apache 2.0 y un tamano de repositorio de 80,6 GB (que incluye pesos del adaptador y artefactos de entrenamiento). El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre openai/gpt-oss-20b (adaptador LoRA PEFT); configuracion LoRA r=64, alpha=128 sobre atencion y expertos, router congelado |
| Parametros totales | 20 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No disponible (el modelo base gpt-oss-20b es de tipo MoE, pero el numero de parametros activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y evalua en BF16; el modelo base admite cuantizacion, pero no se especifica) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion y los expertos del modelo base openai/gpt-oss-20b, manteniendo el router congelado. El entrenamiento se realizo con la libreria Halo 1.3.0 (imagen estandar) en HF Jobs `6b147726`, sobre 2 GPU H200, con una tasa de aprendizaje de 2e-5. El checkpoint elegido es el 380, que registro la menor perdida de evaluacion (0.6294). Los datos de entrenamiento provienen del dataset `charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5` (tag `v1.0.0`).

La innovacion metodologica es la aplicacion de la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del EU AI Act en su canal de analisis antes de emitir la respuesta estructurada. El objetivo es que el modelo determine primero si el sistema es de alto riesgo conforme al Articulo 6 y que requisitos le aplican, y despues genere un informe JSON con un estado por requisito. El entrenamiento es puramente SFT (sin RLHF ni DPO declarados). El autor senala que esta ejecucion uso una tasa de aprendizaje mas suave y un router congelado respecto a v5 Alpha.

## Capacidades

- Generacion de texto y razonamiento sobre normativa: analiza documentacion de sistemas de IA y razona sobre el Reglamento (UE) 2024/1689 en su canal de analisis.
- Evaluacion de brechas de cumplimiento: emite un informe JSON estricto con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento deliberativo: sigue el patron de "razonar sobre las reglas antes de responder" propio de Deliberative Alignment.
- Clasificacion de riesgo: determina si un sistema es de alto riesgo segun el Articulo 6 y que requisitos le aplican.
- Salida estructurada: produce JSON valido y verificable de forma determinista.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: modo de razonamiento con `reasoning_effort` configurable (en las evaluaciones se uso `low`); etiquetas think en el canal de analisis.

## Casos de uso

- Auditoria interna de cumplimiento del EU AI Act: el modelo recibe la documentacion de un sistema de IA y devuelve un informe JSON con el estado de cada requisito, lo que permite a equipos de compliance identificar brechas antes de una evaluacion formal.
- Triaje de sistemas de alto riesgo: dado un inventario de sistemas de IA, el modelo determina cuales caen bajo el Articulo 6 y que requisitos les aplican, priorizando el trabajo de revision humana.
- Generacion de borradores de evaluacion de conformidad: la salida estructurada sirve como punto de partida para documentacion de conformidad, con estados `insufficient_information` que senalan que falta evidencia.
- Integracion en pipelines de gobernanza de IA: el JSON determinista puede consumirse en herramientas de gestion de riesgos o en flujos de CI/CD de documentacion regulatoria.
- Formacion y simulacion: el modelo puede usarse para generar casos de evaluacion de brechas que entrenen a equipos legales o de compliance.
- Investigacion en alineamiento deliberativo: sirve como caso de estudio de aplicacion de Deliberative Alignment a un dominio normativo con reglas explicitas y verificables.
- Pre-evaluacion de proveedores: analizar la documentacion de sistemas de IA de terceros antes de su adopcion, detectando requisitos no cubiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | charlie-halo/halo-eu-ai-act-gap-cases, eval | Task score | 0.828 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0.837 |

Comparativa de ejecuciones de la misma familia (datos del autor):

| Ejecucion | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v4 | 180 | 0.880 | 0.855 | 0.785 | 0.760 | 0.787 |
| v5 Alpha | 620 | 0.758 | no ejecutado | 0.848 | no ejecutado | no ejecutado |
| **v5 Bravo** | **380** | **0.828** | **no ejecutado** | **0.837** | **no ejecutado** | **no ejecutado** |
| v5 Charlie | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 (111/120 parseados) |

El task score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM. Los splits eval y test tienen 102 casos cada uno. El autor advierte que los scores de test son algo optimistas porque el split se uso durante la seleccion. Las evaluaciones se hicieron con vLLM en 1 GPU H200, temperatura 0.3, `reasoning_effort` low y max_tokens 16000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este adaptador. El modelo base gpt-oss-20b en BF16 requiere del orden de 40 GB de VRAM; en cuantizaciones de 8 o 4 bits el requisito baja sustancialmente, pero no se detalla en la informacion proporcionada.
- GPU recomendadas: el autor evaluo con 1 GPU H200 y entreno con 2 GPU H200. Para inferencia en BF16 se recomienda H100/H200 o A100 de 80 GB.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la informacion disponible; dependeria de la cuantizacion del modelo base.
- Opciones de despliegue: vLLM (usado por el autor), ademas de PEFT sobre el modelo base. Otras opciones como llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b | 20B (base) + LoRA | no disponible | 0.828 eval (task score) | Apache 2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | 20B (base) + LoRA | no disponible | 0.875 eval / 0.887 test | Apache 2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 | 20B (base) + LoRA | no disponible | 0.880 eval / 0.855 test | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20B | no disponible | 0.411 test | Apache 2.0 | Hugging Face |

Las alternativas mas directas son las otras ejecuciones de la misma familia Halo; v5 Charlie es el modelo presentado a la competicion y supera a v5 Bravo tanto en eval como en MMLU validation. Modelos comparables de otros autores para la misma tarea no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado por el autor como "superseded": no es el modelo presentado a la competicion (ese es v5 Charlie) y rinde por debajo de v4 en la tarea.
- Especializacion estrecha: esta disenado para evaluacion de brechas del EU AI Act; su uso fuera de ese dominio no esta validado.
- Idioma limitado al ingles: no se declaran capacidades multilingues.
- Riesgo de alucinacion en materia legal: puede emitir estados de requisitos incorrectos o incompletos; la salida debe revisarse por profesionales.
- Los scores de test de la familia son algo optimistas segun el propio autor, porque el split de test se uso durante la seleccion de modelos.
- No se declaran datos sobre sesgos, tool calling, agentes ni contexto maximo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo recae en el usuario.
- El repositorio de 80,6 GB incluye artefactos de entrenamiento; el adaptador en si es de menor tamano, pero no se especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo presentado a la competicion (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Ejecucion v4: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo base en BF16 del autor: https://huggingface.co/charlie-halo/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Writeup / demo: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
