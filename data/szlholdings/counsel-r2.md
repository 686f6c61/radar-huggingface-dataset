# SZLHOLDINGS/counsel-r2

## Resumen

counsel-r2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base unsloth/Qwen3.5-0.8B, publicado por SZLHOLDINGS dentro de su familia "Llamk'aq" (linea E). No es un modelo completo, sino un adaptador de bajo rango que modifica el comportamiento del modelo base para una vertical concreta denominada "counsel", orientada a generacion de texto conversacional con una politica de "fail-closed": las afirmaciones deben llevar fuentes o ser rechazadas.

El adaptador se entreno con QLoRA y rsLoRA (rango 8, alpha 16) sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj, usando el dataset SZLHOLDINGS/szl-1-doctrine-sft junto con turnos verticales gobernados. El entrenamiento consistio en 59 filas y 120 pasos, con una perdida final registrada de 1,7202.

Su relevancia es limitada y muy especifica: se trata de un artefacto experimental de un pipeline interno de SZL Holdings, con recibos de entrenamiento auditados pero sin evaluacion sustantiva ni despliegue aprobado. Resulta util como ejemplo de adaptador LoRA pequeno con trazabilidad de entrenamiento, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen3.5-0.8B; rango 8, alpha 16, en q_proj, k_proj, v_proj, o_proj |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

counsel-r2 es un adaptador PEFT de tipo LoRA con configuracion rsLoRA (rank-stabilized LoRA), rango 8 y alpha 16, aplicado exclusivamente a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj del modelo base Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17). El entrenamiento se realizo con Unsloth en modo QLoRA, con semilla 20260721, sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revision 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) mas turnos verticales gobernados.

El recibo de entrenamiento registra 59 filas, 120 pasos y una perdida de entrenamiento medida de 1,7202 (schema szl.training_receipt.v2, estado MEASURED). La "cut" declarada es "Counsel lane: attention-only; claims carry sources or are refused", es decir, una politica de comportamiento en la que las afirmaciones deben citar fuentes o ser rechazadas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes tecnico reside en el uso de rsLoRA y en la trazabilidad mediante recibos con hash sha256.

## Capacidades

- Generacion de texto conversacional en el dominio "counsel" (asesoria con politica de citacion de fuentes o rechazo).
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen3.5-0.8B.
- Comportamiento "fail-closed": el adaptador esta orientado a rechazar afirmaciones sin fuente en lugar de improvisarlas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de asesoria con citacion obligatoria: el adaptador puede usarse para respuestas en las que cada afirmacion deba acompanarse de una fuente o ser rechazada, aprovechando la politica "claims carry sources or are refused" definida en el entrenamiento.
- Prototipado de verticales de bajo coste: al ser un adaptador LoRA de rango 8 sobre un modelo de 0,8B, permite experimentar con ajuste de comportamiento sin reentrenar el modelo base completo.
- Evaluacion de pipelines de trazabilidad: sirve como caso de estudio para verificar recibos de entrenamiento (schema szl.training_receipt.v2) y auditorias de afirmaciones en repositorios de Hugging Face.
- Filtrado o moderacion de respuestas: el comportamiento fail-closed puede emplearse para detectar y rechazar salidas sin respaldo documental en un flujo de revision.
- Base para investigacion sobre rsLoRA: permite reproducir un entrenamiento QLoRA con configuracion rsLoRA (rango 8, alpha 16) sobre proyecciones de atencion con un dataset pequeno (59 filas).
- Integracion en pipelines internos de SZL Holdings: el repositorio GitHub asociado (szl-holdings/counsel) actua como plano de control y este repositorio de Hub como almacen de artefactos del adaptador.

## Benchmarks y rendimientos

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es un smoke eval (evaluations/smoke-eval-r1.json, schema szl.training_smoke_eval/v2) con salidas medidas pero sin puntuaciones declaradas ("no scores claimed"). La perdida de entrenamiento registrada es 1,7202 tras 120 pasos sobre 59 filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella es la del modelo base mas el adaptador (del orden de unos pocos GB en fp16/bf16, segun el modelo base).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (0,8B), es previsible que quepa en GPU de consumo, aunque no se documenta.
- Cabe en GPU de consumo: no disponible de forma explicita.
- Opciones de despliegue: carga mediante transformers + peft (segun el quickstart de la model card); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta desplegado: la model card indica explicitamente que la finalizacion del entrenamiento no equivale a aprobacion de despliegue y que el despliegue esta condicionado a revision del propietario y a una evaluacion sustantiva.
- Dataset de entrenamiento muy pequeno: 59 filas y 120 pasos, lo que limita la generalizacion del adaptador.
- Sin benchmarks ni puntuaciones: el smoke eval no declara puntuaciones, por lo que no hay evidencia cuantitativa de calidad.
- Riesgo de alucinacion: aunque la politica declarada es fail-closed (citar fuentes o rechazar), no hay evaluacion publicada que verifique su cumplimiento efectivo.
- Idiomas y contexto no documentados: no se informa de la longitud de contexto ni de los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (Qwen3.5-0.8B) tiene su propia licencia que debe verificarse por separado.
- Trazabilidad parcial: la model card indica que "producer_verified" no se reclama y que el enlace de la tarjeta es metadatos de descubrimiento, no atestacion del productor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/counsel-r2
- Repositorio GitHub (plano de control): https://github.com/szl-holdings/counsel
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/adapter-unsloth/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/evaluations/smoke-eval-r1.json
- Recibo Unsloth: https://huggingface.co/SZLHOLDINGS/counsel-r2/blob/62271091e1eaf576864e9c6d4840de7472ab0f71/training_receipt.unsloth.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
