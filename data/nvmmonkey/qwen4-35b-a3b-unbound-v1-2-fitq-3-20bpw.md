# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw

## Resumen

Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw es una cuantizacion del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.2, que a su vez deriva del Qwen/Qwen4-35B-A3B oficial. El autor de esta version es nvmmonkey, que ha convertido los pesos al formato FITQ mediante el conversor de codigo abierto Morrowmake/fitq. Se trata, por tanto, de un artefacto de cuantizacion y no de un modelo entrenado desde cero: no hay entrenamiento adicional, solo compresion de pesos con un presupuesto de 3,20 bits por peso.

El modelo base es un Mixture-of-Experts (MoE) de 35 mil millones de parametros totales con 3 mil millones activos por token, lo que lo situa en la categoria de modelos grandes pero con coste de inferencia propio de un modelo denso de ~3B. La cuantizacion a 3,20 bpw reduce el peso en disco y en memoria respecto al BF16 original, manteniendo una divergencia KL media de 0,075 frente al modelo de referencia segun la evaluacion incluida por el autor.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion poco extendida (FITQ con tablas PLE n-gram en dos variantes) y, por otro, advierte de que el formato no es cargable por herramientas estandar como llama.cpp o vLLM, sino que requiere un runtime especifico llamado TensorFold con parches concretos. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen4-35B-A3B; pesos en formato FITQ |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ a 3,20 bits por peso; tabla PLE int8row (estandar) o IQ4_NL con rotacion Hadamard de 128 puntos (variante iq4nlc) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario FITQ); incluye config y tokenizer |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B, un transformer con capas MoE de 35B parametros totales y 3B activos. Esta version no entrena nada: es una conversion de pesos. El proceso de cuantizacion usa el conversor Morrowmake/fitq (commit 0652918) con la configuracion de calidad maxima del autor: Hessians H_out de dos lados, esfuerzo de busqueda duplicado y texto de calibracion incluido en el paquete. La asignacion de bits sigue el mapa de anchura publicado de 3,20 bpw, leido de la cabecera del fichero FITQ de Qwen4 del mismo autor.

La innovacion tecnica principal es el uso de tablas PLE n-gram en dos variantes. La variante estandar usa una tabla int8row; la variante iq4nlc usa IQ4_NL con signo aleatorio y rotacion Hadamard de 128 puntos, lo que reduce la tabla de 19,4 GiB a unos 10,7 GiB. La cabeza MTP (multi-token prediction) se ha omitido en esta conversion. El autor incluye un drafter DFlash2 separado (no incluido en el repo) para decodificacion especulativa, lo que sugiere que el modelo base soporta ese modo de aceleracion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; no se documentan capacidades adicionales en esta ficha.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, pero no verificadas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repo esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Decodificacion especulativa: compatible con el drafter DFlash2 del autor Morrowmake, que no forma parte de este repositorio.

## Casos de uso

- Despliegue en GPU de 24 GB con la variante iq4nlc: la tabla PLE reducida (10,7 GiB) permite cargar el modelo en una RTX 3090 o 4090 con TensorFold y el parche fork-local descrito en el issue del repositorio de Morrowmake. Es el caso de uso principal declarado por el autor.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 3,20 bpw en un MoE de 35B, con metricas KL y PPL incluidas en eval.json.
- Evaluacion comparativa de formatos FITQ frente a GGUF/AWQ: util para laboratorios que quieran medir la perdida de calidad de FITQ con tabla int8row frente a la variante IQ4_NL.
- Generacion de texto asistida por decodificacion especulativa: combinado con el drafter DFlash2, se puede montar un pipeline de inferencia de baja latencia en un solo nodo consumer.
- Prototipado de asistentes conversacionales con contexto largo: si el modelo base mantiene su ventana de contexto, el MoE de 3B activos ofrece un coste por token bajo para sesiones multi-turno.
- Reproduccion de benchmarks del modelo base en entorno cuantizado: util para validar si la cuantizacion a 3,20 bpw degrada tareas de razonamiento o codigo antes de adoptarla en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| KL media (model.fitq vs BF16 v1.2) | 0,075 | eval.json del autor |
| KL p99 | 0,87 | eval.json del autor |
| PPL variante IQ4_NL-C vs int8row | +0,08 % | model card |
| KL variante IQ4_NL-C vs int8row | 0,035 | model card |
| Top-1 agreement IQ4_NL-C | 94,4 % | model card |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de fidelidad de la cuantizacion, no de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: el repo pesa 63,2 GB en total, pero cada variante se carga por separado. La variante iq4nlc ocupa unos 10,7 GiB de tabla PLE; la variante estandar int8row ocupa unos 19,4 GiB. El peso total del modelo cuantizado a 3,20 bpw ronda los 14 GB, mas la tabla PLE correspondiente.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para la variante iq4nlc con el parche fork-local; A100 40/80 GB o H100 para la variante estandar sin parches.
- Cabe en GPU consumer: si, en RTX 3090/4090 con la variante iq4nlc y TensorFold parcheado; la variante estandar requiere mas memoria por la tabla int8row.
- Opciones de despliegue: exclusivamente TensorFold con los parches de Morrowmake para Qwen4 FITQ (receta publicada en GitHub). No es compatible con llama.cpp, Ollama, vLLM ni TGI en el momento de la publicacion.
- Latencia y throughput: no disponibles. El uso del drafter DFlash2 sugiere que la decodificacion especulativa es el modo previsto para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw | 35B totales / 3B activos | no disponible | FITQ 3,20 bpw | Apache-2.0 | TensorFold + parches |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | transformers / vLLM |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 y cuantizaciones oficiales | Apache-2.0 | ecosistema estandar |
| Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw | drafter (tamano no disponible) | no disponible | FITQ 8,00 bpw | no disponible | TensorFold |

La comparativa se limita a la familia Qwen4-35B-A3B porque no se dispone de datos de modelos alternativos en la informacion proporcionada. La diferencia clave frente al BF16 es el tamano en disco y la necesidad de un runtime no estandar.

## Limitaciones y advertencias

- No es un modelo oficial: ni Qwen ni nokeepai han publicado esta cuantizacion; el autor es un tercero (nvmmonkey).
- Runtime no estandar: requiere TensorFold con parches especificos; la variante iq4nlc solo carga con un parche fork-local adicional y no funciona con la receta estandar.
- Perdida de calidad medible: KL media de 0,075 y p99 de 0,87 frente al BF16; aceptable para muchos usos, pero no para tareas que exijan fidelidad alta al modelo original.
- Cabeza MTP omitida: se pierde la capacidad de multi-token prediction nativa; la decodificacion especulativa depende del drafter externo DFlash2.
- Idiomas no documentados: el repo no declara lista de idiomas, por lo que no se puede garantizar cobertura multilingue.
- Contexto no documentado: no se indica la longitud de contexto soportada en esta conversion.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor original del modelo base debe conservarse en los avisos (LICENSE y NOTICE incluidos en el repo).
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Integridad: verificar model.fitq.sha256 de cada carpeta antes de cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw
- Modelo base cuantizado: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor FITQ: https://github.com/Morrowmake/fitq
- Receta TensorFold para Qwen4 en RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
- Issue del parche fork-local para la tabla IQ4_NL: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold/issues/2
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
