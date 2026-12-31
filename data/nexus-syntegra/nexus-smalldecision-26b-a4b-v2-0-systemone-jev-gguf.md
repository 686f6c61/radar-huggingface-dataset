# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF

## Resumen

Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF es la distribucion cuantizada en GGUF del modelo Nexus SmallDecision 26B A4B v2.0 (familia SystemOne, variante Jev), desarrollado por nexus-syntegra. Se trata de un modelo de "System One": en lugar de generar texto, recibe un estado escrito en texto junto con una pregunta tipada (si/no, eleccion entre hasta 255 opciones o puntuacion ordenada de hasta 10 niveles) y devuelve una probabilidad calibrada para cada respuesta en un unico forward pass, sin escribir ningun token de texto. Esta orientado a tareas de clasificacion y toma de decisiones en produccion: clasificacion de intenciones, analisis de sentimiento, enrutado a herramientas, entre otras.

El modelo parte de Gemma 4 26B-A4B en formato NVFP4 (arquitectura MoE de 25.233.910.814 parametros totales segun los metadatos del Hub) con un adaptador LoRA fusionado a fuerza 0.75. El adaptador es un "soup" uniforme de cuatro ejecuciones de fine-tuning que solo entrenan en las posiciones de respuesta, de modo que el texto de estado nunca se entrena como lenguaje. Se sirve en el diseno "read twice": estado y pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia, lo que aplica a peticiones de hasta 3000 tokens; las mas largas se escriben una sola vez, primero el estado.

Es relevante ahora por su enfoque de clasificacion calibrada en un solo paso y por su eficiencia declarada: 55,6 ms de mediana con un cliente y 24,7 req/s con 16 clientes concurrentes en una RTX 5090 (con kernels batch-invariant), y una cuantizacion IQ4_XS-dyn de 15,0 GB que iguala al Q6_K de 22,6 GB en cuanto a coincidencia con las respuestas de vLLM. La licencia Apache-2.0 y la publicacion de los cuantizados GGUF facilitan su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4 26B-A4B (NVFP4) con adaptador LoRA fusionado |
| Parametros totales | 25.233.910.814 (segun metadatos del Hub; nombre comercial "26B A4B") |
| Parametros activos | A4B segun nomenclatura del modelo; cifra exacta no disponible |
| Longitud de contexto | no disponible (se menciona el umbral de 3.000 tokens para el diseno "read twice"; no se indica la ventana maxima) |
| Tipos de cuantizacion | GGUF: IQ4_XS-dyn (15,0 GB), Q6_K (22,6 GB), entre otros intervalos no detallados en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), cuantizado; repo de 135,9 GB con multiples builds |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B en NVFP4, una arquitectura Mixture of Experts, sobre la que se ha fusionado un adaptador LoRA a fuerza 0,75. El adaptador proviene de un "uniform soup" de cuatro ejecuciones de fine-tuning que entrenan unicamente en los slots de respuesta, de forma que el texto de estado no se trata nunca como lenguaje objetivo. El modelo no genera prosa: lee la pregunta una vez y emite una distribucion de probabilidad sobre respuestas tipadas (si/no, hasta 255 opciones o una puntuacion ordinal de hasta 10 niveles) en un unico forward pass.

El entrenamiento utilizo 165.747 items (contados una vez por ejecucion), de los cuales 165.717 no guardan relacion con benchmarks evaluados en la model card; los 30 restantes son descripciones de funciones del paquete BFCL, sin casos de prueba ni respuestas, lo que invalida estrictamente la condicion zero-shot de un benchmark del Decision Index. Entre las fuentes de datos figuran generadores propios, MASSIVE y MultiDoGO (intenciones), ABCD (dialogos de atencion al cliente), DynaSent (sentimiento), xLAM y Hermes function calling (llamadas a herramientas), documentacion de funciones BFCL y synth-intents-v1 (generado por un modelo maestro para el proyecto). No se menciona el uso de RLHF ni DPO. El diseno de inferencia "read twice" duplica estado y pregunta para peticiones de hasta 3000 tokens.

## Capacidades

- Clasificacion zero-shot con probabilidades calibradas en un solo forward pass, sin generacion de texto.
- Preguntas de respuesta binaria (si/no).
- Eleccion entre hasta 255 opciones en una sola pasada.
- Puntuacion ordenada con hasta 10 niveles.
- Clasificacion de intenciones y enrutado de peticiones.
- Analisis de sentimiento.
- Clasificacion de llamadas a herramientas (tool calling) a partir de descripciones de funciones.
- Capacidad conversacional segun los tags del Hub, aunque el diseno es de decision puntual.
- No dispone de modo de razonamiento generativo ni de salida de texto libre; no se documentan capacidades de vision ni audio.
- Inferencia exclusivamente en ingles (unico idioma declarado).

## Casos de uso

