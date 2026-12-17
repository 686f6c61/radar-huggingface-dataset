# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.0-8b-instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo ibm-granite/granite-3.0-8b-instruct, generadas por Xylolabs para su uso con llama.cpp y otros motores compatibles. El modelo base es un transformer denso de 8.170.848.256 parametros (~8,17 B) desarrollado por IBM, orientado a generacion de texto conversacional e instrucciones, con licencia Apache 2.0.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas calibradas con imatrix desde Q2_K hasta Q8_0, con datos verificables de divergencia KL y coincidencia top-1 frente a la referencia BF16. Esto permite desplegar el modelo en hardware de consumo (GPU de 24 GB o Apple Silicon) manteniendo una fidelidad controlada respecto al modelo original.

El repositorio ocupa 71,6 GB e incluye todas las variantes de cuantizacion en un unico paquete, lo que facilita la seleccion segun las restricciones de memoria del entorno de despliegue. La model card indica soporte de hasta 32K de contexto en configuraciones Q8_0 sobre GPU de 24 GB o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.0-8b-instruct) |
| Parametros totales | 8.170.848.256 (~8,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en 24 GB+) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion del modelo base ibm-granite/granite-3.0-8b-instruct (revision `5af56291`). El modelo base es un transformer denso de 8,17 B de parametros; la informacion disponible en esta pagina no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO durante el entrenamiento del modelo original.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion: las variantes GGUF se han calibrado con imatrix (importance matrix), lo que mejora la fidelidad de las cuantizaciones de baja precision. La model card reporta divergencia KL media y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite evaluar el compromiso entre tamano y calidad de cada variante.

## Capacidades

- Generacion de texto conversacional e instrucciones (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo heredados del modelo base granite-3.0-8b-instruct.
- Soporte de cuantizacion en multiples niveles de precision para ajustar memoria y calidad.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y modo agente: no disponible en la informacion proporcionada para esta ficha (depende del modelo base).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: usar Q8_0 (8,68 GB) permite mantener hasta 32K de contexto segun la model card, adecuado para asistentes de codigo o analisis de documentos largos sin depender de la nube.
- Ejecucion en Apple Silicon: las variantes Q4_K_M (4,94 GB) y Q5_K_M (5,80 GB) caben en Macs con memoria unificada de 16-24 GB y ofrecen un equilibrio razonable de calidad (93,16% y 95,78% de coincidencia top-1 en WikiText-2 respectivamente).
- Servidores con VRAM limitada (8-12 GB): las variantes Q2_K (3,10 GB) y Q3_K_M (4,00 GB) permiten ejecutar el modelo en GPUs de consumo, aceptando una perdida de fidelidad medible (79,98% y 87,59% top-1 en WikiText-2).
- Integracion en pipelines de llama.cpp: la interfaz `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M` facilita la descarga y ejecucion directa, util para prototipado rapido y pruebas de prompts.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten elegir la variante optima para un presupuesto de memoria dado en tareas de generacion de texto.
- Entornos air-gapped o con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local con llama.cpp, el modelo puede desplegarse sin conexion externa para tareas de resumen, redaccion o asistencia interna.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y coincidencia top-1 frente a la referencia BF16 GGUF) en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,305592 | 79,98% | 0,365238 | 73,28% |
| Q3_K_M | 4,00 GB | 0,109187 | 87,59% | 0,112910 | 84,87% |
| IQ4_XS | 4,43 GB | 0,043943 | 92,06% | 0,040426 | 90,65% |
| Q4_K_S | 4,69 GB | 0,036546 | 92,34% | 0,036182 | 90,89% |
| Q4_K_M | 4,94 GB | 0,031078 | 93,16% | 0,030345 | 91,63% |
| Q5_K_M | 5,80 GB | 0,011178 | 95,78% | 0,011061 | 94,98% |
| Q6_K | 6,71 GB | 0,003906 | 97,45% | 0,004314 | 96,75% |
| Q8_0 | 8,68 GB | 0,001120 | 98,54% | 0,001423 | 98,40% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (Q2_K) hasta ~8,7 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que cabe en GPU de 24 GB o superiores (A10, A100, RTX 3090/4090, L4, H100) con hasta 32K de contexto usando Q8_0.
- GPU de consumo: las variantes Q2_K a Q4_K_M caben en GPUs de 8-12 GB (RTX 3060/4060, etc.) con contextos mas reducidos.
- Apple Silicon: compatible con Macs de memoria unificada; la model card menciona Macs con hasta 32K de contexto en Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF tambien Ollama, LM Studio y otros motores basados en llama.cpp. La etiqueta endpoints_compatible sugiere uso con endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | ~8,17 B | hasta 32K (segun model card) | Apache 2.0 | GGUF (8 cuantizaciones) | Cuantizaciones imatrix con metricas KL/top-1 publicadas |
| ibm-granite/granite-3.0-8b-instruct | ~8,17 B | no disponible en esta ficha | Apache 2.0 | safetensors (modelo base) | Modelo original en BF16; referencia de fidelidad |
| Otras cuantizaciones GGUF de granite-3.0-8b-instruct | ~8,17 B | depende del motor | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) muestran perdida notable de fidelidad: 79,98% y 87,59% de coincidencia top-1 en WikiText-2, con divergencia KL de 0,305 y 0,109 respectivamente. Para produccion se recomienda Q4_K_M o superior.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible; aplican las limitaciones del modelo base granite-3.0-8b-instruct.
- Idiomas soportados: no disponible en la informacion proporcionada; conviene verificar la model card del modelo base antes de desplegar en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base ibm-granite/granite-3.0-8b-instruct por si hubiera condiciones adicionales.
- El repositorio ocupa 71,6 GB en total; descargar solo la variante necesaria mediante el selector de ficheros de Hugging Face o el flag `:Q4_K_M` de llama-cli.
- La fecha de creacion del repositorio (2026-12-03) y la ausencia de likes pueden indicar una publicacion reciente o poco validada por la comunidad; se recomienda verificar la integridad de los ficheros antes de usarlos en produccion.
- El contexto maximo de 32K esta condicionado al hardware y a la variante de cuantizacion; en configuraciones menores habra que reducirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
