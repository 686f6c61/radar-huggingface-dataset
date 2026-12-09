# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a es un ajuste fino mediante LoRA y SFT supervisado del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario roger33303 en el contexto de la competicion Halo (white-circle-halo-competition). El modelo está especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689, el Reglamento de Inteligencia Artificial: recibe la documentacion de un sistema de IA, razona sobre la norma en su canal de analisis y devuelve un informe JSON estricto con el estado de cada requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`).

La relevancia tecnica reside en su metodo de entrenamiento: sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339), es decir, aprender a razonar sobre las reglas antes de responder. Se trata de un experimento intermedio, marcado por el propio autor como superseded, dentro de una serie de diez ejecuciones SFT; la variante presentada a concurso fue v5 Charlie. Esta version v5 Alpha se entreno con LoRA de rango 64 sobre las capas de atencion, con el router congelado, sobre una mezcla de datos que incluia unas 900 filas generales para proteger el rendimiento en MMLU.

El resultado es un adaptador PEFT sobre un modelo base de 20 mil millones de parametros de tipo mixture-of-experts, con licencia Apache 2.0. El repositorio ocupa 43,9 GB e incluye el modelo fusionado completo en BF16 en `merged/checkpoint-620/`. La model card advierte que esta ejecucion conservo mejor MMLU pero perdio habilidad en la tarea especifica, por lo que no se llevo mas lejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base gpt-oss-20b; ajuste LoRA sobre atencion |
| Parametros totales | 20 mil millones (modelo base gpt-oss-20b) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y modelo fusionado BF16) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer con mezcla de expertos de 20 mil millones de parametros. Sobre el se aplico un adaptador LoRA de rango 64 y alpha 128, restringido a las capas de atencion y con el router congelado, entrenado con SFT supervisado a una tasa de aprendizaje de 5e-5. El entrenamiento se ejecuto en HF Jobs (identificador 6b147722) sobre 2 GPU H200 con la imagen stock Halo 1.3.0. El checkpoint elegido fue el 620, por tener la menor perdida de evaluacion (0,6478).

Los datos de entrenamiento provienen de roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v5 (tag v1.0.0), una mezcla que combina ejemplos de la tarea de evaluacion de brechas del AI Act con aproximadamente 900 filas generales destinadas a preservar el rendimiento en MMLU. El enfoque metodologico sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar explicitamente sobre los requisitos del reglamento en su canal de analisis antes de emitir el JSON final. No se documenta en la informacion disponible el uso de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto y razonamiento deliberativo sobre normativa: el modelo razona en su canal de analisis sobre el Reglamento (UE) 2024/1689 antes de responder.
- Evaluacion de brechas de cumplimiento: determina si un sistema de IA es de alto riesgo bajo el Articulo 6 y que requisitos le aplican.
- Emision de informes JSON estrictos con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento juridico y de compliance orientado a la documentacion de sistemas de IA.
- Capacidades generales heredadas del modelo base gpt-oss-20b, incluyendo respuesta a preguntas de opcion multiple (MMLU).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento (canal de analisis): si, segun el metodo de Deliberative Alignment.

## Casos de uso

