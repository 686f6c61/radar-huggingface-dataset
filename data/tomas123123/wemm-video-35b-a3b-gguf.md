# tomas123123/WeMM-Video-35B-A3B-GGUF

## Resumen

WeMM-Video-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo multimodal WeMM-Video-35B-A3B, desarrollado por Tencent. Se trata de un modelo de arquitectura Mixture of Experts (MoE) orientado a la comprension de video con audio, capaz de procesar flujos de video y pistas de audio para generar texto (pipeline `video-text-to-text`). El modelo base maneja 35B parametros totales con aproximadamente 3B activos por token, e incluye torres de vision y audio dedicadas.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de video de gran tamano en una unica GPU de consumo de 24 GB (RTX 3090), mediante cuantizaciones IQ directas desde el BF16 original que evitan la perdida acumulada de las cuantizaciones en dos pasos. El autor reporta mediciones de fidelidad de transcripcion de dialogo sobre videos de 120 segundos a 1 fps y 32k de contexto.

La ficha se redacta a partir de los metadatos del repositorio y de la model card; no se dispone de resultados de benchmarks estandar ni de documentacion tecnica adicional del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con torre de vision y torre de audio (Whisper + QFormer) |
| Parametros totales | 35B (aproximado, segun nombre del modelo); metadatos del Hub reportan 1.070.382.088 parametros en los pesos del repo GGUF |
| Parametros activos | ~3B (segun denominacion A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia reportada); 64k requiere offload en 24 GB |
| Tipos de cuantizacion | IQ3_M (14,4 GiB), IQ4_XS (17,4 GiB), IQ3_XXS (12,7 GiB); mmproj y audio sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE multimodal disenada para entrada de video y audio. El repositorio incluye tres componentes diferenciados: el modelo de lenguaje principal (en tres variantes de cuantizacion IQ), una torre de proyeccion visual (`mmproj.gguf`, 0,86 GiB, sin cuantizar) y una torre de audio (`audio.gguf`, 2,14 GiB, basada en Whisper + QFormer, sin cuantizar). Las tres variantes de lenguaje comparten las mismas torres de vision y audio.

Las cuantizaciones se generaron mediante cuantizacion directa desde el BF16 original (64,6 GiB en 17 shards), evitando la degradacion de la cuantizacion en dos saltos (Q4 a Q3). La matriz de importancia (imatrix) se recalculo a partir de la fuente BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Comprension de video con texto: procesamiento de flujos de video a una tasa configurable (1 fps en las pruebas reportadas, hasta 120 frames).
- Comprension de audio integrada: transcripcion y comprension de la pista de audio del video mediante la torre Whisper + QFormer.
- Generacion de texto a partir de video y audio (pipeline `video-text-to-text`).
- Soporte multilingue limitado a ingles y chino.
- Procesamiento de contexto largo: hasta 32k tokens en configuracion de referencia.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.
- El autor indica que ni el modelo ni el runtime aplican filtrado de contenido y que el modelo soporta contenido NSFW.

## Casos de uso

- Analisis de grabaciones de reuniones: el modelo puede transcribir el dialogo y resumir el contenido combinando la pista de audio con la informacion visual, aprovechando el contexto de 32k tokens para sesiones de hasta 120 segundos a 1 fps.
- Indexacion y busqueda de archivo audiovisual: generacion de descripciones textuales de clips para alimentar un indice de busqueda semantica, con soporte de audio para capturar el contenido hablado.
- Moderacion de contenido en video: clasificacion de clips por contenido visual y auditivo; el autor advierte que el modelo no filtra NSFW, por lo que se usaria como clasificador y no como filtro autonomo.
- Subtitulado y transcripcion asistida: la torre de audio permite obtener transcripciones que se pueden alinear con el contenido visual del video.
- Analisis de material de vigilancia o grabaciones de campo: extraccion de eventos relevantes en clips cortos con descripcion textual, ejecutable en una GPU de 24 GB.
- Prototipado de asistentes multimodales en local: despliegue en una RTX 3090 con la variante IQ3_M para entornos de investigacion donde no se quiere depender de APIs externas.
- Generacion de descripciones para accesibilidad: produccion de texto alternativo y descripciones de clips para plataformas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas internas de fidelidad de transcripcion de dialogo (recuperacion de 4-gramas frente a una transcripcion de referencia con Q4_K_M), sobre 5 segmentos de video de aproximadamente 120 segundos, a 1 fps y 32k de contexto:

| Variante | Tamano | Recuperacion 4-gramas (media) |
|---|---|---|
| IQ3_M | 14,4 GiB | 94,4% |
| IQ4_XS | 17,4 GiB | 77,2% (una de las 5 muestras omitio la transcripcion) |
| IQ3_XXS | 12,7 GiB | 81,0% en una pasada; 86,0% con doble pasada |

Detalle por segmento:

| Segmento | IQ3_M | IQ4_XS | IQ3_XXS |
|---|---|---|---|
| seg0 | 84% | 97% | 60% |
| seg1 | 91% | 89% | 89% |
| seg3 | 100% | 100% | 100% |
| seg5 | 96% | 0% | 63% |
| seg7 | 100% | 100% | 93% |
| Media | 94,4% | 77,2% | 81,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en una RTX 3090 (24 GB): IQ3_M (14,4 GiB) con margen amplio para 32k de contexto; IQ4_XS (17,4 GiB) cabe con 32k pero con poco margen; IQ3_XXS (12,7 GiB) es la opcion minima.
- Torres adicionales: `mmproj.gguf` (0,86 GiB) y `audio.gguf` (2,14 GiB) se cargan junto al modelo de lenguaje.
- Contexto de 64k o superior requiere offload en configuraciones de 24 GB.
- GPU recomendadas: RTX 3090 (validada por el autor); no se documentan pruebas en A100, H100 u otras GPU.
- Opciones de despliegue: runtime `wemm-native` y runtimes del ecosistema llama.cpp; no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa con otros modelos de video-texto (por ejemplo, Qwen2-VL, InternVL o LLaVA-Video). La unica comparacion interna disponible es entre las tres cuantizaciones del propio repositorio, resumida en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion comunitaria.
- Los metadatos del Hub reportan 1.070.382.088 parametros en los pesos, lo que no concuerda con la denominacion 35B del modelo; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- Las metricas reportadas por el autor son internas (recuperacion de 4-gramas en transcripcion) y no equivalen a evaluaciones estandar de calidad multimodal.
- El modelo base no documenta datos de entrenamiento ni proceso de alineacion en la informacion disponible.
- Soporte linguistico limitado a ingles y chino.
- El autor declara que el modelo y el runtime no aplican filtrado de contenido y que soportan NSFW; no es adecuado para despliegue sin moderacion externa.
- La licencia Apache 2.0 permite uso comercial, pero las torres de vision y audio provienen del repositorio oficial de Tencent y conviene revisar sus terminos.
- Los resultados de busqueda web asociados a esta consulta no contienen informacion tecnica relevante sobre el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tomas123123/WeMM-Video-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Repositorio GGUF oficial del modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B-GGUF
