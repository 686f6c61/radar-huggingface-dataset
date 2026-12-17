# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Xylolabs/Qwen3.5-27B-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base Qwen/Qwen3.5-27B (revision 81a287ca), publicado por Xylolabs para su uso con llama.cpp y el ecosistema GGUF. El modelo base tiene 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y se distribuye bajo licencia Apache 2.0. El repositorio cubre un rango de cuantizaciones que va desde Q2_K (10,86 GB) hasta Q8_0 (29,05 GB), con tamanos intermedios como IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M y Q6_K.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo y estaciones de trabajo con 24 GB de VRAM, algo imposible con los pesos en BF16. Ademas, el autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada, lo que permite elegir la cuantizacion con criterio cuantitativo y no solo por tamano de fichero. El repositorio incluye ademas soporte multimodal mediante ficheros mmproj, lo que indica que el modelo base Qwen3.5-27B acepta entrada de imagen.

El uso previsto es generacion de texto y conversacion (pipeline text-generation, tag conversational) con despliegue local o en servidor via llama.cpp, con compatibilidad declarada con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-27B; la model card del GGUF no detalla la arquitectura) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware del autor (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; calibracion imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros mmproj BF16 y Q8_0 para entrada multimodal |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo unico verificable es que se trata de una cuantizacion del modelo Qwen/Qwen3.5-27B en la revision 81a287ca, con 26.895.998.464 parametros, y que las cuantizaciones han sido calibradas con imatrix (importance matrix) para reducir la perdida de calidad respecto a la referencia BF16. El autor compara cada cuantizacion contra una referencia GGUF BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out).

La innovacion tecnica destacable de este repositorio es la publicacion de esas metricas de fidelidad por cuantizacion. El salto de calidad mas pronunciado se produce entre Q2_K (KL 0,121507 en WikiText-2, top-1 85,60%) y Q3_K_M (KL 0,045981, top-1 90,92%); a partir de Q5_K_M la divergencia cae por debajo de 0,01 y el acuerdo top-1 supera el 97%. No se dispone de informacion sobre datos de entrenamiento, tokens procesados, RLHF/DPO ni innovaciones de atencion o decodificacion del modelo base.

## Capacidades

- Generacion de texto conversacional (tag conversational en el Hub).
- Entrada multimodal: la model card indica que se puede pasar un fichero mmproj (BF16 o Q8_0) con llama-mtmd-cli para entrada de imagen.
- Ejecucion local en llama.cpp con un unico comando (llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No se detalla en la informacion disponible si el modelo soporta tool calling, function calling, agentes, modo de razonamiento con etiquetas think, matematica o capacidades multilingues concretas.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (16,81 GB) y 32K de contexto cabe en una GPU de 24 GB, lo que permite mantener conversaciones multi-turno con contexto largo sin depender de la nube.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir, extraer datos o responder preguntas sobre contratos, informes o articulos extensos en un equipo con 24-48 GB de memoria.
- Analisis de imagenes con llama-mtmd-cli: pasando el fichero mmproj correspondiente, el modelo acepta entrada visual para tareas de descripcion, extraccion de texto o interpretacion de capturas y diagramas.
- Despliegue en servidor de inferencia con llama.cpp o servidores compatibles: la etiqueta endpoints_compatible y el formato GGUF permiten exponer el modelo en una API interna para equipos de desarrollo.
- Evaluacion de cuantizaciones en pipelines de investigacion: las metricas KL y top-1 publicadas permiten seleccionar la cuantizacion segun el presupuesto de memoria y la fidelidad requerida, por ejemplo IQ4_XS (15,31 GB, KL 0,018787) frente a Q4_K_M (16,81 GB, KL 0,015911).
- Generacion de codigo y documentacion tecnica asistida en entornos aislados: al ejecutarse en local con llama.cpp, el modelo puede usarse en entornos con restricciones de conectividad o de confidencialidad de datos.
- Prototipado rapido con llama-cli: el comando llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M descarga y ejecuta la cuantizacion sin configuracion adicional, util para pruebas de concepto.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 GGUF (divergencia KL media y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,86 GB | 0,121507 | 85,60% | 0,167804 | 83,68% |
| Q3_K_M | 13,50 GB | 0,045981 | 90,92% | 0,055551 | 91,36% |
| IQ4_XS | 15,31 GB | 0,018787 | 94,79% | 0,018536 | 94,35% |
| Q4_K_S | 15,83 GB | 0,017846 | 94,71% | 0,016620 | 95,23% |
| Q4_K_M | 16,81 GB | 0,015911 | 95,31% | 0,013811 | 95,47% |
| Q5_K_M | 19,54 GB | 0,007358 | 97,25% | 0,004141 | 97,19% |
| Q6_K | 22,43 GB | 0,006059 | 97,96% | 0,001944 | 98,06% |
| Q8_0 | 29,05 GB | 0,003278 | 98,80% | 0,000659 | 98,72% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- La model card incluye una tabla de memoria recomendada: 24 GB para Q4_K_M con 32K de contexto, 32 GB para Q6_K con 32K de contexto y 48 GB para Q8_0 con 32K de contexto.
- Tamanos de fichero por cuantizacion: Q2_K 10,86 GB; Q3_K_M 13,50 GB; IQ4_XS 15,31 GB; Q4_K_S 15,83 GB; Q4_K_M 16,81 GB; Q5_K_M 19,54 GB; Q6_K 22,43 GB; Q8_0 29,05 GB.
- Cabe en GPU de consumo: Q4_K_M (16,81 GB) es compatible con tarjetas de 24 GB como la RTX 4090 o la RTX 3090, siempre que se reserve memoria para la cache KV y el contexto.
- Para Q6_K y Q8_0 se recomienda hardware de 32 GB y 48 GB respectivamente (por ejemplo, A6000 de 48 GB o configuraciones multi-GPU).
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli para multimodal) y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base Qwen/Qwen3.5-27B ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, este repositorio se compara consigo mismo entre cuantizaciones: Q4_K_M ofrece un equilibrio de 16,81 GB con KL 0,015911 y top-1 95,31%, mientras que Q8_0 alcanza KL 0,003278 y top-1 98,80% a cambio de 29,05 GB. Frente a otras cuantizaciones GGUF del mismo modelo base de otros autores, no hay datos disponibles para comparar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones de idioma del modelo base.
- Las cuantizaciones de baja precision (Q2_K y Q3_K_M) degradan de forma notable la fidelidad: Q2_K pierde aproximadamente un 14,4% de acuerdo top-1 en WikiText-2 respecto a la referencia BF16.
- La longitud de contexto de 32K aparece en la tabla de hardware del autor; no se confirma si es el maximo del modelo base o solo el contexto recomendado para esas configuraciones de memoria.
- No se detalla el soporte multilingue ni el comportamiento en idiomas distintos del ingles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-27B, ya que la model card del GGUF no incluye avisos adicionales.
- El repositorio ocupa 248,5 GB en total por incluir todas las cuantizaciones y los ficheros mmproj; la descarga completa no es necesaria si solo se usa una cuantizacion.
- El uso multimodal requiere descargar y pasar explicitamente el fichero mmproj correspondiente; sin el, el modelo funciona solo como generador de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
