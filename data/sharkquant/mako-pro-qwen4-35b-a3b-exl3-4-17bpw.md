# SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw es un checkpoint cuantizado en formato EXL3 a 4,17 bits por peso (bpw) derivado de SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16, un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token (denominacion A3B). El autor, SharkQuant, lo distribuye como release experimental orientado a investigacion y comparacion, con un checkpoint completo de 20,28 GB repartido en seis ficheros safetensors indexados.

La relevancia de esta ficha radica en que el checkpoint no es un simple cuantizado: incorpora actualizaciones de GatedDeltaNet (GDN) fusionadas en los pesos, lo que elimina la necesidad de descargar el modelo original, reconstruirlo y aplicar un LoRA en tiempo de ejecucion. La model card reporta una evaluacion sobre una unica GPU Intel Arc Pro B70 con 1.165 tareas correctas de 1.400 (83,21% de precision), un rendimiento de 80,23 aciertos por minuto y 177,10 julios de tarjeta por acierto.

El modelo esta pensado para ejecutarse exclusivamente con el motor xe-serve 0.16.0 y kernels personalizados sobre Intel Arc; la carga con Transformers estandar no esta soportada. La licencia es Apache 2.0, aunque el acceso al checkpoint y a sus dependencias externas (tabla PLE INT8, vision y borrador Glimpse) requiere seguir un procedimiento verificado con hashes concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas GatedDeltaNet y atencion completa; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 524.288 tokens de contexto compartido en la configuracion de evaluacion (ocho slots) |
| Tipos de cuantizacion | EXL3 a 4,17 bits por peso (bpw); KV cache INT8 en la configuracion probada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros indexados) + metadatos de cuantizacion; tamano del repo 20,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y 3B activos por token, con capas de atencion completa combinadas con proyecciones GatedDeltaNet (GDN). El checkpoint EXL3 aplica una cuantizacion de 4,17 bpw sobre los pesos del decoder. Segun la model card, las actualizaciones GDN estan integradas en los pesos: solo se modificaron 90 proyecciones GDN repartidas en 30 capas, mientras que la atencion completa, los expertos compartidos y los expertos enrutados conservan los valores originales del modelo Swift.

El procedimiento de fusion descrito parte de ukisai/Swift-Qwen4-35B-A3B y mezcla a partes iguales (un tercio cada uno) contribuciones de Fable, DeepSeek y Kimi, comprimidas a rango 64 con fuerza global 1,00; la receta omite GLM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Como innovaciones tecnicas destacables, el checkpoint incorpora decodificacion especulativa mediante un borrador externo (Glimpse v1, con hasta siete tokens adaptativos) y una tabla PLE INT8 (ngram_int8_row128.bin) requerida para este perfil, ademas de vision externa (qwen4_vision.safetensors).

## Capacidades

- Generacion de texto y razonamiento en siete dominios evaluados: programacion, depuracion multi-fichero, matematicas, ciencia, finanzas cuantitativas, planificacion y uso exacto de herramientas.
- Soporte de tool calling y uso exacto de herramientas, segun el dominio "exact tool use" de la evaluacion del autor.
- Capacidades multimodales mediante el fichero externo de vision (qwen4_vision.safetensors), requerido por el lanzador incluido.
- Razonamiento multi-paso y planificacion, con modo de bajo esfuerzo de razonamiento en la configuracion de evaluacion.
- Decodificacion especulativa con el borrador Glimpse v1 (hasta siete tokens adaptativos).
- Contexto largo compartido de hasta 524.288 tokens con ocho slots en la configuracion probada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de cuantizaciones EXL3: el checkpoint permite medir precision, aciertos por minuto y consumo energetico frente al modelo original Swift EXL3 y frente a la version v1.0, con un protocolo reproducible de 1.400 tareas sinteticas y semilla fija.
- Investigacion sobre fusion de expertos: al integrar las actualizaciones GDN en los pesos, sirve para estudiar el efecto de mezclas de modelos (Fable, DeepSeek, Kimi) comprimidas a rango 64 sin necesidad de aplicar LoRA en tiempo de ejecucion.
- Despliegue en hardware Intel Arc: el checkpoint esta verificado para Intel Arc Pro B70 con xe-serve 0.16.0, lo que lo hace adecuado para entornos que quieran aprovechar GPUs Intel en lugar de NVIDIA.
- Depuracion multi-fichero y generacion de codigo asistida: el modelo fue evaluado especificamente en tareas de coding y multi-file debugging con un limite de 512 tokens por respuesta, un escenario realista para asistentes de codigo con respuestas cortas.
- Planificacion y uso de herramientas en agentes: el dominio de planificacion y tool use exacto lo hace candidato para pipelines de agentes con llamadas a funciones verificadas.
- Analisis cuantitativo y financiero: el dominio de quantitative finance de la evaluacion sugiere su uso en calculos y razonamiento numerico de baja latencia.
- Servidor local loopback: el lanzador expone el modelo en http://127.0.0.1:18196 con endpoint /health, util para pruebas internas y desarrollo de aplicaciones sin exponer el modelo a red publica.

