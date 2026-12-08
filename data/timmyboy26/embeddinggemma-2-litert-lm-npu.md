# timmyboy26/embeddinggemma-2-litert-lm-npu

## Resumen

EmbeddingGemma 2 para NPUs Snapdragon 8 Elite Gen 6 es una compilación comunitaria de los modelos de embeddings EmbeddingGemma 2 de Google, empaquetados en formato LiteRT-LM para ejecutarse sobre la unidad de procesamiento neuronal (NPU) Hexagon de los chips Qualcomm Snapdragon 8 Elite Gen 6 (SM8950) y Snapdragon 8 Elite Extreme Gen 6 (SM8975). El autor, timmyboy26, cubre un hueco que Google no cubre en sus repositorios oficiales litert-community: los builds publicados por Google llegan hasta el Snapdragon 8 Elite Gen 5 (SM8850), por lo que estas compilaciones amplían la cobertura a la generación siguiente de SoCs.

El paquete incluye las tres variantes de tamaño de la familia: 740M (texto y visión), 440M (texto y visión) y 270M (solo texto). Cada una se distribuye como un fichero `.litertlm` que contiene los grafos del codificador de texto y del codificador de visión compilados para la NPU, mientras que el resto de componentes (tokenizador, embedder, adaptadores y partes de audio) se reutilizan sin cambios del bundle oficial de Google para SM8850.

La relevancia es práctica: permite ejecutar inferencia de embeddings en la NPU de un teléfono Android de gama alta con latencias de milisegundos (4,3-4,7 ms por embedding según el tamaño) y carga inferior a un segundo, algo útil para búsqueda semántica, RAG o clasificación en el propio dispositivo sin depender de la nube. La licencia es la de Gemma, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (codificador de texto y codificador de visión), compilado a LiteRT-LM para NPU Qualcomm Hexagon |
| Parametros totales | Tres variantes: 740M, 440M y 270M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Cuatro longitudes de texto soportadas en los grafos compilados: 128, 256, 512 y 1024 tokens |
| Tipos de cuantizacion | No disponible (el bundle se distribuye precompilado; no se detallan esquemas de cuantización en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de uso de Gemma) |
| Formato de pesos | `.litertlm` (LiteRT-LM), compilado con LiteRT 2.4.1 y QAIRT 2.52.0.261104 |

## Arquitectura y entrenamiento

El modelo subyacente es EmbeddingGemma 2 de Google, un modelo de embeddings orientado a extracción de características (feature-extraction) que produce vectores densos para texto e imagen. Esta publicación no entrena ni ajusta el modelo: recompila los grafos del codificador de texto y del codificador de visión para que se ejecuten en la NPU de los SoCs SM8950 y SM8975. Según la model card, Google emplea el mismo codificador de texto en las tres tallas y el mismo codificador de visión en 440M y 740M, de modo que dos grafos compilados cubren todas las variantes.

La compilación se realizó con LiteRT 2.4.1 (`ai_edge_litert.aot`) y QAIRT 2.52.0.261104, pasando los chips al compilador como modelos SoC de QAIRT 113 (SM8950) y 103 (SM8975), ya que la lista de SoCs de LiteRT termina en SM8850. Se aplicó compartición de pesos entre las cuatro longitudes de texto (128, 256, 512 y 1024 tokens), igual que en los builds de Google. Los grafos compilados sustituyen las secciones equivalentes del bundle oficial de Snapdragon 8 Elite Gen 5 (Qualcomm_SM8850) de cada tamaño; el resto de componentes se mantiene sin cambios. No se detallan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, similitud y recuperación de información.
- Embeddings multimodales texto-imagen en las variantes 440M y 740M (codificador de visión incluido); la variante 270M es solo texto.
- Ejecución en la NPU del dispositivo (Qualcomm Hexagon) mediante LiteRT-LM, con latencias de milisegundos.
- Soporte de cuatro longitudes de contexto de texto precompiladas: 128, 256, 512 y 1024 tokens.
- Integración con la aplicación Android LLM Hub a través de su servicio de embeddings LiteRT-LM (litertlm-android 0.20.1).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; se trata de un modelo de embeddings, no de un modelo generativo de chat.

## Casos de uso

