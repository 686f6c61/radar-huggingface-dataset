# Privoid-ai/Privoid-Potion-Hindi-8M

## Resumen

Privoid-Potion-Hindi-8M es un modelo de embeddings estáticos (static embeddings) para hindi e inglés, incluido hindi romanizado (hinglish), desarrollado por Privoid-ai y publicado bajo licencia Apache 2.0. Se construye destilando el modelo denso `intfloat/multilingual-e5-small` mediante la técnica model2vec, que sustituye el transformer completo por una tabla de embeddings de 32.000 tokens por 256 dimensiones (8,19 M de parámetros). No se ejecuta ningún transformer en inferencia: cada texto se codifica con una media ponderada de vectores precalculados.

El modelo resuelve una necesidad concreta de RAG y búsqueda semántica en contextos de recursos limitados: ofrece recuperación cross-lingual hindi-inglés con un peso de 7,81 MB en int8 y 15,63 MB en fp16, apto para CPU, navegador (transformers.js) y dispositivos edge. En los benchmarks declarados por el autor supera al modelo profesor en recuperación hi-en sobre opus-100 (MRR@10 de 0,905 frente a 0,851) y funciona a más de 11.000 frases por segundo en CPU, dos órdenes de magnitud por encima del transformer original.

Su relevancia actual radica en que demuestra que la destilación estática puede mantener calidad multilingüe competitiva en un espacio de 256 dimensiones y menos de 8 MB, lo que habilita búsqueda semántica privada en cliente sin GPU ni servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec, destilado de un transformer; sin capas de atención en inferencia) |
| Parametros totales | 8.192.000 (32.000 tokens de vocabulario x 256 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings estáticos sin ventana de atención; depende del tokenizador y de la agregación de vectores) |
| Tipos de cuantizacion | fp16 (model2vec, 15,63 MB) e int8 ONNX (7,81 MB) |
| Idiomas soportados | Inglés (en) e hindi (hi), incluido hindi romanizado (hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), tokenizer.json; compatible con model2vec y sentence-transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura model2vec: una tabla de embeddings estáticos de 32.000 entradas y 256 dimensiones que se agrega por media ponderada de tokens para producir el vector de frase. No hay capas de self-attention ni feed-forward en tiempo de inferencia, por lo que el coste de codificación es prácticamente lineal con el número de tokens y no requiere GPU.

Se obtiene por destilación del modelo profesor `intfloat/multilingual-e5-small` (transformer denso de la familia E5 multilingüe). El autor indica que los pares de entrenamiento provienen de fuentes de traducción y recuperación (opus-100, `findnitai/english-to-hinglish`, entre otras), con un protocolo de limpieza estricto: los pares de test se separaron por hash antes del entrenamiento, se usó el split oficial de test de OPUS-100 y se eliminaron 3.013 pares de entrenamiento cuyo texto aparecía en cualquier conjunto de test o en SIB-200. El profesor y las líneas base se evalúan en modo zero-shot, mientras que este modelo ha visto otros pares de las mismas fuentes. No se detalla el número total de tokens de entrenamiento ni si hubo fases de ajuste adicionales.

## Capacidades

- Generación de embeddings de frase para similitud semántica y recuperación de información.
- Recuperación cross-lingual hindi-inglés: una consulta en inglés puede recuperar documentos en hindi y viceversa.
- Manejo de hindi romanizado (hinglish), útil para consultas informales de usuarios.
- Extracción de características (feature-extraction) para clasificación posterior con sondas lineales.
- Compatible con sentence-transformers, model2vec, ONNX Runtime y transformers.js.
- Integrable como modelo de embeddings en pipelines RAG (LangChain, LlamaIndex, Chroma, Qdrant).
- Ejecución en CPU y edge sin dependencia de PyTorch en la ruta ONNX.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un codificador de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones de atención al cliente en hindi e inglés: el modelo permite indexar FAQ y documentación en hindi y recuperar la respuesta correcta ante consultas en inglés o hinglish, con un coste de almacenamiento de 7,81 MB por instancia y más de 11.000 frases por segundo en CPU.
- RAG en dispositivos edge o navegador: al caber en 7,81 MB (int8 ONNX) y ejecutarse con transformers.js u ONNX Runtime sin PyTorch, se puede desplegar la fase de recuperación íntegramente en cliente, manteniendo los datos del usuario en el dispositivo.
- Deduplicación y agrupación de corpus bilingües: la alta calidad de recuperación hi-en (MRR@10 de 0,905 en opus-100) permite emparejar frases equivalentes entre hindi e inglés para limpiar datasets de traducción o construir memorias de traducción.
- Clasificación de temas en hindi: los embeddings sirven como entrada a una sonda de regresión logística; el autor reporta una accuracy de 0,760 en clasificación temática de SIB-200 con int8 ONNX.
- Moderación y filtrado de contenido multilingüe: la similitud coseno frente a prototipos de categorías permite clasificar mensajes en hindi, inglés o hinglish en tiempo real en servidores sin GPU.
- Búsqueda interna en bases de conocimiento corporativas con mezcla de idiomas: indexar documentos en hindi y consultarlos en inglés reduce la necesidad de traducir previamente el corpus, algo habitual en empresas con equipos distribuidos entre India y mercados anglófonos.
- Sistemas de recomendación de contenido basados en similitud textual: la velocidad de codificación (24.783 frases/s en fp16 en CPU) permite recalcular vecinos en tiempo casi real sobre catálogos medianos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). MRR@10 para recuperación y accuracy para clasificación:

