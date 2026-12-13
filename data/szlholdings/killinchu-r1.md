# SZLHOLDINGS/killinchu-r1

## Resumen

Killinchu-r1 es un adaptador LoRA (no un modelo completo) publicado por SZL Holdings bajo el identificador `SZLHOLDINGS/killinchu-r1`. Se trata de un ajuste fino ligero sobre el modelo base `unsloth/Qwen3.5-0.8B`, un transformer denso de aproximadamente 0,8 mil millones de parametros, orientado a tareas de generacion de texto conversacional dentro de la llamada "vertical de investigaciones" del ecosistema interno de SZL Holdings (a11oy estate).

El adaptador se entrena con el patron QLoRA de la casa (r=8, alpha=16, 120 pasos) sobre un conjunto de datos propio denominado `SZLHOLDINGS/szl-1-doctrine-sft`, de solo 51 filas, con una perdida de entrenamiento final de 1,6719. La model card describe una "doctrina fail-closed" en la que las decisiones gobernadas llevan estados de verdad explicitos y los efectos quedan en espera hasta que se completa una vinculacion humana. El modelo esta pensado como componente de un pipeline de OSINT y verificacion de fuentes, no como un asistente generalista.

La relevancia de esta ficha es mas bien metodologica que de rendimiento: documenta un caso de adaptador vertical de muy bajo coste, con trazabilidad de recibos (receipts) y auditoria de afirmaciones, pero con un volumen de datos de entrenamiento minimo y sin resultados de benchmarks publicados. La licencia declarada es Apache 2.0 y la libreria de publicacion es PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B); adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base); adaptador LoRA r=8, alpha=16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base admite cuantizacion pero no se especifica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Qwen3.5-0.8B`, un transformer denso decoder-only de la familia Qwen3.5 en su variante minima de 0,8B. El ajuste se realiza mediante LoRA con rango r=8 y alpha=16, siguiendo el patron QLoRA de Unsloth, durante 120 pasos de entrenamiento. El recibo de entrenamiento (`training_receipt.json`) registra el modelo base `Qwen/Qwen3.5-0.8B` en la revision `2fc06364715b967f1860aea9cf38778875588b17` y el dataset `SZLHOLDINGS/szl-1-doctrine-sft` en la revision `091bf9a5df693649d129974e20af2014e78a4e1e`, con 51 filas y una perdida final de 1,6719.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica innovacion tecnica declarada es la "doctrina fail-closed": un esquema de comportamiento en el que las respuestas del modelo deben portar estados de verdad explicitos y las acciones quedan bloqueadas hasta la confirmacion humana. Se trata de una convencion de diseno y evaluacion, no de un mecanismo arquitectonico nuevo. El repositorio incluye un `smoke_eval.json` que registra salidas medidas sin puntuaciones declaradas.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas no declarados oficialmente en la model card).
- Razonamiento de tipo vertical sobre tareas de investigacion OSINT y verificacion de fuentes, segun la descripcion del autor.
- Aplicacion de la doctrina fail-closed: emision de estados de verdad explicitos y bloqueo de efectos hasta vinculacion humana.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; la doctrina fail-closed sugiere uso en pipelines con intervencion humana.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Verificacion de fuentes en investigacion OSINT: el adaptador puede generar respuestas que citan fuente y fecha para cada afirmacion, alineado con el objetivo declarado de "no inventar identificadores ni fechas narrativas"; adecuado por su entrenamiento sobre la doctrina de honestidad de fuentes.
- Clasificacion de afirmaciones con estados de verdad: util para etiquetar contenido como verificado, no verificado o desconocido en flujos de revision documental, gracias al esquema fail-closed.
- Asistencia en revision humana de decisiones: el modelo puede proponer una decision y mantenerla en estado HOLD hasta que un operador la confirme, lo que encaja en flujos de aprobacion por etapas.
- Generacion de borradores de informes de investigacion: con contexto corto y tareas acotadas, el modelo de 0,8B puede redactar resumenes estructurados que luego se validan manualmente.
- Prototipado rapido de asistentes verticales: al ser un adaptador LoRA pequeno sobre un base de 0,8B, permite iterar en hardware modesto y desplegar en entornos con recursos limitados.
- Filtrado previo en pipelines de datos: el modelo puede marcar entradas que incumplen la doctrina (por ejemplo, afirmaciones sin fuente) antes de pasarlas a un modelo mayor.
- Educacion y demostracion de tecnicas QLoRA: sirve como ejemplo reproducible de ajuste fino con Unsloth y publicacion con recibos auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un `smoke_eval.json` que registra salidas medidas, pero la propia model card indica "no scores claimed" (sin puntuaciones declaradas). No se dispone de cifras de MMLU, HumanEval, GSM8K ni de comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en precision FP16 requiere aproximadamente 1,6 GB solo para pesos; con overhead de activaciones y cache KV, entre 2 y 3 GB en FP16. En cuantizacion de 4 bits (GGUF Q4) puede situarse en torno a 0,6-1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en cuantizacion; una RTX 3060, RTX 4060 o superior permite inferencia comoda en FP16. Para entrenamiento del adaptador LoRA, una RTX 3090 o RTX 4090 es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante con cuantizacion).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el base completo fusionado), TGI, y carga directa con PEFT sobre el base. El adaptador puede fusionarse con el base para despliegue en motores que no soportan LoRA en caliente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU consumer, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Killinchu-r1 (este) | ~0,8B (base) + LoRA | No disponible | Apache 2.0 | safetensors (PEFT) | Adaptador vertical con doctrina fail-closed; sin benchmarks |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Apache 2.0 | safetensors, GGUF | Modelo base generalista; sin ajuste vertical |
| Adaptadores LoRA genericos sobre modelos <1B | ~0,5-1B | Variable | Variable | safetensors (PEFT) | Multitud de adaptadores comunitarios; comparacion cualitativa no disponible |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Volumen de entrenamiento minimo: solo 51 filas y 120 pasos, lo que limita severamente la generalizacion y aumenta el riesgo de sobreajuste a la doctrina interna.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad; la model card declara explicitamente "no scores claimed".
- Riesgo de alucinacion: inherente a modelos de 0,8B y agravado por el entrenamiento escaso; la doctrina fail-closed es una convencion de uso, no una garantia tecnica.
- Idiomas no declarados: no se especifica cobertura multilingue; el rendimiento fuera del espanol e ingles es incierto.
- Contexto no declarado: la longitud de contexto no figura en la model card; debe verificarse en el modelo base antes de usarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del base Qwen3.5-0.8B, cuya licencia debe revisarse por separado.
- Trazabilidad: el repositorio incluye recibos y auditoria de afirmaciones, pero la auditoria solo verifica que existen los recibos, no la calidad del modelo.
- Uso previsto restringido: disenado para la vertical de investigaciones de SZL Holdings; su uso fuera de ese contexto no esta validado.
- Fecha de creacion futura (2026-11-25) y estado "propuesto" en el registro de nombres: la model card indica que el nombre de visualizacion no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/killinchu-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Organizacion: https://huggingface.co/SZLHOLDINGS
- GitHub: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/smoke_eval.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/holo/holo-manifest-v1-1.json