- Búsqueda semántica en el dispositivo: indexar documentos locales del teléfono y recuperar por similitud coseno usando los embeddings de 740M o 440M, con 4,5-4,7 ms por embedding y sin enviar datos a la nube.
- RAG móvil y sin conexión: generar embeddings de fragmentos de texto en la NPU para alimentar un almacén vectorial local y recuperar contexto antes de pasarlo a un LLM generativo en el mismo dispositivo.
- Clasificación y filtrado de contenido: calcular embeddings de mensajes entrantes y compararlos con centroides de categorías para moderación o enrutamiento con latencia inferior a 5 ms por elemento.
- Búsqueda multimodal en galería: con las variantes 440M y 740M, generar embeddings de imágenes y de consultas de texto para recuperación cruzada dentro de una app de fotos.
- Deduplicación y agrupamiento de textos: usar los vectores de 270M (235 MB, la variante más ligera) para agrupar noticias, correos o registros por similitud en dispositivos con menos recursos.
- Detección de similitud en tiempo real: integrar el servicio de embeddings en apps de mensajería o productividad para sugerir respuestas o detectar duplicados mientras el usuario escribe, aprovechando la carga de 0,53-0,64 s y la inferencia en NPU.
- Prototipado de pipelines de embeddings en Android: validar arquitecturas de recuperación sobre hardware real antes de desplegar en servidores, dado que el bundle reutiliza el tokenizador y el embedder oficiales de Google.

## Benchmarks y rendimiento

La model card incluye mediciones de ejecución en una placa de Qualcomm Device Cloud con Snapdragon 8 Elite Extreme Gen 6 (SM8975), Android 17, a través del servicio de embeddings LiteRT-LM de la app LLM Hub (litertlm-android 0.20.1):

| Tamano | Backend | Carga | Por embedding | Coseno relacionado / no relacionado |
|---|---|---|---|---|
| 270M | NPU | 0,64 s | 4,3 ms | 0,78 / 0,51 |
| 440M | NPU | 0,54 s | 4,7 ms | 0,78 / 0,51 |
| 740M | NPU | 0,53 s | 4,5 ms | 0,78 / 0,51 |

Las tres tallas obtienen las mismas puntuaciones de texto porque comparten el codificador de texto. No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. Los builds para SM8950 no se han probado todavía en dispositivo según el autor.

## Requisitos de hardware

- SoCs soportados: Qualcomm Snapdragon 8 Elite Gen 6 (SM8950) y Snapdragon 8 Elite Extreme Gen 6 (SM8975), con NPU Hexagon.
- Tamaño de fichero por variante: 235 MB (270M), 517 MB (440M texto y visión), 614 MB (740M texto y visión) para SM8950; 224 MB, 516 MB y 613 MB respectivamente para SM8975.
- Memoria: no se especifica el consumo de RAM en la información disponible; el repo completo ocupa 2,7 GB.
- No está pensado para GPU de escritorio ni para ejecución en servidores: el formato `.litertlm` está orientado a LiteRT-LM en Android.
- Despliegue: app LLM Hub (Android) o cualquier runtime LiteRT-LM compatible (litertlm-android 0.20.1 probado).
- Latencia medida: 4,3-4,7 ms por embedding y 0,53-0,64 s de carga en SM8975; no hay datos de throughput en lote ni de latencia en SM8950.
- No cabe ni está destinado a GPUs de consumo tipo RTX 4090, A100 o H100; para esos entornos debería usarse el modelo base de EmbeddingGemma 2 en formato estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (timmyboy26) | 740M / 440M / 270M | 128, 256, 512 y 1024 tokens | `.litertlm` para NPU SM8950 y SM8975 | Gemma | Hugging Face, 0 descargas |
| litert-community/embeddinggemma-2-740m-litert-lm | 740M | No disponible | LiteRT-LM para NPU (hasta SM8850) | Gemma | Hugging Face (modelo base) |
| EmbeddingGemma 2 de Google (formato estándar) | 740M / 440M / 270M | No disponible | Pesos estándar para GPU/CPU | Gemma | Repositorios de Google |

La comparativa se limita a la familia EmbeddingGemma 2 porque la información disponible no incluye otros modelos de embeddings con builds para NPU Qualcomm. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- Los builds para SM8950 no se han ejecutado en dispositivo; solo los de SM8975 están probados, según el autor.
- El formato `.litertlm` está atado a LiteRT-LM y a la NPU Qualcomm; no es portable a GPU, CPU de escritorio ni a otros aceleradores sin recompilación.
- Solo se soportan cuatro longitudes de contexto precompiladas (128, 256, 512 y 1024 tokens); entradas más largas requerirían otro grafo.
- La variante 270M es solo texto; las capacidades multimodales texto-imagen se limitan a 440M y 740M.
- No se documentan los idiomas soportados, los sesgos del modelo base ni las tasas de alucinación o error en recuperación.
- La licencia Gemma impone los términos de uso de Google; conviene revisarlos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08), por lo que no hay validación comunitaria independiente.
- Al reutilizar el tokenizador, embedder y adaptadores de Google sin cambios, cualquier limitación del bundle original de SM8850 se hereda en estas compilaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timmyboy26/embeddinggemma-2-litert-lm-npu
- Modelo base: https://huggingface.co/litert-community/embeddinggemma-2-740m-litert-lm
- App LLM Hub: https://github.com/timmyy123/LLM-Hub
