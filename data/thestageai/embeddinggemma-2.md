# TheStageAI/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodales desarrollado originalmente por Google y empaquetado por TheStage AI para su ejecución en hardware Apple Silicon mediante CoreML y la Neural Engine. El modelo proyecta texto, imágenes, audio, vídeo y entradas mixtas (por ejemplo, una imagen junto con su pie de foto) en un único espacio vectorial compartido de 768 dimensiones, normalizado en L2, lo que permite búsquedas cruzadas entre modalidades: una consulta de texto puede recuperar un párrafo, una fotografía, un fragmento de audio o un clip de vídeo.

La variante publicada por TheStage AI es una cuantización del modelo base `google/embeddinggemma-2`, distribuida como bundles de motores CoreML que se cargan a través del SDK propietario TheStage Apple SDK. Está pensada para inferencia totalmente en dispositivo (on-device) en Macs con Apple Silicon, iPhones y iPads físicos, sin depender de servidores remotos una vez inicializado el SDK.

Su relevancia actual radica en la combinación de tres factores: soporte multimodal real en un solo espacio de embeddings, capacidad Matryoshka (los primeros 512, 256 o 128 valores de cada vector son a su vez embeddings válidos de menor dimensión) y despliegue nativo en la Neural Engine de Apple, lo que habilita búsqueda semántica y recuperación de información privada en aplicaciones móviles sin enviar datos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de embeddings de Google; empaquetado como motores CoreML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens para texto; imagen 256-280 tokens; audio 25 tokens/s (primeros 30 s); video 1 frame/s hasta 14 frames por defecto, hasta 140 tokens por frame |
| Tipos de cuantizacion | cuantizacion para CoreML/Neural Engine (relacion base_model: quantized); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bundles de motores CoreML (repo de 10,9 GB); no safetensors ni GGUF |
| Dimension de embedding | 768 (L2-normalizada); Matryoshka 512 / 256 / 128 |
| Modalidades de entrada | texto, imagen, audio, video, mixtas |
| Dispositivo por defecto | NPU (Neural Engine) |
| Version del SDK | TheStage Apple SDK 1.6.0+ |
| Requisitos de sistema | macOS 15.0+, iOS 18.0+, Xcode 16.0+, Swift 6.0+; simulador no soportado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/embeddinggemma-2` (tipo de transformer, numero de capas, dimensiones ocultas ni composicion del dataset de entrenamiento). Lo que si se documenta es que se trata de un modelo de embeddings entrenado con objetivos Matryoshka, de modo que un unico vector de 768 dimensiones puede truncarse a 512, 256 o 128 valores conservando calidad de recuperacion util, lo que permite almacenar y comparar embeddings de menor coste en dispositivos con recursos limitados.

El empaquetado de TheStage AI consiste en motores CoreML optimizados para la Neural Engine, con prompts de tarea predefinidos y limites de tokens gestionados desde el propio bundle. El SDK expone tareas diferenciadas (`query`, `document`, `STS`, `Classification`, `Clustering`, `CodeRetrieval`, `QuestionAnswering`, `FactChecking`) que aplican prefijos o plantillas distintas segun el caso de uso, practica habitual en modelos de recuperacion para mejorar la asimetria entre consulta y documento. No se especifican en la informacion proporcionada detalles sobre RLHF, DPO ni innovaciones de atencion.

## Capacidades

- Generacion de embeddings de texto de hasta 2048 tokens, con truncado indicado mediante el campo `truncated`.
- Embeddings de imagen de cualquier resolucion, consumiendo entre 256 y 280 tokens por imagen.
- Embeddings de audio mono a cualquier frecuencia de muestreo (se remuestrea internamente), a 25 tokens por segundo y limitado a los primeros 30 segundos.
- Embeddings de video a 1 frame por segundo, hasta 14 frames por defecto, con hasta 140 tokens por frame.
- Embeddings mixtos: una sola representacion para combinaciones de texto, imagen, audio y video.
- Espacio vectorial unico y compartido entre modalidades, con identificador `embedding_space_id` para garantizar comparaciones validas.
- Dimensiones Matryoshka seleccionables en inferencia: 768, 512, 256 o 128.
- Prompts de tarea especializados para busqueda, similitud semantica, clasificacion, clustering, recuperacion de codigo, question answering y fact checking.
- Inferencia totalmente en dispositivo tras la inicializacion del SDK, sin llamadas de red durante la inferencia.
- Integracion con Swift (SwiftPM) y Flutter (plugin `thestage_apple_sdk`).

## Casos de uso

- Busqueda semantica local en aplicaciones iOS: indexar notas, correos o documentos del usuario y recuperarlos mediante consultas en lenguaje natural, con todos los calculos en la Neural Engine y sin enviar contenido a servidores externos.
- Busqueda visual en galerias fotograficas: generar embeddings de imagenes y de descripciones textuales en el mismo espacio para permitir consultas como "recibo del restaurante" sobre la fototeca del dispositivo.
- Recuperacion multimodal en apps de productividad: indexar capturas de pantalla, audios de reuniones y clips de video en un unico indice vectorial, de modo que una consulta de texto recupere el fragmento relevante en cualquier formato.
- Deduplicacion y clustering de contenido: agrupar articulos, imagenes o audios similares usando las dimensiones reducidas (128 o 256) para abaratar el almacenamiento y acelerar las comparaciones por similitud coseno.
- Asistentes de atencion al cliente en dispositivo: clasificar y enrutar consultas de usuarios comparandolas contra una base de preguntas frecuentes preindexada, con latencia baja y funcionamiento offline.
- Moderacion y fact checking locales: usar la tarea `FactChecking` para contrastar afirmaciones contra un corpus indexado, o `Classification` para etiquetar contenido sensible antes de su publicacion.
- Recuperacion de codigo en herramientas de desarrollo para macOS: indexar repositorios y fragmentos de codigo con la tarea `CodeRetrieval` para ofrecer busqueda semantica dentro del IDE.
- Sistemas de recomendacion on-device: calcular similitudes entre el perfil de intereses del usuario (texto e imagenes) y el catalogo de contenidos sin exponer datos personales.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad de referencia del modelo base de Google en bf16 (no de la version cuantizada de TheStage AI). Los datos disponibles estan incompletos: solo se muestran las filas de 768 dimensiones y la tabla queda truncada en la columna MIEB lite.

| Dimension | MTEB eng v2 | MTEB Code | MIEB lite | MAEB | MMEB v2 |
|---|---|---|---|---|---|
| 768 | 68,46 | 78,68 | 6... (dato truncado) | no disponible | no disponible |
| 512 | no disponible | no disponible | no disponible | no disponible | no disponible |
| 256 | no disponible | no disponible | no disponible | no disponible | no disponible |
| 128 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de la version CoreML cuantizada, ni datos de latencia o throughput en dispositivos concretos.

## Requisitos de hardware

- Hardware: Mac con Apple Silicon, iPhone o iPad fisico. El simulador no esta soportado.
- Sistema operativo: macOS 15.0 o superior, iOS 18.0 o superior.
- Herramientas de desarrollo: Xcode 16.0+ y Swift 6.0+; Flutter 3.24+ si se usa la via Flutter.
- VRAM: no disponible; el modelo se ejecuta en la Neural Engine y en memoria unificada del dispositivo, no en GPU dedicada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el paquete CoreML no esta pensado para CUDA.
- Despliegue: exclusivamente mediante TheStage Apple SDK (`EmbeddingPipeline` en Swift o `thestage_apple_sdk` en Flutter). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Tamano del repo: 10,9 GB, descargado y cacheado por el SDK en el primer uso.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere un token de acceso de TheStage AI (`th_...`) validado online en la inicializacion; la inferencia posterior es local.

## Comparativa con modelos similares

| Modelo | Desarrollador | Modalidades | Dimension | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| EmbeddingGemma 2 (TheStage AI, CoreML) | TheStage AI sobre Google | texto, imagen, audio, video, mixto | 768 / Matryoshka 512-256-128 | 2048 tokens (texto) | apache-2.0 | CoreML / Neural Engine via SDK propietario |
| google/embeddinggemma-2 (original) | Google | no disponible en la informacion | 768 / Matryoshka | no disponible | no disponible en la informacion | frameworks estandar (no CoreML) |
| Otros modelos de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos suficientes para comparar rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El texto se trunca a 2048 tokens; el audio a los primeros 30 segundos; el video a un maximo de frames configurable (14 por defecto). Contenido mas alla de esos limites se descarta, lo que puede degradar la recuperacion.
- Solo se pueden comparar embeddings con el mismo `embedding_space_id`; mezclar resultados de distintas configuraciones produce similitudes invalidas.
- La inicializacion requiere conexion a internet para validar el token de TheStage AI; el arranque offline falla hasta que se restablezca la conexion.
- Dependencia de un SDK propietario y de un token de acceso, lo que introduce un punto de fallo externo y acoplamiento a un proveedor, pese a que la licencia del modelo sea apache-2.0.
- No funciona en el simulador de iOS ni en hardware que no sea Apple Silicon; no hay ruta documentada para Linux, Windows o GPU NVIDIA.
- Al ser un modelo de embeddings y no generativo, no produce texto; no debe evaluarse con criterios de generacion.
- Riesgo de sesgos inheritos al modelo base de Google: la informacion disponible no detalla la composicion del dataset ni evaluaciones de sesgo.
- No se documentan en la informacion disponible resultados de benchmarks de la version cuantizada, por lo que la perdida de calidad respecto al modelo original en bf16 es desconocida.
- Idiomas soportados no especificados; conviene validar el rendimiento multilingue antes de usarlo en produccion fuera del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio del SDK: https://github.com/TheStageAI/AppleSDK
- Documentacion del SDK: https://docs.thestage.ai
- Portal de tokens: https://app.thestage.ai
