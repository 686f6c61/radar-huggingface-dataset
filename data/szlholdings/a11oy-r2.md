# SZLHOLDINGS/a11oy-r2

## Resumen

a11oy-r2 (nombre de visualizacion Llamk'aq r2) es un adaptador LoRA PEFT desarrollado por SZL Holdings sobre el modelo base unsloth/Qwen3.5-0.8B. No es un modelo independiente: se distribuye como pesos de adaptador en formato safetensors que deben cargarse junto al modelo base Qwen3.5-0.8B para su uso. El entrenamiento se realizo con Unsloth usando rsLoRA de rango 8 y alpha 16 sobre las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj).

El adaptador esta orientado a un dominio muy concreto: toma de decisiones gobernadas dentro de la arquitectura "a11oy estate" de SZL Holdings, con la restriccion explicita de que puede retener (HOLD) y bloquear (BLOCK) pero no ejecutar acciones. El entrenamiento se hizo sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft combinado con turnos verticales gobernados y filas muestreadas de a11oy-code-sft-v1, con 81 filas, 120 pasos y una perdida de entrenamiento registrada de 0.9912.

Su relevancia es limitada y de nicho: se trata de un adaptador experimental con muy pocas descargas (150) y sin evaluacion sustantiva publicada. La propia model card advierte que la finalizacion del entrenamiento no equivale a aprobacion de despliegue y que el modelo no esta desplegado. Es util como ejemplo de adaptacion LoRA de bajo rango sobre un modelo de 0.8B para tareas de clasificacion de decisiones con salida restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador; el modelo base tiene 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |
| Libreria | peft |
| Modelo base | unsloth/Qwen3.5-0.8B (rev 2fc06364715b967f1860aea9cf38778875588b17) |
| Configuracion LoRA | rsLoRA, rango 8, alpha 16, modulos q/k/v/o/gate/up/down_proj |
| Dataset de entrenamiento | SZLHOLDINGS/szl-1-doctrine-sft + turnos verticales gobernados + filas de a11oy-code-sft-v1 |
| Filas / pasos / perdida | 81 filas, 120 pasos, train_loss 0.9912 (MEASURED) |
| Semilla | 20260721 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-0.8B, un transformer de 0.8 mil millones de parametros. La adaptacion emplea rsLoRA (Rank-Stabilized LoRA) con rango 8 y alpha 16 aplicado a las siete proyecciones estandar de atencion y MLP. El entrenamiento se ejecuto con Unsloth, una libreria de optimizacion de fine-tuning, y quedo documentado en ficheros de recibo (training_receipt.unsloth.json y adapter-unsloth/training_receipt.json) con esquema szl.training_receipt.v2.

El dataset de entrenamiento combina SZLHOLDINGS/szl-1-doctrine-sft con turnos verticales gobernados y filas muestreadas de a11oy-code-sft-v1. El conjunto resultante es muy pequeno: 81 filas y 120 pasos de entrenamiento. No se documenta en la informacion disponible el numero total de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica declarada es de tipo organizativo mas que arquitectonico: el adaptador forma parte de un sistema "fail-closed" y "track-measured" donde el modelo puede retener o bloquear decisiones pero no ejecutarlas, con recibos auditables que verifican las afirmaciones de la model card.

## Capacidades

- Generacion de texto conversacional en el dominio de decisiones gobernadas de SZL Holdings.
- Capacidad declarada de emitir decisiones HOLD y BLOCK; no puede ejecutar acciones.
- Integracion con el ecosistema a11oy estate y a11oy vertical.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es fail-closed y restringe la ejecucion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Trazabilidad mediante recibos de entrenamiento auditables (szl.training_receipt.v2).

## Casos de uso

- Clasificacion de decisiones en flujos de aprobacion: el adaptador puede usarse para etiquetar solicitudes como HOLD o BLOCK dentro de un pipeline de gobernanza, aprovechando su entrenamiento especifico en doctrina SZL.
- Filtro previo en sistemas de agentes: al no poder ejecutar acciones, encaja como capa de control que decide si una peticion pasa a revision humana o se rechaza.
- Prototipado de adaptadores LoRA de bajo rango: sirve como ejemplo reproducible de rsLoRA rango 8 sobre un modelo de 0.8B con recibos de entrenamiento auditables.
- Evaluacion de pipelines de fine-tuning con Unsloth: el repositorio incluye recibos y un smoke eval (evaluations/smoke-eval-r1.json) que documentan el proceso, util para validar flujos de entrenamiento.
- Experimentacion academica sobre modelos pequenos con salidas restringidas: el modelo base de 0.8B permite ejecucion en hardware modesto para estudiar comportamiento fail-closed.
- Integracion en el control plane de SZL Holdings: el repositorio GitHub szl-holdings/a11oy actua como receta y plano de control, con este adaptador como artefacto entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el smoke eval registra salidas medidas ("MEASURED outputs, no scores claimed") y que no se reclaman puntuaciones. La unica metrica numerica documentada es la perdida de entrenamiento: train_loss = 0.9912 sobre 81 filas y 120 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0.8B, los requisitos vienen determinados por Qwen3.5-0.8B. Un modelo de 0.8B en FP16 ocupa aproximadamente 1.6 GB de pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base, cabria en GPUs consumer modernas, pero no se documenta.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se especifica en la informacion disponible.
- Opciones de despliegue: carga mediante PEFT sobre transformers con el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| a11oy-r2 (adaptador) | Adaptador sobre 0.8B | No disponible | Apache 2.0 | Hugging Face, 150 descargas | Especifico de dominio SZL Holdings |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | No disponible en esta ficha | Hugging Face (unsloth) | Modelo base sin adaptacion |
| Otros adaptadores LoRA de dominio | Variable | Variable | Variable | Variable | No disponible comparativa concreta |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el dataset de entrenamiento es muy pequeno (81 filas), lo que aumenta el riesgo de sobreajuste y de comportamiento erratico fuera del dominio.
- Riesgo de alucinacion: no evaluado; el smoke eval no reclama puntuaciones y no hay evaluacion sustantiva publicada.
- Limitaciones de contexto o idioma: no disponible; no se documentan idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- La model card advierte explicitamente de que la finalizacion del entrenamiento no es aprobacion de despliegue y que el modelo no esta desplegado; el despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva.
- El adaptador no puede ejecutar acciones por diseno (fail-closed); cualquier uso que requiera ejecucion debe combinarse con otro componente.
- El nombre de visualizacion (Llamk'aq) es solo de visualizacion y no cambia el identificador del repositorio.
- El repositorio GitHub se describe como plano de control y receta; los enlaces de la model card son metadatos de descubrimiento y no atestiguan autoria del productor.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r2
- Repositorio GitHub (control plane): https://github.com/szl-holdings/a11oy
- Registro de activos SZL: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento (adapter-unsloth): https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/training_receipt.unsloth.json
