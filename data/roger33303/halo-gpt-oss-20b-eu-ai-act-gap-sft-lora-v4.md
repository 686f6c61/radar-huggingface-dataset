# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el contexto de la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689 (EU AI Act): recibe la documentacion de un sistema de IA y devuelve un informe JSON estricto con el estado de cada requisito normativo (met, gap, insufficient_information, not_applicable o not_assessable). La relevancia actual del modelo radica en que automatiza una tarea de auditoria regulatoria que hasta ahora requiere revision manual por parte de equipos juridicos y de compliance.

Tecnicamente, se trata de un adaptador PEFT (LoRA) con rango 64 y alpha 128 aplicado sobre las capas de atencion y expertos del modelo base, incluyendo el router entrenado con bias_update. El entrenamiento sigue la metodologia de SFT de Deliberative Alignment (arXiv:2412.16339), en la que el modelo aprende a razonar sobre las reglas antes de emitir la respuesta final. El modelo base gpt-oss-20b es un transformer MoE de OpenAI; el adaptador hereda sus caracteristicas arquitectonicas y su ventana de contexto.

Esta version (v4) es un experimento superado segun la propia model card: forma parte de las 10 ejecuciones SFT que sustentaron la entrada en la competicion, y el modelo finalmente enviado fue v5 Charlie. El checkpoint seleccionado es el 180 (menor perdida de evaluacion, 0.573). La licencia es Apache 2.0 y el repositorio ocupa 152 GB, aunque el adaptador en si es de menor tamano que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE openai/gpt-oss-20b |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20B) |
| Parametros activos | no disponible (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un transformer con arquitectura de mezcla de expertos (MoE). El LoRA tiene rango 64 y alpha 128, y se aplica tanto a las capas de atencion como a las de expertos, incluyendo el entrenamiento del router mediante bias_update. La tasa de aprendizaje fue 5e-5 y el trabajo de SFT se ejecuto en HF Jobs (ID `6b14453a`) sobre 2x H200 con la imagen estandar de Halo 1.3.0.

El entrenamiento sigue la etapa SFT de Deliberative Alignment: el modelo aprende a razonar sobre las reglas del EU AI Act en su canal de analisis antes de producir la respuesta. Los datos provienen del dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v4 (tag `v1.0.0`). Esta ejecucion concreta anadio filas de razonamiento juridico auto-destiladas, es decir, respuestas del propio gpt-oss-20b a otros formatos juridicos, conservadas unicamente cuando eran correctas. El checkpoint elegido fue el 180, con una perdida de evaluacion minima de 0.573.

## Capacidades

- Generacion de informes de brechas de cumplimiento del EU AI Act en formato JSON estricto, con un estado por requisito.
- Razonamiento juridico sobre el Reglamento (UE) 2024/1689 en el canal de analisis (etiquetas think) antes de responder.
- Clasificacion de sistemas de IA como de alto riesgo segun el articulo 6 y determinacion de los requisitos aplicables.
- Evaluacion de documentacion de sistemas de IA para detectar informacion faltante (insufficient_information) o no evaluable (not_assessable).
- Capacidades heredadas del modelo base gpt-oss-20b: generacion de texto, razonamiento y respuesta a preguntas de opcion multiple (evaluado en MMLU).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos de la model card.

## Casos de uso

- Auditoria automatizada de cumplimiento del EU AI Act: el modelo lee la documentacion de un sistema de IA y genera un informe JSON con el estado de cada requisito, lo que permite a los equipos de compliance priorizar brechas sin revisar manualmente cada articulo.
- Triaje previo a revision juridica: se usa como primera pasada para identificar que requisitos estan cubiertos, cuales presentan brechas y cuales carecen de informacion, reduciendo el trabajo de los revisores humanos.
- Clasificacion de riesgo de sistemas de IA: el modelo determina si un sistema es de alto riesgo segun el articulo 6 del reglamento, lo que ayuda a las organizaciones a decidir que regimen de obligaciones les aplica.
- Generacion de checklists de documentacion: a partir de la descripcion de un sistema, el modelo produce la lista de requisitos aplicables y el estado de cada uno, util para preparar expedientes tecnicos.
- Integracion en pipelines de evaluacion regulatoria: al devolver JSON estricto, el modelo puede encadenarse en herramientas que agreguen resultados de multiples sistemas y generen dashboards de cumplimiento.
- Formacion y simulacion interna: el modelo puede usarse para generar casos de prueba de auditoria y comparar como distintos sistemas de IA se comportan frente a los requisitos del reglamento.
- Investigacion en alineamiento deliberativo: sirve como ejemplo reproducible de SFT con razonamiento previo sobre reglas, util para estudiar como el ajuste fino afecta al rendimiento en tareas de razonamiento normativo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| EU AI Act gap assessment | EU AI Act Gap Cases | test | task_score | 0.855 |
| EU AI Act gap assessment | EU AI Act Gap Cases | eval | task_score | 0.880 |
| MMLU (Halo exam_qa) | cais/mmlu | validation | accuracy | 0.785 |
| MMLU (Halo exam_qa) | cais/mmlu | test | accuracy | 0.760 |

La model card incluye ademas una comparativa interna entre ejecuciones. Frente al modelo base gpt-oss-20b (task score en test 0.411, MMLU val 0.896, MMLU test 0.840, AIReg-Bench kappa 0.744), la v4 mejora notablemente en la tarea especifica (0.855) pero cae 11 puntos en MMLU de validacion (0.785 frente a 0.896). El AIReg-Bench kappa de la v4 es 0.787. La metrica task_score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito y reglas del informe), sin juez LLM, sobre 102 casos por split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base gpt-oss-20b y de la cuantizacion elegida.
- GPU recomendadas: el entrenamiento se realizo en 2x H200; para inferencia se puede usar el modelo base en configuraciones equivalentes o menores segun cuantizacion.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base.
- Opciones de despliegue: no disponible en la informacion proporcionada (el adaptador es PEFT y requiere cargarse junto al modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (test) | MMLU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 | LoRA sobre 20B | no disponible | 0.855 | 0.785 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | 0.411 | 0.896 | no disponible | Hugging Face (charlie-halo/gpt-oss-20b-BF16) |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | LoRA sobre 20B | no disponible | 0.887 | 0.847 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | LoRA sobre 20B | no disponible | 0.881 | 0.835 | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo proyecto y al modelo base, ya que no se dispone de datos de modelos externos especializados en evaluacion del EU AI Act en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que la v4 es un experimento superado y que el modelo enviado a la competicion fue v5 Charlie.
- Caida de rendimiento general: el MMLU de validacion baja 11 puntos respecto al modelo base (0.785 frente a 0.896), lo que sugiere una perdida de capacidades generales tras el ajuste fino.
- Especializacion estrecha: el modelo esta disenado para la tarea de evaluacion de brechas del EU AI Act y su rendimiento fuera de ese dominio no esta documentado.
- Idioma: los metadatos solo declaran ingles; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion juridica: aunque el modelo sigue un esquema JSON estricto, sus conclusiones sobre el reglamento deben validarse por un profesional juridico antes de usarse en produccion.
- Datos de benchmarks no verificados: todos los resultados proceden del autor y no han sido verificados de forma independiente.
- Fuga en la seleccion del test: la model card reconoce que el split de test se uso durante la seleccion de modelos, por lo que las cifras de test pueden estar optimistamente sesgadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b puede tener sus propias condiciones que deben revisarse.
- Tamano del repositorio: 152 GB, lo que implica requisitos de almacenamiento considerables para su descarga y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v4
- Dataset de evaluacion: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup / Space del proyecto: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Modelo enviado a la competicion (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
