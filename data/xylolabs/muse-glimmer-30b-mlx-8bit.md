# Xylolabs/Muse-Glimmer-30B-MLX-8bit

## Resumen

Muse-Glimmer-30B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo multimodal meta-models/Muse-Glimmer-30B, publicada por Xylolabs para su ejecucion en Apple Silicon. El repositorio corresponde a un checkpoint de tipo image-text-to-text, es decir, un modelo capaz de procesar imagenes junto con texto y generar respuestas conversacionales. La cuantizacion emplea cuantizacion afin de 8 bits con grupo de 64 (g=64) y normas, escalas y sesgos en BF16, lo que reduce el peso del checkpoint a 29,60 GB frente al modelo base en BF16.

El modelo base pertenece a la familia Muse-Glimmer de meta-models y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos. La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parametros en equipos Mac con memoria unificada de 48 GB o superior, manteniendo una fidelidad muy alta respecto al modelo original: la divergencia KL media frente a la referencia BF16 es de 0,001147 en WikiText-2 y la coincidencia top-1 del 98,63 %.

La ficha se centra en la version cuantizada de Xylolabs, pero conviene tener presente que el modelo original es propiedad de meta-models y que esta publicacion es una derivacion cuantizada. No se dispone de informacion publicada sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (cuantizacion afin, grupo g=64, normas/escalas/sesgos en BF16); existe version 4 bits OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-30B en la informacion disponible. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta imagenes y texto como entrada y genera texto, pero no se especifica si emplea un transformer denso, una arquitectura mixta o un mecanismo de atencion concreto. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada corresponde a la cuantizacion realizada por Xylolabs. Se trata de una cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor publica metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,001147 y coincidencia top-1 del 98,63 % en WikiText-2, y 0,001155 de KL con 98,68 % de top-1 en texto de prosa reservado. Como comparacion, la version 4 bits OBS del mismo autor presenta una KL de 0,019384 y un top-1 del 94,56 % en WikiText-2. El checkpoint ocupa 29,60 GB.

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Razonamiento multimodal a partir de la combinacion de entradas visuales y textuales.
- Ejecucion local en Apple Silicon mediante la libreria MLX y mlx-lm.
- No se dispone de informacion sobre soporte de tool calling, function calling, modo de razonamiento explicito, agentes multi-paso, audio u otras capacidades especiales.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con mlx-lm en equipos con 48 GB o mas de memoria unificada, gestionando conversaciones multi-turno con una ventana de contexto de 32K tokens, lo que resulta adecuado para usuarios que necesitan privacidad y no quieren depender de APIs externas.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede utilizarse para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un flujo conversacional.
- Prototipado de aplicaciones multimodales en desarrollo: gracias a la licencia Apache 2.0 y a la disponibilidad del checkpoint en MLX, los equipos pueden integrar el modelo en pruebas de concepto de asistentes visuales sin costes de licencia.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, por lo que sirve como referencia para estudiar el impacto de la cuantizacion de 8 bits en un modelo de 30B antes de desplegarlo en produccion.
- Generacion de descripciones y resumenes de contenido visual: puede emplearse para etiquetar o describir imagenes en flujos internos de catalogacion, siempre que se valide la calidad en el dominio concreto.
- Investigacion en eficiencia de inferencia en hardware Apple: el checkpoint permite medir latencia y consumo de memoria de un modelo de 30B cuantizado en 8 bits sobre memoria unificada, comparando con la variante de 4 bits del mismo autor.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 29,60 GB | 16,07 GB |
| WikiText-2 KL | 0,001147 | 0,019384 |
| WikiText-2 top-1 | 98,63 % | 94,56 % |
| Held-out KL | 0,001155 | 0,019767 |
| Held-out top-1 | 98,68 % | 94,45 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 29,60 GB; la model card indica que cabe en equipos con 48 GB de memoria unificada o superior.
- Equipos recomendados segun la model card: MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- No esta pensado para GPU NVIDIA ni para CUDA; el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), con integracion en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 30B (no verificado) | 32K | MLX safetensors | Apache 2.0 | KL 0,001147 en WikiText-2 |
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 30B (no verificado) | no disponible | MLX safetensors | Apache 2.0 | 16,07 GB, KL 0,019384 |
| meta-models/Muse-Glimmer-30B | 30B (no verificado) | no disponible | no disponible | Apache 2.0 | Modelo base en BF16 |

No se dispone de datos de rendimiento en tareas estandar para comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- El riesgo de alucinacion no esta cuantificado; como en cualquier modelo generativo, las respuestas deben validarse en aplicaciones de produccion.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin evaluacion previa.
- La cuantizacion de 8 bits introduce una degradacion pequena pero no nula frente a BF16 (KL de 0,001147 en WikiText-2); en tareas sensibles conviene comparar con el modelo base.
- El checkpoint esta en formato MLX y requiere Apple Silicon; no es directamente utilizable en entornos CUDA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base meta-models/Muse-Glimmer-30B.
- El recuento de parametros de 30B proviene del nombre del modelo y no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Version 4 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
