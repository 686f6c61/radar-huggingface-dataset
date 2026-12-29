# SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3-GGUF

## Resumen

ReceiptAgent-Qwen35-0.8B-v3-GGUF es la distribucion cuantizada en formato GGUF del modelo SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3, un ajuste (LoRA con alpha 32 y dropout 0.05, fusionado en los pesos) sobre Qwen/Qwen3.5-0.8B. Lo publica SZLHOLDINGS con licencia Apache-2.0 y se plantea como un modelo conversacional orientado a tareas de agente sobre recibos y documentos, enmarcado en un piloto interno denominado Gate A dentro de su plan "evolve-us".

El modelo tiene 752.393.024 parametros de pesos completos (aproximadamente 0,75 mil millones) y se publica en dos variantes GGUF: una referencia en fp16 de 1,52 GB y una cuantizacion Q4_K_M de unos 500 MB, esta ultima recomendada para ejecucion local. El repositorio ocupa 2,1 GB y esta pensado para inferencia con llama.cpp y runtimes compatibles con GGUF, incluida la infraestructura de endpoints de Hugging Face (tag `endpoints_compatible`).

Su relevancia es practica: demuestra un flujo completo de cadena de derivacion trazable (modelo base Qwen3.5-0.8B, fine-tuning LoRA, fusion, conversion a GGUF y cuantizacion) ejecutado en HF Jobs, documentada con revision fija y auditoria. La calibracion de perplejidad frente a fp16 estaba pendiente en el momento de publicarse la ficha, por lo que la calidad de la cuantizacion Q4_K_M no consta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo derivado de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (convert_hf_to_gguf) y Q4_K_M (llama-quantize) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base sin cuantizar en SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre Qwen/Qwen3.5-0.8B con alpha 32 y dropout 0.05, fusionado en los pesos antes de la conversion. No se detalla en la informacion proporcionada el tipo de atencion ni las particularidades del backbone de Qwen3.5-0.8B, por lo que la arquitectura interna se considera no disponible. El pipeline de publicacion esta explicitamente documentado: fuente fijada en la revision 0f9aa676a9f615cd6b4d6955f51fbe1e51c61252 (2026-12-25), conversion a GGUF con `convert_hf_to_gguf`, cuantizacion con `llama-quantize` en Q4_K_M, y ejecucion remota mediante HF Jobs (job 6b2fed12b24e6835cb6cda22, completado el 2026-12-26 a las 16:43:12 UTC).

No se especifican datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o refuerzo con verifiable rewards). La model card menciona que la autorizacion para el lote se dio el 2026-12-26 por el propietario Stephen P. Lutar, dentro del gate A del plan evolve-us (runbook gate-runbooks-20261226.md), lo que aporta trazabilidad de gobernanza pero no informacion sobre los datos. La calibracion de perplejidad contra la referencia fp16 sobre el conjunto held-out de "estate" estaba pendiente en el momento de la ficha, con umbral de aceptacion de delta <= 0,02 (Gate B).

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el Hub).
- Ejecucion como agente dentro de flujos automatizados (el nombre "ReceiptAgent" y la categoria szl-estate sugieren procesamiento de recibos y documentos, aunque las capacidades concretas no se detallan en la model card).
- Compatibilidad con endpoints alojados y con runtimes GGUF, lo que permite servir el modelo en llama.cpp, Ollama o backends compatibles.
- Soporte de cuantizacion Q4_K_M orientado a despliegue en hardware modesto.
- No consta soporte explicito de tool calling, function calling, modo thinking, vision, audio ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Extraccion de datos de recibos: el modelo puede procesar texto transmitido de recibos y devolver campos estructurados (fecha, comercio, importe, impuestos); su tamano de 0,75 mil millones permite ejecutarlo en CPU o GPU de consumo con baja latencia, y Q4_K_M lo reduce a unos 500 MB.
- Clasificacion de gastos: uso como clasificador conversacional de categorias de gasto en un pipeline de contabilidad, sirviendo como piloto (Gate A) antes de escalar a modelos mayores.
- Automatizacion de atencion al usuario sobre documentos: responder preguntas sobre un recibo o factura concreto en un chat de soporte, integrado como microservicio con backend GGUF.
- Prototipado rapido en entornos con recursos limitados: validar flujos conversacionales en portatiles sin GPU dedicada usando la cuantizacion Q4_K_M y llama.cpp.
- Verificacion de calidad de cuantizacion: uso de las dos variantes (fp16 y Q4_K_M) para comparar perplejidad y decidir que nivel de cuantizacion usar en produccion, replicando la calibracion Gate B descrita por el autor.
- Despliegue en el ecosistema de Hugging Face Endpoints: al estar marcado como `endpoints_compatible`, puede servirse como endpoint gestionado para pruebas A/B frente al modelo sin cuantizar.
- Integracion en pipelines de datos en batch: procesar lotes de recibos con un modelo pequeno reduce coste por documento frente a soluciones de mayor tamano, siempre que las tasas de acierto esten validadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que la calibracion de perplejidad frente a la referencia fp16 sobre el conjunto held-out de "estate" esta pendiente (Gate B, umbral delta <= 0,02).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB para Q4_K_M y 1,5 GB para fp16 (sin contar el contexto KV cache, que crece con la longitud de secuencia).
- Compatible con GPU de consumo: si, cabe en cualquier GPU con al menos 2 GB de memoria grafica; tambien funciona en CPU via llama.cpp.
- GPU recomendadas para este tamano: no requiere GPU de datacenter; tarjetas como RTX 3060 12 GB o RTX 4090 lo ejecutan con holgura y permiten contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, backends compatibles con GGUF, y endpoints gestionados de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 0,75 mil millones de parametros, se espera un rendimiento alto en GPU de consumo, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3-GGUF | 752.393.024 | No disponible | No disponible | Apache-2.0 | GGUF en Hub |
| Qwen/Qwen3.5-0.8B (base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hub de Qwen |
| SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3 (sin cuantizar) | 752.393.024 | No disponible | No disponible | Apache-2.0 | Hub |

No se dispone de comparativas frente a otros modelos de tamano similar (por ejemplo, otros modelos de 0,5-1 mil millones de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste de dominio: es un ajuste LoRA sobre una tarea concreta (recibos/estate) y puede degradarse fuera de ese dominio; no consta evaluacion generalista.
- Calidad de la cuantizacion Q4_K_M no verificada: la calibracion de perplejidad (Gate B) estaba pendiente, por lo que puede haber perdida de precision frente a fp16.
- Riesgo de alucinacion: como cualquier modelo generativo de 0,75 mil millones, puede inventar importes, fechas o campos en extracciones; se recomienda validacion por reglas.
- Idioma: no consta la lista de idiomas soportados; la model card no especifica capacidades multilingues.
- Contexto: no disponible, por lo que no se puede garantizar procesamiento de documentos largos.
- Licencia: Apache-2.0, sin clausulas adicionales conocidas, pero el origen del ajuste (directiva interna del propietario) no informa de restricciones de datos de entrenamiento.
- Estado del proyecto: etiquetado como "Gate A pilot" y con tareas pendientes (calibracion, Demo Space en "wiring"), lo que sugiere un modelo en fase experimental, no listo para produccion sin validacion adicional.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3-GGUF
- Modelo base sin cuantizar: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Qwen35-0.8B-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
