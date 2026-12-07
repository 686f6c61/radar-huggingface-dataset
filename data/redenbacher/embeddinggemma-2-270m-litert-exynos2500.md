# redenbacher/embeddinggemma-2-270m-litert-exynos2500

## Resumen

EmbeddingGemma 2 (270M, text) para la NPU del Exynos 2500 es una conversión del modelo de embeddings de Google `google/embeddinggemma-2`, empaquetado en formato LiteRT-LM y compilado *ahead of time* para la unidad de procesamiento neuronal (NPU) del SoC Samsung Exynos 2500 (identificador E9955). Lo publica el usuario redenbacher a partir del artefacto intermedio de litert-community, y su función es la extracción de características: convertir texto en vectores densos de 768 dimensiones utilizables para búsqueda semántica, clustering o recuperación aumentada.

El modelo resuelve un problema muy concreto: ejecutar un encoder de embeddings de calidad en el propio dispositivo móvil, sin depender de la nube, aprovechando la NPU en lugar de la CPU o la GPU. Para ello se modificó el grafo del encoder original (máscara de padding, posiciones rotatorias, operadores `UNPACK`) de modo que el compilador de Samsung pudiera ejecutarlo de forma determinista y numéricamente fiel. Según el autor, la similitud coseno entre los vectores del modelo modificado en PC y los del original es de al menos 0,9993 en tres textos de prueba.

