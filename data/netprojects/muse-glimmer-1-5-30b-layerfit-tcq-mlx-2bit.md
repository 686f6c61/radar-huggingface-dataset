# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit es una build cuantizada a 2 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects y optimizada para ejecutarse en ordenadores Mac con Apple Silicon. Se trata de una cuantizacion agresiva que reduce los pesos del modelo original (un modelo denso de 30.000 millones de parametros, orientado a codigo y tareas de agente, con ventana de contexto de hasta 1 millon de tokens) a un peso de descarga de 9,2 GB, manteniendo capacidades multimodales de vision y de tool calling.

La relevancia de esta build radica en que permite ejecutar un modelo de 30B en Mac con 24 GB de memoria unificada (y, en su variante solo texto, en equipos de 16 GB), algo imposible con los pesos en BF16 o con cuantizaciones de 4 bits o superiores. La innovacion principal es el esquema TCQ (trellis-coded quantization) combinado con LayerFit, que agrupa pesos de manera conjunta en lugar de individualmente para preservar mejor la fidelidad respecto al modelo original a tasas de compresion muy bajas.

El modelo incluye el decodificador en el propio repositorio y se ejecuta mediante MLX-VLM u oMLX con la opcion de confianza en codigo remoto activada. No es compatible con GPU NVIDIA o AMD, ni con LM Studio, Ollama o llama.cpp; para esos entornos el autor publica builds GGUF separadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse-Glimmer 1.5), multimodal imagen-texto; decodificador personalizado incluido en el repo |
| Parametros totales | 30B (segun el modelo base y la denominacion de la build; no verificado en inferencia) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | 2-bit TCQ (trellis-coded quantization) con LayerFit; el repo ofrece tambien builds de 2.5, 3, 3.5, 4, 5, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

Muse-Glimmer-1.5-30B es un modelo denso de 30B parametros desarrollado por Meta, segun la informacion disponible, disenado para tareas de programacion y uso como agente, con un modo de esfuerzo de razonamiento ajustable. Admite entradas de imagen y texto, lo que lo convierte en un modelo vision-language, y la entrada de texto a imagen a texto (image-text-to-text) es su pipeline declarado. El modelo original se distribuye en BF16 y esta build utiliza esos pesos como referencia.

La cuantizacion aplicada es TCQ, una tecnica de cuantizacion con codificacion trellis en la que los pesos se cuantizan de forma conjunta en lugar de uno a uno. Combinada con LayerFit (una seleccion de precision por capas), produce una build de 2 bits de 9,2 GB que, segun el autor, mantiene el 83,5% de coincidencia en el siguiente token del modelo para respuestas propias y el 76,6% sobre documentos. No se dispone de informacion detallada sobre el conjunto de entrenamiento del modelo base (tokens, composicion, tecnicas de alineacion como RLHF o DPO); estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversacional).
- Razonamiento de varios pasos con modo de esfuerzo de razonamiento ajustable (segun la model card).
- Generacion y comprension de codigo, orientado a tareas de programacion y agentes.
- Razonamiento matematico (la model card reporta resultados propios de GSM8K para la comparativa de builds).
- Capacidades de vision: procesamiento de imagenes en entrada (image-text-to-text) mediante MLX-VLM; existe un add-on de vision de 1,7 GB que se descarga en la primera imagen.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).
- Contexto de hasta 1M tokens en el modelo base.

## Casos de uso

- Desarrollo local asistido en Mac: ejecutar un modelo de 30B en un MacBook con 24 GB de memoria para autocompletado, explicacion y refactorizacion de codigo sin depender de la nube, aprovechando su optimizacion para MLX y su soporte de tool calling.
- Agentes de programacion en local: el modelo puede coordinar flujos multi-paso con llamadas a herramientas en un entorno de desarrollo personal, beneficiandose del modo de razonamiento ajustable y de la ventana de contexto larga.
- Asistente conversacional con imagenes: gracias a sus capacidades image-text-to-text, se puede usar en MLX-VLM para describir capturas, diagramas o errores de pantalla y responder preguntas sobre ellos (requiere el add-on de vision).
- Analisis de documentos extensos en local: la ventana de hasta 1M tokens permite procesar libros tecnicos, codigos base o informes largos directamente en el portatil, util para revisiones de documentacion sin subir datos a terceros.
- Prototipado de herramientas de vision por computador sin GPU NVIDIA: en entornos Apple Silicon, se puede montar un chatbot local que analice imagenes y texto conjuntamente con privacidad total.
- Evaluacion y experimentacion con cuantizacion: investigadores que comparan fidelidad de builds (el repositorio incluye tablas comparativas de KL y coincidencia de siguiente token) pueden integrar esta build en pipelines de evaluacion para estudiar el impacto de la cuantizacion a 2 bits.
- Uso en entornos con memoria muy limitada: cuando se dispone de entre 10 y 16 GB de memoria, la build permite mantener un modelo de 30B en ejecucion (la variante solo texto 2-bit necesita 9,1 GB de pico), adecuada para demos o pruebas en equipos modestos.

## Benchmarks y rendimiento

Los datos de la model card corresponden a mediciones propias del autor comparando builds de la misma familia en un MacBook Pro M5 Max (128 GB) frente a la version BF16 de Meta. No se dispone de resultados de benchmarks estandar como MMLU o HumanEval en la informacion proporcionada. Los datos disponibles son:

