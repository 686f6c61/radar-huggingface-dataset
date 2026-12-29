# SZLHOLDINGS/a11oy-code-r1-candidate

## Resumen

`SZLHOLDINGS/a11oy-code-r1-candidate` (nombre de visualización "Siq'iq code-r1-candidate") es un **adaptador PEFT (LoRA)** publicado por SZL Holdings sobre el modelo base `Qwen/Qwen2.5-Coder-3B-Instruct`. No es un modelo independiente: los pesos del repositorio (0,3 GB en safetensors) son deltas de adaptación que deben cargarse junto al modelo base de Qwen para poder realizar inferencia. Se presenta como candidato de la línea de producto "a11oy-code", dentro de la familia interna "Siq'iq · line I1".

Su relevancia es limitada y de nicho: el repositorio se describe como un "candidato de línea de producto" con recibos de entrenamiento y evaluación. El adaptador se entrenó sobre un currículo SFT de 2.658 pares procedentes de fuentes propias más "doctrina" interna de SZL Holdings. La model card no documenta arquitectura, longitud de contexto, idiomas ni tamaño de los rangos LoRA, y los resultados de evaluación publicados se reducen a una puntuación agregada de 3/6 en una batería interna sin detalle por tarea.

Por todo ello, la ficha debe leerse como una pieza de trazabilidad de un experimento interno y no como un modelo de código listo para producción: cualquier uso práctico depende por completo de las capacidades, contexto y licencia del modelo base Qwen2.5-Coder-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct; rangos y targets del adaptador no disponibles |
| Parametros totales | Adaptador no disponible (repo de 0,3 GB); modelo base: 3B (aprox. 3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (herencia del modelo base: 32.768 tokens segun la documentacion oficial de Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | No disponible para el adaptador; el base admite cuantizacion de sus pesos (GGUF/AWQ/GPTQ) pero no hay recibos que validen el adaptador sobre base cuantizado |
| Idiomas soportados | No disponibles (la model card no los declara; el base Qwen2.5-Coder-3B-Instruct es multilingue en codigo y texto, pero no hay verificacion para el adaptador) |
| Licencia | `qwen-research` (heredada del modelo base, enlazada a la LICENSE de Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | Safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT cargado sobre `Qwen/Qwen2.5-Coder-3B-Instruct` (`base_model_relation: adapter`). No se especifican en la model card los rangos LoRA, los modulos objetivo ni hiperparametros de entrenamiento; tampoco se documenta si se aplicaron factores como rank-stabilized LoRA o merge de adaptador.

El entrenamiento se describe mediante recibos: un currículo SFT denominado `SZLHOLDINGS/a11oy-code-sft-v1` con 2.658 pares ("estate source + doctrine", es decir, fuentes propias y doctrina interna de la organizacion). No se han publicado datos sobre número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de optimización (decodificación especulativa, atención lineal, etc.). Los recibos `training_receipt.json` y `training_report.json` están enlazados en el repo, pero los detalles solo han quedado reflejados como metadatos sin cifras verificables en la informacion disponible.

## Capacidades

- Generacion de texto y codigo (heredadas del modelo base Qwen2.5-Coder-3B-Instruct).
- Modo conversacional: la model card declara pipeline `text-generation` y la etiqueta `conversational`.
- Seguimiento de instrucciones en formato conversacional, heredado del base Instruct.
- Tool calling / function calling: no confirmado para el adaptador; el base Qwen2.5-Coder-Instruct declara soporte, pero no hay pruebas específicas sobre este adaptador.
- Agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingues: no documentadas para el adaptador.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- El autor lo etiqueta como "MEASURED" con recibos y eval battery, pero la documentacion publicada no detalla casos de uso cubiertos.

## Casos de uso

- Experimentacion interna de la organización: servir como punto de partida para reproducir el currículo SFT (`a11oy-code-sft-v1`) sobre Qwen2.5-Coder-3B-Instruct y comparar frente a los recibos existentes. Apropiado porque los artefactos de evaluación y entrenamiento ya están registrados.
- Evaluación de pipelines PEFT: usar el adaptador como caso de prueba para validar flujos de carga/merge con `peft` y comprobar compatibilidad con el modelo base antes de desplegar otros adaptadores propios.
- Prototipado rápido de asistentes de código en un entorno de investigación: gracias a la base de 3B y al formato conversacional del adaptador, cabe en hardware modesto (una GPU consumer), aunque sin garantías de calidad fuera del banco interno.
- Auditoría de trazabilidad (audit trail): el repo incluye etiquetas `szl-audit:2026-12-21`, recibos de evaluación y repositorios asociados, lo que permite auditar cómo se construyó el modelo dentro de un proceso de I+D.
- Reproducción de resultados internos para terceros que auditen la familia Siq'iq: permite re-ejecutar `eval_battery.json` y comparar con la puntuación publicada de 3/6.
- Base para investigación sobre datasets pequeños (2.658 pares) con adaptadores LoRA de bajo rango sobre modelos de código de 3B, siempre con el marco licencial de `qwen-research` (no apto para uso comercial sin autorización).

## Benchmarks y rendimiento

Los únicos datos publicados son recibos agregados sin desglose por tarea:

| Recepcion | Puntuacion | Estado | Modelo / lane | Curriculum |
|---|---|---|---|---|
| eval_battery.json | 3/6 | MEASURED | SZLHOLDINGS/a11oy-code-r1-candidate | SZLHOLDINGS/a11oy-code-sft-v1 |
| estate-battery-a11oy-code-r1-candidate.json | 3/6 | MEASURED | SZLHOLDINGS/a11oy-code-r1-candidate | - |
| mass-battery-a11oy_code_r1_trained.json | 3/6 | MEASURED | SZLHOLDINGS/a11oy-code-r1-candidate | SZLHOLDINGS/a11oy-code-sft-v1 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador PEFT ocupa ~0,3 GB en safetensors; la inferencia requiere cargar ademas el modelo base Qwen2.5-Coder-3B-Instruct (~6 GB en bfloat16, ~4-5 GB en FP16, ~2-2,5 GB en cuantizacion 4 bits).
- VRAM estimada para inferencia con base en FP16: entorno a 8-10 GB sumando pesos, KV cache y overhead (sin datos oficiales del adaptador; calculado a partir del tamano del base).
- GPU recomendadas: una RTX 4070/4080/4090 o similar de 16-24 GB cubre holgadamente el base en FP16; una tarjeta de 8 GB puede usar el base cuantizado a 4 bits si se valida la compatibilidad del adaptador.
- Cabe en GPU consumer: sí, en la mayoria de tarjetas con ≥8 GB para el modelo base; no hay datos sobre el rendimiento del adaptador con base cuantizado.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con Qwen2.5-Coder-3B-Instruct; para cargar el adaptador se requiere `peft` (o convertir previamente el adaptador a formato compatible con llama.cpp). Transformers + peft es la via natural.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/a11oy-code-r1-candidate | Adaptador LoRA sobre 3B | Adaptador no disponible + 3B base | No disponible (base 32K) | qwen-research | HF, 133 descargas, sin likes |
| Qwen/Qwen2.5-Coder-3B-Instruct | Modelo base instruct | 3B | 32.768 tokens | qwen-research (segun YAML base) | HF, ampliamente utilizado |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | Base instruct más pequeño | 1,5B | 32.768 tokens | qwen-research | Alternativa equivalente para hardware muy limitado |
| SZLHOLDINGS/a11oy-code-sft-v1 | Currículo SFT / referencia | No disponible | No disponible | No disponible en esta ficha | Dataset referenciado por los recibos del adaptador |

No hay datos de rendimiento del adaptador frente a estos modelos más alla del 3/6 del banco interno, por lo que la comparación funcional no es significativa.

## Limitaciones y advertencias

- **Licencia**: hereda `qwen-research`, lo que restringe el uso comercial y exige cumplir los términos del repositorio del modelo base Qwen2.5-Coder-3B-Instruct. Verificar la LICENSE antes de cualquier uso.
- **Calidad**: la evaluación publicada es un único 3/6 en batería interna sin detalle por tarea; no hay evidencias de que el adaptador mejore al base en tareas de código estándar (HumanEval, SWE-bench, etc.).
- **Dependencia del base**: no es un modelo autocontenido; sin Qwen2.5-Coder-3B-Instruct no hay inferencia. La cuantización del base puede alterar el comportamiento del adaptador.
- **Sesgos**: no hay documentación sobre sesgos; al heredar de Qwen2.5-Coder, arrastra los sesgos de su base y de los datos usados en SFT (fuentes propias y "doctrina" interna no auditables desde fuera).
- **Alucinación**: riesgo típico de un modelo de 3B afinado con 2.658 pares; sin benchmark de alucinación ni evaluación factual.
- **Contexto e idiomas**: no hay confirmación de la longitud de contexto efectiva ni de la cobertura multilingüe del adaptador, más allá de lo heredado del base.
- **Estado del repositorio**: etiquetas de auditoría fechadas, "candidate" y score "UNKNOWN" en metadatos; usar como experimento, no como modelo de producción.
- **Advertencia de contenido**: la model card contiene bannners y secciones Holo-Stats con contenido promocional y enlaces propios que no afectan a la inferencia pero sí a la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Recibos de evaluación: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/eval_battery.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/receipts/training_receipt.json
- Informe de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-code-r1-candidate/blob/main/training_report.json
- Batería estate: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/estate-battery-a11oy-code-r1-candidate.json
- Batería mass: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-a11oy_code_r1_trained.json
- Organizacion: https://huggingface.co/SZLHOLDINGS
- GitHub: https://github.com/szl-holdings
