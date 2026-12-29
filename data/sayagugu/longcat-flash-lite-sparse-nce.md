# SayaGugu/LongCat-Flash-Lite-Sparse-NCE

## Resumen

LongCat-Flash-Lite-Sparse-NCE es un modelo de lenguaje de tipo mixture-of-experts desarrollado por el autor de Hugging Face SayaGugu (con autoría del paper a cargo de Yunlong Deng y colaboradores), obtenido mediante ajuste fino supervisado completo del checkpoint base meituan-longcat/LongCat-Flash-Lite-Sparse. Implementa la técnica Native Context Editing (NCE), descrita en el paper "Editing as Language: Teaching LLM Agents a Grammar for Native Context Editing", que permite a un agente de programación eliminar resultados redundantes, sustituir logs extensos por resúmenes o añadir notas como parte de una respuesta ordinaria emitida en tokens nativos.

El modelo cuenta con 69.127.158.912 parámetros totales, de los cuales 3.000 millones están activos por token, y emplea una arquitectura de attention sparse propia de LongCat soportada por el runtime NCE en SGLang. El contexto de trabajo documentado alcanza los 65.536 tokens en la configuración de despliegue de ejemplo y los 256.000 tokens en la evaluación de benchmarks del paper. Su relevancia actual reside en que hace explícita la gestión de memoria activa del agente mediante un vocabulario ampliado con 70 tokens NCE y direcciones de dos tokens, lo que lo orienta a tareas de agentes autónomos de programación de largo horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con sparse attention de LongCat y vocabulario extendido con 70 tokens NCE |
| Parametros totales | 69.127.158.912 (69B) |
| Parametros activos | 3B |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue SGLang; 256K en la evaluación de benchmarks del paper |
| Tipos de cuantizacion | BF16 y FP32 en los pesos publicados; no disponible para otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (26 shards) |

## Arquitectura y entrenamiento

LongCat-Flash-Lite-Sparse-NCE parte de LongCat-Flash-Lite-Sparse, un transformer MoE con 69B parámetros totales y 3B activos, al que se ha incorporado un vocabulario de 131.072 entradas que incluye 70 tokens NCE específicos. El ajuste se ha realizado mediante supervisión completa (full supervised fine-tuning) durante tres épocas hasta el step 7.034, con una receta pública que detalla optimizador, schedule, batch size y packing length.

La innovación central es la gramática de edición de contexto: el agente puede referirse a posiciones del contexto mediante direcciones de dos tokens y emitir operaciones (descartar un resultado, reemplazar un log largo por un resumen o añadir una nota) que el runtime NCE ejecuta para construir el siguiente prompt a partir del contexto actualizado. El runtime preserva los tokens nativos en la completion, devuelve la acción visible al harness, y requiere que el servidor SGLang disponga de sparse attention de LongCat y soporte de over-encoding, manteniendo `skip_special_tokens=false` y usando el tokenizer del checkpoint.

## Capacidades

- Generación de texto en modo completions raw y conversacional.
- Agente de programación con editing nativo de contexto: eliminación de resultados redundantes mediante direcciones de dos tokens.
- Sustitución de log largos por resúmenes y adjunción de notas al contexto activo.
- Atención sparse de LongCat con ventanas de contexto de 65.536 tokens en despliegue y 256K en evaluación.
- Soporte de tool calling implícito en el bucle del harness, que aporta las observaciones de las herramientas ejecutadas.
- Licencia MIT para uso comercial.

## Casos de uso

- Agentes de programación de largo horizonte: el runtime NCE permite descartar resultados de herramientas obsoletos y resumir logs extensos dentro del flujo de 256K tokens, manteniendo la ventana operativa campacta en tareas tipo SWE-bench.
- Depuración de pipelines CI/CD: el agente reemplaza la salida completa de compilaciones o pruebas por resúmenes accionables, reduciendo el contexto consumido en ciclos iterativos sobre un repositorio.
- Análisis de trazas de ejecución: los 70 tokens NCE y direcciones de dos tokens permiten referenciar líneas concretas de una traza registrada en el contexto sin reintroducir el log íntegro.
- Asistentes sobre editores de código en producción: con sparse attention y ventana de 65.536 tokens en SGLang, el modelo puede mantener el estado de un fichero y sus modificaciones a lo largo de múltiples turnos.
- Evaluación de agentes sobre benchmarks de ingeniería de software: el checkpoint reporta éxito del 70,0 % en SWE-bench Verified y 38,2 % en Terminal-Bench 2.0 bajo presupuesto de 256K, por lo que sirve como referencia ética para reproducción.
- Investigación sobre gestión de memoria de agentes: el vocabulario ampliado de 70 tokens NCE y el runtime abierto permiten experimentos controlados sobre gramática de edición de contexto y sus efectos en la precisión.
- Generación de resúmenes jerárquicos de conversaciones técnicas: el modelo puede condensar observaciones previas y añadirlas como notas persistentes para sesiones multi-turno.

