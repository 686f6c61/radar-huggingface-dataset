# staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin es una cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario staccs. Se trata de un artefacto GGUF de 3,5 bits por peso (15,51 GB) diseñado específicamente para ejecutar un modelo MoE de 35.900 millones de parámetros totales en tarjetas gráficas de 12 GB de VRAM de la generación Ampere (RTX 3060 12 GB, RTX 3080 12 GB, RTX 3080 Ti 12 GB), manteniendo una ventana de contexto de 262.144 tokens.

La particularidad técnica del artefacto es que no funciona con llama.cpp estándar: requiere el fork llamAmpere v0.8.1 o superior, que implementa formatos de cuantización propios (AI6.5NL, AmpInt+) y una caché automática de expertos en VRAM que mantiene los expertos enrutados en RAM del sistema mientras el resto de pesos reside en la GPU. Además, el modelo depende de una tabla de embeddings N-gram externa de 20.000 millones de parámetros por capa, descargada por separado y servida bajo demanda desde SSD.

La model card del autor mezcla la descripción técnica de la cuantización con un conjunto de afirmaciones sobre "circuitos de consenso" (SHA-256, QWork/1) y un "shard" de garantía en Lean 4 que, según el texto, se incluirían por defecto en los pesos. Estas afirmaciones no están verificadas ni son estándar en el ecosistema de modelos abiertos, por lo que deben tratarse con cautela. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabecera MTP integrada y tabla de embeddings N-gram por capa |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) en configuración de 12 GB VRAM; hasta 1M en tarjetas de 24 GB según la model card |
| Tipos de cuantizacion | GGUF 3,5 bpw (AI6.5NL para atención, expertos compartidos y cabeza de salida; AmpInt+ 3-bit para los 120 tensores de expertos enrutados; Q8_0 para embeddings y hyper-connections; BF16 para normas y gates) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llamAmpere v0.8.1+, no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica el sufijo A3B. La model card de esta cuantización menciona una cabecera MTP (multi-token prediction) integrada en el mismo archivo de pesos y una tabla de embeddings N-gram externa de 20.000 millones de parámetros repartida por capa, que se descarga como artefacto independiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento, ya que la model card proporcionada se centra exclusivamente en la cuantización. La innovación técnica destacable de este artefacto es el layout de cuantización mixta: atención y expertos compartidos en 6,5 y 5 bits, los 120 tensores de expertos enrutados en 3 bits con ponderación de Hessian, y caché KV de 4 bits en formato SJ-KVaRN, lo que permite mantener contexto de 256K dentro de un presupuesto de 11.264 MiB de VRAM.

Las afirmaciones de la model card sobre "circuitos de consenso" SHA-256, QWork/1 y un shard de garantía en Lean 4 v4.36.0 con nanoda 0.4.17 no se corresponden con componentes estándar de un modelo de lenguaje y no están verificadas de forma independiente. La propia model card indica "cero ajuste fino, cero pesos de verificador aprendidos", lo que sugiere que se trata de metadatos o shards auxiliares empaquetados junto al modelo, no de capacidades aprendidas.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado image-text-to-text (capacidad multimodal según el tag del repositorio).
- Razonamiento y matemáticas: el modelo base Qwen4 está orientado a tareas de razonamiento, aunque no se aportan resultados concretos en la información disponible.
- Generación de código: presumible por la familia Qwen, sin datos específicos en la model card.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: los idiomas no están declarados en el repositorio.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explícito.
- Capacidad multimodal (image-text-to-text): declarada en el pipeline tag del repositorio, sin detalles sobre resolución, número de imágenes o arquitectura del encoder visual.

## Casos de uso

