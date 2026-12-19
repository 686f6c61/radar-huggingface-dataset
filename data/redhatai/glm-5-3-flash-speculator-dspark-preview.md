# RedHatAI/GLM-5.3-Flash-speculator.dspark-preview

## Resumen

RedHatAI/GLM-5.3-Flash-speculator.dspark-preview es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por Red Hat AI, que acelera la inferencia de zai-org/GLM-5.3-Flash sin modificar la calidad de las salidas del modelo verificador. No es un modelo generativo autonomo: su funcion es proponer hasta 8 tokens por paso de decodificacion que el modelo objetivo valida en paralelo, reduciendo el numero de pasos necesarios para completar una generacion.

El checkpoint implementa el algoritmo DSpark, una extension de DFlash que incorpora una cabeza de Markov (rango 256) para modelar dependencias entre tokens dentro del bloque propuesto y una cabeza de confianza que predice la probabilidad de aceptacion por posicion. El backbone es una red de 5 capas de estilo Qwen3 con 2.539 millones de parametros, que consume seis estados ocultos auxiliares del modelo objetivo (capas 20, 28, 32, 36, 40 y 44) mas su estado final implicito (capa 45).

La relevancia practica esta en el coste de servir modelos de contexto largo: con una longitud de contexto configurada de 1.048.576 tokens y una tasa de aceptacion que alcanza el 63,98% en razonamiento matematico, el speculator puede reducir de forma sustancial la latencia por token en despliegues de GLM-5.3-Flash. Se distribuye bajo licencia MIT y en formato safetensors (bfloat16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel: backbone de 5 capas estilo Qwen3 + cabeza de Markov (vanilla, rango 256) + cabeza de confianza con caracteristicas de Markov |
| Parametros totales | 2.539.312.001 (2,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (maxima configurada); entrenamiento con secuencias de 8.192 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en bfloat16) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Safetensors (bfloat16) |

Datos adicionales del checkpoint: vocabulario del borrador de 154.880 tokens, token de mascara con ID 154.856, maximo de 512 anclas por secuencia, longitud maxima de borrador de 8 tokens, modelo base zai-org/GLM-5.3-Flash (arquitectura objetivo Glm5NextForConditionalGeneration), tamano del repositorio 10,2 GB, libreria speculators, checkpoint publicado correspondiente a la epoca 2 (paso global 270.979) de un entrenamiento de tres epocas.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DSpark. Un backbone de 5 capas procesa los estados ocultos auxiliares extraidos del modelo objetivo en las capas 20, 28, 32, 36, 40 y 44, junto con el estado oculto final implicito de la capa 45. Sobre esa representacion, la cabeza de Markov modela las dependencias intra-bloque entre los tokens propuestos y la cabeza de confianza estima la aceptacion por posicion, lo que permite proponer bloques de hasta 8 tokens y descartar los que no superan el umbral de verificacion. La extraccion de estados ocultos solo es necesaria durante el entrenamiento; para servir el speculator basta el checkpoint completo con el plugin Speculators.

El entrenamiento partio de una inicializacion DSpark fresca de 5 capas y utilizo una version regenerada de Open PerfectBlend (1.731.254 filas JSONL originales; 1.723.733 ejemplos validos tras excluir 7.521 filas con mascaras de perdida vacias), regenerada con GLM-5.3-Flash a temperatura 1,0 y esfuerzos de razonamiento low, high y max. Las secuencias se truncaron a 8.192 tokens y se dividieron 99/1 entre entrenamiento y validacion. Se uso el optimizador Muon (lr 0,001), planificador lineal, FSDP con sharding y una funcion de perdida combinada de entropia cruzada (0,1) y distancia de variacion total (0,9). La extraccion de estados ocultos se ejecuto en dos trays NVIDIA GB300 con vLLM 0.28.1rc1.dev580+g385dce36b, y el entrenamiento en un tercer tray con cuatro rangos FSDP, usando Speculators en el commit b9c51bc.

## Capacidades

- Decodificacion especulativa: propone hasta 8 tokens por paso de decodificacion para el verificador zai-org/GLM-5.3-Flash, con verificacion en paralelo.
- Modelado de dependencias intra-bloque mediante cabeza de Markov (rango 256) y prediccion de aceptacion por posicion mediante cabeza de confianza.
- Aprovechamiento de estados ocultos intermedios del modelo objetivo (capas 20, 28, 32, 36, 40, 44 y 45).
- Soporte de contexto largo: configuracion de hasta 1.048.576 tokens en el modelo objetivo.
- Integracion con vLLM mediante el plugin Speculators y el metodo de decodificacion especulativa "dspark".
- No genera texto de forma autonoma: no tiene capacidades propias de razonamiento, codigo, vision, tool calling ni agentes; todas esas capacidades provienen del modelo verificador.

## Casos de uso

- Servicio de inferencia de GLM-5.3-Flash con baja latencia: desplegar el speculator junto al verificador en vLLM con `--speculative-config` y `num_speculative_tokens: 8` para reducir el numero de pasos de decodificacion por respuesta en cargas interactivas.
- Razonamiento matematico en produccion: en tareas de math_reasoning la tasa de aceptacion alcanza el 63,98% y la longitud media de aceptacion 6,12 tokens, por lo que el coste por token generado cae de forma notable en pipelines de resolucion de problemas.
- Generacion de codigo asistida: con una aceptacion del 46,74% en HumanEval (4,74 tokens aceptados de media), el speculator es adecuado para autocompletado y generacion de codigo en IDE o en servicios de revision, donde la latencia percibida es critica.
- Sistemas RAG con contexto largo: en el conjunto rag la aceptacion es del 35,01% (3,80 tokens de media); combinado con la ventana de 1.048.576 tokens del objetivo, permite servir consultas sobre documentos extensos con menor latencia.
- Atencion al cliente automatizada: conversaciones multi-turno sobre GLM-5.3-Flash donde la reduccion de latencia por turno mejora la experiencia, aunque la aceptacion en qa (26,39%) y question (27,33%) es menor que en tareas de codigo o matematicas.
- Evaluacion de infraestructura de decodificacion especulativa: el checkpoint sirve como referencia reproducible (configuracion YAML, hardware y versiones documentadas) para medir el impacto de DSpark frente a otros metodos de especulacion en clústeres con GPU GB300 o equivalentes.
- Despliegue en entornos con vLLM y tensor parallelism 4: la configuracion de servicio documentada (TP=4, `--max-model-len 16384`, KV cache en fp8) sirve como plantilla para despliegues multi-GPU del modelo objetivo con aceleracion especulativa.

## Benchmarks y rendimiento

Resultados de aceptacion end-to-end con el checkpoint de la epoca 2 y el verificador zai-org/GLM-5.3-Flash (temperatura 0, top_p=1, 8 tokens de borrador, tensor parallelism 4, contexto de servidor de 16.384 tokens, hasta 200 peticiones por conjunto):

| Dataset | Longitud de aceptacion | Tasa de aceptacion | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HumanEval | 4,74 | 46,74% | 85,5% | 70,1% | 57,1% | 46,2% | 37,7% | 31,0% | 25,4% | 20,9% |
| math_reasoning | 6,12 | 63,98% | 92,9% | 85,0% | 76,3% | 67,1% | 58,0% | 50,2% | 43,9% | 38,4% |
| qa | 3,11 | 26,39% | 73,1% | 50,1% | 33,3% | 22,0% | 14,3% | 9,0% | 5,8% | 3,5% |
| question | 3,19 | 27,33% | 73,0% | 49,6% | 33,3% | 22,8% | 15,8% | 10,9% | 7,7% | 5,5% |
| rag | 3,80 | 35,01% | 80,1% | 61,5% | (datos no disponibles en la informacion proporcionada) | | | | | |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, GSM8K u otros) en la informacion disponible; las metricas anteriores miden exclusivamente la aceptacion del borrador.

