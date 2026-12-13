# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate

## Resumen

Chimpu qwen35-0.8b-v3-candidate es un adaptador PEFT (LoRA) desarrollado por SZLHOLDINGS sobre el modelo base unsloth/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parametros. El adaptador esta orientado a tareas de extraccion y procesamiento de recibos (receipt agent), dentro de la linea B de la familia Chimpu del autor. Se publica bajo licencia Apache 2.0 y con la libreria PEFT, lo que implica que no es un modelo autonomo sino un conjunto de pesos de adaptacion que requiere cargar el modelo base para su uso.

El modelo se presenta como un candidato de version 3 con un estado declarado como "MEASURED" basado en un conjunto de recibos de evaluacion (eval battery), aunque el propio autor divulga que el informe de entrenamiento lleva la marca NOT-QUALIFIED para la prueba de humo (smoke test). Es relevante para desarrolladores interesados en agentes especializados de dominio muy acotado (documentos financieros, tickets, recibos) que quieran partir de un modelo pequeno y desplegable en hardware modesto.

La informacion publica disponible es limitada: no se documentan idiomas soportados, composicion del dataset de entrenamiento, numero de tokens, ni resultados de benchmarks estandar. La model card esta dominada por elementos de presentacion (banners, badges, leaderboards de la organizacion) y por enlaces a ficheros de recibos de evaluacion, sin una descripcion tecnica detallada del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B); adaptador PEFT/LoRA |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA (por la libreria declarada y los tags `peft` y `adapter`) montado sobre unsloth/Qwen3.5-0.8B, un transformer denso de la familia Qwen 3.5 en su variante mas pequena. No se especifica en la model card el rango del adaptador, las capas objetivo, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona curriculos de SFT (por ejemplo, SZLHOLDINGS/szl-1-doctrine-sft y SZLHOLDINGS/verticals-sft-v1) asociados a algunas de las ejecuciones de evaluacion, lo que sugiere un entrenamiento por etapas de ajuste supervisado, pero sin detalle tecnico publico.

La model card incluye recibos de evaluacion (`eval_battery.json`, `eval_battery_lane5_final.json`, `eval_battery_steward_root.json`) que reportan una puntuacion de 3/6 en la bateria de evaluacion, asi como un `training_report.json` con estado MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED. El autor declara explicitamente que no se reclama una superacion de la prueba de humo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Extraccion de informacion estructurada orientada a recibos y documentos financieros, segun el nombre del repositorio (receipt agent).
- Ajuste de dominio mediante adaptador LoRA sobre un modelo base pequeno, lo que permite especializacion sin reentrenar el modelo completo.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Extraccion de campos de recibos y tickets: el adaptador puede emplearse para convertir texto OCR de recibos en campos estructurados (fecha, importe, comercio, impuestos), aprovechando el ajuste de dominio sobre el modelo base de 0,8B.
- Clasificacion de documentos financieros: dado su tamano reducido, es adecuado para clasificar lotes de documentos en pipelines de ingestion con requisitos de latencia bajos.
- Procesamiento por lotes en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,8B, puede ejecutarse en GPU de consumo o incluso en CPU con cuantizacion, lo que facilita el despliegue en edge o en servidores modestos.
- Prototipado rapido de agentes de dominio: sirve como punto de partida para experimentar con flujos de agente de recibos antes de escalar a modelos mayores.
- Validacion de pipelines de evaluacion: los recibos de evaluacion incluidos permiten reproducir la bateria de pruebas del autor y comparar con futuras versiones del adaptador.
- Filtrado y preprocesado en sistemas de contabilidad: puede usarse como primer paso para normalizar y enrutar documentos antes de un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

Los unicos datos publicados son los recibos de evaluacion del propio autor, que reportan una puntuacion de 3/6 en la bateria de evaluacion interna. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Evaluacion | Resultado | Estado |
|---|---|---|
| eval_battery.json | 3/6 | MEASURED |
| eval_battery_lane5_final.json | 3/6 | MEASURED |
| eval_battery_steward_root.json | 3/6 | MEASURED |
| estate-battery (dataset frontier-54-runs) | 3/6 | MEASURED |
| training_report.json | - | MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo base de 0,8B, la inferencia en fp16 requiere aproximadamente 1,6-2 GB de VRAM; en cuantizacion de 8 bits, en torno a 1 GB; en 4 bits, por debajo de 1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son viables una vez fusionado el adaptador con el modelo base; el adaptador PEFT puede cargarse con la libreria `peft` y `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados por el autor. La comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chimpu qwen35-0.8b-v3-candidate (este modelo) | ~0,8B (base) + adaptador | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| unsloth/Qwen3.5-0.8B (modelo base) | ~0,8B | No disponible | No disponible | Hugging Face |
| Qwen2.5-0.5B / 1.5B (referencia de la familia) | 0,5B / 1,5B | 32K (tipico en la familia) | Apache 2.0 | Hugging Face |

Los datos de la familia Qwen2.5 se incluyen solo como referencia estructural; no se dispone de comparaciones de rendimiento verificadas con este adaptador.

## Limitaciones y advertencias

- El autor declara explicitamente que el informe de entrenamiento lleva la marca NOT-QUALIFIED para la prueba de humo; no se reclama que el modelo supere dicha prueba.
- La puntuacion de 3/6 en la bateria de evaluacion interna es baja y no equivale a una validacion en benchmarks estandar.
- No se documentan sesgos conocidos, pero al derivar de un modelo base pequeno y de un ajuste de dominio acotado, es probable que presente sesgos inheritos al modelo base y al dataset de ajuste.
- Riesgo de alucinacion: elevado en tareas fuera del dominio de recibos, dado el tamano reducido del modelo base.
- Limitaciones de contexto e idioma: no documentadas; se desconoce la ventana de contexto efectiva y los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base unsloth/Qwen3.5-0.8B, cuya licencia no se detalla en la informacion disponible.
- El repositorio ocupa 22 GB, lo que sugiere la presencia de artefactos adicionales (recibos, imagenes, posiblemente pesos del modelo base); conviene revisar el contenido antes de descargarlo completo.
- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organizacion: https://huggingface.co/SZLHOLDINGS
- GitHub: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/receipts/eval_battery.json
- Recibo de evaluacion (lane 5): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/receipts/eval_battery_lane5_final.json
- Recibo de evaluacion (steward root): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/receipts/eval_battery_steward_root.json
- Auditoria de carga del adaptador: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/receipts/adapter_load_audit.json
- Informe de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/training_report.json
- Informe de entrenamiento (smoke NOT-QUALIFIED): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/training_report.salad-smoke-NOT-QUALIFIED.json
- Dataset de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
