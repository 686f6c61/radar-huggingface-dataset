# stealth-model/Qwen3.8-Flash-Next__Qwen4-news

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por Alibaba Qwen, distribuido aquí en formato GGUF por el usuario Stealth Models bajo el identificador `stealth-model/Qwen3.8-Flash-Next__Qwen4-news`. Se trata de un modelo de arquitectura MoE (mixture of experts) de tipo preview que anticipa el diseño de la futura familia Qwen 4, con 176.943.899.520 parámetros totales según los datos de safetensors y una innovadora memoria n-gram aprendida combinada con atención dispersa.

El modelo incorpora 512 expertos, de los cuales solo 10 se activan por token, lo que permite que la mayor parte de los pesos resida en RAM del sistema mientras la GPU mantiene únicamente 4-5,5 GB en VRAM. Soporta una longitud de contexto nativa de 262.144 tokens, ampliable hasta 1 millón mediante YaRN, y acepta entradas de imagen y vídeo a través de módulos mmproj separados.

Su relevancia actual radica en que es el preview público de la arquitectura Qwen 4, con soporte para decodificación especulativa mediante MTP (multi-token prediction) y ngram-mod, además de una tabla n-gram de 29 GB (54 GB en Q5) que puede residir en SSD. Está pensado para despliegue en llama.cpp desde la versión b11971 y se distribuye bajo licencia qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención dispersa y memoria n-gram aprendida |
| Parametros totales | 176.943.899.520 |
| Parametros activos | 10 expertos por token de 512 totales (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q2_K_XL, Q4_K_XL, Q5_K_XL; mmproj en Q4_K, Q6_K, Q8_0, F16; MTP en Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj separados para visión y MTP para decodificación especulativa |

## Arquitectura y entrenamiento

La arquitectura combina una capa de mezcla de expertos con 512 expertos (10 activos por token) y 48 capas de expertos, junto con una memoria n-gram aprendida que actúa como tabla de consulta junto a la atención dispersa. Esta tabla n-gram tiene un tamaño de 29 GB en cuantización Q2 y 54 GB en Q5, y puede residir en SSD o en RAM según la configuración. El modelo incorpora además una capa MTP (multi-token prediction) entrenada por Qwen que permite decodificación especulativa con una mejora medida por Unsloth de 1,3 a 1,7 veces en velocidad de salida.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que Qwen3.8-Flash-Next es un preview de la arquitectura Qwen 4 y que el modelo posterior Qwen4-35B-A3B se publicó bajo Apache 2.0, sin detallar el proceso de entrenamiento del modelo aquí descrito.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto nativo de 262.144 tokens.
- Procesamiento de imágenes y vídeo mediante módulos mmproj separados (Q4_K, Q6_K, Q8_0, F16).
- Modo de razonamiento configurable con niveles xhigh, high, low y off (según la model card del modelo Qwen4-35B-A3B asociado; para Flash-Next no se detalla explícitamente).
- Decodificación especulativa mediante MTP (multi-token prediction) con soporte en la rama `qwen4exp/mtp` de llama.cpp de Unsloth.
- Decodificación especulativa mediante ngram-mod, que redacta tokens a partir del texto ya presente en el contexto.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Procesamiento de documentos largos: el modelo puede ingerir hasta 262.144 tokens nativos (1 millón con YaRN) en una sola pasada, lo que permite analizar contratos, informes o bases de código completas sin fragmentación.
- Edición y resumen de código: la combinación de ngram-mod (que aprovecha texto ya presente en el contexto) y contexto largo lo hace adecuado para tareas de refactorización y resumen donde la salida repite parcialmente la entrada.
- Asistentes conversacionales con memoria extendida: gracias a la caché KV cuantizada a 4 bits (aproximadamente 2 GB a 256k y 8 GB a 1M), se pueden mantener sesiones multi-turno muy largas en hardware de gama media.
- Análisis de vídeo e imagen: los módulos mmproj permiten incorporar capacidades de visión para descripción, extracción de información o moderación de contenido visual.
- Despliegue en hardware de consumo: con solo 4-5,5 GB en VRAM y los expertos en RAM del sistema, el modelo puede ejecutarse en GPUs de 16 GB combinadas con 64 GB de RAM, lo que democratiza el acceso a un modelo de 177B parámetros.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: el contexto de 1M tokens con YaRN permite inyectar grandes volúmenes de documentación recuperada sin truncamientos agresivos.
- Prototipado de pipelines de agentes con decodificación especulativa: MTP y ngram-mod aceleran la generación en escenarios de edición iterativa y resumen, reduciendo la latencia percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima en GPU: 4-5,5 GB (los expertos permanecen en RAM del sistema).
- Configuraciones recomendadas según la model card:
  - GPU de 16 GB con 64 GB de RAM: Q2_K_XL (79 GB), `--n-cpu-moe 42` a 256k.
  - GPU de 24 GB con 64 GB de RAM: Q2_K_XL, `--n-cpu-moe 34` a 256k.
  - GPU de 24 GB con 96 GB de RAM: Q4_K_XL (111 GB), `--n-cpu-moe 41` a 256k.
  - GPU de 32 GB con 96-128 GB de RAM: Q4_K_XL, `--n-cpu-moe 36` a 256k.
  - GPU de 32 GB con 128 GB de RAM: Q5_K_XL (158 GB), `--n-cpu-moe 39` a 256k (mejor calidad).
  - AMD Strix Halo o NVIDIA DGX Spark con 128 GB unificados: Q4_K_XL, todos los expertos en GPU.
  - 192 GB o más de memoria unificada: Q5_K_XL, todos los expertos en GPU.
- Caché KV a 4 bits (`-ctk q4_0 -ctv q4_0`): aproximadamente 2 GB a 256k y 8 GB a 1M.
- Tabla n-gram: 29 GB (Q2) o 54 GB (Q5); puede residir en SSD con `-ot "^per_layer_token_embd\.weight$=CPU" --lazy-mode on`.
- MTP: 2,8 GB de VRAM (1,9 GB con Q4_K_M); requiere incrementar `--n-cpu-moe` en 3 (Q2) o 2 (Q4/Q5).
- Opciones de despliegue: llama.cpp b11971 (28 de octubre) o superior; rama `qwen4exp/mtp` de Unsloth para MTP (soporte en llama.cpp oficial en revisión).
- Latencia y throughput: mejora de 1,3 a 1,7 veces con MTP según medición de Unsloth; no se dispone de cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (este) | 176.943.899.520 totales, 10/512 expertos activos | 262.144 nativo / 1M con YaRN | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B | 35B totales, 3B activos | 1M nativo | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible (mencionado en la model card) |

La model card menciona además los modelos Qwen4 27B, Flash y Plus como pendientes de publicación, sin datos técnicos disponibles. No se dispone de información suficiente para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo de tipo preview: la model card lo describe como anticipo de la arquitectura Qwen 4, por lo que su comportamiento puede diferir del de los modelos finales.
- Licencia qwen-community-1.0: es necesario revisar los términos completos en el enlace de licencia antes de uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe equilibrado.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran escala; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- Requisitos de memoria considerables: aunque la VRAM en GPU es baja, se necesitan entre 64 y 192 GB de RAM del sistema según la cuantización, lo que limita el despliegue en equipos de gama baja.
- Dependencia de versiones específicas de llama.cpp (b11971 o superior) y de la rama no oficial `qwen4exp/mtp` de Unsloth para MTP, lo que puede afectar a la estabilidad en producción.
- La tabla n-gram en SSD introduce lecturas por token que pueden penalizar la latencia si el almacenamiento no es NVMe rápido.
- No se han publicado benchmarks oficiales en la información disponible, lo que impide validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news
- GGUF de Qwen4-35B-A3B: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Licencia: https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news/blob/main/Qwen3.8-Flash-Next/LICENSE
- Sitio de Stealth Models: https://stealthmodels.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
