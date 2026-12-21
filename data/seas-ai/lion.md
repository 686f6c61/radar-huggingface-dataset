# SEAS-AI/LION

## Resumen

LION (Lightweight Input-to-Option Network) es un modelo desarrollado por SEAS-AI publicado en Hugging Face bajo licencia Apache 2.0. A diferencia de un modelo generativo convencional, LION es un modelo discriminativo de seleccion multiple: recibe una pregunta junto con un conjunto de opciones y asigna probabilidades a cada una de ellas. Se construye sobre un decoder de texto preentrenado afinado, al que se anaden un modulo compacto de lectura de opciones (option readout) y compuertas residuales aprendidas (learned residual gates).

El checkpoint ocupa 8,4 GB en el repositorio y se distribuye en un unico archivo `LION.safetensors`, por lo que el formato de pesos disponible es safetensors. El modelo no es un generador de texto: sus pesos requieren el motor de inferencia propio de LION para ejecutarse. La arquitectura subyacente declara 32 capas de decoder, con un modo de inferencia por defecto (`passes=2`) en el que las capas 12 a 23 se ejecutan dos veces con compuertas aprendidas.

Su relevancia practica radica en que plantea un enfoque especializado para tareas de evaluacion tipo test o seleccion entre alternativas, con un limite de 32.768 tokens por prompt formateado y entrenamiento realizado sobre 507.539 preguntas con probabilidades de profesor. No obstante, la ausencia de resultados publicados, de validacion independiente y de detalles sobre el modelo base limita seriamente su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de texto preentrenado afinado con option readout compacto y compuertas residuales aprendidas; 32 capas de decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por prompt formateado (limite de inferencia); entrenado hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`LION.safetensors`) |

## Arquitectura y entrenamiento

LION parte de un decoder de texto preentrenado cuyos pesos originales han sido modificados durante el afinado. Sobre esa base se anaden dos componentes: un modulo compacto de lectura de opciones que transforma las representaciones del decoder en probabilidades por opcion, y compuertas residuales aprendidas que controlan el flujo de informacion entre capas. El motor de inferencia admite dos modos: `passes=1`, que ejecuta una sola pasada por las 32 capas del decoder, y `passes=2` (por defecto), en el que las capas 12 a 23 se ejecutan dos veces con las compuertas aprendidas mientras el resto se ejecuta una sola vez. Los indices de capa empiezan en cero.

El entrenamiento se realizo sobre 507.539 preguntas con probabilidades de profesor, mezclando ejemplos procedentes de pools de benchmarks publicos. El autor advierte explicitamente de que los resultados obtenidos sobre esos benchmarks publicos no deben interpretarse como estimaciones independientes en un conjunto de validacion reservado. No se realizo validacion ni ajuste de temperatura para este checkpoint, y la temperatura es 1.0. Cada pregunta se codifica de forma separada, los prompts de mas de 8.192 tokens se procesan individualmente y el motor no trunca texto: si un prompt supera el limite de 32.768 tokens, la peticion completa se marca como no soportada. Los conjuntos de opciones demasiado grandes pueden resolverse mediante eliminacion agrupada (grouped elimination).

## Capacidades

- Asignacion de probabilidades a opciones en tareas de seleccion multiple, a partir de una pregunta y un conjunto de alternativas.
- Modos de inferencia configurables (`passes=1` y `passes=2`) sobre el mismo archivo de pesos.
- Manejo de prompts largos: hasta 32.768 tokens por prompt formateado, con procesamiento individual por encima de 8.192 tokens.
- Eliminacion agrupada para conjuntos de opciones que exceden el limite en una sola pasada.
- No es un generador de texto: no produce respuestas libres, solo probabilidades sobre opciones suministradas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Evaluacion automatica de examenes tipo test: el modelo recibe el enunciado y las opciones y devuelve una distribucion de probabilidad por alternativa, lo que permite puntuar con incertidumbre calibrada en lugar de una respuesta unica.
- Clasificacion de intenciones en chatbots: si se reformula la intencion del usuario como una pregunta con un conjunto cerrado de etiquetas candidatas, LION asigna probabilidades a cada etiqueta; el limite de 32.768 tokens permite incluir historial de conversacion extenso.
- Enrutado de tickets de soporte: cada ticket se codifica junto con las categorias disponibles y las probabilidades resultantes permiten decidir la asignacion o escalar a revision humana cuando la distribucion es plana.
- Sistemas de recomendacion con opciones cerradas: dado un contexto de usuario y un conjunto de items candidatos, el modelo puntua cada opcion; la eliminacion agrupada permite manejar catalogos grandes que no caben en un unico prompt.
- Evaluacion de modelos y conjuntos de datos: al estar entrenado con probabilidades de profesor sobre preguntas de benchmarks publicos, puede emplearse como referencia para comparar distribuciones de respuesta, aunque no como estimador independiente de rendimiento.
- Filtrado previo en pipelines de generacion: como etapa de seleccion entre borradores o respuestas candidatas generadas por otro modelo, asignando probabilidad a cada candidato antes de la verificacion final.
- Analisis de encuestas y cuestionarios: procesamiento de respuestas de opcion multiple con contexto largo, aprovechando el soporte de hasta 32.768 tokens por prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que el entrenamiento incluyo ejemplos de pools de benchmarks publicos y que los resultados sobre esos benchmarks no deben interpretarse como estimaciones independientes en datos reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 8,4 GB en safetensors; en precision nativa (16 bits) los pesos rondarian los 8 GB, por lo que la inferencia requeriria al menos esa cantidad mas el espacio de activaciones del contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano de pesos, tarjetas con 16 GB o mas de VRAM serian el minimo razonable en precision nativa, aunque no hay datos oficiales.
- Opciones de despliegue: el autor indica explicitamente que los pesos requieren el motor de inferencia propio de LION. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modo `passes=2` ejecuta dos veces las capas 12 a 23, lo que implica un coste de computo adicional frente a `passes=1`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un generador de texto: solo asigna probabilidades a opciones suministradas; no puede producir respuestas libres.
- Dependencia de un motor de inferencia propietario del autor: los pesos no son directamente utilizables en frameworks estandar como vLLM, llama.cpp, Ollama o TGI.
- Limite estricto de 32.768 tokens por prompt formateado; el motor no trunca y marca como no soportadas las peticiones que lo exceden.
- Entrenado hasta 8.192 tokens: la precision por encima de esa longitud no ha sido establecida.
- Sin validacion ni ajuste de temperatura para este checkpoint; temperatura fija de 1.0.
- Riesgo de sobreajuste a benchmarks: el entrenamiento incluyo ejemplos de pools de benchmarks publicos, por lo que los resultados publicos no son estimaciones independientes.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la calibracion de las probabilidades por opcion no ha sido validada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Cero descargas y cero likes en el momento de la consulta, sin pipeline declarado en Hugging Face: senal de un checkpoint muy reciente y sin adopcion verificable.

## Enlaces

- Hugging Face: https://huggingface.co/SEAS-AI/LION
