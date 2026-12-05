# nl1cs/gemmbeddings-text

## Resumen

Gemmbeddings-text es la variante de codificador de texto de Gemmbeddings, una conversión a Core ML del modelo multimodal de embeddings `google/embeddinggemma-2`. El autor, nl1cs, ha reescrito los grafos de cómputo para aprovechar el Apple Neural Engine y ha comprimido parte de los pesos, manteniendo una similitud coseno de al menos 0.998 frente al modelo original de Google en precisión fp32. El resultado es un paquete ligero (114 MB para el codificador de texto más 135 MB de tabla de tokens y 3.9 MB de tokenizador) que se ejecuta de forma nativa en iOS 18 y macOS 15 o superior.

El modelo resuelve la necesidad de generar embeddings de texto de alta calidad en el dispositivo, sin depender de la nube ni de frameworks de Python. Al estar empaquetado como `.mlpackage`, se integra directamente en aplicaciones Swift y aprovecha la aceleración por hardware de Apple. La relevancia actual radica en que permite búsqueda semántica, similitud de frases y recuperación de información completamente offline en dispositivos Apple, con latencias de milisegundos.

El repositorio completo incluye también codificadores de imagen y audio que proyectan sus entradas al mismo espacio de embeddings, aunque esta ficha se centra en la parte de texto, que es la que se instala de forma independiente. El modelo base es Gemma, un transformer denso, del que no se detallan el número de parámetros ni la longitud de contexto original en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/embeddinggemma-2), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1152 tokens (funciones de 64, 80, 144, 288, 512, 576, 768 y 1152 tokens); ventana deslizante bidireccional de 512 tokens para textos de más de 513 tokens |
| Tipos de cuantizacion | Pesos del codificador de texto a 6 bits (tablas de búsqueda por 16 canales de salida, k-means); tabla de tokens int8 con escala por fila; activaciones en fp16 |
| Idiomas soportados | No especificados oficialmente; probado con inglés, alemán y japonés (con emoji) en las pruebas de precisión |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`), tabla de tokens en formato propietario `embeddings.q8`, tokenizador binario `tokenizer.bin` (deflate) |

## Arquitectura y entrenamiento

El modelo es una conversión del transformer denso `google/embeddinggemma-2` a Core ML, no un entrenamiento nuevo. El autor ha reescrito los grafos para el Apple Neural Engine y ha aplicado compresión selectiva: los pesos del codificador de texto se cuantizan a 6 bits mediante tablas de búsqueda por cada 16 canales de salida generadas con k-means. Se probó cuantización a 4 bits y se descartó porque los embeddings caían a coseno 0.92–0.97 y el NDCG@10 en SciFact bajaba a 0.826. Las activaciones se mantienen en fp16, con rangos medidos sobre texto, imagen y audio reales para evitar desbordamiento.

La tabla de tokens (262.144 filas de 512 dimensiones) se almacena en int8 con una escala fp16 por fila, lo que mantiene un error de aproximadamente el 1 % por valor y un coseno de al menos 0.99984 respecto a la tabla de 16 bits. El tokenizador binario conserva exactamente el vocabulario y el orden de merges de `tokenizer.json` de Google, con identificadores idénticos en todas las pruebas. No se detalla en la información disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto para similitud semántica y sentence-similarity.
- Recuperación de información y búsqueda semántica (evaluado en SciFact y STS-B).
- Codificación de consultas cortas (64 tokens) y documentos largos (hasta 1152 tokens).
- Ventana deslizante bidireccional de 512 tokens para textos que superan los 513 tokens.
- Soporte multilingüe probado en inglés, alemán y japonés con emoji.
- Búsqueda de código (code search) validada en las pruebas de precisión.
- Proyección de texto, imagen y audio al mismo espacio de embeddings cuando se instalan los módulos opcionales.
- Ejecución en el dispositivo mediante el Apple Neural Engine, sin necesidad de red.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento, ya que es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica local en aplicaciones iOS y macOS: el codificador genera embeddings de consultas en 2,5 ms y de documentos de 512 tokens en 25 ms en un M5, lo que permite indexar y consultar contenido sin conexión.
- Similitud de frases y deduplicación de contenido: con embeddings de coseno 0.998 frente al modelo fp32, se pueden agrupar documentos o detectar duplicados en bases de datos locales con alta fidelidad.
- Recuperación aumentada en el dispositivo (RAG offline): al ejecutarse en el Neural Engine y ocupar 253 MB en disco, se integra en apps que necesitan recuperar pasajes de documentos privados sin enviar datos a la nube.
- Búsqueda de código en editores y herramientas de desarrollo: las pruebas incluyen code search, y la ventana de hasta 1152 tokens permite indexar fragmentos de código completos.
- Clasificación y filtrado de contenido multilingüe: el soporte probado de alemán y japonés con emoji permite construir clasificadores de texto por similitud en aplicaciones internacionales.
- Búsqueda multimodal cuando se instalan los módulos de imagen y audio: un mismo espacio de embeddings permite buscar una foto o un clip de audio mediante una consulta de texto, con latencias de 25 a 720 ms por imagen según el nivel de detalle.
- Procesamiento de audio para transcripción semántica: clips de hasta 30 s se codifican en 113 ms, útil para indexar notas de voz o reuniones en el dispositivo.

## Benchmarks y rendimiento

| Métrica | Modelo de Google en fp16 Core ML (FluidInference) | Esta release | Esta release con tabla de tokens de 16 bits |
|---|---|---|---|
| SciFact NDCG@10 | 0.8543 | 0.8490 | 0.8516 |
| STS-B Spearman | 0.8750 | 0.8741 | 0.8741 |

Precisión frente a fp32 (coseno mínimo, medido con la librería Swift en un Mac M5):

| Entrada | Casos | Peor coseno |
|---|---|---|
| Texto (consultas, documentos, code search, alemán, japonés con emoji, documento de 966 tokens) | 11 | 0.9981 |
| Imagen | 16 | 0.9982 |
| Texto con imagen | 1 | 0.9983 |
| Audio | 3 | 0.9985 |
| Texto con audio | 1 | 0.9983 |

Velocidad en Mac M5 a través de la librería Swift:

| Operación | Tiempo |
|---|---|
| Consulta de búsqueda (64 tokens) | 2,5 ms |
| Documento de 512 tokens | 25 ms |
| Imagen de 70 / 280 / 1120 tokens | 25 / 107 / 720 ms |
| Clip de audio de 30 s | 113 ms (unos 110 ms por clip en lotes) |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en el Apple Neural Engine y en memoria unificada de los chips Apple.
- Espacio en disco: 253 MB para la instalación solo de texto (114 MB del codificador, 135 MB de tabla de tokens y 3,9 MB de tokenizador); 740 MB con imagen y audio.
- Hardware recomendado: chips Apple con Neural Engine, es decir, iOS 18 o macOS 15 en adelante. Las pruebas se realizaron en un Mac con chip M5.
- No cabe en GPU de consumo tipo NVIDIA ni en entornos x86 convencionales, ya que el formato es Core ML y está optimizado para hardware Apple.
- Despliegue: la librería Swift compila cada `.mlpackage` en el dispositivo y luego lo elimina, por lo que el coste en disco equivale al tamaño de la descarga.
- Latencia y throughput: consultas de 2,5 ms y documentos de 512 tokens de 25 ms en M5; el throughput en lotes no se detalla, aunque para audio se indica aproximadamente 110 ms por clip en lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Gemmbeddings-text (esta release) | no disponible | 1152 tokens | Apache 2.0 | Core ML / Apple | SciFact 0.8490, STS-B 0.8741 |
| google/embeddinggemma-2 (fp32 original) | no disponible | no disponible | Apache 2.0 | Python / sentence-transformers | Referencia de precisión; el coseno de esta release es ≥ 0.998 |
| Conversión fp16 Core ML de FluidInference | no disponible | no disponible | no disponible | Core ML / Apple | SciFact 0.8543, STS-B 0.8750 |

No se dispone de datos de otros modelos de embeddings comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está limitado a la plataforma Apple (iOS 18 / macOS 15 o superior) y al formato Core ML; no es portable a otros entornos sin reconversión.
- La cuantización a 6 bits introduce una pérdida mínima pero medible: el peor coseno frente a fp32 es 0.9981 en texto, y SciFact baja de 0.8543 a 0.8490 respecto a la conversión fp16 de referencia.
- La tabla de tokens en int8 reduce ligeramente el NDCG@10 en SciFact (0.8490 frente a 0.8516 con 16 bits), aunque el autor atribuye la diferencia a ruido en el desempate de resultados.
- Los idiomas soportados no están declarados oficialmente; las pruebas cubren inglés, alemán y japonés, por lo que el rendimiento en otras lenguas no está garantizado.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La versión actual es incompatible con la revisión anterior (`05268f234afb1fa843177168786b924bcfab4774`): el código escrito para aquella no puede leer esta.
- Aunque la licencia es Apache 2.0, se recomienda revisar el archivo `LICENSE` del repositorio y las condiciones del modelo base `google/embeddinggemma-2` para uso comercial.
- No se han publicado datos sobre sesgos ni sobre tasas de alucinación, dado que no es un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nl1cs/gemmbeddings-text
- Modelo base: https://huggingface.co/google/embeddinggemma-2
