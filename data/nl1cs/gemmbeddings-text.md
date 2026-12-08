# nl1cs/gemmbeddings-text

## Resumen

Gemmbeddings-text es la variante de codificador de texto de Gemmbeddings, una conversión a Core ML del modelo multimodal de embeddings google/embeddinggemma-2, realizada por el desarrollador independiente nl1cs. El modelo transforma texto, imágenes y audio en un espacio vectorial común, pero esta ficha se centra en la parte de texto, que se distribuye de forma independiente para que una aplicación que solo necesite embeddings textuales descargue únicamente la carpeta raíz. Está pensado para ejecutarse en el Neural Engine de dispositivos Apple con iOS 18 o macOS 15 en adelante, lo que lo sitúa en el nicho de la inferencia local en el ecosistema Apple.

La propuesta de valor es la fidelidad respecto al original: el autor declara que todos los embeddings probados alcanzan una similitud coseno de 0,998 o superior frente al modelo fp32 de Google ejecutado con sentence-transformers. Para lograrlo, reescribió los grafos para hardware Apple y aplicó compresión selectiva de pesos: cuantización de 6 bits mediante tablas de búsqueda por cada 16 canales de salida en el codificador de texto, tabla de tokens en int8 con una escala por fila y tokenizador binario con deflate. El resultado es un paquete de unos 253 MB en disco para la instalación solo de texto.

El modelo es relevante para desarrolladores que quieran incorporar búsqueda semántica, similitud de frases o extracción de características en aplicaciones nativas de Apple sin depender de la nube, con latencias declaradas de 2,5 ms para una consulta de 64 tokens y 25 ms para un documento de 512 tokens en un Mac con chip M5. La licencia es Apache 2.0 y el repositorio acumula 176 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (base google/embeddinggemma-2), convertido a Core ML con grafos reescritos para Apple Neural Engine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 1152 tokens; funciones separadas para 64, 80, 144, 288, 512, 576, 768 y 1152 tokens; ventana deslizante bidireccional de 512 tokens para textos de más de 513 tokens |
| Tipos de cuantizacion | Pesos de 6 bits con tablas de búsqueda k-means por cada 16 canales de salida; tabla de tokens int8 con escala fp16 por fila; activaciones en fp16; tokenizador binario con deflate |
| Idiomas soportados | No declarados explícitamente; las pruebas de precisión incluyen alemán y japonés con emoji, además de inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage), tabla de tokens en formato binario propio (embeddings.q8), tokenizador binario (tokenizer.bin) |

## Arquitectura y entrenamiento

El modelo subyacente es google/embeddinggemma-2, un codificador de embeddings de la familia Gemma. Gemmbeddings no entrena desde cero: parte de los pesos de Google y reescribe los grafos computacionales para que se ejecuten en el Neural Engine de Apple. La innovación técnica principal reside en la compresión selectiva verificada contra el original en fp32: el codificador de texto usa tablas de búsqueda de 6 bits por cada 16 canales de salida, una aproximación con k-means que mantiene el peor embedding textual en 0,998 de coseno frente a fp32. El autor probó 4 bits y lo descartó porque los embeddings caían a 0,92–0,97 y el NDCG@10 en SciFact bajaba a 0,826.

La tabla de tokens se comprime a int8 con una escala fp16 independiente por cada una de las 262.144 filas, de modo que los tokens raros y los frecuentes conservan la misma precisión relativa (aproximadamente un 1 % de error por valor); la variante de 4 bits fue rechazada por degradar a 0,997. El tokenizador binario conserva exactamente el vocabulario y el orden de merges del tokenizer.json de Google, con identificadores idénticos en todas las pruebas. El rango de activaciones de cada entrada de normalización se midió sobre texto real para escalarlo de forma que los cuadrados queden lejos del límite de fp16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto para similitud de frases, búsqueda semántica y extracción de características.
- Codificación en un espacio compartido con imágenes y audio, lo que permite búsquedas cruzadas entre modalidades (texto con imagen, texto con audio).
- Funciones de tamaño fijo para 64, 80, 144, 288, 512, 576, 768 y 1152 tokens, con pesos compartidos en disco.
- Ventana deslizante bidireccional de 512 tokens para documentos de más de 513 tokens.
- Soporte multilingüe parcial verificado en pruebas: consultas y documentos en inglés, alemán y japonés con emoji.
- Búsqueda de código: el autor incluye code search entre los casos de prueba de precisión.
- Ejecución en el Neural Engine de Apple, sin necesidad de GPU dedicada ni de conexión a la nube.
- No se menciona soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica local en aplicaciones iOS y macOS: el modelo indexa documentos y consultas en el Neural Engine con 25 ms por documento de 512 tokens, lo que permite búsqueda instantánea sin enviar datos a servidores externos.
- Similitud de frases y deduplicación de contenido: con embeddings de 0,998 de fidelidad respecto al original, se puede agrupar o deduplicar textos en pipelines de curación de datos ejecutados en un Mac.
- Búsqueda de código en editores y herramientas de desarrollo: el autor valida explícitamente code search, de modo que el modelo sirve para indexar fragmentos de código y recuperarlos por descripción en lenguaje natural.
- Clasificación y enrutamiento de tickets de soporte: los embeddings permiten agrupar consultas por tema y dirigirlas al equipo adecuado, con la ventaja de que el procesamiento ocurre en el dispositivo y cumple requisitos de privacidad.
- Recuperación aumentada (RAG) en aplicaciones nativas de Apple: el codificador de texto alimenta un índice vectorial local para recuperar contexto antes de pasarlo a un LLM, con la ventana de 1152 tokens para documentos largos.
- Búsqueda multimodal en aplicaciones de fotos o notas de voz: al compartir espacio con los codificadores de imagen y audio, una consulta textual puede recuperar imágenes o clips de hasta 30 segundos.
- Filtrado y moderación de contenido en el dispositivo: la comparación de embeddings contra patrones conocidos permite detectar contenido similar sin salir del dispositivo.

