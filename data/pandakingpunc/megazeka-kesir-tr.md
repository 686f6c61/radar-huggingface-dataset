# pandakingpunc/megazeka-kesir-tr

## Resumen

Megazeka-Kesir es un adaptador LoRA (QLoRA) en castellano de facto turco que convierte el modelo base Qwen3.5-4B en un resolutor de fracciones paso a paso. Lo desarrolla el usuario pandakingpunc y resuelve un problema muy concreto: que un modelo pequeno explique en turco, con operaciones intermedias verificables, como se suman, restan, multiplican, simplifican o comparan fracciones, y que termine siempre con una linea `Sonuç: <fraccion>`. La version 2.0, publicada en noviembre de 2026, migra desde Qwen2.5-1.5B-Instruct (v1.0) a Qwen3.5-4B manteniendo el mismo dataset de 18.000 preguntas y los mismos hiperparametros.

El interes no esta en el tamano (4.000 millones de parametros en el base, adaptador de 0,2 GB) sino en la trazabilidad: el modelo escribe la lectura del enunciado, elige la operacion, aplica el algoritmo de Euclides para el maximo comun divisor y simplifica, de modo que un error se localiza en el paso concreto donde aparece. Segun la model card, en una prueba ciega de 120 preguntas paso de 103/120 aciertos (v1.0) a 119/120 (v2.0), y los problemas verbales con dos cantidades pasaron de 4/10 a 10/10.

Es relevante ahora porque demuestra que un ajuste fino ligero sobre un base de 4B puede superar en una tarea estrecha y verificable a modelos mucho mayores, y porque publica el dataset, los tests y las salidas crudas en JSONL, algo poco habitual en adaptadores de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA/QLoRA entrenado mediante PEFT |
| Parametros totales | 4.000 millones en el modelo base; el adaptador ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-4B (no detalladas en la model card) |
| Idiomas soportados | turco (`tr`); en las dos pruebas ciegas registradas no hubo respuestas en otro idioma |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA sobre Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento uso el dataset `pandakingpunc/megazeka-kesir-tr-steps`, con 18.000 preguntas y sus resoluciones paso a paso en turco. Las etiquetas del repositorio confirman QLoRA y el enfoque step-by-step. La model card indica que los datos, los ajustes de entrenamiento y el sistema de puntuacion son identicos entre v1.0 y v2.0: el unico cambio es el modelo base (Qwen2.5-1.5B-Instruct pasa a Qwen3.5-4B), con el mismo numero de pasos de entrenamiento.

La innovacion tecnica no esta en la arquitectura sino en el formato de salida: el modelo estructura cada respuesta en pasos numerados que incluyen la lectura del enunciado en palabras (`Okunuş: bir bucuk = 1 tam 1/2`), la eleccion explicita de la operacion, el calculo del maximo comun divisor mediante el algoritmo de Euclides escrito linea a linea y la simplificacion final. Esa disciplina de formato es lo que permite auditar el razonamiento y medir "respuestas con al menos una igualdad intermedia erronea", una metrica que la model card reporta explicitamente (14 en v1.0 frente a 1 en v2.0 en la prueba nueva). No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto en turco con resolucion aritmetica de fracciones paso a paso.
- Suma, resta, multiplicacion y division de fracciones, incluidos signos negativos y numeros mixtos.
- Simplificacion de fracciones y calculo del maximo comun divisor con el algoritmo de Euclides explicitado.
- Comparacion de fracciones mediante relleno de huecos (por ejemplo, decidir si `-19/24` es menor que `-25/32`).
- Conversion entre fraccion impropia, numero mixto y forma decimal hablada.
- Deteccion de casos indefinidos: devuelve `tanimsiz` para divisiones por cero como `47/0`.
- Resolucion de problemas verbales en turco que requieren traducir palabras a fracciones y elegir la operacion (por ejemplo, "bir bucuk metrelik telin dokuzda dordu").
- Formato de respuesta fijo y parseable, terminado en `Sonuç: <fraccion>`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Correccion automatica de ejercicios de fracciones en turco: el formato `Sonuç:` permite extraer la respuesta final con una expresion regular y comparar con la clave, mientras que los pasos intermedios permiten generar feedback sobre donde fallo el alumno.
- Tutoria educativa paso a paso: el modelo explica la lectura del enunciado y la eleccion de operacion, lo que sirve para plataformas de refuerzo escolar en turco que necesitan justificar cada paso, no solo el resultado.
- Generacion de datasets sinteticos verificables: al producir resoluciones con igualdades intermedias comprobables, sus salidas se pueden validar automaticamente y reutilizar como material de entrenamiento para modelos mayores.
- Preprocesado en pipelines de evaluacion: integrado como corrector de expresiones fraccionarias en formularios o examenes digitalizados, normalizando respuestas del tipo `-54/90` a `-3/5`.
- Asistente de matematicas embebido en aplicaciones moviles o web de bajo coste: con 4B de parametros y un adaptador de 0,2 GB, se puede servir en una sola GPU consumer con cuantizacion, sin depender de APIs externas.
- Investigacion sobre fidelidad del razonamiento: la metrica de "igualdades intermedias erroneas" y las salidas crudas en JSONL lo convierten en un banco de pruebas controlado para estudiar si el modelo realmente calcula o imita el formato.
- Filtrado y anotacion de contenido educativo en turco: clasificar problemas de fracciones por tipo (simbolico, verbal, comparacion) a partir de la propia estructura de la respuesta.

