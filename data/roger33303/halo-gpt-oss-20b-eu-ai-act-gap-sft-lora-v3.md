# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 es un ajuste fino mediante LoRA y SFT supervisado del modelo openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo. El modelo está especializado en la evaluacion de brechas de cumplimiento (gap assessment) del Reglamento (UE) 2024/1689, el Reglamento de Inteligencia Artificial de la Union Europea. Su tarea consiste en leer la documentacion de un sistema de IA, razonar sobre la normativa en su canal de analisis y devolver un informe JSON estricto con el estado de cada requisito: `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.

El metodo sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339): el modelo aprende a razonar sobre las reglas antes de responder. La version v3 es un experimento superado dentro de una serie de diez ejecuciones SFT; el modelo presentado a la competicion es la v5 Charlie. En v3 se anadieron filas de chat general (respuestas del modelo base) para detener el bucle degenerativo de v2; el bucle se detuvo, pero no supero a v2 en el split de evaluacion, por lo que nunca se ejecuto sobre el split de test.

El modelo base gpt-oss-20b es un transformer de tipo Mixture of Experts (MoE) de OpenAI con 21 mil millones de parametros totales y aproximadamente 3,6 mil millones activos por token. La adaptacion LoRA emplea rango 64, alpha 128 sobre atencion y expertos, con el router entrenado mediante bias_update, tasa de aprendizaje 5e-5 y checkpoint-150 seleccionado por menor perdida de evaluacion (0.6015).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base openai/gpt-oss-20b; adaptacion LoRA (PEFT) |
| Parametros totales | 21 mil millones (modelo base) |
| Parametros activos | Aproximadamente 3,6 mil millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor sirve el checkpoint fusionado en BF16) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA y checkpoint fusionado BF16) |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer con arquitectura Mixture of Experts. Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128 sobre las capas de atencion y los expertos, con el router entrenado mediante bias_update. El ajuste se realizo con SFT supervisado a una tasa de aprendizaje de 5e-5, sobre el dataset roger33303/halo-eu-ai-act-gap-dataset-sft-mix (tag v1.0.0), que combina casos de evaluacion de brechas del EU AI Act con filas de chat general anadidas especificamente para mitigar el bucle degenerativo observado en la version v2.

El entrenamiento se ejecuto como trabajo de HF Jobs (identificador 6b141499) sobre 2 GPU H200 con la imagen stock Halo 1.3.0. Se selecciono el checkpoint-150 por presentar la menor perdida de evaluacion (0.6015). La innovacion metodologica principal es la aplicacion de la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del reglamento en su canal de analisis antes de emitir la respuesta estructurada, lo que mejora la coherencia del razonamiento normativo.

## Capacidades

- Generacion de texto y razonamiento normativo sobre el Reglamento (UE) 2024/1689.
- Evaluacion de brechas de cumplimiento: determina si un sistema de IA es de alto riesgo bajo el Articulo 6 y que requisitos le aplican.
- Emision de informes JSON estrictos con estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento en canal de analisis antes de la respuesta (estilo deliberativo).
- Capacidades heredadas del modelo base gpt-oss-20b (generacion, codigo, matematicas), aunque el ajuste esta orientado a la tarea de cumplimiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: emplea etiquetas think para el razonamiento previo a la respuesta.

## Casos de uso

- Auditoria automatizada de sistemas de IA: el modelo lee la documentacion tecnica de un sistema y genera un informe de brechas frente al EU AI Act, clasificando cada requisito como cumplido, ausente o no evaluable. Es adecuado por su entrenamiento especifico en la tarea y su salida JSON determinista.
- Triaje de cumplimiento en equipos juridicos: permite preclasificar rapidamente si un sistema cae en la categoria de alto riesgo del Articulo 6, reduciendo el trabajo manual inicial de revision normativa.
- Generacion de checklists de requisitos: a partir de la descripcion de un sistema, el modelo produce la lista de obligaciones aplicables y su estado, util para preparar documentacion de conformidad.
- Integracion en pipelines de gobernanza de IA: la salida JSON estricta facilita su consumo por herramientas de gestion de riesgos y registros de cumplimiento.
- Formacion y simulacion interna: sirve para generar casos de prueba y escenarios de evaluacion que ayuden a los equipos a entender las exigencias del reglamento.
- Investigacion sobre Deliberative Alignment: como ejemplo reproducible de la etapa SFT aplicada a razonamiento normativo, util para estudiar alineamiento deliberativo en dominios legales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Task score, eval split | EU AI Act Gap Cases (eval) | 0.860 |
| Task score, test split | EU AI Act Gap Cases (test) | no ejecutado |
| MMLU val | Halo exam_qa (1.531 preguntas) | no ejecutado |
| MMLU test | Halo exam_qa (14.042 preguntas) | no ejecutado |
| AIReg-Bench kappa | 120 items | 0.624 |

Comparativa con otras ejecuciones de la misma serie (datos del autor):

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v2 | 75 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (3/120 parseados) |
| v3 | 150 | 0.860 | no ejecutado | no ejecutado | no ejecutado | 0.624 |
| v4 | 180 | 0.880 | 0.855 | 0.785 | 0.760 | 0.787 |
| v5 Charlie | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |

El task score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas del informe), de 0 a 1, sin juez LLM. Los splits de evaluacion y test contienen 102 casos cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fusionado en BF16 requiere una GPU de 80 GB o mas, segun el autor.
- GPU recomendadas: H200 (usada por el autor para evaluacion con vLLM); cualquier GPU con 80 GB o mas en BF16.
- Cabe en GPU de consumo: no en BF16; requeriria cuantizacion (no documentada en la informacion disponible) para intentarlo en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--recount_summary`); llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion se realizo con temperatura 0.3, reasoning_effort low y max_tokens 16000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3 | 21B (3,6B activos) | no disponible | no ejecutado (eval 0.860) | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | 21B (3,6B activos) | no disponible | 0.887 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 21B (3,6B activos) | no disponible | 0.411 | apache-2.0 | Hugging Face |

Dentro de la misma serie, v5 Charlie supera a v3 tanto en eval (0.875 frente a 0.860) como en test (0.887 frente a no ejecutado), y es el modelo presentado a la competicion. No se dispone de comparaciones con modelos de otros autores para esta tarea especifica.

## Limitaciones y advertencias

- Experimento superado: el autor indica explicitamente que v3 fue superado por v5 Charlie; no debe usarse como modelo de referencia.
- Nunca evaluado en el split de test: el rendimiento real fuera de evaluacion no esta medido.
- Entrenado unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en razonamiento normativo: las conclusiones sobre aplicabilidad del reglamento deben ser revisadas por profesionales juridicos.
- El task score es una metrica determinista propia del autor, no verificada de forma independiente.
- El AIReg-Bench kappa de 0.624 es inferior al de otras ejecuciones de la serie (v4 0.787, v5 Charlie 0.761).
- Requiere GPU de 80 GB o mas en BF16; no hay informacion sobre cuantizaciones que permitan desplegarlo en hardware menor.
- Licencia apache-2.0 permite uso comercial, pero la calidad del modelo en produccion no esta validada.
- La model card advierte de que la evaluacion se realizo con configuracion especifica (temperatura 0.3, reasoning_effort low); otros ajustes pueden alterar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Modelo presentado a la competicion (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup en Space: https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Dataset de entrenamiento SFT: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix
- Dataset de casos de evaluacion: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Modelo base en BF16: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