La relevancia actual es la de un ejemplo de despliegue de IA generativa en silicio móvil: un encoder pequeño (270M parámetros, contexto de 512 tokens) compilado para una NPU comercial, con métricas de latencia reales medidas en un Galaxy Z Flip7. No es un modelo de propósito general ni un LLM conversacional, sino un componente de infraestructura para pipelines de recuperación en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (EmbeddingGemma 2), compilado como bloque LiteRT-LM para NPU |
| Parametros totales | 270M (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; las secuencias más largas se rechazan |
| Tipos de cuantizacion | no disponible (el artefacto es un binario compilado, no pesos cuantizables por el usuario) |
| Idiomas soportados | no disponible en la información proporcionada (las pruebas del autor usan textos en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM compilado para NPU Exynos 2500; no safetensors ni GGUF) |
| Dimension de los embeddings | 768 |
| Tamano del repositorio | 0,4 GB (archivo compilado de 386 MB frente a 165 MB del original; el encoder compilado ocupa 311 MB) |
| Hardware objetivo | NPU Samsung Exynos 2500 (E9955) |
| Toolchain | LiteRT 2.4.1 con plugin del compilador de Samsung (modificado) y Samsung Exynos AI LiteCore 1.3.0 |
| Runtime | LiteRT-LM 0.20.1, `EmbeddingEngine`, `Backend.NPU`, `maxInputLength = 512` |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer de 270M parámetros orientado a generar embeddings de texto, del que se conserva únicamente la variante de 512 tokens, con los pesos en la misma sección del archivo. La conversión no reentrena el modelo: modifica el grafo para que sea compatible con la NPU y numéricamente estable. Los cambios documentados son cuatro: la máscara de padding se calcula con multiplicación y suma en lugar de `NOT_EQUAL` y `LOGICAL_NOT`, y su producto externo con `BATCH_MATMUL` (como `MUL` estirado provocaba resultados no deterministas entre ejecuciones); las posiciones rotatorias usan tablas constantes con la forma `x * [cos, cos] + [x2, x1] * [-sin, sin]` para evitar que el compilador devolviera el mismo producto para ambas mitades; y `UNPACK` se sustituye por `SLICE` y `RESHAPE`, almacenando la escala de cada capa a tamaño completo.

La compilación se realizó con LiteRT 2.4.1 y su plugin de Samsung, junto con Exynos AI LiteCore 1.3.0, generando un único bloque con la parte de NPU al principio del archivo (la librería de Samsung maneja los offsets en 32 bits). Las búsquedas de vocabulario se ejecutan fuera de la NPU. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, la composición de datos ni si hubo RLHF o DPO; esos detalles corresponden a la model card de `google/embeddinggemma-2`, no incluida en la información disponible.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica y recuperación de información.
- Procesamiento de entradas de hasta 512 tokens; las secuencias más largas son rechazadas de forma explícita.
- Ejecución en la NPU del Exynos 2500 mediante LiteRT-LM, con las búsquedas de vocabulario en CPU.
- Similitud coseno respecto al modelo original en PC de al menos 0,9993 en las pruebas del autor, y mediana de 0,999 sobre 3.456 textos en inglés.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No dispone de capacidades de visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: indexar notas, correos o mensajes del usuario en el dispositivo y recuperar por significado sin enviar datos a la nube, aprovechando la NPU para no consumir batería en CPU.
- Recuperación aumentada (RAG) en el dispositivo: generar embeddings de fragmentos de documentos y de la consulta del usuario para alimentar un pequeño LLM local, con la ventaja de privacidad y de latencia de 0,24 s por texto medida en el Galaxy Z Flip7.
- Asistentes de reuniones y transcripciones: el autor validó el modelo con pasajes de transcripciones de reuniones y preguntas sobre ellas, un escenario realista para resumir o consultar actas sin salir del teléfono.
- Deduplicación y clustering de contenido: agrupar noticias, tickets de soporte o reseñas por similitud vectorial en el propio dispositivo antes de sincronizar con un servidor.
- Filtrado y clasificación previa en pipelines de moderación: calcular embeddings de mensajes entrantes y compararlos con prototipos de categorías para un triaje rápido en el borde.
- Sistemas de recomendación ligeros: representar ítems y preferencias del usuario como vectores y calcular similitudes en local para recomendaciones sensibles a la privacidad.
- Prototipado de despliegue en NPU: servir como referencia técnica para equipos que quieran compilar sus propios encoders con LiteRT-LM y el compilador de Samsung para el Exynos 2500.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Latencia por texto (Galaxy Z Flip7, Exynos 2500, 3.456 textos en inglés) | 0,24 s por texto |
| Similitud coseno mediana frente al original en PC | 0,999 |
| Similitud coseno en PC frente al original (3 textos de prueba) | ≥ 0,9993 |
| Recall@5 en búsqueda de respuestas (183 preguntas) | 57 % (modelo original en PC: 58 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible; el modelo es un encoder y esas métricas no aplican directamente.

## Requisitos de hardware

- Hardware obligatorio: NPU del Samsung Exynos 2500 (E9955); no funciona en otras NPU ni en GPU/CPU genéricas con este artefacto.
- Espacio en disco: 386 MB para el archivo compilado (311 MB corresponden al encoder compilado).
- Memoria: no disponible; el modelo está pensado para ejecutarse en un teléfono con el runtime de Samsung (`libenn_public_api_cpp.so`).
- No cabe ni está pensado para GPU de consumo (RTX 4090, etc.); para inferencia en PC debe usarse el modelo original `google/embeddinggemma-2` o el artefacto LiteRT-LM sin compilar de litert-community.
- Despliegue: LiteRT-LM 0.20.1 con `EmbeddingEngine`, `Backend.NPU` y `maxInputLength = 512`, a través de la librería de dispatch de Samsung.
- Throughput estimado: aproximadamente 4 textos por segundo en el dispositivo de prueba (0,24 s por texto), con las búsquedas de vocabulario fuera de la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/embeddinggemma-2-270m-litert-exynos2500 | 270M | 512 tokens | `.litertlm` para NPU Exynos 2500 | Apache 2.0 | Hugging Face, 0 descargas |
| google/embeddinggemma-2 | 270M | no disponible en la información | safetensors (presumiblemente) | Apache 2.0 | Hugging Face (modelo base) |
| litert-community/embeddinggemma-2-text-270m-litert-lm | 270M | 512 tokens | `.litertlm` sin compilar | Apache 2.0 | Hugging Face |

La comparación con otros encoders de tamaño similar (por ejemplo, familias de embeddings de 300M o menos) no está disponible en la información proporcionada. La diferencia clave frente a los dos artefactos anteriores es la compilación específica para la NPU del Exynos 2500 y las modificaciones de grafo que la hacen viable.

## Limitaciones y advertencias

- Dependencia total del hardware: el artefacto solo se ejecuta en la NPU del Exynos 2500; no es portable a otros SoC, GPU o CPU.
- Ventana de contexto fija de 512 tokens; las entradas más largas se rechazan sin truncado automático, lo que exige segmentar los documentos en el pipeline.
- El autor solo documenta evaluaciones con textos en inglés; el comportamiento en castellano u otros idiomas no está verificado.
- El archivo compilado es más del doble de grande que el original (386 MB frente a 165 MB), lo que afecta al tamaño de la aplicación.
- La fidelidad numérica se midió con tres textos en PC y con la mediana sobre 3.456 textos en el dispositivo; no hay una evaluación exhaustiva de sesgos ni de robustez.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperaciones incorrectas: el recall@5 del 57 % implica que en el 43 % de las consultas la respuesta correcta no está entre los cinco primeros resultados.
- La licencia Apache 2.0 permite uso comercial, pero la compilación depende de componentes de Samsung (LiteCore, runtime NPU) cuyos términos de uso deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni soporte más allá de la model card del autor.
- El modelo base es `google/embeddinggemma-2`; cualquier limitación de sesgo o cobertura lingüística de ese modelo se hereda aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/embeddinggemma-2-270m-litert-exynos2500
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Artefacto LiteRT-LM de origen: https://huggingface.co/litert-community/embeddinggemma-2-text-270m-litert-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- LiteRT-LM: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