## Benchmarks y rendimiento

Evaluacion del autor sobre una unica Intel Arc Pro B70, 1.400 tareas sinteticas (200 por dominio en siete dominios), razonamiento de bajo esfuerzo, temperatura 0, semilla 472, limite de 512 tokens, KV INT8, chunks de prefill de 4.096, Glimpse adaptativo hasta siete tokens, ocho slots y 524.288 tokens de contexto compartido:

| Checkpoint | Correctas estrictas / 1.400 | Precision | Correctas por minuto | Julios de tarjeta por acierto |
|---|---:|---:|---:|---:|
| Original Swift EXL3 | 1.167 | 83,36% | 74,87 | 189,44 |
| Fusion v1.0 | 1.154 | 82,43% | 81,70 | 173,78 |
| Fusion v1.1-rc1 | 1.165 | 83,21% | 80,23 | 177,10 |

El autor indica que la diferencia de precision de v1.1-rc1 frente a v1.0 fue de +0,79 puntos (intervalo de confianza del 95%: -0,64 a +2,29) y de -0,14 puntos frente a Swift (-1,64 a +1,43), y que la version RC no cumplio los criterios prespecificados de mejora de eficiencia o calidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 20,28 GB; con los ficheros externos (unos 22,5 GB) y el runtime, se recomienda reservar al menos 21 GB para el checkpoint mas espacio adicional.
- GPU recomendada: Intel Arc Pro B70, unica configuracion probada por el autor, con Level Zero y CPUs 0-11.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: exclusivamente xe-serve 0.16.0 con kernels personalizados y el parche de motor incluido; la carga con Transformers estandar no esta soportada. El servidor escucha en 127.0.0.1:18196 con el ID qwen4-35b-a3b-xebit4.
- Almacenamiento: directorio de assets en NVMe; el directorio de runtime debe contener xe-serve y kernels/.
- Latencia y throughput: 80,23 aciertos por minuto y 177,10 julios por acierto en la evaluacion del autor sobre una B70; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw (v1.1-rc1) | 35B totales / 3B activos | 524.288 tokens (config. evaluacion) | 83,21% en 1.400 tareas propias | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Original Swift EXL3 | 35B totales / 3B activos | 524.288 tokens (config. evaluacion) | 83,36% en el mismo test | no disponible | Referenciado en la model card |
| Fusion v1.0 | 35B totales / 3B activos | 524.288 tokens (config. evaluacion) | 82,43% en el mismo test | no disponible | Checkpoint enlazado en la model card |

La comparativa se limita a las tres variantes medidas por el autor sobre el mismo conjunto de tareas; no se dispone de datos frente a otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Release experimental: el propio autor lo etiqueta como "experimental" y "research release"; la paridad de calidad con el modelo original no esta demostrada (intervalo inferior del 95% en -2,50 puntos para v1.0).
- La version v1.1-rc1 no cumplio los criterios prespecificados de mejora de eficiencia o calidad; las etiquetas describen objetivos de release, no garantias.
- Dependencia estricta de xe-serve 0.16.0 y kernels personalizados: el verificador exige hashes exactos y las compilaciones independientes pueden diferir; no funciona con Transformers estandar.
- Requiere cinco ficheros externos adicionales (tabla PLE INT8, vision y borrador Glimpse) bajo sus propios terminos, unos 22,5 GB en total, ademas del checkpoint.
- Los resultados de evaluacion provienen de tareas sinteticas, un unico modelo de GPU y una configuracion concreta; pueden variar en otras cargas de trabajo o hardware.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo se evalua con temperatura 0 y limite de 512 tokens, sin datos sobre comportamiento en generacion abierta.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 en el checkpoint, pero los ficheros externos se rigen por sus propios terminos, que deben revisarse antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Checkpoint v1.0: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental
- Checkpoint v1.1-rc1: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.1-rc1
- Modelo de partida: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Tabla PLE Qwen4: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE/tree/7bccf9854a0c670cd7e57d70567c0c19d7538c52
- Vision Swift: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9/tree/8718441be0bdf303c1a4483ae7f6de93db93c7a1
- Borrador Glimpse v1: https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B/tree/8b259dd604d7c5141ac29b0c4c860921f85565d6
- Motor xe-serve (commit fijado): https://github.com/SergiioB/xe-serve/tree/18ebd6bddff8d14ebc0518e3a2fffd5a452e03f4
