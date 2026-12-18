# redenbacher/embeddinggemma-2-270m-litert-exynos2600

## Resumen

`redenbacher/embeddinggemma-2-270m-litert-exynos2600` es una conversión del modelo de embeddings de texto EmbeddingGemma 2 (270M) de Google, compilada de forma anticipada (AOT) para la NPU del SoC Samsung Exynos 2600 (código `E9965`) mediante LiteRT-LM. El objetivo no es generar texto, sino producir representaciones vectoriales de 768 dimensiones a partir de entradas de hasta 512 tokens, ejecutando la práctica totalidad del grafo (1.291 operaciones) en la NPU del dispositivo en lugar de en CPU o GPU.

El modelo parte de `litert-community/embeddinggemma-2-text-270m-litert-lm` (revisión `9be6e8b90982095dc05c2bd162e4b954ee4dbac7`) y aplica una serie de modificaciones al encoder para que el compilador de Samsung genere código correcto: sustitución de máscaras `NOT_EQUAL`/`LOGICAL_NOT` por operaciones aritméticas, construcción de la máscara de atención con un único `BATCH_MATMUL`, tablas constantes para las posiciones rotatorias y reemplazo de `UNPACK` por `SLICE` y `RESHAPE`. Su relevancia radica en que permite búsqueda semántica y recuperación en local, sin nube, en teléfonos con Exynos 2600.

Es un artefacto experimental de un autor individual (0 descargas, 0 likes en el momento de la consulta) y **no ha sido probado en un dispositivo Exynos 2600 real**: se generó con el mismo procedimiento que una build para Exynos 2500 que sí se verificó en un Galaxy Z Flip7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (EmbeddingGemma 2, 270M) con RoPE, compilado para NPU Exynos 2600 mediante LiteRT-LM |
| Parametros totales | 270M (según nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (las entradas más largas se rechazan) |
| Tipos de cuantizacion | No disponible (no se indica el esquema de cuantización del artefacto) |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, bloque compilado AOT para NPU; 377 MB frente a 165 MB del original) |
| Dimension de embedding | 768 |
| Tamano del repo | 0,4 GB |
| Libreria / runtime | LiteRT-LM 0.20.1 (`EmbeddingEngine`, `Backend.NPU`, `maxInputLength = 512`) |
| Pipeline | feature-extraction |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

El artefacto es un encoder transformer de 270M de parámetros orientado a extracción de características (embeddings de texto), derivado de EmbeddingGemma 2 de Google. No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la información proporcionada.

Las innovaciones documentadas son de compilación y portabilidad, no de arquitectura del modelo en sí. El encoder se modificó antes de compilar para evitar comportamientos erróneos del compilador de Samsung: (1) se conserva únicamente el encoder de 512 tokens; (2) la máscara de padding se calcula con multiplicación y suma en lugar de `NOT_EQUAL` y `LOGICAL_NOT`, y su producto exterior con `BATCH_MATMUL` (como `MUL` extendido provocaba resultados no deterministas en la NPU del Exynos 2500); (3) la máscara de atención se construye a tamaño completo con un solo `BATCH_MATMUL`, evitando la concatenación de un tensor consigo mismo que en el Exynos 2500 reutilizaba valores residuales de memoria; (4) las posiciones rotatorias usan tablas constantes con la forma `x * [cos, cos] + [x2, x1] * [-sin, sin]`; (5) `UNPACK` se sustituye por `SLICE` y `RESHAPE`, y la escala de cada capa se almacena a tamaño completo. La compilación se realizó con LiteRT 2.4.1 (plugin de Samsung con cambios) y Samsung Exynos AI LiteCore 1.3.0, en un único bloque con las 1.291 operaciones en NPU. El bloque NPU se coloca al principio del fichero porque la librería de Samsung maneja offsets de 32 bits. Las búsquedas de vocabulario se ejecutan fuera de la NPU.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica, recuperación y clustering.
- Ejecución íntegra del encoder en la NPU del Exynos 2600 (1.291 operaciones), con el runtime nativo `libenn_public_api_cpp.so` del dispositivo.
- Entradas de hasta 512 tokens; las más largas se rechazan en lugar de truncarse.
- Integración con `EmbeddingEngine` de LiteRT-LM 0.20.1 con `Backend.NPU` y `maxInputLength = 512`.
- No es un modelo generativo: no hay tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Soporte multilingüe: no disponible en la información proporcionada.
- Fidelidad numérica declarada: en PC, los vectores para tres textos reales presentaron una similitud coseno de al menos 0,9994 respecto al original, comparable a la variación del propio original ante perturbaciones de 0,00001 en la entrada.

