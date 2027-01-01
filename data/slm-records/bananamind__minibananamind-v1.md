# SLM-Records/BananaMind__MiniBananaMind-V1

## Resumen

MiniBananaMind-V1 es un modelo de lenguaje causal de estilo LLaMA desarrollado por BananaMind (publicado bajo la organizacion SLM-Records en el Hub de Hugging Face) y entrenado desde cero sobre texto transmitido en streaming del corpus FineWeb-Edu. Con aproximadamente 21,5 millones de parametros, 6 capas, dimension oculta de 256 y una ventana de contexto de 512 tokens, se posiciona como un modelo base muy pequeno, orientado a la experimentacion y a la inspeccion didactica de pipelines de generacion autoregresiva.

No es un asistente instruct-tuned ni ha recibido alineamiento para chat: su uso previsto es la continuacion de texto y las pruebas de tokenizacion, parametros de muestreo y flujos de inferencia. Su relevancia actual es practica para investigadores y desarrolladores que necesitan un checkpoint ligero, con licencia Apache 2.0, que se ejecuta en CPU o en cualquier GPU consumer y que permite estudiar el comportamiento de un decoder-only desde sus primeros principios.

El checkpoint se publica en formato safetensors con pesos en float32 y una licencia permisiva para uso comercial, aunque el autor advierte explicitamente de que no es apto para asistentes en produccion ni para tareas que exijan conocimiento factual fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only de estilo LLaMA |
| Parametros totales | ~21.499.136 (~21,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en float32; el formato es compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint en float32) |
| Capas | 6 |
| Dimension oculta | 256 |
| Cabezas de atencion | 8 |
| Cabezas KV | 8 |
| Dimension intermedia | 768 |
| Tamano de vocabulario | 32.000 |
| Libreria | transformers |
| Tarea (pipeline) | text-generation |

## Arquitectura y entrenamiento

MiniBananaMind-V1 es un transformer causal decoder-only con disposicion de bloques de estilo LLaMA: 6 capas, dimension oculta de 256, 8 cabezas de atencion y 8 cabezas KV (atencion multi-cabeza clasica, sin agrupacion de KV), y una capa feed-forward con dimension intermedia de 768. El vocabulario tiene 32.000 tokens y la ventana de contexto maxima es de 512 tokens. Los pesos se almacenan en float32, lo que explica que el repositorio ocupe aproximadamente 0,1 GB.

El entrenamiento se realizo desde cero para prediccion del siguiente token sobre texto transmitido en streaming del dataset HuggingFaceFW/fineweb-edu, un corpus web de calidad educativa publicado por Hugging Face dentro de la familia FineWeb. La model card no indica el numero de tokens vistos, la composicion detallada del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de alineamiento como RLHF o DPO; todo ello figura como no disponible. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas: se trata de un diseño transformer estandar y minimalista.

## Capacidades

- Generacion de texto autoregresiva mediante continuacion de prefijos (next-token prediction).
- Capacidad de modelado del lenguaje a pequena escala: coherencia local en frases cortas y continuaciones de estilo web educativo.
- Compatible con el ecosistema `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`) y con text-generation-inference segun los tags del Hub.
- Soporte de inferencia con parametros de muestreo estandar: temperatura, top-p, penalizacion de repeticion y longitud maxima de generacion.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de capacidades especiales documentadas: sin modo de razonamiento, sin vision y sin audio.
- Multilingue: no disponible; los idiomas soportados no estan documentados en la model card.

## Casos de uso

- Docencia de generacion decoder-only: el modelo permite mostrar en aula como funciona un LM autoregresivo con 6 capas y 21,5 M de parametros, inspeccionando pesos, activaciones y logits en un checkpoint que cabe en memoria en cualquier portatil.
- Pruebas de tokenizacion y parametros de generacion: sirve como banco de pruebas para comparar configuraciones de temperatura (el autor recomienda 0,2 para continuaciones estables), top-p y penalizacion de repeticion sobre prompts de continuacion.
- Validacion de pipelines de inferencia: al cargarse con `AutoModelForCausalLM` y pesos safetensors en float32, es util para comprobar integraciones de `transformers`, servidores de text-generation-inference o scripts propios antes de escalar a modelos mayores.
- Experimentos de investigacion a pequena escala: permite reproducir experimentos de scaling, ablaciones de hiperparametros o estudios de datos de entrenamiento con un coste computacional minimo.
- Generacion de continuaciones para prototipos de interfaz: en demos de aplicaciones de autocompletado o texto predictivo de baja exigencia, el modelo puede generar continuaciones cortas en CPU con latencia reducida.
- Evaluacion comparativa de corpus: al estar entrenado exclusivamente con FineWeb-Edu, puede emplearse como referencia pequena para estudiar diferencias de estilo respecto a modelos entrenados con otros corpus web.
- Analisis de sesgos y seguridad en modelos pequenos: sirve para estudiar como se manifiestan sesgos y patrones inseguros heredados de datos web a escala reducida antes de abordar modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,09-0,15 GB para pesos (21,5 M de parametros a 4 bytes por parametro), mas la memoria de activaciones y el cache KV, muy reducida por la ventana de 512 tokens y las 8 cabezas KV; el consumo total cabe holgadamente en menos de 1 GB.
- En cuantizacion de 8 o 4 bits (no documentada por el autor pero aplicable con herramientas estandar), los pesos bajan a decenas de megabytes, sin necesidad de GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU consumer (incluso integradas) y en CPU. GPUs como RTX 4090, A100 o H100 son innecesarias y quedan sobredimensionadas para un modelo de este tamano.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (formato documentado), text-generation-inference segun los tags del Hub; conversiones a GGUF o integracion en llama.cpp/Ollama no estan documentadas por el autor.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones. Con 21,5 M de parametros y contexto de 512 tokens, se espera una generacion rapida incluso en CPU, pero no hay cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniBananaMind-V1 | ~21,5 M | 512 | Apache 2.0 | Hugging Face (SLM-Records) | Base LLaMA-style, entrenado en FineWeb-Edu |
| Modelos tipo nanoGPT (GPT-2 pequenos) | ~10-124 M | 512-1024 | MIT/variada | Repos abiertos, no Hub | Comparacion generica; no disponible el detalle de checkpoint concreto |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Hugging Face | ~50 veces mas grande; contexto 4 veces mayor |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | Hugging Face | Modelo base de investigacion; ~3 veces mas grande |

Datos comparativos de rendimiento no disponibles: no hay benchmarks publicados de MiniBananaMind-V1 ni tablas comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: el modelo puede inventar hechos, nombres, citas y fechas, segun advierte la propia model card.
- No esta instruido ni alineado para comportamiento de chat: no se recomienda usarlo como asistente ni para responder preguntas factuales.
- Puede reproducir sesgos o patrones inseguros presentes en los datos web de escala masiva empleados en el entrenamiento.
- Ventana de contexto muy corta (512 tokens): limita el uso con documentos largos, historiales de conversacion extensos o tareas de recuperacion de informacion.
- Tamano reducido: la capacidad de razonamiento y de recuperacion factual es considerablemente inferior a la de modelos mas grandes.
- Idiomas soportados no documentados; no se garantiza el rendimiento multilingue.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor desaconseja explicitamente el uso en asistentes de produccion y en aplicaciones criticas para la seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que valide el checkpoint ni reportes de calidad independientes.
- No hay datos publicados sobre el numero de tokens de entrenamiento, el dataset exacto ni la reproducibilidad del entrenamiento, lo que dificulta auditar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__MiniBananaMind-V1
- Enlace citado en la model card: https://huggingface.co/BananaMind/MiniBananaMind-V1
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