## Benchmarks y rendimiento

Los datos proceden de las pruebas ciegas publicadas por el autor (`gercek4` y `gercek5`), no de benchmarks estandar como MMLU o GSM8K.

| Metrica | v1.0 (Qwen2.5-1.5B) | v2.0 (Qwen3.5-4B) |
|---|---:|---:|
| Prueba nueva (`gercek5`), valor final correcto | 103/120 | 119/120 (99,2 %) |
| Prueba nueva sin los 7 ejercicios solapados con el entrenamiento | 97/113 | 112/113 |
| Prueba nueva, 24 preguntas simbolicas | 22/24 | 24/24 |
| Prueba nueva, respuestas con al menos una igualdad intermedia erronea | 14 | 1 |
| Prueba anterior (`gercek4`), valor final correcto | 103/120 | 115/120 (95,8 %) |
| Prueba anterior, 24 preguntas simbolicas | 21/24 | 23/24 |
| Prueba anterior, respuestas con al menos una igualdad intermedia erronea | 20 | 2 |
| Problemas verbales que combinan dos cantidades | 4/10 | 10/10 |
| Problemas verbales de cantidad restante | 6/10 | 10/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en FP16 requiere unos 8 GB; en cuantizacion de 4 bits, entre 2,5 y 3,5 GB, mas el adaptador (0,2 GB) y el overhead de contexto.
- GPU recomendadas: A100 o H100 para servir en FP16 con concurrencia; RTX 4090 o L40S para produccion en una sola tarjeta; RTX 3090, 4080 o 4070 Ti para inferencia en 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits, y en 12-16 GB en FP16 con contexto moderado.
- Opciones de despliegue: vLLM o TGI para servir el base con el adaptador LoRA cargado; llama.cpp u Ollama fusionando el adaptador en un GGUF; transformers con PEFT para uso en scripts.
- Latencia y throughput: no disponibles en la informacion proporcionada. El formato de salida es largo (decenas de lineas por respuesta), por lo que el coste dominante es la generacion de tokens, no el preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Kesir v2.0 | 4B (base) + LoRA | no disponible | Fracciones en turco paso a paso | apache-2.0 | Hugging Face (adaptador) |
| Megazeka-Kesir v1.0 | 1,5B (base) + LoRA | no disponible | Misma tarea, base Qwen2.5 | apache-2.0 | Mismo repositorio, etiqueta v1.0 |
| Qwen3.5-4B (base sin ajuste) | 4B | no disponible | Modelo generalista | segun el base | Hugging Face |
| Qwen2.5-1.5B-Instruct (base de v1.0) | 1,5B | no disponible | Modelo generalista | segun el base | Hugging Face |

La comparacion relevante es interna: v2.0 supera a v1.0 en todas las metricas reportadas con el mismo dataset y los mismos pasos de entrenamiento, lo que aisla el efecto del modelo base. No se dispone de comparaciones con otros adaptadores especializados en fracciones o en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: esta entrenado para fracciones y problemas verbales de fracciones en turco; no es un modelo generalista y su rendimiento fuera de ese ambito no esta evaluado.
- Solo turco: la model card no reporta capacidades en otros idiomas y el dataset es exclusivamente turco.
- Riesgo de alucinacion en los pasos intermedios: aunque en v2.0 solo 1 de 120 respuestas de la prueba nueva contenia una igualdad intermedia erronea, el fallo persiste y un resultado final correcto no garantiza que el razonamiento mostrado sea valido.
- Sesgo de formato: el modelo tiende a reproducir la plantilla de pasos aprendida; puede aplicar el algoritmo de Euclides o la lectura del enunciado de forma mecanicamente correcta pero irrelevante en problemas atipicos.
- Riesgo de contaminacion: el autor reconoce que 7 de las 120 preguntas de la prueba nueva solapan estructuras de operaciones vistas en entrenamiento; la cifra limpia es 112/113, no 119/120.
- Dependencia del base: el adaptador solo funciona con Qwen3.5-4B; no es un modelo autonomo y requiere cargar el base para inferir.
- Licencia apache-2.0 en el adaptador, pero el uso comercial del base Qwen3.5-4B queda sujeto a los terminos de su propia licencia, que deben verificarse por separado.
- Sin datos publicos de latencia, throughput ni comportamiento con prompts adversarios o jailbreak.
- El repositorio tiene 85 descargas y 1 like en el momento de la consulta: validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-kesir-tr
- Dataset de entrenamiento: https://huggingface.co/datasets/pandakingpunc/megazeka-kesir-tr-steps
- Codigo fuente y tests (v2.0): https://github.com/pandakingpunc/megazeka-kesir/tree/v2.0
- Version v1.0 sobre Qwen2.5-1.5B: https://github.com/pandakingpunc/megazeka-kesir/tree/v1.0
- Salidas de la prueba nueva (`gercek5`): https://github.com/pandakingpunc/megazeka-kesir/blob/v2.0/reports/tahminler/v2-gercek5.jsonl
- Salidas de la prueba anterior (`gercek4`): https://github.com/pandakingpunc/megazeka-kesir/blob/v2.0/reports/tahminler/v2-gercek4.jsonl
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