| Metrica | 2-bit TCQ (esta build) | 2.5-bit TCQ | 3-bit LayerFit TCQ | 4-bit LayerFit TCQ | 8-bit |
|---|---|---|---|---|---|
| Tamano de descarga | 9,2 GB | 10,8 GB | 12,7 GB | 16,2 GB | 33,4 GB |
| Coincidencia siguiente token (respuestas propias) | 83,5% | 89,0% | 92,5% | 96,0% | 99,1% |
| Coincidencia siguiente token (documentos) | 76,6% | 81,3% | 85,6% | 91,3% | 97,1% |
| KL (respuestas propias) | 0,260 | 0,131 | 0,066 | 0,019 | 0,001 |
| KL (documentos) | 0,322 | 0,207 | 0,129 | 0,061 | 0,011 |
| GSM8K (200 preguntas, greedy) | 187/200 | 192/200 | 192/200 | 194/200 | 193/200 |
| Memoria pico en las pruebas | 10,6 GB | 12,1 GB | 14,2 GB | 18,2 GB | 34,6 GB |

Adicionalmente, la model card indica que en QuantMark, benchmark publico de builds de Muse Glimmer, ninguna build de este tamano o menor se acerca tanto al original (KL 0,165 con 7,0 GiB de pesos de lenguaje); el resultado esta marcado como Community porque fue ejecutado por el propio autor con la herramienta de QuantMark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 10,6 GB medido en las pruebas del autor para esta build de 2 bits; la variante solo texto 2-bit reduce el pico a 9,1 GB.
- Equipos recomendados: Mac con Apple Silicon. Segun el autor, un Mac con 24 GB de memoria unificada es comodo; para 16 GB hay que usar la build solo texto de 2 bits.
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No es compatible con GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Mac con 16-24 GB de memoria unificada (con la build solo texto en 16 GB).
- Opciones de despliegue: MLX-VLM (>= 0.8.6) y oMLX, ambos con la opcion de confianza en codigo remoto activada para cargar el decodificador personalizado. No funciona en LM Studio, Ollama ni llama.cpp; para esos entornos el autor ofrece builds GGUF.
- Latencia y throughput estimados: no disponibles (la model card no publica cifras de velocidad).

## Comparativa con modelos similares

La comparativa natural es con las otras builds de la misma familia Muse-Glimmer-1.5-30B publicadas por netprojects y con el modelo base de Meta:

| Build | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B denso | 1M tokens | Referencia | Apache 2.0 | Hugging Face (meta-models) |
| 2-bit LayerFit TCQ MLX (esta build) | 30B | 1M tokens | 83,5% siguiente token; KL 0,260 | Apache 2.0 | Hugging Face (netprojects) |
| 2.5-bit LayerFit TCQ MLX | 30B | 1M tokens | 89,0% siguiente token; KL 0,131 | Apache 2.0 | Hugging Face (netprojects) |
| 3-bit LayerFit MLX | 30B | 1M tokens | 88,2% siguiente token; KL 0,137 | Apache 2.0 | Hugging Face (netprojects) |
| Muse-Glimmer-1.5-30B-GGUF | 30B | 1M tokens | No disponible | Apache 2.0 | Hugging Face (netprojects) |

No hay informacion proporcionada sobre modelos de otros desarrolladores comparables en tamano o tarea, por lo que la comparativa con alternativas ajenas a esta familia no esta disponible.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion medible: la coincidencia de siguiente token frente al BF16 baja al 83,5% en respuestas propias y al 76,6% en documentos, con KL de 0,260 y 0,322 respectivamente. Para casos que requieran maxima fidelidad se recomienda subir a 2.5-bit, 3-bit o 4-bit segun memoria disponible.
- Requiere ejecutar codigo personalizado (`custom_code`): es imprescindible activar `--trust-remote-code` en MLX-VLM o "Trust Remote Code" en oMLX. Esto implica ejecutar codigo del autor del repositorio y debe evaluarse en entornos no confiables.
- Restriccion de plataforma: no funciona en NVIDIA, AMD, LM Studio, Ollama ni llama.cpp. Quien necesite esos entornos debe usar las builds GGUF del mismo autor.
- Riesgo de alucinacion: no se dispone de informacion especifica sobre tasas de alucinacion del modelo base ni de esta build; al ser un modelo cuantizado agresivamente, dicho riesgo puede verse amplificado.
- Idiomas: no disponible; la model card no detalla los idiomas soportados ni la calidad del castellano.
- Licencia: Apache 2.0, permitiendo uso comercial con las obligaciones habituales de atribucion y conservacion de avisos, tanto del modelo base como de la build cuantizada.
- Las mediciones de fidelidad (KL, coincidencia de token, GSM8K) han sido realizadas por el propio autor y no estan verificadas de forma independiente; el resultado en QuantMark esta marcado como Community.
- El recuento de parametros no esta verificado segun la propia ficha de la plataforma; no debe inferirse el tamano en memoria solo de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF (para llama.cpp, Ollama, LM Studio): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Build solo texto 2-bit (16 GB de memoria): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 2.5-bit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Add-on de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- QuantMark (benchmark de builds de Muse Glimmer): https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
