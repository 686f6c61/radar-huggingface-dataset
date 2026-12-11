# TheStageAI/embeddinggemma-300m

## Resumen

EmbeddingGemma 300M (on-device) es una distribucion empaquetada y comprimida del modelo de embeddings de texto google/embeddinggemma-300m de Google, preparada por TheStage AI para su ejecucion local en dispositivos Apple Silicon (macOS/iOS) y telefonos con Snapdragon. El modelo convierte una frase o un pasaje en un unico vector de 768 dimensiones, pensado para busqueda semantica, recuperacion de informacion, clustering y memoria en aplicaciones moviles sin que el texto salga del dispositivo.

El modelo base es un transformer de 300 millones de parametros con embeddings entrenados con Matryoshka, de modo que los primeros 512, 256 o 128 valores del vector siguen siendo embeddings validos y permiten recortar dimensionalidad segun el coste de almacenamiento y latencia. Soporta mas de 100 idiomas segun la model card original. La relevancia actual esta en el despliegue on-device: TheStage AI ofrece builds Core ML para Apple y builds especificos para las NPU Hexagon de los Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5.

Este repositorio concreto contiene solo la variante de texto y sus motores estan cifrados: se descargan, cachean y abren mediante el SDK de TheStage, no estan pensados para cargarse directamente. Para nuevas apps en Apple, el propio autor recomienda el modelo TheStageAI/embeddinggemma-2 con EmbeddingPipeline (SDK 1.6.0+), que unifica texto, imagen, audio y video en un mismo espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/embeddinggemma-300m), empaquetado como Core ML y builds NPU Hexagon |
| Parametros totales | 300M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica motores "comprimidos" sin detallar el esquema) |
| Idiomas soportados | 100+ (segun la model card del modelo original) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | Core ML (engines.zip), builds Android para Qualcomm SM8550-SM8850 y Hexagon NPU; motores cifrados gestionados por el SDK |
| Dimension del embedding | 768; Matryoshka, usable a 512, 256 o 128 |
| Tarea | feature-extraction / text embeddings |
| Tamano del repo | 7.9 GB |
| Libreria | coreml |

## Arquitectura y entrenamiento

El modelo subyacente es google/embeddinggemma-300m, un transformer de 300M de parametros especializado en generar embeddings de frases y pasajes. La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Google y no se reproduce aqui. La innovacion destacable es el entrenamiento Matryoshka: el vector de 768 dimensiones puede truncarse a 512, 256 o 128 valores conservando utilidad para similitud semantica, lo que permite ajustar el equilibrio entre precision y coste en el dispositivo.

TheStage AI no reentrena el modelo: lo comprime y lo empaqueta para dos familias de hardware. En Apple genera un pack Core ML generico mas archivos AOT precompilados por familia de chip; en Android produce un build por chip Snapdragon (sm8550 a sm8850) y un build unico para la NPU Hexagon. El SDK selecciona automaticamente el build adecuado al dispositivo. Los motores se entregan cifrados y se abren con un token de acceso de app.thestage.ai pasado a `initialize` una vez por arranque de la app; la inferencia se ejecuta integramente en el dispositivo.

## Capacidades

- Generacion de embeddings de texto para frases y pasajes, con salida de 768 dimensiones.
- Embeddings Matryoshka: truncables a 512, 256 y 128 dimensiones sin reentrenar.
- Similitud semantica entre frases (sentence-similarity).
- Recuperacion de informacion y busqueda semantica (retrieval).
- Agrupamiento y deduplicacion de textos por similitud de vectores.
- Memoria semantica local para agentes y asistentes dentro de una app.
- Soporte multilingue de mas de 100 idiomas (segun el modelo original).
- Ejecucion totalmente on-device, sin enviar texto a servidores.
- No soporta generacion de texto, tool calling, vision ni audio en esta variante; para multimodalidad el autor remite a TheStageAI/embeddinggemma-2.

## Casos de uso