## Requisitos de hardware

- VRAM para el speculator: el repositorio ocupa 10,2 GB en safetensors bfloat16, por lo que el borrador completo requiere del orden de 10 GB de memoria si se carga en bfloat16; no se han publicado cifras de VRAM para cuantizaciones reducidas.
- VRAM para el modelo verificador: no disponible en la informacion proporcionada; el despliegue documentado asume tensor parallelism 4 y KV cache en fp8, lo que implica un modelo objetivo de gran tamano distribuido en al menos 4 GPU.
- GPU recomendadas: el entrenamiento se realizo en tres trays NVIDIA GB300 (dos para extraccion de estados ocultos y uno con cuatro rangos FSDP); el despliegue documentado usa tensor parallelism 4 sobre hardware no especificado. No hay datos de funcionamiento en GPU de consumo (RTX 4090 u similares).
- Cabe en GPU de consumo: no disponible; el speculator por si solo (unos 10 GB) podria caber en GPU de 16-24 GB, pero el sistema completo depende del verificador GLM-5.3-Flash, cuyos requisitos no se detallan.
- Opciones de despliegue: vLLM con soporte compatible para DSpark y el plugin Speculators. La configuracion validada es vLLM 0.28.1rc1.dev580+g385dce36b con Speculators 0.7.0.dev174. No se declara compatibilidad con una version estable sin modificar de vLLM. No hay informacion sobre llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras absolutas de latencia o throughput; el beneficio se expresa como longitud de aceptacion (entre 3,11 y 6,12 tokens por paso segun el conjunto) frente a 1 token por paso sin especulacion.