- Enrutado de intenciones en atencion al cliente: el modelo recibe el texto del usuario y una lista de hasta 255 intents y devuelve la probabilidad de cada uno en un solo paso, adecuado para clasificacion de baja latencia (55,6 ms de mediana en RTX 5090).
- Analisis de sentimiento automatizado: puntuacion ordinal de hasta 10 niveles o eleccion binaria sobre resenas, con probabilidades calibradas (ECE 0,0093 en su conjunto de validacion propio, 0,0687 en MMLU-Pro) que permiten fijar umbrales de forma fiable.
- Seleccion de herramienta en agentes: dado un estado y las descripciones de funciones disponibles, el modelo devuelve la probabilidad de cada herramienta candidata, sustituyendo a una generacion libre mas lenta e impredecible.
- Moderacion y triaje de contenido: decisiones si/no con probabilidad asociada sobre colas de mensajes, gestionando hasta 24,7 req/s con 16 clientes concurrentes en una unica RTX 5090.
- Clasificacion de tickets y priorizacion en produccion: eleccion entre categorias predefinidas sobre solicitudes de soporte, aprovechando las cuantizaciones IQ4_XS-dyn de 15,0 GB para despliegue en una sola GPU.
- Cuestionarios y decisiones de conocimiento controlado: preguntas de opcion multiple sobre un estado textual (por ejemplo, seleccion de respuestas o comprobaciones de fecha/afirmacion) sin coste de decodificacion autoregresiva.
- Clasificacion de polaridad sobre resenas largas: las peticiones de mas de 3000 tokens pasan al modo de lectura unica (estado primero), permitiendo procesar documentos mas extensos.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision (modelo) | Gemma stock |
|---|---|---|
| MMLU-Pro | 60,15 % | 52,51 % |
| ECE en MMLU-Pro (menor es mejor) | 0,0687 | 0,3680 |
| ECE en conjunto held-out propio | 0,0093 | 0,1166 |
| Diferencia en MMLU-Pro con offset por posicion eliminado | +5,81 puntos | - |

Ganancias sobre Gemma stock en conjuntos no vistos en entrenamiento: MMLU-Pro +7,64, nibzard banking77 +1,95, full SST-5 +1,94, nibzard clinc150 +1,51, IMDB polarity-choice +0,55 e IMDB polarity -0,25. La diferencia en MMLU-Pro mezcla el adaptador con el diseno "read twice", que no se ejecuto sobre Gemma stock.

Rendimiento declarado (RTX 5090): mediana de 55,6 ms por respuesta y 24,7 req/s con 16 clientes usando kernels batch-invariant; con kernels por defecto, 42,5 ms y 32,0 req/s, sin reproducibilidad. IQ4_XS-dyn (15,0 GB) mantiene el mismo nivel que Q6_K (22,6 GB) frente a las respuestas de vLLM.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 15 GB para IQ4_XS-dyn y 22,6 GB para Q6_K; los builds `-dyn` mantienen atencion, MLP denso y embeddings a 8 bits y solo reducen los pesos de expertos.
- GPU recomendadas: RTX 5090 (medidas de latencia y throughput proporcionadas por el autor); tarjetas de gama alta de 24 GB o mas para Q6_K; no se publican datos para A100 ni H100.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB segun cuantizacion.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); el autor indica que el modelo necesita un runtime que renderice peticiones y lea las respuestas, incluido en la carpeta `nexus_systemone/` del repositorio bajo la misma licencia; no se menciona vLLM, Ollama ni TGI para esta distribucion GGUF.
- Latencia y throughput: 55,6 ms y 24,7 req/s en RTX 5090 con kernels batch-invariant; 42,5 ms y 32,0 req/s con kernels por defecto, sin garantia de reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / notas | Licencia |
|---|---|---|---|---|
| Nexus SmallDecision 26B A4B (Jev-GGUF) | 25.233.910.814 totales (MoE) | no disponible (umbral de 3.000 tokens para "read twice") | MMLU-Pro 60,15 %; ECE 0,0687; clasificacion en un paso | Apache-2.0 |
| Nexus SmallDecision SystemOne Jev (modelo base) | no disponible | no disponible | Version sin cuantizar del mismo modelo; referencia de comparacion del autor | Apache-2.0 |
| Gemma 4 26B-A4B (stock) | arquitectura MoE de la que deriva | no disponible | MMLU-Pro 52,51 %; ECE 0,3680; generacion autoregresiva, no clasificador calibrado | no disponible en la informacion |
| Modelos especificos de clasificacion de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es estrictamente zero-shot para un benchmark del Decision Index: 30 descripciones de funciones de BFCL (sin test cases ni respuestas) participaron en el entrenamiento.
- Solo soporta ingles; no hay cobertura multilingue documentada.
- Necesita un runtime especifico (`nexus_systemone/`) que renderice las peticiones en el formato esperado y lea la salida en el token `<ans>`; con otro runtime no responde como se pretende.
- La longitud maxima de contexto no esta publicada; solo se indica que el diseno "read twice" se aplica hasta 3000 tokens y que las peticiones mas largas se escriben una sola vez.
- Las cifras de latencia dependen del tipo de kernel: los kernels por defecto son mas rapidos pero no reproducibles; los batch-invariant son mas lentos.
- Aunque la model card cita ECE frente a la precision, existen sesgos no documentados y el analisis de calibracion en MMLU-Pro (0,0687) es peor que en el held-out propio (0,0093), por lo que conviene validar la calibracion en el dominio de despliegue.
- Licencia Apache-2.0: no impone restricciones de uso comercial, pero conviene verificar las condiciones del modelo base Gemma subyacente, no detalladas en la informacion disponible.
- No se han publicado resultados de benchmarks de otros modelos comparables en la informacion disponible; la comparativa se limita a las cifras del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Papers referenciados en los tags: https://arxiv.org/abs/2204.08582, https://arxiv.org/abs/2012.15349, https://arxiv.org/abs/2406.18518
