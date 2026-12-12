# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario roger33303 (identificado en la model card como parte del equipo charlie-halo) en el marco de la competición White Circle Halo, en la pista `ft-gpt-oss`. Su propósito es especializar un modelo de lenguaje general en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689, el Reglamento de Inteligencia Artificial de la Union Europea.

El modelo recibe la documentacion de un sistema de IA, razona sobre los requisitos aplicables del reglamento en su canal de analisis y devuelve un informe JSON estricto de brechas, con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`). La metodologia sigue la etapa SFT de Deliberative Alignment: aprender a razonar sobre las reglas antes de responder.

Se trata de un experimento superado dentro de la propia familia de runs del autor: la model card indica explicitamente que la version enviada a la competicion es v5 Charlie, y que este v6 Bravo no supero a aquella. Aun asi, resulta relevante como ejemplo reproducible de ajuste fino con LoRA sobre un modelo MoE de 20B para una tarea de razonamiento normativo con salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE openai/gpt-oss-20b |
| Parametros totales | no disponible (el adaptador LoRA tiene r 64, alpha 128; el modelo base es gpt-oss-20b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre openai/gpt-oss-20b, un transformer con mezcla de expertos (MoE). El adaptador usa rango 64 y alpha 128, aplicado sobre las capas de atencion y sobre los expertos, con el router tambien entrenado mediante `bias_update`. El entrenamiento se realizo con la libreria Halo 1.3.0 sobre HF Jobs `6b15482d`, en 2 GPU H200, con una tasa de aprendizaje de 5e-5. El checkpoint elegido es el 260, el de menor perdida de evaluacion (0.6218).

Los datos de entrenamiento provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6b (tag v1.0.0). La innovacion metodologica es la aplicacion de Deliberative Alignment al dominio normativo: el modelo aprende a razonar sobre los articulos del reglamento en su canal de analisis antes de emitir el informe JSON. Respecto a la version v6 Alpha, esta v6 Bravo sustituye las filas adicionales respondidas por gpt-oss-120b, lo que corrigio casi por completo el olvido catastrofico de v6 Alpha, aunque sin superar a v5 Charlie.

## Capacidades

- Generacion de texto y razonamiento normativo sobre el Reglamento (UE) 2024/1689.
- Evaluacion de brechas de cumplimiento: clasifica cada requisito con uno de cinco estados.
- Salida estructurada en JSON estricto con reglas de formato definidas.
- Razonamiento deliberativo en canal de analisis (etiquetas think) antes de la respuesta final.
- Clasificacion de riesgo segun el articulo 6 del reglamento.
- Capacidades generales heredadas del modelo base gpt-oss-20b (conocimiento general, matematicas basicas), aunque el ajuste esta orientado a la tarea legal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso

- Auditoria interna de sistemas de IA: el modelo lee la documentacion tecnica de un sistema y genera un informe JSON con el estado de cada requisito del reglamento, util para equipos de compliance que necesitan un primer borrador estructurado.
- Triaje de riesgo regulatorio: dado un caso de uso, el modelo razona sobre el articulo 6 y determina si el sistema es de alto riesgo, lo que permite priorizar revisiones legales.
- Pre-revision de expedientes de conformidad: integrado en un pipeline documental, marca que requisitos estan cubiertos y cuales presentan brechas antes de la revision humana.
- Generacion de checklists de cumplimiento: a partir de la descripcion de un sistema, produce una lista de requisitos aplicables con su estado, reutilizable como plantilla de auditoria.
- Formacion y simulacion legal: sirve como entorno de practica para equipos juridicos que quieren contrastar su interpretacion del reglamento con la del modelo.
- Investigacion sobre alineamiento deliberativo: al ser un adaptador reproducible con hiperparametros documentados, permite estudiar como el SFT con razonamiento previo afecta al rendimiento en tareas normativas.
- Prototipado de asistentes regulatorios: base para construir un asistente conversacional especializado en el AI Act, con salida estructurada facil de parsear por herramientas posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases | test | Task score | 0.875 |
| EU AI Act gap assessment | EU AI Act Gap Cases | eval | Task score | 0.865 |
| MMLU (Halo exam_qa) | cais/mmlu | validation | Accuracy | 0.834 |
| MMLU (Halo exam_qa) | cais/mmlu | test | Accuracy | 0.785 |

Comparativa interna de runs del autor (seleccion):

| Run | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v5 Charlie | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v6 Bravo (este) | 260 | 0.865 | 0.875 | 0.834 | 0.785 | 0.780 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 |

El task score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas del informe), sin juez LLM. Los splits eval y test constan de 102 casos cada uno. El autor advierte que el test split no se entreno, pero si se uso durante la seleccion, por lo que las puntuaciones de test estan parcialmente contaminadas.

## Requisitos de hardware

- VRAM para inferencia: al ser un adaptador LoRA sobre gpt-oss-20b, requiere cargar el modelo base completo. La VRAM concreta para el modelo base en BF16 o cuantizado no esta disponible en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en 2 GPU H200. Para inferencia, se puede usar el modelo base en configuraciones de una o varias GPU, pero no se especifican requisitos minimos.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: al ser un adaptador PEFT, se puede servir con frameworks compatibles con PEFT y el modelo base (por ejemplo, vLLM o TGI con soporte de adaptadores), pero no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (test) | MMLU test | Licencia |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b | LoRA sobre gpt-oss-20b | no disponible | 0.875 | 0.785 | apache-2.0 |
| v5 Charlie (mismo autor) | LoRA sobre gpt-oss-20b | no disponible | 0.887 | 0.794 | apache-2.0 |
| v6 Alpha (mismo autor) | LoRA sobre gpt-oss-20b | no disponible | 0.891 | 0.670 | apache-2.0 |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | 0.411 | 0.840 | no disponible en esta ficha |

No se dispone de datos de modelos de la competencia ni de alternativas externas especializadas en el AI Act en la informacion proporcionada. La comparativa se limita a los runs del mismo autor y al modelo base.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que es un experimento superado y que el modelo enviado a la competicion es v5 Charlie, con mejores puntuaciones en test.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse solo en ingles y sobre un corpus normativo concreto, puede presentar sesgos de dominio y de idioma.
- Riesgo de alucinacion: el modelo genera informes JSON con estados por requisito; una clasificacion incorrecta como `met` o `gap` puede tener consecuencias legales si se usa sin revision humana.
- Limitaciones de contexto e idioma: solo se declara ingles; no se especifica la longitud de contexto efectiva del adaptador.
- Contaminacion del test split: el autor advierte que el test split se uso durante la seleccion de modelos, por lo que las puntuaciones de test no son una medida limpia de generalizacion.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial, pero debe verificarse la licencia del modelo base openai/gpt-oss-20b y el cumplimiento del propio reglamento en el despliegue.
- Caveat de produccion: es un adaptador LoRA, no un modelo completo; requiere cargar el modelo base y un stack compatible con PEFT. No se documentan requisitos de hardware ni latencia para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v6b
- Dataset de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Modelo enviado a la competicion (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup en Space: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
