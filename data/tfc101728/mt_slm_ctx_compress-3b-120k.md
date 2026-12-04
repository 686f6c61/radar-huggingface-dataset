# tfc101728/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario tfc101728 para la competicion o arena "ctx_compress-3b-120k" de la plataforma Microtensor. Su tarea concreta es compactar la sesion completa de un agente de programacion (hasta 120.000 tokens de historial) en un resumen estructurado de nueve secciones, que es el formato exigido por dicha arena. No es, por tanto, un modelo de proposito general, sino una herramienta de compresion de contexto orientada a pipelines de agentes de codigo.

El modelo parte de ibm-granite/granite-4.0-h-micro (licencia Apache 2.0, revision d5f01a3ea75f088947be3aae039f4ad52837dfde) y se ha afinado mediante LoRA de rango 64 aplicada a todas las capas lineales, con aprendizaje supervisado solo sobre las completaciones y posterior fusion en pesos bf16. El resultado es un checkpoint de 3.191.396.096 parametros (aproximadamente 3,2 mil millones) alojado en safetensors, con un repositorio de 6,4 GB.

Su relevancia es acotada pero clara: resuelve el problema de la explosion de contexto en agentes de codificacion de larga duracion, donde el historial de interacciones supera con facilidad la ventana de muchos modelos. Al convertir sesiones de hasta 120k tokens en un resumen de formato fijo, permite mantener la continuidad de un agente sin reenviar todo el historial en cada turno. La licencia es "other" (microtensor-submission), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (arquitectura hibrida del modelo base IBM Granite 4.0) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de sesion de entrada (objetivo de la tarea); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), terminos en microtensor.cloud/terms |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base ibm-granite/granite-4.0-h-micro, etiquetada en el repositorio como granitemoehybrid, es decir, una arquitectura hibrida de la familia Granite 4.0 de IBM. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 64 en todas las capas lineales, calculando la perdida unicamente sobre las completaciones (no sobre el prompt) y fusionando despues los adaptadores en pesos bf16. El checkpoint resultante se carga con AutoModelForCausalLM.

Los datos de entrenamiento provienen del split de entrenamiento del dataset microtensor-io/ctx-compress-3b-120k, compuesto por sesiones de entre 20.000 y 120.000 tokens. Los objetivos de entrenamiento son deterministas y se construyen a partir de las propias etiquetas del split, lo que garantiza consistencia entre entradas y salidas esperadas. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que las puntuaciones de la arena se rellenan a partir del registro tras la primera epoca, pero no se aportan valores numericos.

## Capacidades

- Compresion de contexto: convierte una sesion de agente de codigo de hasta 120.000 tokens en un resumen estructurado de nueve secciones segun el formato de la arena ctx_compress-3b-120k.
- Generacion de resumenes deterministas: entrenado con objetivos deterministas derivados de las etiquetas del dataset, lo que favorece salidas reproducibles y consistentes con el formato.
- Procesamiento de historiales de codigo de gran longitud: disenado especificamente para sesiones de 20k a 120k tokens, muy por encima de la ventana tipica de modelos de su tamano.
- Generacion de texto base: al derivar de Granite 4.0 h-micro, conserva las capacidades generales del modelo base, aunque no se documentan explicitamente en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; el modelo esta pensado como componente de memoria de agentes, no como agente autonomo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Memoria de agentes de programacion de larga duracion: en un agente que trabaja durante horas sobre un repositorio, el modelo recibe el historial completo de la sesion (hasta 120k tokens) y devuelve un resumen de nueve secciones que se reinyecta como contexto compacto en el siguiente turno, reduciendo el coste de tokens y evitando desbordar la ventana del modelo principal.
- Compactacion de logs de sesion para auditoria: los equipos pueden procesar sesiones de desarrollo registradas y obtener resumenes homogeneos que faciliten la revision posterior de decisiones tecnicas y cambios aplicados.
- Traspaso de contexto entre agentes o entre turnos: cuando un agente debe cambiar de instancia o de modelo, el resumen generado sirve como estado serializado de la conversacion, manteniendo la coherencia sin arrastrar todo el historial.
- Reduccion de costes en pipelines de inferencia: al sustituir historiales de decenas de miles de tokens por un resumen fijo, se disminuye el gasto en tokens de entrada en sistemas que facturan por contexto procesado.
- Generacion de documentacion a partir de sesiones de codigo: el resumen estructurado puede alimentar plantillas de changelog o notas de ingenieria derivadas de la actividad real del agente.
- Evaluacion y benchmarking de compresion de contexto: sirve como referencia dentro de la arena Microtensor para comparar estrategias de compactacion de sesiones de agentes de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las puntuaciones de la arena se rellenan desde el registro tras la primera epoca, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos bf16 (3,2 mil millones de parametros) se requieren aproximadamente 6,4 GB solo para los pesos; en la practica, entre 8 y 10 GB para margen de activaciones y cache KV.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 3,2 GB; en 4 bits, a unos 1,6 GB, aunque no se documentan cuantizaciones oficiales publicadas para este checkpoint.
- GPU recomendadas: A100 o H100 para despliegues de produccion con lotes; RTX 4090 o RTX 3090 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (por ejemplo RTX 3060 Ti de 8 GB con margen justo) y con holgura en 12-16 GB; en cuantizacion 4 bits cabria en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama si se generan cuantizaciones GGUF, y transformers con AutoModelForCausalLM, que es el metodo de carga documentado en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | sesiones de hasta 120k tokens | compresion de contexto de agentes de codigo | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | proposito general | Apache 2.0 | Hugging Face |
| Modelos de resumen genericos de ~3B | variable | variable | resumen de texto general | variable | Hugging Face |

La comparacion directa con alternativas especializadas en compresion de contexto de agentes no esta disponible en la informacion proporcionada. El modelo base Granite 4.0 h-micro es la referencia natural: comparte arquitectura y parametros, pero no esta afinado para la tarea de compactacion ni para el formato de nueve secciones de la arena.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para producir el resumen de nueve secciones de la arena ctx_compress-3b-120k; su comportamiento fuera de ese formato no esta garantizado.
- Licencia restrictiva: la licencia "other" (microtensor-submission) remite a los terminos de microtensor.cloud/terms, que deben revisarse antes de cualquier uso comercial o redistribucion. El modelo base es Apache 2.0, pero el checkpoint derivado no lo es.
- Riesgo de alucinacion: como todo modelo generativo, puede introducir detalles no presentes en la sesion original al resumir; en contextos de auditoria conviene verificar el resumen contra el historial.
- Idiomas: no se documenta que idiomas cubre el ajuste fino; el dataset de entrenamiento podria estar sesgado hacia el ingles propio de sesiones de codigo.
- Sesgos: no disponible; no se documenta analisis de sesgos del checkpoint ni del dataset de entrenamiento.
- Contexto: aunque la tarea admite entradas de hasta 120k tokens, la ventana nativa del modelo base no se especifica en la informacion disponible, por lo que entradas cercanas al limite podrian truncarse segun la implementacion.
- Madurez: el repositorio tiene muy pocas descargas y ningun "like", y las puntuaciones de la arena no se han publicado; no hay evidencia publica de rendimiento en produccion.
- Sin cuantizaciones oficiales: no se ofrecen versiones GGUF, AWQ ni GPTQ en el repositorio, lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tfc101728/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Terminos de licencia: https://www.microtensor.cloud/terms