- Busqueda semantica en apps moviles: indexar notas, correos o documentos del usuario en vectores de 768 dimensiones y recuperar por significado, sin subir contenido a la nube.
- Asistentes con memoria local: almacenar embeddings de conversaciones previas en el dispositivo y recuperar contexto relevante antes de responder, con la garantia de que el texto no sale del telefono.
- Clasificacion y enrutado de tickets en atencion al cliente: calcular similitud entre el mensaje entrante y prototipos de categoria para asignar el ticket, usando la version de 128 o 256 dimensiones si el volumen es alto.
- Deduplicacion y clustering de contenido: agrupar articulos, resenas o registros similares en pipelines de datos ejecutados en portatiles Apple Silicon.
- Recomendacion de contenido en apps de lectura o noticias: embeber articulos y preferencias del usuario on-device para sugerir sin perfilado centralizado.
- Filtrado de seguridad y moderacion local: comparar textos contra listas de referencia embebidas para detectar contenido proximo a patrones conocidos antes de cualquier envio a servidor.
- Recuperacion aumentada en apps de productividad: indexar la base documental del usuario y servir fragmentos relevantes a un LLM local o remoto segun la politica de privacidad de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Apple: macOS e iOS sobre Apple Silicon; el repositorio incluye un pack Core ML generico y archivos AOT precompilados por familia de chip.
- Android: Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5, con builds por chip (qualcomm_sm8550 a qualcomm_sm8850) y un build unico para la NPU Hexagon.
- VRAM/RAM estimada para inferencia: no disponible. El repo ocupa 7.9 GB, pero incluye todos los builds y no refleja el peso de un motor individual.
- GPU de escritorio: no aplica; el empaquetado esta orientado a Core ML y NPU movil, no a CUDA.
- Cabe en consumer GPU: no es el objetivo del paquete; para inferencia en GPU NVIDIA habria que usar el modelo original google/embeddinggemma-300m con un runtime estandar.
- Opciones de despliegue: SDK de TheStage para Apple (github.com/TheStageAI/AppleSDK) y Android (github.com/TheStageAI/AndroidSDK). Para servidores, el modelo original es compatible con runtimes de embeddings habituales (no detallado en esta ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| TheStageAI/embeddinggemma-300m | 300M | 768 (Matryoshka) | no disponible | Gemma Terms of Use | On-device Core ML y NPU Snapdragon |
| google/embeddinggemma-300m | 300M | 768 (Matryoshka) | no disponible | Gemma Terms of Use | Modelo original, runtime estandar |
| TheStageAI/embeddinggemma-2 | no disponible | no disponible | no disponible | Gemma Terms of Use (segun model card) | On-device multimodal (texto, imagen, audio, video) |
| Otros modelos de embeddings de ~300M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los motores estan cifrados y no pueden cargarse directamente: requieren el SDK de TheStage y un token de acceso de app.thestage.ai.
- La licencia es la Gemma Terms of Use, no una licencia permisiva; revisar las condiciones antes de uso comercial.
- Este paquete no es una release oficial de Google; es una distribucion de TheStage AI sobre el modelo de Google.
- Solo produce embeddings de texto: no genera texto, no hace tool calling y no procesa imagenes ni audio.
- Para nuevas apps en Apple el propio autor recomienda TheStageAI/embeddinggemma-2 con EmbeddingPipeline, lo que sugiere que esta variante queda como texto unicamente.
- La longitud de contexto no se detalla en la informacion disponible; textos largos pueden requerir troceado.
- Riesgo de sesgos y alucinacion de similitud: los embeddings pueden recuperar pasajes semantica pero no factualmente relevantes; conviene validar la calidad de recuperacion en el dominio concreto.
- La cobertura de 100+ idiomas proviene de la model card del modelo original y no se ha verificado en esta distribucion.
- El rendimiento depende del chip: los builds Snapdragon cubren solo las generaciones listadas; dispositivos fuera de esa lista no estan soportados por los motores incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStageAI/embeddinggemma-300m
- Modelo original: https://huggingface.co/google/embeddinggemma-300m
- Modelo recomendado para Apple: https://huggingface.co/TheStageAI/embeddinggemma-2
- Plataforma TheStage: https://app.thestage.ai
- SDK Apple: https://github.com/TheStageAI/AppleSDK
- SDK Android: https://github.com/TheStageAI/AndroidSDK
- Documentacion: https://docs.thestage.ai
- Coleccion de modelos on-device: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- TheStage AI en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
