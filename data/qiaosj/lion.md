# qiaosj/LION

## Resumen

LION (Lightweight Input-to-Option Network) es un modelo de seleccion de opciones desarrollado por el usuario qiaosj y publicado en Hugging Face con licencia Apache 2.0. A diferencia de un modelo generativo convencional, LION asigna probabilidades a las opciones que acompanan a cada pregunta, funcionando como un clasificador de opciones multiple choice basado en un decoder de texto preentrenado y ajustado finamente. El checkpoint ocupa 8,4 GB en formato safetensors.

El modelo incorpora un cabezal de lectura de opciones compacto y compuertas residuales aprendidas sobre un decoder de 32 capas. Su modo de inferencia por defecto realiza dos pasadas: las capas 12 a 23 se ejecutan dos veces con las compuertas aprendidas, mientras el resto se ejecuta una sola vez. Requiere un motor de inferencia especifico (LION inference engine) y no puede emplearse como generador de texto libre.

Su relevancia practica radica en tareas de evaluacion y seleccion entre alternativas con contextos largos: admite hasta 32.768 tokens por prompt formateado, con procesamiento individual por encima de 8.192 tokens y sin truncado automatico. Fue entrenado sobre 507.539 preguntas con probabilidades de profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de texto preentrenado ajustado finamente con cabezal de lectura de opciones y compuertas residuales aprendidas; inferencia en una o dos pasadas sobre 32 capas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens por prompt formateado; entrenado hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`LION.safetensors`) |

## Arquitectura y entrenamiento

LION parte de un decoder de texto preentrenado de 32 capas cuyos pesos originales han sido modificados. Sobre esa base anade un cabezal de lectura de opciones compacto y compuertas residuales aprendidas. La inferencia admite dos configuraciones: `passes=1`, con una sola pasada por las 32 capas, y `passes=2` (valor por defecto), en la que las capas 12 a 23 se ejecutan dos veces con las compuertas aprendidas y el resto una sola vez. Los indices de capa empiezan en cero. Cada pregunta se codifica de forma independiente.

El entrenamiento se realizo sobre 507.539 preguntas con probabilidades de profesor. La mezcla de entrenamiento incluye ejemplos de conjuntos de benchmarks publicos, por lo que los resultados publicos no deben interpretarse como estimaciones independientes sobre datos no vistos. No se realizo validacion ni ajuste de temperatura para este checkpoint; la temperatura es 1,0. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Asignacion de probabilidades a opciones multiple choice para una pregunta dada.
- Seleccion entre conjuntos de opciones, con eliminacion agrupada para conjuntos de opciones demasiado grandes.
- Procesamiento de prompts de hasta 32.768 tokens; los prompts de mas de 8.192 tokens se procesan de forma individual.
- No trunca texto: si un prompt excede el limite, la peticion completa se marca como no soportada.
- No es un generador de texto libre; los pesos requieren el motor de inferencia especifico de LION.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de examenes tipo test: el modelo recibe el enunciado y las opciones y devuelve probabilidades por opcion, lo que permite puntuar automaticamente bancos de preguntas con enunciados largos de hasta 32.768 tokens.
- Clasificacion de intenciones con etiquetas candidatas: dado un texto de usuario y un conjunto cerrado de etiquetas, LION asigna probabilidades a cada etiqueta; las etiquetas proporcionan la lista de opciones de forma natural.
- Enrutamiento de tickets o correos: con el contenido del mensaje como pregunta y las categorias del flujo de soporte como opciones, se obtiene una distribucion de probabilidad util para enrutar o para marcar casos ambiguos.
- Re-ranking documental por eleccion multiple: se presenta la consulta junto con fragmentos candidatos y se compara la probabilidad asignada a cada opcion, descartando los candidatos con menor probabilidad.
- Analisis de encuestas de opcion multiple: procesamiento de respuestas abiertas o preguntas de investigacion con opciones predefinidas, aprovechando la ventana de contexto extendida para incluir contexto adicional por pregunta.
- Control de calidad en revision de contenido: comparar un fragmento con un conjunto de categorias de conformidad o de riesgo y usar las probabilidades como senal de revision manual.
- Inferencia batch sobre conjuntos de evaluacion: el motor admite prompts largos procesados individualmente, lo que resulta adecuado para evaluar grandes bancos de preguntas de forma reproducible con temperatura fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte ademas que la mezcla de entrenamiento incluye ejemplos de conjuntos de benchmarks publicos, por lo que cualquier resultado publico no constituiria una estimacion independiente sobre datos no vistos.

## Requisitos de hardware

- El checkpoint pesa 8,4 GB en safetensors; la VRAM necesaria para inferencia dependeria del tamano efectivo del decoder subyacente y del modo de pasadas, ambos no disponibles en la informacion proporcionada.
- El limite de 32.768 tokens por prompt condiciona la memoria de activaciones en prompts largos; los prompts de mas de 8.192 tokens se procesan individualmente, lo que reduce el batching.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: requiere el LION inference engine; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Advertencia: el modo por defecto ejecuta dos pasadas sobre las capas 12 a 23, lo que incrementa el coste frente a `passes=1`.

## Comparativa con modelos similares

No hay datos publicados de rendimiento ni especificaciones de parametros de LION que permitan comparaciones cuantitativas. La categoria (seleccion de opciones con decoder ajustado finamente y motor de inferencia propietario) no tiene equivalentes documentados en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LION | No disponible | 32.768 tokens | No disponible | Apache 2.0 | qiaosj/LION en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: los pesos requieren el LION inference engine y no producen texto libre.
- Contaminacion de benchmark: la mezcla de entrenamiento incluye ejemplos de conjuntos de benchmarks publicos; los resultados publicos no son estimaciones independientes.
- Sin validacion ni ajuste de temperatura: temperatura fija en 1,0 y sin validacion documentada para este checkpoint.
- La precision mas alla de 8.192 tokens no esta establecida, aunque el limite de inferencia sea de 32.768 tokens.
- No trunca texto: los prompts que exceden el limite se marcan como no soportados, por lo que hay que controlar la longitud antes de enviar.
- Los prompts de mas de 8.192 tokens se procesan de forma individual, con perdida de paralelismo.
- No se documentan sesgos conocidos, riesgo de alucinacion (al no generar texto libre) ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/qiaosj/LION
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
