# SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Mako Pro-Qwen4-35B-A3B-EXL3-4.17bpw es un checkpoint cuantizado en EXL3 a 4,17 bits por peso (bpw) de un modelo MoE de 35.000 millones de parametros con 3.000 millones activos, denominado Qwen4-35B-A3B. Lo publica SharkQuant el 18 de diciembre de 2026 como parte de su serie de fusiones Mako (v1.1-rc1, marcada como experimental y de investigacion) y deriva del checkpoint en BF16 del mismo autor.

El modelo combina una mezcla de expertos con capas Gated DeltaNet, una atencion lineal hibrida que reduce el coste del contexto largo. Sobre la receta de fusion se inyectaron pesos de adaptadores de Fable 5, DeepSeek V4.1 Flash y Kimi K3 en 90 proyecciones Gated DeltaNet, con fuerza de mezcla reducida de 1,50 a 1,00 y sin necesidad de LoRA en tiempo de ejecucion. El objetivo declarado es mejorar la precision en programacion y depuracion multiarchivo frente al modelo base de la familia (Swift) manteniendo el consumo energetico y el numero de tokens de razonamiento bajo control.

Su relevancia practica es que cabe en 20,28 GB de pesos cuantizados y se ha validado en una unica GPU de consumo profesional Intel Arc Pro B70 con el runtime xe-serve 0.16.0, lo que lo hace interesante para despliegues locales de codigo y agentes con presupuesto de VRAM limitado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet (atencion lineal) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, sufijo A3B) |
| Longitud de contexto | 524.288 tokens compartidos entre 8 slots en la configuracion de pruebas (contexto por slot: 65.536 tokens) |
| Tipos de cuantizacion | EXL3 a 4,17 bpw; KV cache INT8 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 archivos indexados) + metadatos de cuantizacion |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) de 35B parametros con 3B activos por token, combinada con proyecciones Gated DeltaNet, un mecanismo de atencion lineal que sustituye parte de la atencion cuadratica para abaratar el procesamiento de contextos largos. El checkpoint no se entrena desde cero: es una fusion de pesos (_weight merging_) sobre el modelo base Mako-Pro-Qwen4-35B-A3B-BF16, que a su vez parte de Qwen4-35B-A3B.

En concreto, la receta de la version v1.1-rc1 retira el adaptador GLM de la receta Speed, asigna el mismo peso a Fable 5, DeepSeek V4.1 Flash y Kimi K3, y reduce la fuerza de fusion de 1,50 a 1,00. El blend resultante se hornea en 90 proyecciones Gated DeltaNet; los pesos de atencion y de expertos quedan intactos y no se necesita LoRA en ejecucion. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La cuantizacion EXL3 a 4,17 bpw se realiza con el formato ExLlamaV3, orientado a GPUs con alta velocidad de memoria, y en este caso el autor la ha validado especificamente sobre Intel Arc Pro B70 mediante xe-serve, un runtime alternativo al ecosistema CUDA.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (las pruebas usan "low reasoning effort").
- Programacion: es el dominio donde el autor reporta la mayor mejora relativa frente a Swift (+3,45% en precision de codigo).
- Depuracion multiarchivo (+2,70% relativo frente a Swift en la evaluacion del autor).
- Matematicas, ciencia, finanzas cuantitativas y planificacion, evaluados como dominios especificos pero sin mejora sobre Swift.
- Uso de herramientas (_tool use_) con precision medida en el dominio "exact tool use".
- Capacidades de agente multietapa, compatibles con decodificacion especulativa (el benchmark usa un limite de borrador de 7 tokens, "Glimpse adaptativo").
- Procesamiento de contexto largo: 524.288 tokens agregados con 8 slots concurrentes en la configuracion probada.
- No hay informacion disponible sobre vision, audio o capacidades multimodales.
- No hay informacion disponible sobre idiomas soportados mas alla de los datos de entrenamiento del modelo base Qwen.

## Casos de uso

