# xuhaiyang3110/RECAP-Forcing

## Resumen

RECAP-Forcing es un checkpoint de ajuste fino (fine-tuning) del modelo de generacion de video texto-a-video Wan2.1-T2V-1.3B, publicado por el usuario xuhaiyang3110. Se presenta como el checkpoint baseline entrenado por los autores del articulo RECAP-Forcing, siguiendo la receta denominada Infinite-Forcing con un sumidero de atencion (V-sink) de tamano 1 y una ventana de atencion local de 6. El modelo hereda la arquitectura y el tamano del modelo base Wan2.1-T2V-1.3B, un transformer de difusion para generacion de video de aproximadamente 1.300 millones de parametros.

El problema que aborda es la generacion de video de larga duracion o de extension indefinida (infinite video generation), un escenario en el que los modelos de difusion estandar sufren deriva temporal y perdida de coherencia al superar la ventana de contexto de entrenamiento. La tecnica V-sink con atencion local busca mantener la estabilidad a lo largo del tiempo limitando el coste de atencion y anclando la generacion a un conjunto reducido de tokens de referencia.

La relevancia actual del checkpoint es fundamentalmente de investigacion: sirve como referencia (baseline) reproducible para comparar frente a metodos de extension de video. El repositorio tiene un tamano de 5,7 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es un artefacto de investigacion reciente y de nicho. La informacion publica disponible es muy limitada: la model card es minima y remite al repositorio de GitHub para codigo y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto-a-video (heredada de Wan2.1-T2V-1.3B); atencion con V-sink (`sink_size: 1`) y ventana de atencion local (`local_attn_size: 6`) |
| Parametros totales | aproximadamente 1.300 millones (segun el modelo base Wan2.1-T2V-1.3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion local de 6 unidades segun la receta Infinite-Forcing) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada es texto; no se documentan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch, `vsink1_ema_600.pt`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Wan2.1-T2V-1.3B, un modelo de difusion texto-a-video de tipo transformer con aproximadamente 1.300 millones de parametros. Sobre esa base, RECAP-Forcing aplica la receta Infinite-Forcing, que introduce un sumidero de atencion (V-sink) de tamano 1 y una ventana de atencion local de 6. Esta configuracion limita el coste computacional de la atencion y permite extender la generacion mas alla de la duracion vista en entrenamiento, manteniendo cierta consistencia temporal mediante el ancla del sumidero.

El checkpoint publicado (`vsink1_ema_600.pt`) corresponde a un baseline entrenado por los autores y usa pesos EMA (media movil exponencial), segun el sufijo `ema_600`. No se detalla en la informacion disponible el numero de tokens o clips de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion de video). Tampoco se especifican innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal mas alla de la ventana local descrita.

## Capacidades

- Generacion de video a partir de prompts de texto (texto-a-video), heredada del modelo base Wan2.1-T2V-1.3B.
- Generacion de video de larga duracion o extension indefinida mediante la receta Infinite-Forcing con V-sink y atencion local.
- Mantenimiento de coherencia temporal a lo largo de secuencias extendidas gracias al ancla del sumidero de atencion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifican idiomas de los prompts).
- No se documentan capacidades especiales adicionales (modo thinking, vision, audio) mas alla de la generacion de video.

## Casos de uso

- Investigacion en generacion de video infinito: el checkpoint sirve como baseline reproducible para comparar metodos de extension temporal, ya que reproduce la configuracion V-sink documentada en el articulo RECAP-Forcing.
- Reproduccion de experimentos: permite a otros grupos validar los resultados del paper partiendo de los mismos pesos EMA (`ema_600`) y la misma receta de atencion.
- Generacion de clips de duracion extendida: util para producir secuencias mas largas que la ventana de entrenamiento del modelo base manteniendo coherencia temporal mediante el sumidero de atencion.
- Prototipado de pipelines texto-a-video: al estar bajo licencia Apache 2.0, puede integrarse en prototipos de investigacion sin restricciones comerciales estrictas.
- Fine-tuning posterior: al ser un checkpoint PyTorch sobre Wan2.1, puede servir de punto de partida para ajustes adicionales con otras tecnicas de extension temporal.
- Estudio de mecanismos de atencion: la configuracion concreta (`sink_size: 1`, `local_attn_size: 6`) permite analizar el efecto del tamano de sumidero y de la ventana local en la calidad y estabilidad del video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de difusion de video de aproximadamente 1.300 millones de parametros en precision completa suele requerir del orden de 10-16 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; por tamano del modelo base, cabria esperar GPUs de gama alta (A100, H100) o consumer de gama alta (RTX 4090), pero no se confirma.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: el autor remite al repositorio de GitHub (https://github.com/xXuHaiyang/RECAP-Forcing) para codigo y uso; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / extension | Licencia | Disponibilidad |
|---|---|---|---|---|
| RECAP-Forcing (este) | aprox. 1.300 M | ventana local 6, V-sink 1 (Infinite-Forcing) | Apache 2.0 | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B (base) | aprox. 1.300 M | ventana estandar del modelo base | Apache 2.0 | Hugging Face |
| Otros metodos de video infinito | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de generacion de video infinito no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base Wan2.1-T2V-1.3B, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- La model card es minima y no documenta sesgos conocidos, composicion del dataset ni evaluacion de calidad.
- Riesgo de alucinacion visual y de deriva temporal inherente a los modelos de difusion de video, especialmente en secuencias largas.
- No se especifican los idiomas soportados para los prompts de texto.
- El checkpoint esta en formato `.pt` (PyTorch), lo que puede complicar su carga frente a formatos estandarizados como safetensors.
- Es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Wan2.1 y del codigo del repositorio antes de un uso comercial.
- No se documentan requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar un despliegue en produccion.
- El nombre del checkpoint (`ema_600`) sugiere un estado intermedio de entrenamiento; no se confirma que sea el mejor checkpoint del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/xuhaiyang3110/RECAP-Forcing
- Repositorio de codigo: https://github.com/xXuHaiyang/RECAP-Forcing
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
