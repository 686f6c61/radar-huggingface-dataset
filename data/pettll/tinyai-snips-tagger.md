# pettll/tinyai-snips-tagger

## Resumen
Tiny AI SNIPS tagger es un modelo de etiquetado de tokens (token classification) desarrollado por pettll para extraccion de campos (slot filling) en peticiones cortas en ingles, como "play the newest album by Blur on Spotify". Marca palabras dentro de la peticion y nunca genera texto nuevo, por lo que cada valor extraido se copia literalmente de la entrada del usuario, lo que reduce el riesgo de alucinacion de contenido. Es el etiquetador asociado al informe "A few hundred labels beat a 7B model".

El modelo es extremadamente pequeno: 166.568 pesos en un archivo de 4,3 MB y ejecucion sobre CPU ordinaria con Python puro, sin dependencias externas. Se encuadra dentro del pipeline `token-classification` de Hugging Face, soporta unicamente ingles y se distribuye bajo licencia Apache 2.0. Su relevancia radica en demostrar que una arquitectura clasica (perceptron promediado con decodificacion de Viterbi) entrenada con 13.710 peticiones etiquetadas puede superar a un LLM de 7B parametros en una tarea acotada de extraccion de campos sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron promediado (Collins, 2002) con etiquetas BIO, decodificacion de Viterbi y 8 epocas |
| Parametros totales | 166.568 pesos (archivo de 4,3 MB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos de precision completa en archivo de 4,3 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo de 4,3 MB empaquetado junto al codigo (tagger.py); formato exacto no especificado en la model card |

## Arquitectura y entrenamiento
El modelo es un perceptron promediado por tipo de peticion, con etiquetado BIO (begin, inside, outside), decodificacion mediante Viterbi y 8 epocas de entrenamiento. No usa redes neuronales profundas ni transformers: la model card incide en que el metodo tiene decadas de antiguedad y no aporta innovacion tecnica. El codigo del tagger (`tagger.py`) procede del proyecto tinyai-runtime.

Se entreno con 13.710 peticiones etiquetadas del conjunto SNIPS voice assistant (licencia CC0), cubriendo siete tipos de peticion: AddToPlaylist, BookRestaurant, GetWeather, PlayMusic, RateBook, SearchCreativeWork y SearchScreeningEvent. No se emplearon RLHF ni DPO. La model card indica que el entrenamiento requirio entre 200 y 500 ejemplos por tipo de peticion para superar a un modelo de 7B y que los archivos publicados reproducen las mismas respuestas que el informe en las 210 peticiones de test.

## Capacidades
- Extraccion de campos (slot filling) en peticiones cortas en ingles, marcando palabras con etiquetas BIO.
- Funcionamiento como etiquetador puro: nunca genera texto; los valores devueltos se copian de la peticion original.
- Soporte de siete tipos de peticion predefinidos (AddToPlaylist, BookRestaurant, GetWeather, PlayMusic, RateBook, SearchCreativeWork, SearchScreeningEvent); el tipo debe ser indicado por el llamante.
- Ejecucion sobre CPU con Python puro, sin paquetes adicionales.
- Uso tanto por linea de comandos (`python extract.py PlayMusic "..."`) como desde Python (`extractor = Extractor(); extractor("PlayMusic", "...")`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, codigo, matematicas, vision ni audio segun la informacion disponible.

## Casos de uso
- Extraccion de artistas, albumes y servicios musicales en asistentes de voz: el modelo marca los campos artist, music_item, sort y service de peticiones como "play the newest album by Blur on Spotify" y devuelve un JSON con valores copiados literalmente de la entrada.
- Analisis de reseñas o catalogos de libros con peticiones RateBook: identifica campos de valoracion y articulo en CPU sin necesidad de GPU, apto para procesar grandes lotes en entornos con recursos limitados.
- Busqueda de eventos y peliculas (SearchScreeningEvent, SearchCreativeWork): extrae titulos, ubicaciones y fechas cuando el tipo de peticion ya se conoce por el flujo de la aplicacion.
- Reserva de restaurantes (BookRestaurant): extrae campos de servicios como tipo de cocina, hora y ubicacion en peticiones cortas, ideal para backends con latencia estricta.
- Consultas meteorologicas (GetWeather): obtiene lugar y momento en peticiones de voz o texto, integrándose en pipelines de sistemas embebidos donde no hay GPU disponible.
- Aplicaciones de bajo consumo (IoT, edge, Raspberry Pi): al ocupar 4,3 MB y ejecutarse en CPU con Python, puede desplegarse en dispositivos ligeros o como componente previo al parser de intenciones.
- Generacion de datos etiquetados: actua como anotador rapido en CPU para preetiquetar peticiones antes de revision humana o de entrenar otro tagger con ejemplos propios.

## Benchmarks y rendimiento
Evaluacion sobre 210 peticiones de validacion SNIPS (30 por tipo), con el tipo de peticion conocido y contando un acierto solo si el valor coincide con las palabras marcadas, ignorando mayusculas y espacios.

| Tipo de peticion | Field F1 |
|---|---|
| **Global** | **0.956** |
| AddToPlaylist | 0.958 |
| BookRestaurant | 0.910 |
| GetWeather | 0.905 |
| PlayMusic | 0.929 |
| RateBook | 1.000 |
| SearchCreativeWork | 1.000 |
| SearchScreeningEvent | 1.000 |

Comparativa reportada en el informe sobre las mismas 210 peticiones: un Qwen2.5 7B alcanzo 0.895 con diez ejemplos por tipo en el prompt, consumiendo unas 9,7 s por peticion frente a unos 0,3 ms por peticion del tagger ejecutando en un Intel Xeon a 2,10 GHz. La model card advierte de que la comparacion favorece al tagger porque se entreno con miles de peticiones similares a las de test. Con 30 peticiones por tipo, las puntuaciones individuales son aproximadas.

## Requisitos de hardware
- VRAM: no requiere GPU; el archivo de pesos ocupa 4,3 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; funciona en cualquier CPU x86 o ARM con Python.
- Cabe en cualquier dispositivo consumer, incluidos sistemas embebidos y microordenadores; no aplica el concepto de GPU de consumo.
- Opciones de despliegue: script `extract.py` y clase `Extractor` del propio repositorio; runtime `tinyai-runtime`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI por estar orientado a un formato y codigo propios.
- Latencia y throughput: aproximadamente 0,3 ms por peticion en un Intel Xeon a 2,10 GHz segun el informe; no se publican cifras de throughput en otros procesadores ni de memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (210 peticiones SNIPS) | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tiny AI SNIPS tagger | 166.568 (4,3 MB) | no disponible | Field F1 0,956 | 0,3 ms en Xeon 2,10 GHz | Apache 2.0 | Hugging Face |
| Qwen2.5 7B | 7B | no disponible en la informacion | Field F1 0,895 con few-shot | 9,7 s por peticion | no disponible en la informacion | disponible publicamente |

La model card no compara el tagger con otros clasificadores de la misma categoria (CRF, BiLSTM-CRF o modelos BERT de token classification); se omite la comparacion por falta de datos.

## Limitaciones y advertencias
- Solo conoce los siete tipos de peticion SNIPS y sus campos; para otro dominio es necesario entrenarlo con ejemplos propios (entre 200 y 500 por tipo en el informe).
- Las peticiones de test se parecen a las de entrenamiento; redacciones distintas seran mas dificiles de etiquetar correctamente.
- Solo ingles y solo peticiones cortas; no se especifica la longitud maxima admitida.
- El tipo de peticion debe indicarse en la llamada; si se proporciona un tipo incorrecto o una peticion fuera de tema, el modelo marcara igualmente alguna palabra.
- Riesgo de falsos positivos en los marcados: la model card advierte explicitamente de que "puede marcar las palabras equivocadas", aunque al copiar los valores de la entrada no inventa contenido.
- No se dispone de informacion sobre sesgos; los datos SNIPS pueden no representar variedades dialectales o vocabulario fuera de dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- La model card declara el uso de un asistente de IA (Claude de Anthropic) para ejecutar experimentos, escribir codigo y redactar el informe; la autoria y responsabilidad de las afirmaciones recaen en P. Muller.

## Enlaces
- Hugging Face: https://huggingface.co/pettll/tinyai-snips-tagger
- Informe en Zenodo: https://doi.org/10.5281/zenodo.25730443
- Repositorio tinyai-runtime: https://github.com/pettll/tinyai-runtime
- Conjunto de datos SNIPS: https://github.com/sonos/nlu-benchmark