| Tarea | Potion-Hindi fp16 | Potion-Hindi int8 ONNX | intfloat/multilingual-e5-small | minishlab/potion-multilingual-128M |
|---|---:|---:|---:|---:|
| hi-en retrieval (opus-100), n=1568 | 0,906 | 0,905 | 0,851 | 0,469 |
| rom-en retrieval (findnitai/english-to-hinglish), n=800 | 0,983 | 0,983 | 0,830 | 0,830 |
| SIB-200 hin_Deva -> eng_Latn retrieval, n=204 | 0,998 | 0,998 | 1,000 | 0,968 |
| SIB-200 topic classification, accuracy, n=204 | 0,760 | 0,760 | 0,858 | 0,735 |

Rendimiento en CPU (frases por segundo, codificación por lotes de frases de Wikipedia):

| Modelo | Tamano | Frases/s en CPU |
|---|---:|---:|
| Potion-Hindi int8 ONNX | 7,82 MB | 11.745 |
| Potion-Hindi fp16 (model2vec) | 15,63 MB | 24.783 |
| intfloat/multilingual-e5-small (profesor) | no disponible | 186 |

Consistencia entre formatos: la similitud coseno media frente a fp16 es de 0,9991 para int8 y de 0,9993 para int8 ONNX.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El modelo pesa 7,81 MB en int8 ONNX y 15,63 MB en fp16; cabe en memoria RAM de cualquier equipo actual.
- GPU recomendadas: ninguna es necesaria; si se dispone de GPU, la inferencia es igualmente rápida pero el cuello de botella pasa a ser el tokenizador y el movimiento de datos.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente RAM para el runtime ONNX.
- Opciones de despliegue: model2vec (`StaticModel.from_pretrained`), sentence-transformers, ONNX Runtime (sin PyTorch), transformers.js para navegador, y como backend de embeddings en LangChain, LlamaIndex, Chroma y Qdrant.
- Latencia y throughput: 11.745 frases/s en int8 ONNX y 24.783 frases/s en fp16 en CPU, según las mediciones del autor en su máquina; el modelo profesor rinde 186 frases/s en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MRR@10 hi-en opus-100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid-Potion-Hindi-8M | 8,19 M | No disponible (embeddings estáticos) | 0,905 (int8 ONNX) | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| intfloat/multilingual-e5-small | No disponible en la informacion | No disponible en la informacion | 0,851 | MIT (según model card del autor original; no confirmado en la informacion proporcionada) | Hugging Face, sentence-transformers |
| minishlab/potion-multilingual-128M | 128 M (según nombre) | No disponible (embeddings estáticos) | 0,469 | No disponible en la informacion | Hugging Face, model2vec |

El modelo supera al profesor en recuperación hi-en y rom-en con un tamaño dos órdenes de magnitud menor, pero queda por debajo en clasificación temática (0,760 frente a 0,858). Frente a `potion-multilingual-128M`, ofrece mejor rendimiento en las tareas hindi evaluadas con una huella 16 veces menor.

## Limitaciones y advertencias

- Solo codifica embeddings: no genera texto ni mantiene conversaciones; no es apto para tareas generativas, tool calling ni razonamiento.
- Cobertura lingüística limitada a inglés e hindi (incluido hinglish); no se ha evaluado en otras lenguas y el comportamiento fuera de ese par no está documentado.
- La agregación por media ponderada de tokens pierde información de orden y de dependencias largas; la calidad puede degradarse en frases con negaciones, sintaxis compleja o documentos muy largos.
- En clasificación temática SIB-200 rinde por debajo del profesor (0,760 frente a 0,858), por lo que no es la mejor opción para tareas que requieran representaciones semánticas más ricas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; además, el modelo se entrenó con pares de las mismas fuentes que los conjuntos de evaluación (aunque el autor aplicó un protocolo de limpieza por hash), lo que puede favorecer ligeramente sus resultados frente a las líneas base zero-shot.
- No hay información sobre sesgos demográficos, culturales o lingüísticos del modelo; al derivar de un corpus multilingüe no auditado, pueden heredarse sesgos del profesor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `intfloat/multilingual-e5-small` tiene su propia licencia que conviene revisar antes de redistribuir derivados.
- No se documenta la longitud máxima de entrada soportada ni el comportamiento con truncamiento; en producción conviene fijar un límite de tokens por fragmento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria ni soporte contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Hindi-8M
- Modelo base (profesor): https://huggingface.co/intfloat/multilingual-e5-small
- Librería model2vec: https://github.com/MinishLab/model2vec
- Librería sentence-transformers: https://www.sbert.net/
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Dataset english-to-hinglish: https://huggingface.co/datasets/findnitai/english-to-hinglish
- Modelo comparable potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
