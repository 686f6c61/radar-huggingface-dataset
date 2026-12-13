# Swight5/Moonburst-Raptor-3.0

## Resumen

Moonburst-Raptor-3.0 es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) de 82.053.641 parametros entrenados, publicado por el autor Swight5 (Chuck Lee) bajo licencia Apache 2.0. No es un modelo autonomo: requiere un modelo padre cuantizado que no se identifica en el paquete, de modo que una descarga limpia del repositorio no permite ejecutar inferencia por si sola. El adaptador se aplica sobre 144 capas objetivo con rango 32 y anade capacidades de localizacion de objetos mediante predicciones de puntos (point grounding) sobre imagenes.

La propuesta del modelo es resolver tareas de vision-lenguaje donde se pide localizar un objeto concreto descrito en lenguaje natural y devolver un punto en la imagen. Sobre consultas directas de COCO acierta 118 de 500 casos, y en el benchmark propio PointBench obtiene 684 de 982 respuestas correctas. El modelo combinado con su padre pre-fusion alcanza 8.752.394.073 parametros unicos, lo que lo situa en la categoria de modelos de vision-lenguaje de tamano medio-grande.

Es relevante como ejemplo de adaptacion eficiente de parametros (PEFT) orientada a una tarea concreta de grounding visual, con evaluacion publicada de latencias p95 y con un flujo de verificacion de integridad reproducible en macOS. Su interes practico esta limitado por la ausencia del identificador del modelo padre y del runtime exacto, lo que impide desplegarlo sin trabajo adicional de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (rank 32) sobre modelo padre cuantizado de vision-lenguaje; 144 capas objetivo |
| Parametros totales | 82.053.641 (adaptador entrenado); 8.752.394.073 parametros unicos del modelo combinado pre-fusion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el padre es cuantizado; formato exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador DoRA de rango 32 aplicado sobre 144 capas de un modelo padre cuantizado de vision-lenguaje. DoRA descompone los pesos en magnitud y direccion, lo que permite un ajuste fino mas estable que LoRA clasico con un coste de parametros reducido. El adaptador contiene 82.053.641 parametros entrenados y el modelo combinado pre-fusion suma 8.752.394.073 parametros unicos. No se incluye cabeza auxiliar de reflejos, modelo de navegador ni motor de razonamiento separado.

El entrenamiento consistio en 60 pasos de optimizador completados (60/60) con una asignacion pico de 15,297 GB en Apple Silicon, dentro de un presupuesto de 18 GB. Esa cifra corresponde al entrenamiento y no garantiza el consumo de memoria en inferencia en otra maquina. Los datos de entrenamiento incluyen PixMo junto con selecciones especificas de tareas de COCO y FineGym; el aviso NOTICE del repositorio menciona derechos de medios no resueltos. No se documentan el numero total de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Localizacion de objetos mediante prediccion de puntos sobre imagenes a partir de una consulta en lenguaje natural (point grounding).
- Respuesta a consultas directas sobre imagenes de COCO con una tasa de acierto de 118/500.
- Inspeccion de instancias seleccionadas cuando varios objetos son visualmente similares, segun indica la model card.
- Capacidades de vision-lenguaje heredadas del modelo padre cuantizado (no detalladas en la informacion disponible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica explicitamente que no incluye motor de razonamiento separado.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modo de pensamiento, audio ni etiquetas think.

## Casos de uso

- Anotacion asistida de datasets de vision: el adaptador puede generar puntos de referencia sobre objetos descritos en texto para pre-anotar imagenes de COCO o dominios similares, reduciendo el trabajo manual de etiquetado antes de la revision humana.
- Localizacion de productos en imagenes de catalogo: dada una consulta textual sobre un articulo concreto, el modelo devuelve un punto sobre la instancia correspondiente, util para sistemas de busqueda visual en comercio electronico.
- Verificacion de presencia de objetos en control de calidad industrial: se puede consultar si un componente aparece en una imagen de inspeccion y donde, con la advertencia de que la tasa de acierto medida es moderada.
- Asistencia a robots o agentes visuales en tareas de senalamiento: el punto predicho puede servir como objetivo para un pipeline de manipulacion o navegacion que consuma coordenadas, siempre que se valide la precision en el dominio concreto.
- Analisis de imagenes deportivas: el entrenamiento incluye selecciones de FineGym, por lo que el adaptador puede localizar elementos en secuencias de gimnasia y deporte para analisis de movimiento o indexacion de video.
- Prototipado de investigación en PEFT: sirve como referencia reproducible de un ajuste DoRA de rango 32 sobre un VLM cuantizado, con pasos de entrenamiento, memoria pico y evaluacion publicados, util para comparar metodologias de adaptacion.
- Filtrado previo en pipelines de moderacion o curaduria visual: el modelo puede senalar la ubicacion de objetos solicitados para que un segundo modelo o un revisor humano confirme la decision.

## Benchmarks y rendimiento

| Tarea | Correctas / total | Invalidas | Latencia p95 (ms) |
|---|---:|---:|---:|
| PointBench | 684 / 982 | 24 | 7.401,4 |
| Direct COCO | 118 / 500 | 2 | 5.040,7 |

Las salidas invalidas permanecen en el denominador. El resultado de COCO es una puntuacion directa de tarea, no un AP de deteccion. Estas pruebas no miden seguimiento ni continuidad de identidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El dato de 15,297 GB corresponde al pico de entrenamiento en Apple Silicon y no es trasladable a inferencia.
- GPU recomendadas: no disponible; el autor documenta el entrenamiento en Apple Silicon y no especifica GPU para despliegue.
- Compatibilidad con GPU de consumo: no confirmada. El modelo combinado ronda los 8.750 millones de parametros, lo que en cuantizacion de 4 bits podria situarse en el rango de 5-6 GB, pero el formato de cuantizacion del padre no se detalla.
- Opciones de despliegue: el autor indica cargar el modelo padre cuantizado y su procesador en un runtime DoRA, aplicando `model.safetensors` con los objetivos y la escala de `adapter_config.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p95 de 7.401,4 ms en PointBench y 5.040,7 ms en COCO directo, medidas en el entorno del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks estandar que permitan situar este adaptador frente a alternativas de grounding visual como Grounding DINO, Shikra o Qwen-VL. Ademas, al depender de un modelo padre no identificado, la comparacion directa de parametros y contexto no es posible.

## Limitaciones y advertencias

- El paquete no incluye el identificador exacto del modelo padre ni el runtime, por lo que una descarga limpia no permite ejecutar inferencia; es necesario identificar y obtener el padre por separado.
- La tasa de acierto en COCO directo es de 118/500 (23,6 %), insuficiente para uso autonomo en produccion sin supervision humana.
- Se registran 24 salidas invalidas en PointBench y 2 en COCO, que se contabilizan en el denominador; el manejo de salidas malformadas debe implementarse en el pipeline.
- No se han evaluado seguimiento de objetos ni continuidad de identidad, por lo que no es apto para tareas de tracking sin validacion adicional.
- El aviso NOTICE del repositorio menciona derechos de medios no resueltos en el conjunto de entrenamiento, lo que requiere revision legal antes de un uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion medido.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un padre cuantizado no identificado puede imponer restricciones adicionales segun la licencia de ese padre.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-Raptor-3.0
- Repositorio del autor en Hugging Face (Swight5): https://huggingface.co/Swight5
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