- Asistente de programacion en local: el modelo cabe en 20,28 GB de pesos y se ejecuta en una unica GPU Intel Arc Pro B70, por lo que puede desplegarse como copiloto de codigo en una estacion de trabajo sin acceso a la nube. Su ganancia relativa en coding (+3,45%) lo hace preferible a la variante Swift para genera codigo.
- Depuracion de repositorios multiarchivo: combina 3B parametros activos (latencia de decodificacion baja) con ventana de contexto larga (hasta 524.288 tokens agregados), suficiente para cargar varios archivos de un proyecto y razonar sobre trazas de pila y dependencias cruzadas.
- Agentes con _tool calling_ en pipelines CI/CD: el autor evalua explicitamente el dominio de "exact tool use" y el modelo soporta decodificacion especulativa con borrador, lo que reduce el coste de llamadas encadenadas. Apropiado para tareas como generar parches, abrir issues o ejecutar comandos a traves de herramientas.
- Despliegue con restricciones energeticas: el modelo reporta un 6,51% menos de energia GPU por respuesta correcta frente a Swift, lo que lo hace adecuado para entornos con presupuesto termico o de electricidad limitado (servidores edge, estaciones de trabajo).
- Evaluacion de tecnicas de cuantizacion y fusion: el autor publica recetas de merge (Fable 5, DeepSeek V4.1 Flash, Kimi K3) y resultados con intervalos de confianza, lo que convierte este checkpoint en una referencia para investigadores que quieran reproducir o comparar metodos de fusion de pesos en modelos MoE.
- Procesamiento de documentos tecnicos largos: con 65.536 tokens por slot y 8 slots concurrentes, el modelo puede atender a varios usuarios simultaneamente sobre documentos extensos (manuales, informes) en un unico servidor de inferencia.
- Prototipado de agentes de razonamiento con bajo consumo de tokens: el modelo genera un 7,45% menos de tokens de razonamiento que Swift, lo que abarata las iteraciones de un agente que ejecute varios intentos por tarea.

## Benchmarks y rendimiento

Los resultados publicados son comparaciones relativas frente a la variante Swift EXL3 (mismo 4,17 bpw) en una Intel Arc Pro B70, medidos con xe-serve 0.16.0, Glimpse adaptativo, esfuerzo de razonamiento bajo, temperatura 0, semilla 472, limite de 512 tokens, KV INT8, prefills de 4.096 tokens y 8 slots sobre 524.288 tokens.

| Metrica (relativa a Swift) | Mako Pro | Mako Speed |
|---|---:|---:|
| Respuestas correctas por minuto | +7,16% | +9,13% |
| Energia GPU por respuesta correcta | -6,51% | -8,26% |
| Tokens de razonamiento | -7,45% | -9,53% |
| Precision en codigo y depuracion | +3,03% | 0,00% |
| Precision global | -0,17% | -1,11% |

Desglose por dominio (cambio relativo de precision frente a Swift):

| Dominio | Mako Pro | Mako Speed |
|---|---:|---:|
| Codigo | +3,45% | -1,38% |
| Depuracion multiarchivo | +2,70% | +1,08% |
| Matematicas | -1,70% | -3,41% |
| Ciencia | 0,00% | +3,85% |
| Finanzas cuantitativas | -2,52% | -1,68% |
| Planificacion | -2,31% | -3,47% |
| Uso exacto de herramientas | -1,07% | -3,21% |

