# swas-uk/adaption_sap_support_ticket_analysis

## Resumen

`adaption_sap_support_ticket_analysis` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`, un transformer de tipo Mixture of Experts (MoE) con 46,7B parametros totales. Lo publica el usuario `swas-uk` y ha sido generado mediante SFT con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos orientado al analisis de tickets de soporte de SAP.

El adaptador especializa al modelo base en tareas del dominio de soporte tecnico empresarial, con especial enfasis en el ambito "technology" (52% de los datos de entrenamiento). Se distribuye como pesos LoRA en FP32 (0,2 GB de repositorio), pensado para fusionarse con el modelo base o cargarse dinamicamente con la libreria `peft`.

Su relevancia es limitada pero concreta: es un ejemplo de adaptacion de bajo coste de un MoE grande a un dominio vertical, con evaluacion declarada de win rate del 85% frente al modelo base en el dominio technology. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no dispone de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Mixtral-8x7B-Instruct-v0.1 |
| Parametros totales | 46,7B (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | No disponible (el modelo base Mixtral-8x7B activa ~12,9B por token) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; entrenado en BF16 con pesos maestros FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Mixtral-8x7B-Instruct-v0.1`, un modelo MoE con 8 expertos por capa y enrutamiento top-2, con 46,7B parametros totales y aproximadamente 12,9B activos por token. El entrenamiento se realizo con SFT (supervised fine-tuning) mediante AutoScientist de Adaption Labs, con formato de datos de tipo chat y `train_on_inputs` desactivado.

Los hiperparametros declarados son: LoRA con rango 64, alpha 128, dropout 0,05, modulos entrenables `q_proj`, `k_proj`, `v_proj` y `o_proj` (solo las proyecciones de atencion), 5 epocas, batch size "max", learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,05, max grad norm 1 y min lr ratio 0,1. El entrenamiento se hizo en precision mixta BF16, manteniendo los pesos LoRA como maestros FP32 y exportandolos en FP32 sin cuantizacion.

El conjunto de datos consta de 19.584 filas adaptadas con la siguiente distribucion por dominio: technology (52%), corporate-business (9%), code (9%), how-to (7%), hr (4%), legal (2%), data-analysis-visualization (2%), writing-editing-communication (2%), science (2%), medical (2%), math (1%), culture (1%), history (1%), geography (1%), personal-growth (1%) y animal-nature (1%). No se indica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a analisis de tickets de soporte de SAP y dominios empresariales relacionados.
- Razonamiento y respuesta en formato conversacional (chat), heredado del modelo base instruct.
- Capacidad de fusionarse con el modelo base mediante `merge_and_unload()` para inferencia mas rapida.
- Soporte multilingue limitado al ingles (idioma declarado: en).
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.
- El modelo base Mixtral-8x7B-Instruct-v0.1 soporta generacion de codigo, matematicas y razonamiento general, aunque el adaptador esta especializado en el dominio de soporte.

## Casos de uso

- Clasificacion y triaje de tickets de SAP: el adaptador puede recibir el texto de un ticket y devolver una categoria, prioridad o resumen, aprovechando el entrenamiento especifico sobre datos de soporte tecnico (52% del dataset en technology).
- Asistencia a agentes de soporte: generacion de respuestas sugeridas o borradores de contestacion a partir del historial de la incidencia, con el modelo base como motor de lenguaje y el adaptador ajustando el estilo y el dominio.
- Analisis de causa raiz en incidencias empresariales: el modelo puede estructurar sintomas, modulos afectados y pasos de diagnostico a partir de descripciones en lenguaje natural.
- Extraccion de informacion estructurada de tickets: conversion de texto libre en campos como modulo SAP, severidad, cliente o accion recomendada, util en pipelines de ticketing.
- Generacion de documentacion de soporte: redaccion de articulos de base de conocimiento o notas internas a partir de resoluciones previas.
- Clasificacion de dominios mixtos: aunque el foco es technology, el dataset incluye proporciones menores de corporate-business, hr, legal y code, lo que permite cierto grado de enrutamiento o etiquetado en tickets que mezclan areas.
- Evaluacion comparativa de adaptadores: util como referencia para medir el efecto de un LoRA de rango 64 sobre un MoE grande en una tarea vertical concreta.

## Benchmarks y rendimiento

El autor publica una unica metrica de evaluacion: win rate frente al modelo base en un conjunto de test held-out dentro de la distribucion y en un conjunto de test de dominio mas amplio.

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 85% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se detallan el tamano de los conjuntos de evaluacion ni la metodologia de calculo del win rate.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 0,2 GB en FP32; el requisito real lo determina el modelo base Mixtral-8x7B-Instruct-v0.1.
- VRAM estimada para el modelo base en BF16: aproximadamente 90-95 GB de pesos, mas overhead de activaciones y KV cache. En cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4) se reduce a unos 25-30 GB.
- GPU recomendadas: H100 80GB, A100 80GB o configuraciones multi-GPU para BF16. En consumer, una RTX 4090 (24 GB) solo permite cuantizacion agresiva (4-bit o inferior) y con contexto reducido; dos RTX 4090 o una RTX 3090/4090 en configuracion multi-GPU son mas realistas.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador y fusion con `merge_and_unload()`), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de LoRA sin fusionar anade overhead; el autor recomienda fusionar para inferencia mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_sap_support_ticket_analysis (este) | LoRA r=64 sobre 46,7B MoE | No disponible | Adaptador de dominio para soporte SAP | other | Hugging Face, 0 descargas |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B MoE (~12,9B activos) | 32K (segun model card del base) | Modelo general instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de dominio comparables | Variable | Depende del base | Especializacion vertical | Variable | No disponible en la informacion proporcionada |

La comparativa directa con otros adaptadores de dominio no esta disponible en la informacion proporcionada. Frente al modelo base, el adaptador declara un win rate del 85% en el dominio technology, a coste de un posible estrechamiento de capacidades generales.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos; es necesario revisar la licencia del modelo base (Apache 2.0) y las condiciones del autor antes de uso comercial.
- Idioma unico: solo ingles declarado; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia externa de validacion independiente.
- Riesgo de alucinacion heredado del modelo base, agravado en un dominio tecnico donde las respuestas incorrectas sobre SAP pueden tener consecuencias operativas.
- El adaptador solo entrena proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), no las capas MLP ni el enrutador MoE, lo que limita la profundidad de la especializacion.
- Evaluacion limitada: un unico win rate del 85% en technology, sin tamano de test, sin intervalos de confianza y sin benchmarks estandar.
- No se documentan capacidades de tool calling ni de agentes; si se necesitan, dependen del comportamiento del modelo base y no estan validadas tras el ajuste.
- El dataset de entrenamiento incluye dominios muy minoritarios (1-2%), por lo que el rendimiento fuera de technology puede ser erratico.
- La longitud de contexto efectiva no esta documentada para el adaptador; asumir la del modelo base sin validacion puede ser arriesgado.

## Enlaces

- Hugging Face: https://huggingface.co/swas-uk/adaption_sap_support_ticket_analysis
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
