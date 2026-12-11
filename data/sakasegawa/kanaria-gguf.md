# sakasegawa/kanaria-GGUF

## Resumen

Kanaria v1.0 GGUF es la versión cuantizada y empaquetada para speech.cpp del modelo de reconocimiento automático de voz Kanaria v1.0, desarrollado por Parakeet Inc. Se trata de un reconocedor de habla japonesa de 262 millones de parámetros cuyo codificador deriva de Zipformer con una rama ModernBERT-Ja-70M, y que emplea un transductor sin estado (stateless transducer) para decodificar de forma voraz o mediante búsqueda por haces.

El modelo resuelve el problema de la transcripción de audio en japonés con un tamaño reducido y una huella de memoria muy contenida, lo que permite ejecutarlo en CPU, Metal (macOS) o Vulkan (Windows y Linux) sin necesidad de GPU dedicada. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para pipelines de ASR en producción, con formatos GGUF propios de speech.cpp que van desde F16 (0,53 GB) hasta Q4_K (0,17 GB).

Es importante señalar que estos ficheros solo funcionan en speech.cpp 0.17.0 o superior: su diseño interno es específico de speech.cpp y no son compatibles con llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF. El repositorio de Hugging Face acumula 13 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador derivado de Zipformer con rama ModernBERT-Ja-70M; transductor sin estado (encoder, decoder, joiner) |
| Parametros totales | 262.015.516 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo acepta una locución de hasta 60 s; speech.cpp trocea audio de más de 30 s en fragmentos de hasta 30 s en puntos de silencio |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (incluye licencia MIT de ModernBERT-Ja-70M) |
| Formato de pesos | GGUF (diseño propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de voz de tipo transductor sin estado. El codificador deriva de Zipformer e incorpora una rama basada en ModernBERT-Ja-70M, mientras que el decodificador y el joiner completan la arquitectura de transductor. El paquete GGUF incluye el filterbank, el codificador con su rama ModernBERT, el decodificador, el joiner y el vocabulario en un único fichero. En las cuantizaciones Q6_K, Q5_K y Q4_K, las matrices del decodificador y del joiner se mantienen en Q8_0 para preservar precisión, mientras que las capas lineales y los embeddings del resto de componentes se cuantizan al tipo indicado.

La decodificación puede ser voraz o mediante búsqueda por haces; esta última reproduce la salida de la búsqueda por haces de la aplicación Parapper de Parakeet. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La verificación de precisión se realizó comparando cada etapa contra el ejemplo de la model card ejecutado con ONNX Runtime 1.24.4 sobre los modelos ONNX en FP32, así como sobre cuatro grabaciones japonesas de entre 6 y 45 segundos, y la búsqueda por haces contra la de Parapper sobre el mismo decodificador y joiner.

## Capacidades

- Reconocimiento automático de voz en japonés (transcripción de audio a texto).
- Decodificación voraz y decodificación mediante búsqueda por haces (`--decoding beam`).
- Generación de marcas de tiempo (`--timestamps`).
- Procesamiento de audio largo mediante troceado automático en fragmentos de hasta 30 s en puntos de silencio, con unión posterior de los textos.
- Ejecución en CPU, en macOS con Metal y en Windows y Linux con Vulkan.
- Servidor HTTP integrado mediante `speech serve` con opción de apertura automática.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR descrito.

## Casos de uso

- Transcripción de reuniones: el modelo trocea audio de más de 30 s en fragmentos de hasta 30 s en puntos de silencio y une los textos, y con `--timestamps` permite generar actas con marcas temporales por intervención.
- Subtitulado de contenido audiovisual en japonés: la decodificación por haces (`--decoding beam`) reproduce la salida de Parapper y ofrece mayor calidad que la decodificación voraz para textos que se publican.
- Servicio de transcripción bajo demanda: `speech serve kanaria-v1.0 --open` levanta un servidor HTTP que puede integrarse en una aplicación web o en un backend de gestión documental.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse solo en CPU, permite transcribir archivos en máquinas modestas o en contenedores sin acelerador, con el fichero Q4_K de 0,17 GB como opción de mínimo consumo.
- Aplicaciones de escritorio en macOS: la ejecución con Metal en un Apple M5 permite integrar la transcripción en herramientas nativas sin depender de servicios en la nube.
- Despliegue en Windows y Linux con Vulkan: útil para estaciones de trabajo con GPU integradas o discretas que no requieren CUDA, manteniendo la inferencia local.
- Dictado y accesibilidad: la latencia reducida de un modelo de 262 M y su formato Q8_0 de 0,28 GB lo hacen adecuado para dictado en tiempo real en equipos de consumo.

## Benchmarks y rendimiento

En asr-ja-bench v1.1 (18.318 locuciones japonesas, 23,4 horas, cinco conjuntos de test públicos), con cada conjunto evaluado completo y puntuado con jacer 1.2.0 (CER de cada conjunto ponderado por sus horas), la model card informa del CER de speech.cpp y, tras una barra, del CER que acepta otras grafías de las mismas palabras. El ejemplo de la model card sobre ONNX Runtime 1.24.4 en CPU, medido del mismo modo, da 6,37 % / 4,10 % con los modelos FP32 y 6,40 % / (valor truncado en la información disponible).

| Sistema | CER | CER con grafías alternativas |
|---|---|---|
| Kanaria v1.0 en ONNX Runtime 1.24.4, CPU, FP32 | 6,37 % | 4,10 % |
| Kanaria v1.0 en ONNX Runtime 1.24.4, CPU, otra precisión | 6,40 % | No disponible (dato truncado) |
| Kanaria v1.0 GGUF en speech.cpp | No disponible (dato truncado) | No disponible (dato truncado) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: no requiere GPU dedicada; el modelo se ejecuta en CPU. El fichero mayor (F16) ocupa 0,53 GB y el menor (Q4_K) 0,17 GB, por lo que la memoria necesaria es muy reducida.
- GPU recomendadas: no se especifican modelos concretos; la model card cita ejecución con Metal en macOS (probado en un Apple M5) y con Vulkan en Windows y Linux.
- GPU de consumo: cabe en cualquier GPU de consumo con soporte Metal o Vulkan, dado el tamaño del modelo; no se detallan modelos concretos.
- Opciones de despliegue: exclusivamente speech.cpp 0.17.0 o superior, mediante `speech asr`, `speech serve` o pasando la ruta a un fichero descargado. No es compatible con llama.cpp, LM Studio, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|---|
| Kanaria v1.0 GGUF (esta ficha) | 262 M | Locución de hasta 60 s; troceado a 30 s en speech.cpp | Japonés | Apache 2.0 | GGUF propio de speech.cpp | speech.cpp 0.17.0+ |
| Kanaria v1.0 original (Parakeet-Inc/kanaria) | 262 M | Locución de hasta 60 s | Japonés | Apache 2.0 | ONNX (FP32) | ONNX Runtime 1.24.4 |
| Alternativas de ASR japonés de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de ASR japonés con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo reconoce japonés; no soporta otros idiomas.
- Los ficheros GGUF son exclusivos de speech.cpp 0.17.0 o superior y no funcionan en llama.cpp, LM Studio, Ollama ni otras herramientas compatibles con GGUF.
- El modelo original acepta una locución de hasta 60 s; speech.cpp trocea audio de más de 30 s en fragmentos de hasta 30 s en puntos de silencio, lo que puede introducir errores en las uniones.
- No se dispone de información sobre sesgos del modelo ni sobre tasas de alucinación en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE; la rama ModernBERT-Ja-70M está sujeta a licencia MIT, cuyo texto se incluye en el repositorio.
- El repositorio tiene un uso muy bajo (13 descargas, 0 likes), por lo que la validación comunitaria es escasa.
- Los datos de benchmarks en la model card están truncados en la información disponible, lo que impide verificar el CER completo de speech.cpp frente a ONNX Runtime.
- No hay datos publicados sobre latencia ni throughput en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/kanaria-GGUF
- Modelo base: https://huggingface.co/Parakeet-Inc/kanaria
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación de Kanaria en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/kanaria.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