## Casos de uso

- Búsqueda semántica en el dispositivo: indexar notas, correos o documentos locales y recuperar los más relevantes por similitud coseno sin enviar datos a la nube, aprovechando los 512 tokens de ventana por fragmento.
- Detección de duplicados y agrupamiento (clustering) de contenidos: generar embeddings de 768 dimensiones de titulares, mensajes o registros y agrupar por proximidad vectorial en el propio teléfono.
- Clasificación zero-shot de texto corto: comparar el embedding de una consulta con descripciones de categorías precalculadas para enrutar tickets, correos o formularios.
- Recomendación de contenido local: calcular embeddings de artículos o productos y sugerir elementos similares en aplicaciones de lectura o catálogos offline.
- RAG en el borde (edge RAG): usar el modelo como recuperador en un pipeline local junto a un LLM pequeño, reduciendo la latencia y la dependencia de red en asistentes móviles.
- Filtrado y moderación previa: calcular la similitud de mensajes frente a una lista de ejemplos etiquetados para marcar contenido sospechoso antes de procesarlo con un modelo mayor.
- Búsqueda por similitud en aplicaciones de accesibilidad: emparejar consultas dictadas o transcritas con entradas de una base de conocimiento local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad respecto al original en PC: similitud coseno ≥ 0,9994 en tres textos reales. No se han medido latencia ni throughput en un Exynos 2600 real.

## Requisitos de hardware

- NPU Samsung Exynos 2600 (código `E9965`) como destino de ejecución; el artefacto está compilado AOT para ese SoC y no es portable a otras NPU.
- Runtime: LiteRT-LM 0.20.1 con `EmbeddingEngine`, `Backend.NPU` y `maxInputLength = 512`, más la librería de despacho de Samsung y `libenn_public_api_cpp.so` del dispositivo.
- Almacenamiento: fichero `.litertlm` de 377 MB (el bloque compilado del encoder ocupa 302 MB), frente a 165 MB del original.
- VRAM/GPU: no aplica; no se documenta despliegue en GPU ni en PC para este artefacto (las comprobaciones de fidelidad se hicieron en PC, pero no se describe el entorno).
- No cabe ni está pensado para GPU de consumo (RTX 4090, etc.); el despliegue objetivo es un teléfono con Exynos 2600.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Estado |
|---|---|---|---|---|---|
| redenbacher/embeddinggemma-2-270m-litert-exynos2600 | 270M | 512 tokens | NPU Exynos 2600 (LiteRT-LM) | Apache 2.0 | No probado en dispositivo real |
| redenbacher/embeddinggemma-2-270m-litert-exynos2500 | 270M | 512 tokens | NPU Exynos 2500 (LiteRT-LM) | Apache 2.0 | Verificado en Galaxy Z Flip7 |
| litert-community/embeddinggemma-2-text-270m-litert-lm | 270M | No disponible | LiteRT-LM genérico (165 MB) | Apache 2.0 | Base de la conversión |
| google/embeddinggemma-2 | 270M | No disponible | Modelo original de Google | Apache 2.0 | Referencia de calidad |

## Limitaciones y advertencias

- **No probado en Exynos 2600**: el propio autor advierte de que el compilador de Samsung puede producir resultados numéricamente incorrectos sin emitir errores; recomienda comparar los vectores con los del modelo original antes de confiar en él.
- Entradas limitadas a 512 tokens; las más largas se rechazan, lo que obliga a trocear documentos.
- Artefacto específico de un SoC: no funciona en Exynos 2500 ni en otras NPU sin recompilación.
- Tamaño inflado (377 MB frente a 165 MB) por la compilación AOT y el reordenamiento del fichero.
- Sin datos sobre sesgos, idiomas soportados ni calidad de recuperación medidos para esta build.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí el riesgo de recuperaciones erróneas si los embeddings se degradan por la compilación.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de herramientas de Samsung (LiteRT, LiteCore, runtime del dispositivo) puede tener condiciones propias no detalladas aquí.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/embeddinggemma-2-270m-litert-exynos2600
- Build para Exynos 2500: https://huggingface.co/redenbacher/embeddinggemma-2-270m-litert-exynos2500
- Base LiteRT-LM: https://huggingface.co/litert-community/embeddinggemma-2-text-270m-litert-lm
- Modelo original de Google: https://huggingface.co/google/embeddinggemma-2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