Intervalos de confianza pareados al 95% publicados por el autor para Pro frente a Swift: precision global -1,64 a +1,43 puntos porcentuales; respuestas correctas por minuto +3,47% a +10,93%; energia GPU por respuesta correcta -9,64% a -3,23%. El propio autor reconoce que las ganancias en codigo y depuracion son exploratorias y que el intervalo de precision global incluye cero, por lo que la prueba no permite declarar un ganador en accuracy. No hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,28 GB; con KV cache INT8 y overhead del runtime, el autor recomienda aproximadamente 22,5 GB de activos externos adicionales, por lo que se necesita una GPU con 24 GB o mas de memoria util.
- GPU recomendadas: Intel Arc Pro B70 (probada por el autor) para el runtime xe-serve. Otras GPU Intel Arc con al menos 24 GB para el mismo runtime. En GPUs NVIDIA, la inferencia dependera de que exista soporte de EXL3 para dicha plataforma, circunstancia no confirmada en la informacion disponible.
- ¿Cabe en consumer GPU? No en tarjetas de 8 o 12 GB. Una GPU con 24 GB (por ejemplo, la clase RTX 4090 o la Arc Pro B70) es el minimo realista. Con cuantizaciones alternativas GGUF mas agresivas podria reducirse, pero no hay datos publicados al respecto.
- Opciones de despliegue: xe-serve 0.16.0 es el runtime validado. El resto de runtimes habilitados para EXL3 (ExLlamaV3, TabbyAPI) no estan mencionados en la informacion disponible; llama.cpp, Ollama y vLLM no estan confirmados para este formato de cuantizacion.
- Latencia y throughput: el autor reporta un incremento de velocidad de decodificacion inferior al 1% frente a Swift, y 7,16% mas de respuestas correctas por minuto en el conjunto de pruebas. No se publican tokens por segundo absolutos.
- Contexto: la configuracion probada usa 8 slots con 524.288 tokens compartidos, es decir, 65.536 tokens por slot, con chunk de prefill de 4.096 tokens y snapshots de prefijo en host desactivados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relativo | Disponibilidad |
|---|---|---|---|---|---|
| Mako Pro-Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales / 3B activos | 524.288 tokens (8 slots, configuracion de pruebas) | Apache 2.0 | +3,45% coding, -0,17% global frente a Swift | Publico en HF, 20,28 GB |
| Swift-Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales / 3B activos | no disponible | no disponible | Base de referencia; mayor precision global pero menor coding | Publico en HF (enlazado por el autor) |
| Mako Speed-Qwen4-35B-A3B-EXL3-4.17bpw | 35B totales / 3B activos | no disponible | no disponible | +9,13% correctas/min, -1,11% global | Publico en HF (enlazado por el autor) |
| SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16 | 35B totales / 3B activos | no disponible | no disponible | Version sin cuantizar de la que deriva este checkpoint | Publico en HF |

No se dispone de comparativas frente a modelos de otros proveedores (por ejemplo, MoE de 30-40B de otros constructores) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental y de investigacion (v1.1-rc1); el propio autor lo desaconseja para decisiones de alto riesgo, incluidas operaciones de trading.
- Los intervalos de confianza del 95% para la precision global frente a Swift incluyen cero (-1,64 a +1,43 puntos porcentuales): no hay evidencia estadistica de que Pro sea mas preciso globalmente.
- Las ganancias en codigo y depuracion son exploratorias y no cumplen los criterios prespecificados por el autor para justificar una actualizacion frente a Speed.
- El modelo pierde precision en matematicas, finanzas cuantitativas, planificacion y uso exacto de herramientas frente a Swift, segun los datos publicados.
- Riesgo de alucinacion estandar en modelos de codigo y agentes: el autor recomienda revisar el codigo y las llamadas a herramientas generadas antes de usarlas.
- No hay informacion sobre idiomas soportados, datos de entrenamiento ni sesgos conocidos; recomendable evaluar en castellano antes de desplegar en produccion.
- Requiere aproximadamente 22,5 GB adicionales de activos externos para el runtime xe-serve, lo que limita el despliegue a GPU con 24 GB o mas.
- El runtime validado es xe-serve sobre Intel Arc; no hay confirmacion de soporte en otras plataformas (CUDA, ROCm) ni con otros motores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es derivado de un base_model ("SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16") cuyas condiciones de procedencia no se detallan en la informacion disponible; conviene verificar la cadena de licencias antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Pesos BF16: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Variante Mako Speed: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Linea base Swift: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Coleccion SharkQuant Mako Qwen4 Fusion Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