## Benchmarks y rendimiento

Precisión frente a sentence-transformers con el modelo fp32 de Google, medida con la librería Swift en un Mac M5:

| Entrada | Casos | Peor coseno |
|---|---|---|
| Texto (consultas, documentos, búsqueda de código, alemán, japonés con emoji, documento de 966 tokens) | 11 | 0,9981 |
| Imágenes (foto, factura escaneada, vertical, horizontal, pequeña; todos los niveles de detalle) | 16 | 0,9982 |
| Texto con una imagen | 1 | 0,9983 |
| Audio (clips de voz de 4, 6 y 12 s) | 3 | 0,9985 |
| Texto con un clip de audio | 1 | 0,9983 |

Benchmarks de recuperación, un texto por llamada a 512 tokens en el Neural Engine:

| Modelo | SciFact NDCG@10 | STS-B Spearman |
|---|---|---|
| Modelo de Google, conversión Core ML fp16 (FluidInference) | 0,8543 | 0,8750 |
| Esta versión | 0,8490 | 0,8741 |
| Esta versión con tabla de tokens de 16 bits en lugar de 8 bits | 0,8516 | 0,8741 |

El autor señala que la diferencia en SciFact entre las tablas de 8 y 16 bits proviene de 3 de 300 consultas en las que dos resultados vecinos intercambian posiciones, y que una tabla de 6 bits obtuvo 0,8514, por encima de la de 8 bits, lo que indica que estas diferencias están dentro del ruido de desempate.

Velocidad en un Mac M5 a través de la librería Swift:

| Operación | Tiempo |
|---|---|
| Consulta de búsqueda (64 tokens) | 2,5 ms |
| Documento de 512 tokens | 25 ms |
| Imagen a 70 / 280 / 1120 tokens | 25 / 107 / 720 ms |
| Clip de audio de 30 s | 113 ms (unos 110 ms por clip en lotes) |

## Requisitos de hardware

- Dirigido al Neural Engine de Apple; requiere iOS 18 o macOS 15 en adelante.
- Instalación solo de texto: 253 MB de descarga y aproximadamente 253 MB en disco; la librería Swift compila cada paquete en el dispositivo y luego lo elimina.
- Instalación completa con imagen y audio: 740 MB de descarga y aproximadamente 740 MB en disco.
- No requiere GPU dedicada; el codificador de texto se ejecuta en el Neural Engine y el de imagen en la GPU del chip Apple.
- No se documentan requisitos para GPUs NVIDIA (A100, H100, RTX 4090) ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el formato Core ML es específico del ecosistema Apple.
- Latencias medidas en un Mac M5: 2,5 ms para consultas de 64 tokens y 25 ms para documentos de 512 tokens; el rendimiento en otros chips Apple no se detalla.
- El despliegue se realiza mediante la librería Swift ntna141/Gemmbeddings, que compila los paquetes en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemmbeddings-text (este) | no disponible | 1152 tokens | Apache 2.0 | Core ML para Apple | Compresión 6 bits e int8 verificada; SciFact 0,8490; STS-B 0,8741 |
| google/embeddinggemma-2 (fp32) | no disponible | no disponible | no disponible en la información | Hugging Face | Referencia de precisión; coseno 0,998 frente a esta versión |
| Conversión Core ML fp16 de FluidInference | no disponible | no disponible | no disponible en la información | Core ML | SciFact 0,8543; STS-B 0,8750; sin compresión de tabla de tokens |

No se dispone de datos sobre otros modelos de embeddings comparables (por ejemplo, de la familia E5 o BGE) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base google/embeddinggemma-2 puede tener condiciones adicionales que conviene verificar antes de un uso comercial.
- La ficha no declara la lista completa de idiomas soportados; las pruebas cubren inglés, alemán y japonés, por lo que el rendimiento en otras lenguas es incierto.
- La ventana máxima es de 1152 tokens; los textos más largos requieren la ventana deslizante de 512 tokens, lo que puede perder contexto global.
- La cuantización de 6 bits e int8 introduce diferencias medibles: el SciFact baja de 0,8543 a 0,8490 respecto a la conversión fp16 de referencia.
- El modelo está atado al ecosistema Apple (Core ML, Neural Engine, iOS 18/macOS 15); no es portable a otras plataformas sin reconversión.
- La versión actual rompe compatibilidad con la revisión anterior: el código escrito para la revisión previa no puede leer este paquete.
- El autor reconoce que las diferencias de benchmark entre variantes de cuantización están dentro del ruido de desempate, por lo que las comparaciones de terceros de milésimas pueden no ser significativas.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica al ser un modelo de embeddings), pero los sesgos del corpus de entrenamiento del modelo base pueden propagarse a los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nl1cs/gemmbeddings-text
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Librería Swift: https://github.com/ntna141/Gemmbeddings
