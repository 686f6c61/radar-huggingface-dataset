# nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF

## Resumen

Granite-4.2-3B-DoomQuant-GGUF es una cuantizacion en formato GGUF del modelo base ibm-granite/granite-4.2-3b, realizada por el usuario nexus-syntegra mediante su metodologia propietaria DoomQuant. El modelo base es un transformer de 3.659.737.600 parametros con una ventana de contexto de 131.072 tokens, orientado a generacion de texto y conversacion multilingue en doce idiomas. La version cuantizada se distribuye en seis variantes de cuantizacion (desde IQ3_XXS hasta Q6_K) con tamanos que van de 1,55 GB a 3,00 GB, frente a los 7,32 GB del modelo original.

La propuesta de valor de esta version es la preservacion de la fidelidad respecto al original: segun el autor, la variante DQ-Q4_K_M (2,24 GB) reproduce la misma siguiente palabra que el modelo original en el 95,6% de los casos, lo que se traduce en un 67% menos de "drift" que el Q4_K_M oficial a igual tamano. El modelo mantiene la licencia Apache 2.0 del original y es compatible con llama.cpp, Ollama y LM Studio sin dependencias adicionales.

Su relevancia radica en que permite ejecutar un modelo de 3,6 mil millones de parametros con 128K de contexto en equipos de consumo, incluyendo Macs y GPUs sin CUDA, manteniendo una calidad cercana al modelo original y un rendimiento de hasta 325 tokens por segundo en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-3b); detalles de atencion no disponibles |
| Parametros totales | 3.659.737.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF: DQ-IQ3_XXS, DQ-Q3_K_M, DQ-IQ4_XS, DQ-Q4_K_M, DQ-Q5_K_M, DQ-Q6_K |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo por variante) |
| Tamano del repositorio | 13,3 GB (conjunto de todas las variantes) |
| Bits por parametro (DQ-Q4_K_M) | 4,89 de media |
| Libreria | gguf / llama.cpp |
| Modelo base | ibm-granite/granite-4.2-3b |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint ibm-granite/granite-4.2-3b, un transformer de 3.659.737.600 parametros con 131.072 tokens de ventana de contexto. La model card de esta cuantizacion no documenta la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de atencion) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El propietario de esos detalles es la model card de ibm-granite/granite-4.2-3b, que no esta incluida en la informacion proporcionada.

La innovacion tecnica destacable reside en el metodo de cuantizacion DoomQuant, descrito por el autor como un proceso que optimiza cada variante para el modelo concreto y para el motor de inferencia que la ejecuta, priorizando la fidelidad al original sobre la reduccion de tamano. El autor afirma que cada archivo se valido con 164.001 tokens de texto no visto durante la cuantizacion y se comparo con 15 archivos GGUF publicados, midiendo dos metricas: "palabras cambiadas de cada 100" (coincidencia de la siguiente palabra con el original) y "drift" (puntuacion propia donde 0 es copia perfecta y valores menores son mejores). Segun los datos del autor, DQ-Q4_K_M reduce el drift un 67% respecto al Q4_K_M oficial a igual tamano, y DQ-IQ3_XXS (1,55 GB) presenta menos drift que el Q4_K_M oficial (2,24 GB). El metoDo cumple con el formato GGUF estandar, por lo que no requiere software adicional.

## Capacidades

- Generacion de texto y conversacion multirrol en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Modo "thinking" y llamadas a herramientas (tool calling): la model card indica que estas capacidades requieren llama.cpp; Ollama solo soporta chat plano.
- Razonamiento en varios pasos y soporte para agentes, segun las menciones a tool calls y thinking del autor.
- Compatibilidad con la API estilo OpenAI expuesta por llama-server.
- Integracion directa con llama.cpp, Ollama y LM Studio.
- Codigo, matematicas y vision: no disponibles en la informacion proporcionada.
- Capacidades de audio o multimodalidad: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil o escritorio sin GPU dedicada: con DQ-IQ3_XXS (1,55 GB, 2,47 GB con 8K de contexto) el modelo funciona en CPU o en GPUs integradas Intel/AMD, cubriendo chat multilingue con baja huella de memoria.
- Atencion al cliente automatizada: los 131.072 tokens de contexto permiten mantener historiales largos y documentos de referencia extensos en conversaciones de varios turnos, y el soporte multilingue cubre los 12 idiomas declarados.
- Agente con llamadas a herramientas en produccion: en llama.cpp, el modelo admite tool calling y modo thinking, lo que permite integrarlo en automatizaciones que invocan APIs externas, calculadoras o buscadores.
- Despliegue en estaciones de trabajo con GPU de consumo: DQ-Q4_K_M (2,24 GB, 325 tokens/s en una RTX 5090) permite servir un asistente de codigo o de redaccion domestico con rendimiento casi de tiempo real; con 32K de contexto requiere 5,19 GB de memoria.
- Servicio multi-usuario autoalojado: el autor reporta 1.478 tokens/s agregados con 32 chats concurrentes en una RTX 5090 usando DQ-Q4_K_M, lo que habilita un pequeno equipo interno compartiendo una unica GPU.
- Generacion aumentada por recuperacion (RAG) en entornos con datos sensibles: la cuantizacion reduce el coste de memoria para cargar documentos largos (hasta 128K tokens) sin salir de la infraestructura local, manteniendo la licencia Apache 2.0 para uso comercial.
- Traduccion y asistencia de redaccion multilingue: los 12 idiomas declarados permiten cubrir comunicacion interna en equipos internacionales con un unico modelo de 2-3 GB.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de fidelidad y velocidad respecto al modelo original, realizadas por el autor (no hay benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion proporcionada).

