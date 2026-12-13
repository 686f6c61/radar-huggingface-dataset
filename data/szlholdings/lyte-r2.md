# SZLHOLDINGS/lyte-r2

## Resumen

lyte-r2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3.5-0.8B, publicado por SZL Holdings bajo el paraguas de su familia "Llamk'aq" (linea E) y orientado a un vertical inmobiliario denominado "a11oy-estate". No se trata de un modelo completo, sino de un adaptador de bajo rango que modifica el comportamiento del modelo base de 0,8 mil millones de parametros para ajustarlo a un dominio concreto mediante ajuste supervisado (SFT) sobre el dataset propietario SZLHOLDINGS/szl-1-doctrine-sft.

El entrenamiento se realizo con QLoRA y rsLoRA (rank 8, alpha 16) sobre las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con un total de 59 filas de datos y 120 pasos, alcanzando una perdida de entrenamiento medida de 0,7028. El autor documenta explicitamente que la finalizacion del entrenamiento no equivale a aprobacion de despliegue y que el modelo no esta desplegado; el despliegue queda condicionado a revision del propietario y a una evaluacion sustantiva.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion interna con trazabilidad de recibos (receipts) y verificacion de claims, no de un modelo de proposito general. La model card esta construida con un enfasis notable en la auditabilidad (hashes sha256, revisiones de dataset y modelo base, estados MEASURED) mas que en capacidades o rendimiento. La licencia es Apache 2.0 y el repositorio ocupa 0,0 GB, coherente con un adaptador de rango bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA de rank 8; el modelo base declara 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento QLoRA; el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) mediante rsLoRA de rank 8 y alpha 16, cubriendo las siete proyecciones lineales principales del transformer (atencion y MLP). El entrenamiento se ejecuto con Unsloth y QLoRA, con empaquetado automatico (auto packing) y semilla 20260721. El dataset empleado es SZLHOLDINGS/szl-1-doctrine-sft (revision 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) combinado con "governed vertical turns" del dominio inmobiliario, sumando 59 filas y 120 pasos de entrenamiento.

La innovacion tecnica destacable no esta en la arquitectura sino en el aparato de trazabilidad: el repositorio incluye recibos de entrenamiento (training_receipt.unsloth.json, schema szl.training_receipt.v2) con estado MEASURED, hashes sha256 y una auditoria de claims que verifica que los valores declarados en la tarjeta coinciden con los recibos. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal; el ajuste es puramente SFT sobre un conjunto de datos muy reducido.

## Capacidades

- Generacion de texto conversacional sobre el modelo base Qwen3.5-0.8B, con el sesgo de dominio introducido por el adaptador.
- Ajuste orientado a un vertical inmobiliario ("a11oy-estate") segun los tags del repositorio.
- Herencia de las capacidades del modelo base (no verificadas ni documentadas en esta tarjeta).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta declarado).
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes inmobiliarios: el adaptador puede cargarse sobre Qwen3.5-0.8B para experimentar con respuestas de dominio inmobiliario en entornos de laboratorio, dado su caracter de artefacto de investigacion y no de produccion.
- Investigacion sobre ajuste eficiente: sirve como ejemplo reproducible de un pipeline QLoRA + rsLoRA con recibos auditables, util para estudiar trazabilidad de entrenamientos pequenos.
- Evaluacion de tecnicas de gobernanza de datos: el repositorio documenta revisiones de dataset y modelo base, lo que permite auditar como se versionan los insumos de un ajuste.
- Base para experimentos de verticalizacion: equipos que quieran medir cuanto puede especializarse un modelo de 0,8B con 59 filas de datos pueden usar este adaptador como punto de partida.
- Docencia y formacion: util para explicar el formato de adaptadores PEFT, la carga con transformers + peft y la estructura de una model card con verificacion de claims.
- Integracion en pipelines de evaluacion: el smoke eval incluido (evaluations/smoke-eval-r1.json) permite comparar salidas antes y despues del ajuste en un marco controlado.
- No se recomienda su uso en atencion al cliente real, generacion de codigo en produccion ni tareas de razonamiento complejo, dada la ausencia de evaluaciones sustantivas y el tamano del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un smoke eval (evaluations/smoke-eval-r1.json) con estado MEASURED y salidas registradas, pero el propio autor indica que no se reclaman puntuaciones ("no scores claimed"). La unica metrica cuantitativa documentada es la perdida de entrenamiento: 0,7028 sobre 59 filas y 120 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre un modelo de 0,8B, la huella corresponde practicamente a la del modelo base mas el adaptador (de pocos MB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, cabria esperar ejecucion en GPU consumer, pero no se documenta.
- Cabe en GPU consumer: no confirmado por el autor; el tamano del modelo base (0,8B) sugiere que si, pero no hay dato oficial.
- Opciones de despliegue: carga mediante transformers + peft (documentado en el quickstart de la tarjeta). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lyte-r2 (este) | Adaptador LoRA sobre 0,8B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (96 descargas) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (unsloth) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con otros adaptadores o modelos de dominio inmobiliario. La comparacion mas directa es con su propio modelo base, del que no se documentan metricas en esta tarjeta.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo NO esta desplegado y que el despliegue esta bloqueado hasta revision del propietario y una evaluacion sustantiva.
- Dataset de entrenamiento muy reducido (59 filas, 120 pasos): alto riesgo de sobreajuste y de generalizacion limitada fuera del dominio vertical.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad, razonamiento o seguridad.
- Riesgo de alucinacion: inherente al modelo base y no mitigado de forma documentada; el adaptador no incluye mecanismos de verificacion.
- Sesgos conocidos: no documentados, pero el dataset propietario y de dominio estrecho puede introducir sesgos especificos no auditados.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue.
- Longitud de contexto no documentada: no apto para tareas que requieran ventanas largas sin verificacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no otorga aprobacion de despliegue y la responsabilidad de validacion recae en el usuario.
- La model card incluye nombres y terminologia (quechua, "Chakana", "Llamk'aq") de caracter display; no implican capacidades adicionales.
- El repositorio ocupa 0,0 GB y las descargas son 96: ecosistema muy limitado, sin comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/lyte-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Repositorio de wiring: https://github.com/szl-holdings/lyte-services
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/lyte-r2/blob/50b256e3a2d75f392bad9eef03f9a2fff6a16e6c/training_receipt.unsloth.json