- Inferencia local en GPU de 12 GB: el caso de uso principal del artefacto es ejecutar un MoE de 35,9B en tarjetas Ampere de 12 GB (RTX 3060, 3080, 3080 Ti) manteniendo 256K de contexto, algo imposible con cuantizaciones GGUF convencionales de este tamaño.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y caché KV de 4 bits, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada, siempre que el usuario acepte la latencia de prefill en GPU.
- Asistentes conversacionales con memoria extensa: la ventana de 256K permite mantener historiales de conversación muy largos sin truncado, útil en atención al cliente o tutoría técnica.
- Análisis de imágenes y texto combinados: el pipeline image-text-to-text sugiere uso en tareas de descripción de imágenes, OCR asistido o respuesta a preguntas sobre capturas, aunque no hay detalles sobre el encoder visual.
- Experimentación con cuantización extrema: el layout mixto (3 bits en expertos, 6,5 bits en atención) sirve como banco de pruebas para estudiar la degradación de calidad en MoE con cuantización agresiva.
- Despliegue en estaciones de trabajo con VRAM limitada: al mantener los expertos en RAM del sistema y usar caché automática en VRAM, encaja en equipos con 32-64 GB de RAM y una GPU de 12 GB, sin necesidad de A100 o H100.
- Investigación sobre verificación formal: si los shards Lean 4 mencionados existen realmente, podrían usarse para experimentar con trazabilidad de afirmaciones, aunque su naturaleza no está verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de calidad de cuantización relativas a la tabla N-gram: la variante de 8 bits iguala la tabla BF16 con una diferencia de 0,0003 KLD; la de 5 bits queda en 0,0002 KLD; y la de 4 bits añade entre 0,0004 y 0,0008 KLD. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: 11.264 MiB (aproximadamente 11 GB) en configuración de 12 GB, con unos 6,7 GB libres para la caché de expertos en VRAM tras reservar pesos no-expertos (~1,9 GiB), caché KV de 256K en 4 bits (~1,3 GiB) y buffers de cómputo.
- GPU recomendadas: RTX 3060 12 GB, RTX 3080 12 GB, RTX 3080 Ti 12 GB (Ampere). En tarjetas de 24 GB se puede ejecutar con contexto completo de hasta 1M según la model card.
- RAM del sistema: al menos el tamaño del archivo del modelo (15,51 GB) en RAM libre, ya que los expertos enrutados residen en memoria del sistema.
- Almacenamiento: el archivo GGUF principal ocupa 15,51 GB; la tabla N-gram externa añade 21,76 GB (8 bits), 15,36 GB (5 bits) o 11,52 GB (4 bits). Total entre 27 y 37 GB de disco.
- Despliegue: exclusivamente mediante llamAmpere v0.8.1+ (Linux y Windows) con `llama-server`. No funciona en llama.cpp estándar, vLLM, SGLang, Ollama ni TGI.
- Latencias y throughput: no disponibles. La model card no aporta tokens por segundo ni tiempos de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-12GB-3.5bpw (este) | 35,9B totales / 3B activos | 256K (12 GB) / 1M (24 GB) | GGUF llamAmpere | Apache 2.0 | Comunitaria, requiere fork |
| Qwen4-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Oficial en Hugging Face |
| Cuantizaciones GGUF estándar de Qwen4-35B-A3B | 35,9B totales / 3B activos | limitada por VRAM disponible | GGUF llama.cpp | Apache 2.0 | Amplia, pero no cabe en 12 GB con contexto largo |

La comparativa se limita al modelo base y a cuantizaciones estándar porque no se dispone de datos de rendimiento de alternativas en la información proporcionada. La ventaja diferencial de este artefacto es la combinación de 12 GB de VRAM y 256K de contexto, que las cuantizaciones GGUF convencionales no ofrecen para un MoE de este tamaño.

## Limitaciones y advertencias

- Dependencia de un fork no estándar: requiere llamAmpere v0.8.1+, lo que limita la portabilidad y la integración con herramientas del ecosistema (vLLM, SGLang, TGI, Ollama).
- Dependencia de una tabla N-gram externa de hasta 21,76 GB que debe descargarse aparte y servirse desde SSD; sin ella el modelo no funciona correctamente.
- Naturaleza comunitaria del artefacto: publicado por un usuario individual (staccs), con 0 descargas y 0 likes en el momento de la consulta, sin validación independiente.
- Afirmaciones no verificadas: la model card incluye referencias a "circuitos de consenso" SHA-256, QWork/1 y un shard Lean 4 que no son componentes estándar de un modelo de lenguaje y no están respaldados por documentación técnica independiente.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan datos de evaluación que permitan cuantificarlo.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingüe sin información del modelo base.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del fork llamAmpere y de la tabla N-gram externa debe verificarse por separado.
- Contexto efectivo: aunque se declaran 256K tokens, la calidad en ventanas tan largas no está evaluada y depende de la cuantización de la caché KV a 4 bits.
- Rendimiento real desconocido: no hay benchmarks ni mediciones de throughput publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram externa: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
