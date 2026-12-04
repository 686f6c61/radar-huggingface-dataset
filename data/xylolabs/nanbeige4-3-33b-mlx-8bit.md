# Xylolabs/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-33B, desarrollado originalmente por Nanbeige. La cuantizacion la firma Xylolabs, que publica esta variante junto a una version en 4 bits (OBS mixta) para facilitar el despliegue del modelo en equipos Mac con memoria unificada. El modelo base es un transformer de tipo Llama con aproximadamente 33.100 millones de parametros, lo que lo situa en la gama de modelos de tamano medio-grande orientados a generacion de texto y conversacion.

El interes de esta ficha reside en que permite ejecutar un modelo de 33B en hardware de consumo de Apple (MacBook Pro, Mac Studio) sin depender de GPUs dedicadas, manteniendo una fidelidad alta respecto a la referencia en BF16. Segun la model card, la cuantizacion 8 bits alcanza una divergencia KL media de 0,008497 en WikiText-2 y un 96,64% de acuerdo top-1, unos valores que indican una degradacion muy contenida.

La licencia Apache 2.0 del modelo base y de la cuantizacion facilita su uso comercial, si bien la informacion disponible sobre el modelo original (idiomas, datos de entrenamiento, benchmarks) es limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada del modelo base Nanbeige4.3-33B) |
| Parametros totales | 33.118.977.024 (33,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine (g=64) con normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre Nanbeige4.3-33B, un modelo de arquitectura transformer de tipo Llama con 33,1B parametros. La variante MLX 8-bit emplea cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica en las capas mas sensibles. La calibracion de la variante 4-bit utiliza el metodo Hessian OBS con asignacion mixta de 4, 6 y 8 bits.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo original mas alla de las propias de la arquitectura Llama.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y respuesta a instrucciones, heredado del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo en un MacBook Pro o Mac Studio con 64 GB de memoria unificada para prototipado y desarrollo sin GPU dedicada, aprovechando el soporte nativo de MLX.
- Generacion de texto en entornos con privacidad estricta: al correr en local, los datos no salen del dispositivo, lo que resulta adecuado para documentacion interna o borradores con informacion sensible.
- Asistentes conversacionales de escritorio: desplegar un chatbot multi-turno con hasta 32K de contexto en un Mac Studio para tareas de soporte interno.
- Evaluacion comparativa de cuantizaciones: usar esta variante 8-bit junto a la 4-bit del mismo autor para medir el impacto de la cuantizacion en calidad (KL y top-1) en flujos de investigacion.
- Generacion asistida de codigo y documentacion tecnica en local, siempre que se valide la salida, dado que no hay benchmarks publicados que confirmen su rendimiento en estas tareas.
- Fines educativos y de investigacion: estudiar el comportamiento de un modelo de 33B cuantizado en hardware de consumo y comparar fidelidad frente a BF16.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 35,19 GB | 19,13 GB |
| WikiText-2 KL | 0,008497 | 0,081926 |
| WikiText-2 top-1 | 96,64% | 88,49% |
| Held-out KL | 0,005817 | 0,060831 |
| Held-out top-1 | 97,31% | 90,56% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,19 GB de pesos en 8 bits; se recomienda al menos 64 GB de memoria unificada para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac Studio, Mac Studio Ultra). No aplica a GPUs NVIDIA/AMD en este formato.
- Cabe en consumer hardware: si, en Mac con 64 GB o mas de memoria unificada (32K de contexto segun la model card).
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se documentan otros runtimes para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Nanbeige4.3-33B-MLX-8bit (este) | 33,1B | 32K | MLX safetensors 8-bit | Apache 2.0 | Cuantizacion 8-bit, KL 0,0085 en WikiText-2 |
| Nanbeige4.3-33B-MLX-4bit | 33,1B | 32K | MLX safetensors 4-bit OBS | Apache 2.0 | Menor tamano (19,13 GB), KL 0,0819 |
| Nanbeige4.3-33B (base) | 33,1B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible, por lo que el rendimiento real en produccion es incierto.
- La cuantizacion 8-bit introduce una degradacion pequena pero medible (KL 0,0085; top-1 96,64% en WikiText-2); en tareas sensibles conviene validar frente a BF16.
- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible con vLLM, llama.cpp, TGI ni GPUs NVIDIA sin conversion adicional.
- Idiomas soportados no documentados: riesgo de comportamiento deficiente en castellano u otros idiomas no verificados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de sesgo ni de seguridad publicadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Nanbeige4.3-33B por si hubiera terminos adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