## Benchmarks y rendimiento

Task success at a 256K budget as reported in the paper:

| Benchmark | Resultado |
|---|---:|
| Terminal-Bench 2.0 | 38,2 % |
| SWE-bench Verified | 70,0 % |
| SWE-bench Multilingual | 62,3 % |
| SWE-bench Pro | 44,9 % |

## Requisitos de hardware

- Pesos en BF16 y FP32 con 69B parámetros totales y 3B activos: el repositorio de safetensors ocupa 138,3 GB, por lo que el shard de pesos completo exige más de 138,3 GB de VRAM o almacenamiento accesible.
- Configuración de referencia del autor: `--tp-size 4` en SGLang, es decir, cuatro GPUs en tensor paralelo para servir con `--context-length 65536`, `--chunked-prefill-size 2048` y `--max-running-requests 2`.
- GPU recomendadas: no disponible de forma explícita en la información; por tamaño de pesos, encaja en nodos con 4 GPUs de 48 GB o superior (A100 80GB, H100) en tensor paralelo.
- GPU de consumo (RTX 4090): no cabe el checkpoint publicado en BF16/FP32 en una única GPU de 24 GB; la información no documenta versiones cuantizadas para consumer.
- Despliegue: SGLang con soporte de sparse attention de LongCat y over-encoding, más el runtime Python `nce.inference` del repositorio native-context-editing.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCat-Flash-Lite-Sparse-NCE | 69B total / 3B activos | 65K en SGLang; 256K en evaluación del paper | SWE-bench Verified 70,0 %; Terminal-Bench 2.0 38,2 % | MIT | Hugging Face, safetensors |
| LongCat-Flash-Lite-Sparse (base) | 69B total / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas compatibles de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo requiere el runtime NCE y un servidor SGLang con sparse attention de LongCat y over-encoding; no funciona con vLLM, llama.cpp, Ollama ni TGI convencionales.
- Es obligatorio usar el tokenizer del checkpoint y el ajuste `skip_special_tokens=false`; el incumplimiento invalida las direcciones de dos tokens.
- El harness debe aportar las observaciones de las herramientas; el modelo no ejecuta acciones del sistema por sí mismo.
- Los resultados publicados corresponden a un presupuesto de 256K tokens en evaluación, mientras que la configuración de despliegue del ejemplo usa 65.536 tokens; la degradación fuera de ese presupuesto no está documentada.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre evaluación de sesgos, toxicidad o tasa de alucinación de este checkpoint.
- Idiomas soportados: no disponibles; el evaluation reportado incluye SWE-bench Multilingual, pero la cobertura idiomática del texto generado no está detallada.
- Licencia MIT sin restricciones comerciales declaradas, pero la dependencia de runtime SGLang modificado y del tokenizer específico implica cautela en producción por complejidad operativa.
- El número de descargas del Hub al momento de la ficha es 0, lo que indica ausencia de validación comunitaria sobre este checkpoint.
- La etiqueta `arxiv:2610.25550` y la fecha de creación (2026-12-29) sitúan la publicación reciente, con pocos datos externos de reproducción.

## Enlaces

- [Hugging Face — SayaGugu/LongCat-Flash-Lite-Sparse-NCE](https://huggingface.co/SayaGugu/LongCat-Flash-Lite-Sparse-NCE)
- [Modelo base — meituan-longcat/LongCat-Flash-Lite-Sparse](https://huggingface.co/meituan-longcat/LongCat-Flash-Lite-Sparse)
- [Paper — Editing as Language: Teaching LLM Agents a Grammar for Native Context Editing (arXiv:2610.25550)](https://arxiv.org/abs/2610.25550)
- [Proyecto Native Context Editing](https://dengyl20.github.io/native-context-editing/)
- [Runtime e instrucciones de inferencia (INFERENCE.md)](https://github.com/dengyl20/native-context-editing/blob/main/INFERENCE.md)
- [Repositorio native-context-editing](https://github.com/dengyl20/native-context-editing)
- [100 trazas anotadas de programación](https://dengyl20.github.io/native-context-editing/annotation.html)
- [Receta de entrenamiento LongCat](https://github.com/dengyl20/native-context-editing/tree/main/models/longcat)
- [Guía de anotación (ANNOTATION.md)](https://github.com/dengyl20/native-context-editing/blob/main/ANNOTATION.md)
- [Ejecuciones grabadas de demostración](https://dengyl20.github.io/native-context-editing/demo.html)