## Comparativa con modelos similares

No se dispone de datos de otros speculators comparables en la informacion proporcionada (ni de DFlash, EAGLE, Medusa u otros metodos) que permitan una comparativa cuantitativa. La tabla siguiente recoge solo los datos disponibles del modelo y marca como no disponibles los campos sin informacion.

| Modelo | Tipo | Parametros | Contexto | Aceptacion | Licencia |
|---|---|---:|---:|---|---|
| RedHatAI/GLM-5.3-Flash-speculator.dspark-preview | Borrador DSpark para GLM-5.3-Flash | 2,54 mil millones | 1.048.576 (objetivo) | 26,39%-63,98% segun conjunto | MIT |
| Otros speculators (DFlash, EAGLE, Medusa) | Borrador de decodificacion especulativa | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un checkpoint de vista previa (epoca 2 de 3): el autor indica que la configuracion y el comportamiento de servicio estan validados, pero no es la version final del entrenamiento.
- Requiere una version de vLLM con soporte compatible para DSpark y el plugin Speculators; no se declara compatibilidad con versiones estables sin modificar de vLLM, lo que limita su uso en entornos con versiones fijadas.
- No es un modelo autonomo: sin el verificador zai-org/GLM-5.3-Flash no produce salidas utiles. Cualquier sesgo, alucinacion o limitacion linguistica del modelo objetivo se hereda integramente.
- El rendimiento de aceptacion varia mucho segun la tarea: del 63,98% en math_reasoning al 26,39% en qa, por lo que la aceleracion efectiva es menor en tareas conversacionales o de respuesta a preguntas.
- La configuracion de servicio documentada limita el contexto del servidor a 16.384 tokens, muy por debajo de la longitud maxima configurada de 1.048.576 tokens; no hay datos de aceptacion con contextos mas largos.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni comportamiento en lenguas distintas del ingles.
- Licencia MIT: permisiva para uso comercial, sin restricciones declaradas, pero el uso en produccion queda sujeto tambien a la licencia y condiciones del modelo objetivo GLM-5.3-Flash.
- El checkpoint se distribuye en bfloat16 sin cuantizaciones publicadas; no hay datos de degradacion de aceptacion bajo cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-Flash-speculator.dspark-preview
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Libreria Speculators: https://github.com/vllm-project/speculators
- Commit de entrenamiento de Speculators: https://github.com/vllm-project/speculators/commit/b9c51bcfc134923eae2b6a6f8246ae3500d5c42f
- Dataset Open PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
