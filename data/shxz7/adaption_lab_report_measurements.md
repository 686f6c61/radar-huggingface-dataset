# shxz7/adaption_lab_report_measurements

## Resumen

`shxz7/adaption_lab_report_measurements` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `openai/gpt-oss-120b`, un transformer de tipo Mixture-of-Experts de 120.000 millones de parametros. Lo publica el usuario `shxz7` utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, sobre un conjunto de datos orientado a mediciones de informes de laboratorio y dominios cientifico-tecnicos.

El adaptador no es un modelo autonomo: requiere cargar el modelo base y aplicar los pesos LoRA (o fusionarlos). Su interes practico es acotado pero claro: especializa un modelo generalista de gran escala en tareas de interpretacion y generacion de contenido tecnico-cientifico (medicina, ciencia, analisis de datos, codigo) con un coste de entrenamiento bajo (adaptador de 0,2 GB) y sin reentrenar el modelo completo.

Al tratarse de un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto experimental mas que un modelo listo para produccion. La evaluacion publicada se limita a un win rate del 20 % frente al modelo base en el dominio general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `openai/gpt-oss-120b` |
| Parametros totales | 120B en el modelo base; adaptador LoRA con r=64 sobre q_proj, k_proj, v_proj, o_proj (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (heredados del modelo base `gpt-oss-120b`) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; el modelo base admite las cuantizaciones soportadas por `gpt-oss-120b` (no detalladas aqui) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT (supervised fine-tuning) en formato de chat sobre el modelo base `openai/gpt-oss-120b`, que es un transformer con arquitectura Mixture-of-Experts. El entrenamiento se realiza con LoRA de rango 64 y alpha 128, dropout 0,05, sobre los modulos de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`. Se ejecutan 6 epocas con batch size maximo, learning rate 0,0006, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y `max_grad_norm` 1, con `train_on_inputs=false` (solo se calcula la perdida sobre las respuestas).

El adaptador se entrena en precision mixta BF16, pero los pesos entrenables LoRA se mantienen como master weights en FP32 y se guardan directamente en FP32 sin cuantizar. El conjunto de datos contiene 50.872 filas con la siguiente distribucion por dominio: medicina (30 %), ciencia (16 %), analisis de datos y visualizacion (16 %), codigo (11 %), tecnologia (8 %), matematicas (3 %), how-to (3 %), educacion academica (3 %), negocios corporativos (3 %), redaccion y comunicacion (3 %), gobernanza (2 %), cultura (2 %) e historia (2 %). No se documenta el uso de RLHF ni DPO; el metodo declarado es exclusivamente SFT.

## Capacidades

- Generacion de texto en ingles con especializacion en dominios medico-cientificos y tecnicos.
- Razonamiento y respuesta a preguntas sobre mediciones de laboratorio e interpretacion de datos experimentales.
- Generacion y analisis de codigo (11 % del dataset de entrenamiento).
- Analisis de datos y visualizacion (16 % del dataset).
- Matematicas basicas y aplicadas (3 % del dataset).
- Soporte de conversaciones multi-turno en formato chat.
- Capacidades de tool calling, function calling, agentes o modo thinking: no disponibles de forma explicita en la informacion proporcionada (dependen del modelo base `gpt-oss-120b`).
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Interpretacion de informes de laboratorio: el adaptador se ha entrenado con un 30 % de datos medicos, por lo que puede utilizarse para resumir o explicar mediciones clinicas en ingles dentro de un asistente de apoyo a personal sanitario, siempre con supervision humana.
- Asistencia en documentacion cientifica: con un 16 % de datos de ciencia, puede ayudar a redactar secciones de metodos o resultados a partir de mediciones experimentales.
- Analisis exploratorio de datos: el 16 % de datos de analisis y visualizacion permite generar codigo de pandas/matplotlib y explicar graficos en flujos de trabajo de ciencia de datos.
- Generacion de codigo de soporte: el 11 % de datos de codigo permite completar scripts de procesamiento de datos o utilidades en pipelines internos, fusionando el adaptador con el modelo base para reducir latencia.
- Educacion tecnica: el 3 % de datos academicos y el 3 % de how-to permiten construir un tutor que explique conceptos cientificos con ejemplos practicos.
- Redaccion tecnica corporativa: el 3 % de datos de redaccion y el 3 % de negocios permiten generar informes internos o resumenes ejecutivos de contenido tecnico.
- Prototipado de investigacion en adaptacion de modelos: sirve como referencia reproducible de un pipeline AutoScientist con hiperparametros documentados (r=64, alpha=128, 6 epocas) para experimentar con LoRA sobre modelos MoE de 120B.

## Benchmarks y rendimiento

La unica metrica publicada es el win rate frente al modelo base en un conjunto de test fuera de distribucion:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 20 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 20 % indica una mejora moderada en el dominio general segun la evaluacion del autor, pero no se detalla el tamano del conjunto de evaluacion ni el protocolo de comparacion.

## Requisitos de hardware

- VRAM para inferencia: el modelo base `gpt-oss-120b` en BF16 requiere aproximadamente 240 GB de VRAM; en cuantizacion de 8 bits, en torno a 120 GB; en 4 bits, en torno a 60 GB. El adaptador LoRA anade un coste marginal (repo de 0,2 GB).
- GPU recomendadas: para BF16, nodos multi-GPU con A100 80GB (al menos 3), H100 80GB (al menos 3) o H200. Para cuantizacion 4 bits, es posible con 2x A100 80GB o 2x H100 80GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta en cuantizacion 4 bits, dado el tamano del modelo base. Requiere descarga en CPU o configuraciones multi-GPU de centro de datos.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador), vLLM con soporte de adaptadores LoRA, TGI. `llama.cpp` y Ollama dependen de que exista una conversion GGUF del modelo base `gpt-oss-120b`, no confirmada en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `shxz7/adaption_lab_report_measurements` (adaptador sobre `gpt-oss-120b`) | 120B base + LoRA r=64 | no disponible | other | Hugging Face, 0 descargas |
| `openai/gpt-oss-120b` (modelo base) | 120B MoE | no disponible | other | Hugging Face |
| Adaptadores LoRA genericos sobre `gpt-oss-120b` | 120B base + LoRA | no disponible | variable | Hugging Face |

La comparativa con alternativas de la misma categoria (adaptadores LoRA sobre modelos MoE de 120B) no esta disponible en la informacion proporcionada. Frente al modelo base, el adaptador anade especializacion en dominios medico-cientificos a cambio de un posible deterioro en capacidades generales fuera de esos dominios, algo que el win rate del 20 % en el dominio general no permite descartar del todo.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: no puede usarse sin cargar `openai/gpt-oss-120b`.
- Solo soporta ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- La evaluacion publicada es minima (un unico win rate del 20 % en dominio general) y no incluye benchmarks estandar ni detalles del conjunto de test.
- Riesgo de alucinacion en contenido medico: el 30 % de datos medicos no garantiza precision clinica; cualquier uso en salud requiere revision profesional.
- Licencia "other" sin texto de licencia detallado en la informacion proporcionada; las condiciones de uso comercial no estan claras y deben consultarse antes de desplegar.
- El adaptador se guarda en FP32, lo que anade un consumo de memoria no despreciable al fusionarlo con el modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni datos sobre el origen de los datos de entrenamiento (procedencia, consentimiento, calidad).

## Enlaces

- Hugging Face: https://huggingface.co/shxz7/adaption_lab_report_measurements
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Adaption Labs: https://adaptionlabs.ai
