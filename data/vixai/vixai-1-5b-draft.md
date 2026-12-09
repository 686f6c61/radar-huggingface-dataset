# Vixai/Vixai-1.5B-Draft

## Resumen

Vixai-1.5B-Draft es un modelo borrador (draft model) de 1.500 millones de parametros publicado por Vixai bajo licencia Apache 2.0, disenado especificamente para decodificacion especulativa contra el modelo objetivo Vixai-7B. Su funcion no es la generacion autonoma de texto de alta calidad, sino proponer secuencias candidatas de tokens que el modelo grande verifica en paralelo, reduciendo el numero de pasos de decodificacion secuencial necesarios.

El modelo se distribuye con las etiquetas `speculative-decoding` y `efficient-inference`, lo que lo situa en la categoria de herramientas de optimizacion de inferencia mas que en la de modelos de proposito general. La model card declara una tasa de aceptacion especulativa de entre 2,4x y 3,1x frente a Vixai-7B, es decir, que por cada paso de verificacion del modelo objetivo se aceptan de media entre 2,4 y 3,1 tokens propuestos por el borrador.

La relevancia de este tipo de modelos radica en que permiten acelerar la inferencia de modelos de mayor tamano sin modificar sus pesos ni requerir hardware adicional, a coste de un incremento moderado de memoria para alojar el borrador. La informacion publica disponible es muy limitada: no se detallan arquitectura, contexto, datos de entrenamiento ni benchmarks, por lo que esta ficha refleja exclusivamente lo declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1,5B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, numero de capas, dimension oculta, mecanismo de atencion ni vocabulario). Tampoco se detallan los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF o DPO, ni el procedimiento de destilacion o alineacion con el modelo objetivo Vixai-7B.

La unica innovacion tecnica declarada es su proposito como modelo borrador en un esquema de decodificacion especulativa, con una tasa de aceptacion declarada de 2,4x a 3,1x contra Vixai-7B. No se especifica si el borrador comparte tokenizador con el modelo objetivo, requisito habitual para que la verificacion especulativa sea valida, aunque es de esperar que asi sea dado el diseno declarado.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa contra Vixai-7B.
- Propuesta de secuencias de varios tokens por paso de verificacion, con aceptacion declarada de 2,4x a 3,1x.
- Aceleracion de la inferencia del modelo objetivo sin modificar sus pesos.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.
- No esta pensado para uso como modelo de generacion autonomo; su valor esta en el pipeline de inferencia junto al modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion con Vixai-7B: desplegar el borrador junto al modelo objetivo en el mismo servidor para reducir la latencia por token generado, aprovechando la tasa de aceptacion declarada de 2,4x a 3,1x.
- Servicios de chat de baja latencia: usar el par borrador-objetivo para disminuir el tiempo hasta el primer token y el tiempo por token en respuestas conversacionales, manteniendo la calidad del modelo de 7B.
- Generacion de codigo interactiva: en asistentes de autocompletado o edicion de codigo donde la latencia percibida es critica, el borrador reduce los pasos secuenciales manteniendo la verificacion del modelo grande.
- Procesamiento por lotes con restricciones de tiempo: en pipelines de resumen o clasificacion de documentos donde el throughput importa, la decodificacion especulativa incrementa los tokens por segundo del modelo objetivo.
- Despliegue en infraestructura con GPU de memoria limitada: al ser un modelo de 1,5B, el coste adicional de memoria para alojar el borrador es moderado frente al modelo de 7B, lo que permite habilitar la aceleracion en nodos con margen de VRAM ajustado.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: util como componente de referencia para investigadores que comparan estrategias de draft-target con modelos de distinto tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la tasa de aceptacion especulativa de 2,4x a 3,1x contra Vixai-7B, sin detallar la metodologia de medicion, el conjunto de datos de evaluacion ni las condiciones de hardware.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 3 GB en FP16 para 1,5B de parametros; alrededor de 1,5 GB en cuantizacion de 8 bits y en torno a 0,8-1 GB en 4 bits, calculado a partir del numero de parametros, no de datos publicados por el autor.
- VRAM total del sistema: la del borrador mas la del modelo objetivo Vixai-7B (aproximadamente 14 GB en FP16, sin contar cache KV ni overhead del runtime).
- GPU recomendadas: no especificadas por el autor. Por tamano, el par borrador-objetivo es viable en GPUs de 24 GB (RTX 4090, L4, A10G) en FP16 con contexto moderado, y en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: el borrador por si solo si; el par completo depende de la cuantizacion y del contexto.
- Opciones de despliegue: no declaradas. La decodificacion especulativa requiere runtimes con soporte explicito para draft models (por ejemplo, vLLM con speculative decoding, TensorRT-LLM o implementaciones equivalentes); llama.cpp y Ollama no se confirman como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles mas alla del factor de aceptacion declarado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Datos publicos |
|---|---|---|---|---|---|
| Vixai-1.5B-Draft | 1,5B | no disponible | Borrador para decodificacion especulativa contra Vixai-7B | Apache 2.0 | Minimos (solo tasa de aceptacion) |
| Alternativas de borrador para modelos de 7B | no disponible | no disponible | Borrador especulativo | variable | no disponible |
| Modelos de 1,5B de proposito general | ~1,5B | variable | Generacion de texto | variable | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria. La comparacion relevante es funcional: este modelo solo tiene sentido en combinacion con Vixai-7B, no como sustituto de un modelo de generacion general.

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay arquitectura, tokenizador, contexto, datos de entrenamiento ni evaluacion de calidad declarados.
- El modelo no esta pensado para uso autonomo; emplearlo sin el modelo objetivo produce texto de calidad no verificada.
- La tasa de aceptacion de 2,4x a 3,1x es una afirmacion del autor sin metodologia publicada; el rendimiento real dependera del dominio, la temperatura de muestreo y el tokenizador compartido con Vixai-7B.
- Si el borrador y el modelo objetivo no comparten tokenizador o vocabulario, la decodificacion especulativa no es aplicable; este dato no se confirma en la model card.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado; en el esquema especulativo, el modelo objetivo verifica los tokens propuestos, lo que mitiga parcialmente el riesgo en la salida final.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no se declaran restricciones adicionales.
- Advertencia de produccion: verificar empiricamente la tasa de aceptacion en el dominio concreto antes de dimensionar infraestructura en funcion de las cifras declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/Vixai/Vixai-1.5B-Draft
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
