# tensorwire/Hy-MT2-30B-A3B-int5k32

## Resumen

Hy-MT2-30B-A3B-int5k32 es una cuantizacion a 5 bits del modelo de traduccion tencent/Hy-MT2-30B-A3B, realizada por tensorwire con su propio formato de numeros y de ficheros (int5k32). El modelo original lo desarrolla Tencent y esta orientado a tareas de traduccion automatica, con una arquitectura de mezcla de expertos (MoE) indicada por el sufijo A3B y por la presencia de matrices de router y expertos en el repositorio.

El paquete ocupa 21,42 GB y contiene 18.432 tensores en formato int5k32 y 241 tensores en FP16. El punto clave es que estos ficheros no son GGUF ni un checkpoint estandar de transformers: requieren el motor de inferencia de tensorwire. Cualquier otro runtime debe usar el repositorio original de Tencent.

La relevancia de esta ficha es practica: permite evaluar rapidamente una variante cuantizada de un modelo especializado en traduccion, con licencia Apache-2.0, pero con restricciones fuertes de despliegue que conviene conocer antes de integrarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo y la estructura de router y expertos del repo |
| Parametros totales | 30B en el modelo base (segun el nombre; no verificado en este repo) |
| Parametros activos | 3B en el modelo base (segun el nombre; no verificado en este repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso), FP16 para embeddings, norms y bias del router |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capas (L00000 a L00047) mas skeleton.safetensors; layout propietario de tensorwire |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy-MT2-30B-A3B, es un modelo MoE con 30.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. Esta especializado en traduccion, tal como indica el pipeline `translation`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Esta version concreta no reentrena el modelo: aplica una cuantizacion int5k32 sobre capas lineales, expertos, router y cabeza de salida. Cada fila de una matriz de pesos se divide en grupos de 256 pesos, cada grupo en 8 bloques de 32 pesos; cada peso es un entero de 5 bits y cada bloque tiene una escala de 6 bits y un minimo de 6 bits, con dos factores FP16 por grupo. Es la misma estructura de bloques de Q5_K de llama.cpp, pero con un orden de bytes propio de tensorwire. Ademas, los tensores originales en BF16 se recortan a FP16, el bias del router pasa de FP32 a FP16 y la matriz del router se renombra de `mlp.router.gate.weight` a `mlp.gate.weight`.

## Capacidades

- Traduccion automatica de texto, tarea principal del pipeline declarado.
- Generacion de texto en contexto de traduccion y post-edicion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el modelo esta orientado a traduccion, pero no hay lista de idiomas soportados publicada.
- Modo de pensamiento o vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de contenidos: el modelo puede generar traducciones de fragmentos de Markdown o HTML siempre que se ejecute sobre el motor de tensorwire; la cuantizacion a 5,5 bits reduce el peso en disco y en memoria.
- Localizacion de productos y fichas de e-commerce: procesar lotes de descripciones cortas con un modelo especializado evita prompts genericos de traduccion y reduce deriva terminologica.
- Traduccion de documentacion interna en entornos con requisitos de soberania del dato: al poder ejecutarse en infraestructura propia, no requiere enviar textos a APIs de terceros.
- Post-edicion de traducciones automaticas: usar el modelo para reescribir segmentos ya traducidos y ajustar estilo o registro, con coste por token bajo gracias a los 3B parametros activos del MoE.
- Generacion de subtitulos multilingues: traducir transcripciones segmentadas por lotes en un servidor con GPU unica.
- Evaluacion comparativa de cuantizaciones: como referencia para medir la perdida de calidad de int5k32 frente al modelo original en tareas de traduccion, usando el mismo prompt y temperaturas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo pesa 21,42 GB en disco; esta cifra es un limite inferior aproximado de memoria necesaria para cargar los pesos.
- VRAM estimada: al menos 22-24 GB para pesos y overhead de ejecucion, sin contar cache KV; con contexto largo el requisito crece.
- GPU recomendadas: A100 40 GB o H100 para produccion con contexto amplio; RTX 3090 o 4090 de 24 GB como minimo ajustado.
- Cabe en GPU de consumo de 24 GB, con margen limitado y probablemente sin contextos muy largos.
- Opciones de despliegue: unicamente el motor de tensorwire; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este layout.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime compatible | Notas |
|---|---|---|---|---|---|
| tensorwire/Hy-MT2-30B-A3B-int5k32 | 30B totales, 3B activos (segun nombre) | no disponible | Apache-2.0 | Solo tensorwire | Vista cuantizada, 21,42 GB |
| tencent/Hy-MT2-30B-A3B | 30B totales, 3B activos (segun nombre) | no disponible | Apache-2.0 | Transformers, vLLM y otros | Modelo original, pesos completos |
| Alternativas de traduccion de 30B MoE | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparables |

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir del modelo base.
- Las puntuaciones de benchmarks de la model card original pertenecen a los pesos originales y no a esta version cuantizada.
- Los ficheros no son GGUF ni un checkpoint de transformers: requieren el motor de tensorwire, lo que limita portabilidad y despliegue.
- El recorte de BF16 a FP16 y de FP32 a FP16 en el bias del router introduce pequenas perdidas numericas.
- La cuantizacion puede afectar especialmente a terminos poco frecuentes o nombres propios en traduccion.
- No hay informacion publicada sobre sesgos, idiomas soportados ni rendimiento real de esta variante.
- La licencia Apache-2.0 permite uso comercial, pero tensorwire no ha sido revisada por Tencent y el mantenimiento del formato depende del autor de la cuantizacion.
- Proyecto con muy poca traccion: 17 descargas y 1 like en la fecha de consulta, lo que reduce la probabilidad de soporte o correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Hy-MT2-30B-A3B-int5k32
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B
- Repositorio original, revision citada: 64a60e8cdeb00ac3e836a1dde56f6c44f4be3752
- Licencia: LICENSE en el repositorio de Hugging Face
