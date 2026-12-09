# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 para la competicion White Circle Halo (track `ft-gpt-oss`). El modelo esta especializado en evaluar brechas de cumplimiento (gap assessment) del Reglamento (UE) 2024/1689, el Reglamento de Inteligencia Artificial de la Union Europea. Dado un sistema de IA descrito en documentacion, el modelo razona sobre la normativa en un canal de analisis interno y devuelve un informe JSON estricto con un estado para cada requisito: `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`.

La relevancia del modelo es acotada pero concreta: aplica la etapa SFT del metodo Deliberative Alignment (aprender a razonar sobre las reglas antes de responder) a un dominio regulatorio de alto valor practico y con plazos de cumplimiento inminentes. Se construye sobre gpt-oss-20b, un transformer con mezcla de expertos (MoE) de 20 000 millones de parametros totales, y se distribuye como adaptador PEFT en safetensors con licencia Apache 2.0.

Es importante senalar que la propia model card lo describe como un experimento superado: de las diez ejecuciones SFT presentadas a la competicion, el modelo enviado finalmente fue v5 Charlie. v6 Bravo se incluye como referencia comparativa dentro de la familia, no como el resultado recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre openai/gpt-oss-20b, transformer con mezcla de expertos (MoE) |
| Parametros totales | 20 000 millones (modelo base); el adaptador LoRA es un subconjunto de rango bajo |
| Parametros activos | no disponible (heredado del modelo base; la model card no lo detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador LoRA se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA | r 64, alpha 128 sobre atencion y expertos; router entrenado (bias_update) |
| Tasa de aprendizaje | 5e-5 |
| Checkpoint elegido | checkpoint-260 (menor perdida de evaluacion: 0.6218) |
| Hardware de entrenamiento | 2x H200, imagen Halo 1.3.0, HF Jobs `6b15482d` |
| Tamano del repositorio | 70.1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion y los expertos del modelo base gpt-oss-20b, con el router tambien entrenado mediante `bias_update`. El entrenamiento se realizo con la libreria Halo 1.3.0 sobre dos GPU H200, con una tasa de aprendizaje de 5e-5. El conjunto de datos de entrenamiento es roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v6b (tag `v1.0.0`), y el checkpoint seleccionado fue el 260, por presentar la menor perdida de evaluacion (0.6218).

La innovacion metodologica principal es la aplicacion de la etapa SFT de Deliberative Alignment (paper arXiv 2412.16339): el modelo aprende a razonar explicitamente sobre las reglas del Reglamento (UE) 2024/1689 antes de emitir la respuesta final, usando un canal de analisis separado. Respecto a la iteracion v6 Alpha, esta version sustituye las filas adicionales del dataset por respuestas generadas con gpt-oss-120b, lo que segun el autor corrige casi por completo el olvido catastrofico observado en Alpha (que cayo a 0.702 en MMLU de validacion), aunque no logra superar a v5 Charlie en la tarea objetivo.

## Capacidades

- Generacion de texto y razonamiento estructurado sobre normativa regulatoria de la UE.
- Razonamiento deliberativo en canal de analisis interno antes de la respuesta final.
- Emision de informes JSON estrictos con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Clasificacion de sistemas de IA como de alto riesgo segun el Articulo 6 del Reglamento (UE) 2024/1689.
- Identificacion de requisitos vinculantes aplicables a un sistema de IA descrito en documentacion.
- Capacidades generales heredadas del modelo base gpt-oss-20b (conocimiento general, razonamiento, codigo), parcialmente preservadas segun los resultados de MMLU.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Auditoria interna de cumplimiento del AI Act: el modelo recibe la documentacion tecnica de un sistema de IA y devuelve un informe de brechas con estado por requisito, util para equipos de compliance que necesitan un primer filtro antes de la revision legal humana.
- Triaje de sistemas de alto riesgo: dado un inventario de sistemas de IA, el modelo clasifica cada uno segun el Articulo 6 y senala que requisitos del reglamento le aplican, permitiendo priorizar esfuerzos de adecuacion.
- Generacion de checklists de cumplimiento: a partir de la descripcion de un sistema, el modelo produce una lista estructurada de requisitos con su estado, que sirve como base para planes de accion documentados.
- Deteccion de informacion faltante: el estado `insufficient_information` permite identificar que documentacion adicional debe recopilar el equipo antes de completar una evaluacion de conformidad.
- Pre-revision de expedientes tecnicos: el modelo puede procesar documentacion extensa y generar un borrador de evaluacion que un auditor humano revisa y valida, reduciendo el tiempo de revision inicial.
- Formacion y capacitacion interna: el razonamiento explicito sobre articulos y requisitos sirve como material didactico para equipos juridicos y de ingenieria que deben entender la aplicacion practica del reglamento.
- Investigacion sobre alineamiento deliberativo: el modelo y sus ejecuciones hermanas (v1 a v7) constituyen un caso de estudio publico sobre como el SFT con razonamiento previo afecta al rendimiento en dominios regulatorios y al olvido catastrofico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases, test | Task score | 0.875 |
| EU AI Act gap assessment | EU AI Act Gap Cases, eval | Task score | 0.865 |
| MMLU (Halo exam_qa) | cais/mmlu, validation | Accuracy | 0.834 |
| MMLU (Halo exam_qa) | cais/mmlu, test | Accuracy | 0.785 |

Comparativa dentro de la familia de ejecuciones del autor (task score en test, MMLU test, kappa de AIReg-Bench):

| Ejecucion | Eval | Test | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|
| gpt-oss-20b (base) | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v4 | 0.880 | 0.855 | 0.785 | 0.760 | 0.787 |
| v5 Charlie (enviado) | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v6 Bravo (este modelo) | 0.865 | 0.875 | 0.834 | 0.785 | 0.780 |
| v7 Alpha | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 |

El task score es una metrica determinista del "Examiner" del autor (JSON valido, estado correcto por requisito, reglas del informe), sin juez LLM. Las splits eval y test tienen 102 casos cada una. El propio autor advierte que las puntuaciones de test son algo optimistas porque la split se uso durante la seleccion de modelos.

## Requisitos de hardware

- El adaptador LoRA es ligero, pero requiere cargar el modelo base gpt-oss-20b completo (20 000 millones de parametros) para la inferencia.
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa, un modelo MoE de 20B en BF16 requiere del orden de 40 GB, y en cuantizacion de 4 bits alrededor de 12-16 GB, pero estos valores no los confirma la model card.
- GPU recomendadas: el autor uso 1x H200 para las ejecuciones de tarea con vLLM, y 2x H200 para el entrenamiento.
- GPU de consumo: no confirmado en la informacion disponible; la viabilidad en RTX 4090 u otras GPU de consumo depende de la cuantizacion del modelo base y no esta documentada.
- Opciones de despliegue: vLLM (usado por el autor en las evaluaciones). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (test) | MMLU test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-...-v6b (este) | 20B (LoRA) | no disponible | 0.875 | 0.785 | Apache 2.0 | Hugging Face |
| halo-gpt-oss-20b-...-v5c (enviado) | 20B (LoRA) | no disponible | 0.887 | 0.794 | Apache 2.0 | Hugging Face |
| halo-gpt-oss-20b-...-v7 | 20B (LoRA) | no disponible | 0.881 | 0.795 | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | 0.411 | 0.840 | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de la competencia ni con otros sistemas especializados en cumplimiento del AI Act en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo superado: la propia model card lo califica como experimento superado; el modelo enviado a la competicion fue v5 Charlie, con mejor task score en test (0.887 frente a 0.875).
- Las puntuaciones de test son optimistas: el autor reconoce que la split de test se uso durante la seleccion de modelos, por lo que los resultados no reflejan un rendimiento limpio en datos no vistos.
- Metricas no verificadas de forma independiente: todos los resultados son declarados por el autor y marcados como `verified: false`.
- Solo ingles: el modelo esta entrenado y evaluado en ingles, lo que limita su uso en contextos en castellano u otras lenguas de la UE.
- Riesgo de alucinacion: como todo modelo generativo aplicado a dominio legal, puede inventar requisitos o estados incorrectos; el propio diseno incluye el estado `insufficient_information` precisamente para mitigar esto, pero no lo elimina.
- No sustituye asesoramiento juridico: el modelo produce informes de brechas que requieren validacion por un profesional cualificado antes de cualquier uso en produccion.
- Olvido catastrofico: la ejecucion hermana v6 Alpha mostro una caida severa en MMLU (0.702 en validacion); v6 Bravo lo corrige parcialmente (0.834) pero sigue por debajo del base (0.896).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b tiene sus propias condiciones que deben respetarse.
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentacion extensa.
- Formato de salida estricto: el modelo esta disenado para emitir JSON con un esquema concreto; usos fuera de ese esquema pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-dataset-sft-mix-v6b
- Dataset de evaluacion: https://huggingface.co/datasets/roger33303/halo-eu-ai-act-gap-cases
- Modelo enviado (v5 Charlie): https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Ejecucion v6 Alpha: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6
- Ejecucion v7 Alpha: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Modelo base en BF16 del autor: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Writeup (Space): https://huggingface.co/spaces/roger33303/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
