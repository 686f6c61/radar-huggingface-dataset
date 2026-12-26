# zoloziak/Gemma-4-31B-it-mlx-m2pro32

## Resumen
Gemma-4-31B-it-mlx-m2pro32 es una cuantizacion personalizada en formato MLX del modelo google/gemma-4-31B-it, publicada por el usuario zoloziak. El modelo base es un transformer denso de 31.000 millones de parametros desarrollado por Google, ajustado para instrucciones (variante -it). La particularidad de esta version es una receta de cuantizacion mixta no uniforme disenada especificamente para ejecutarse integramente en memoria unificada de 32 GB de un Apple M2 Pro, con un peso total en disco de 29,3 GB.

El problema que resuelve es el de ejecutar un modelo de 31B en un portatil Apple Silicon sin recurrir a paginacion desde SSD. Las cuantizaciones uniformes a 4 bits tienden a degradar tensores sensibles (embeddings, atencion, lm_head), mientras que esta receta asigna 8 bits a los tensores criticos y 6 bits con distintos tamanos de grupo a las proyecciones MLP, dejando espacio suficiente para una cache KV y un contexto real.

Es relevante ahora porque el ecosistema MLX de Apple esta creciendo como alternativa local a las GPU dedicadas, y el modelo pertenece a la familia Gemma 4 de Google, con licencia "other" derivada del modelo base. La evaluacion de esta cuantizacion esta pendiente segun el propio autor, que no reclama ningun resultado de benchmarks hasta medirlo en el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, segun el modelo base) |
| Parametros totales | 31B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 8 bits en atencion, embeddings y lm_head; 6 bits grupo 32 en down-projections MLP; 6 bits grupo 64 en gate/up; minimo 4 bits grupo 32 en tablas de embeddings de n-gramas (si aplica a la familia) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base google/gemma-4-31B-it) |
| Formato de pesos | MLX safetensors |
| Tamano del repositorio | 29,3 GB |
| Modelo base | google/gemma-4-31B-it |
| Libreria | MLX (mlx-lm, mlx-vlm) |
| Hardware objetivo | Apple M2 Pro con 32 GB de memoria unificada |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer denso de 31B parametros correspondiente a la familia Gemma 4 de Google en su variante ajustada para instrucciones. Esta publicacion no contiene entrenamiento adicional: es una conversion y cuantizacion post-entrenamiento del checkpoint google/gemma-4-31B-it mediante mlx-lm / mlx-vlm, aplicando un predicado afine de bits mixtos por tensor.

La innovacion reside en la receta de cuantizacion: en lugar de aplicar un 4 bits uniforme, se protegen con 8 bits los tensores que determinan la atencion y la prediccion del siguiente token (atencion, embeddings, lm_head); se asignan 6 bits con grupo 32 a las down-projections MLP (la via de escritura al stream residual); 6 bits con grupo 64 a gate/up; y, cuando la arquitectura lo incluye, se protege shared experts y cabezas MTP para decodificacion especulativa. La receta completa por tensor esta en `recipe-m2pro32.json` en el repositorio. No se publican datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO, ya que corresponden al modelo base y no se detallan aqui.

## Capacidades
- Generacion de texto y ajuste para instrucciones (variante -it del modelo base).
- Razonamiento multi-turno y seguimiento de instrucciones, sujeto a la ventana de contexto del modelo base (no documentada en esta ficha).
- Capacidades de vision indicadas por el soporte via mlx-vlm, si el modelo base incluye torre de vision (no confirmado en la informacion disponible).
- Ejecucion local en Apple Silicon con MLX, sin requisito de GPU NVIDIA.
- Compatibilidad con mlx-lm y mlx-vlm para generacion e inferencia.
- No se documentan capacidades de tool calling, function calling ni agentes en la informacion proporcionada.

## Casos de uso
- Inferencia local en portatil Apple M2 Pro: el modelo cabe en 29,3 GB de pesos dentro de los 32 GB de memoria unificada, permitiendo ejecutarlo sin paginacion a SSD y con margen para cache KV.
- Prototipado y desarrollo offline en entornos sin GPU: desarrolladores que trabajan en portatiles Apple pueden ejecutar un 31B para pruebas de prompting y evaluacion cualitativa sin alquilar infraestructura cloud.
- Evaluacion de tecnicas de cuantizacion mixta: la receta por tensor y el archivo `recipe-m2pro32.json` sirven como referencia reproducible para investigar el impacto de asignar bits por tipo de tensor.
- Generacion de texto asistida en estaciones de trabajo MAC: redaccion, resumen y tareas de instruccion en flujos locales con requisitos de privacidad, ejecutando el modelo integramente en el equipo.
- Base para afinado ligero o experimentos de evaluacion: al estar en formato MLX safetensors, puede cargarse con mlx-lm para tareas de evaluacion comparativa frente a cuantizaciones uniformes de 4 bits.
- Escenarios de investigacion en eficiencia de memoria: permite medir latencia, throughput y calidad en hardware consumer de 32 GB frente a configuraciones alternativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion esta pendiente y que no se emiten afirmaciones de rendimiento hasta medir en el hardware objetivo.

## Requisitos de hardware
- Memoria: 29,3 GB de pesos en disco, disenado para residir en 32 GB de memoria unificada de un Apple M2 Pro, con margen para cache KV.
- GPU recomendada: Apple M2 Pro con 32 GB de memoria unificada (hardware objetivo de la receta).
- Compatibilidad con GPU consumer NVIDIA: no aplica, formato MLX orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm y mlx-vlm. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles (evaluacion pendiente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-mlx-m2pro32 (este) | 31B | No disponible | Mixta 8/6/4 bits MLX | other | Hugging Face, MLX |
| google/gemma-4-31B-it | 31B | No disponible | Sin cuantizar (bf16/fp16) | other | Hugging Face, modelo base |
| Cuantizacion uniforme 4 bits de Gemma-4-31B-it | 31B | No disponible | 4 bits uniforme | other | No disponible en la busqueda |
| Otros modelos 31B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente sobre alternativas equivalentes en la busqueda proporcionada para una comparativa numerica detallada.

## Limitaciones y advertencias
- La cuantizacion introduce perdida de precision inevitable, aunque menor en tensores criticos; el impacto exacto en calidad no esta medido.
- Evaluacion pendiente: no hay datos de benchmarks que respalden el rendimiento en tareas concretas.
- Ventana de contexto del modelo base no documentada en esta ficha; puede limitar tareas de contexto largo.
- Licencia "other" heredada del modelo base: es necesario revisar los terminos de google/gemma-4-31B-it antes de cualquier uso comercial.
- Formato MLX: no portable a GPU NVIDIA ni a stacks estandar como vLLM o TGI sin reconversion.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir del mismo.
- Dependencia total de memoria unificada de 32 GB: en configuraciones con menos RAM el modelo no cabe sin paginacion.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni historial de uso conocido.

## Enlaces
- Hugging Face: https://huggingface.co/zoloziak/Gemma-4-31B-it-mlx-m2pro32
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Receta de cuantizacion: `recipe-m2pro32.json` en el repositorio de Hugging Face
- Descargas: 0 | Likes: 0 | Creado: 2026-12-26 | Actualizado: 2026-12-26
- No se encontraron papers, blogs, repos adicionales ni demos en la informacion disponible.