- Auditoria interna de sistemas de IA: el modelo recibe la documentacion de un sistema y devuelve un informe estructurado de brechas frente al AI Act, util para equipos de compliance que necesitan un primer borrador revisable.
- Triaje de clasificacion de riesgo: dado un sistema de IA descrito en documentacion, el modelo razona si cae en la categoria de alto riesgo del Articulo 6 y que obligaciones le vinculan.
- Generacion de listas de verificacion de cumplimiento: a partir de un JSON de estados por requisito, un equipo legal puede derivar tareas pendientes y evidencias faltantes.
- Pre-evaluacion antes de una auditoria formal: el modelo identifica requisitos con informacion insuficiente (`insufficient_information`), lo que orienta que documentacion adicional solicitar.
- Investigacion en alineamiento deliberativo: sirve como referencia reproducible de la etapa SFT de Deliberative Alignment aplicada a un dominio normativo concreto.
- Prototipado de asistentes legales especializados: util como base para experimentar con razonamiento sobre reglas antes de responder, aunque el autor lo marca como experimento superado.
- Evaluacion comparativa de metodos de ajuste: la serie de ejecuciones v1-v7 permite estudiar el equilibrio entre preservar capacidades generales (MMLU) y adquirir habilidad en la tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado v5 Alpha | Referencia base gpt-oss-20b |
|---|---|---|---|
| EU AI Act Gap Cases (eval) | Task score | 0,758 | no ejecutado en eval |
| EU AI Act Gap Cases (test) | Task score | no ejecutado | 0,411 |
| MMLU (Halo exam_qa, validation) | Accuracy | 0,848 | 0,896 |
| MMLU (Halo exam_qa, test) | Accuracy | no ejecutado | 0,840 |
| AIReg-Bench | Kappa ponderado | no ejecutado | 0,744 |

Para contexto, dentro de la misma serie, v5 Charlie obtuvo 0,875 en eval y 0,887 en test, con MMLU validation de 0,847 y test de 0,794, y un kappa de 0,761 en AIReg-Bench. El task score es una puntuacion determinista del Examiner (JSON valido, estado correcto por requisito y reglas del informe), de 0 a 1, sin juez LLM. Las puntuaciones de test son algo optimistas segun el autor, porque el split de test influyo en la seleccion final entre finalistas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en BF16 requiere del orden de 40 GB o mas, coherente con un modelo de 20 mil millones de parametros; los pesos del repositorio ocupan 43,9 GB.
- GPU recomendadas: el autor ejecuto las evaluaciones con vLLM sobre 1 GPU H200; el entrenamiento uso 2 GPU H200.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con cuantizacion agresiva podria ser viable en GPUs de 24 GB, pero no se documenta.
- Opciones de despliegue: vLLM (usado por el autor con temperature 0.3, reasoning_effort low, max_tokens 16000 y `--recount_summary`); otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este ajuste.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (eval) | MMLU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| v5 Alpha (este) | 20B (MoE, LoRA) | no disponible | 0,758 | 0,848 | apache-2.0 | Hugging Face |
| v5 Charlie | 20B (MoE, LoRA) | no disponible | 0,875 | 0,847 | apache-2.0 | Hugging Face |
| v7 Alpha | 20B (MoE, LoRA) | no disponible | 0,872 | 0,835 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | no ejecutado | 0,896 | apache-2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque la informacion disponible no incluye modelos externos comparables en la tarea de evaluacion de brechas del AI Act.

## Limitaciones y advertencias

- Experimento superado: el propio autor lo marca como superseded; la variante presentada a concurso fue v5 Charlie, con mejor rendimiento en la tarea.
- Perdida de habilidad en la tarea: conservo mejor MMLU pero perdio capacidad especifica de evaluacion de brechas, con un task score de 0,758 frente a 0,875 de v5 Charlie.
- Riesgo de alucinacion juridica: al razonar sobre normativa compleja, puede emitir estados incorrectos o justificaciones no fundamentadas; requiere revision humana.
- Puntuaciones de test optimistas: el split de test influyo en la seleccion de finalistas, por lo que los numeros de test no son una estimacion limpia.
- Idiomas: limitado al ingles segun la model card, lo que restringe su uso directo en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las evaluaciones de cumplimiento.
- No apto como sustituto de asesoramiento legal: los informes generados deben validarse por profesionales antes de cualquier decision regulatoria.
- Datos de benchmarks no verificados: los resultados del model-index estan marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base en BF16 del autor: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Variante presentada a concurso (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Espacio del proyecto: https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de evaluacion: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Paper de Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Variantes de la serie: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v2, https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3, https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4, https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5b, https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6, https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b, https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