| Variante | Tamano de descarga | Memoria con 8K de contexto | Palabras cambiadas de 100 | Drift | Velocidad (tokens/s, 1 chat, RTX 5090) |
|---|---|---|---|---|---|
| DQ-IQ3_XXS | 1,55 GB | 2,47 GB | 9,4 | 124,1 | 364 |
| DQ-Q3_K_M | 1,84 GB | 2,75 GB | 6,8 | 74,7 | 344 |
| DQ-IQ4_XS | 2,05 GB | 2,96 GB | 5,4 | 53,8 | 336 |
| DQ-Q4_K_M | 2,24 GB | 3,16 GB | 4,4 | 48,8 | 325 |
| DQ-Q5_K_M | 2,61 GB | 3,53 GB | 3,0 | 30,8 | 309 |
| DQ-Q6_K | 3,00 GB | 3,92 GB | 2,2 | 23,4 | 290 |
| Original (referencia) | 7,32 GB | No medido | 0 | 0 | No medido |

Datos adicionales medidos por el autor con DQ-Q4_K_M en una NVIDIA GeForce RTX 5090: 1.478 tokens/s agregados con 32 chats concurrentes; 5,19 GB de memoria con 32K de contexto; 98,9% de la velocidad de otros archivos de tamano equivalente (mediana de 15 pares). La velocidad del modelo original no fue medida. El metodo de validacion empleo 164.001 tokens de texto no visto.

Comparativa con los 15 archivos GGUF publicados: segun el autor, ninguno de los 15 archivos GGUF probados se acerca mas al original que el archivo DoomQuant de igual tamano o menor. No se proporcionan los nombres de esos 15 archivos ni los resultados individuales.

## Requisitos de hardware

- VRAM estimada para inferencia (con 8K de contexto): 2,47 GB (DQ-IQ3_XXS), 2,75 GB (DQ-Q3_K_M), 2,96 GB (DQ-IQ4_XS), 3,16 GB (DQ-Q4_K_M), 3,53 GB (DQ-Q5_K_M) y 3,92 GB (DQ-Q6_K). Con 32K de contexto, DQ-Q4_K_M requiere 5,19 GB.
- GPU recomendadas: NVIDIA GeForce RTX 5090 para las mediciones publicadas (325 tokens/s en single chat, 1.478 tokens/s agregados con 32 chats). Cualquier GPU NVIDIA, AMD o Intel es compatible, asi como Macs y CPU sin aceleracion.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs con 4 GB o mas de VRAM; DQ-Q4_K_M cabe en GPUs de 4 GB con contexto de 8K.
- Opciones de despliegue: llama.cpp (probado con la build b12800), Ollama y LM Studio. En Ollama solo chat; tool calls y thinking requieren llama.cpp.
- Latencia y throughput: entre 290 y 364 tokens/s en una RTX 5090 segun la variante con 8K de contexto y un unico chat; 1.478 tokens/s agregados con 32 conversaciones simultaneas (DQ-Q4_K_M).
- Nota de compatibilidad: versiones de llama.cpp anteriores a la b12800 pueden no reconocer el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant (este) | 3,66 mil millones | 131.072 | Apache 2.0 | GGUF (6 variantes) | 1,55–3,00 GB de descarga; 159–364 tokens/s en RTX 5090; drift 23,4–124,1 |
| Granite-4.2-3B original | 3,66 mil millones | 131.072 | Apache 2.0 | Pesos originales (safetensors, no confirmado) | 7,32 GB de descarga; fidelidad 100%, drift 0; velocidad no medida |
| Q4_K_M oficial de Granite 4.2 3B | 3,66 mil millones | 131.072 | Apache 2.0 | GGUF | 2,24 GB; el autor reporta un drift 67% superior a DQ-Q4_K_M al mismo tamano |
| Otros 15 archivos GGUF publicados | 3,66 mil millones | 131.072 | Apache 2.0 (segun el base) | GGUF | Probados por el autor; todos con mayor drift que el archivo DoomQuant de igual tamano o menor |

No se ofrecen comparativas con modelos de otros laboratorios (Llama, Qwen, Gemma) en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce deriva respecto al original: incluso DQ-Q6_K cambia 2,2 palabras de cada 100 y tiene un drift de 23,4, por lo que no es equivalente al modelo sin cuantizar en tareas sensibles a la precision.
- Las mediciones de fidelidad, drift y velocidad provienen del propio autor de la cuantizacion, no de evaluacion independiente, y se limitan a una unica GPU (RTX 5090) y a un corpus de 164.001 tokens.
- Ollama solo soporta chat plano: las capacidades de tool calling y modo thinking requieren llama.cpp, lo que condiciona los despliegues basados en agentes.
- Se necesita llama.cpp build b12800 o posterior; versiones antiguas pueden fallar al cargar el modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion, calidad especifica por idioma ni rendimiento en tareas de codigo o matematicas en la informacion disponible.
- El repositorio tiene 0 descargas y 1 "like" en el momento de la consulta, lo que indica que no existe validacion externa de la comunidad; se recomienda probar en el propio entorno antes de produccion.
- Los parametros activos no aplican (no es un modelo MoE); el modelo no dispone de capacidades de vision o audio documentadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base ibm-granite/granite-4.2-3b por si imponen condiciones adicionales que no figuren en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
