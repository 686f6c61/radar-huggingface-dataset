# smdesai/GLiFormer-0.4B-v1.5-H8-CoreAI

## Resumen

GLiFormer 0.4B v1.5 H8 CoreAI es un port optimizado para Core AI (el runtime de Apple para modelos en dispositivo, iOS 27+ y macOS 27+) del modelo `knowledgator/gliformer-0.4b-v1.5`. GLiFormer es un encoder DeBERTa-v3-large de aproximadamente 0,4 mil millones de parámetros con cabezas de tarea ligeras, desarrollado originalmente por Knowledgator. Este port, publicado por el usuario smdesai, mantiene el encoder y las cabezas de edición en FP16 pero almacena el resto de cabezas de tarea en int8, reduciendo el tamaño de descarga y caché en un 14 % respecto a la variante FP16.

El modelo resuelve un problema práctico: ejecutar múltiples tareas de extracción y estructuración de información sobre texto en un solo pase, en hardware Apple, sin depender de la nube. Cubre reconocimiento de entidades (planas o anidadas), clasificación de texto monoetiqueta y multietiqueta, extracción conjunta de entidades y relaciones, extracción de registros estructurados (campos de texto, clase y enumerados, objetos anidados, listas, números, fechas y horas), campos calculados, edición de texto (ortografía, gramática, reescrituras instruidas) y generación de embeddings de texto.

Es relevante ahora porque demuestra un patrón de despliegue en dispositivo para modelos de extracción estructurada: segmentación del encoder en trozos de 128 tokens con pesos compartidos entre longitudes, atención DeBERTa reescrita para grafos convertidos y cuantización selectiva int8 solo en cabezas de tarea, preservando FP16 donde la cuantización degradaba decisiones de edición o de registros anidados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-v3-large con cabezas de tarea ligeras (GLiFormer) |
| Parametros totales | aproximadamente 0,4 mil millones (303M en capas del encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 4096 tokens (longitudes de mezcla disponibles: 128, 256, 384, 512, 768, 1024, 1536, 2048, 2560, 3072, 3584, 4096) |
| Tipos de cuantizacion | int8 con una escala por bloque de 32 canales de entrada (weight-only, simetrica con recorte) en cabezas de tarea; FP16 en encoder, cabezas de edicion y proyecciones finales de menos de 64 filas; FP32 en cabezas numericas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | assets Core AI (`.aimodel`), tokenizer SentencePiece Unigram con vocabulario de 128k; no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un encoder DeBERTa-v3-large con atención desenredada y posiciones relativas, al que se añaden cabezas de tarea ligeras para entidades, clasificación, relaciones, registros estructurados, opciones, normalización, cálculo y embeddings, además de cabezas de edición (`editops`, `editcontent`) que comparten un único conjunto de pesos para 48 funciones. El export a Core AI reescribe la estructura del grafo: buckets de posición relativa constantes en lugar del camino de log-buckets en coma flotante, desplazamiento relativo sin gather, SDPA fusionada, proyecciones QKV fusionadas y proyecciones de clave/consulta de posición relativa plegadas y preescaladas en tablas constantes por capa.

El encoder se reagrupa en segmentos de 128 tokens (`seg_0` a `seg_24`) de modo que los pesos se almacenan una sola vez y sirven para cualquier longitud de texto; la atención sobre la fila completa se resuelve con assets `mix_<L>` sin pesos, uno por longitud. El BiLSTM de palabras se despliega en pasos de 32 palabras con estado arrastrado, y los helpers del upstream que ramifican según valores de tensores se sustituyen por código de forma fija bajo precondiciones que garantiza el host. La cuantización int8 se aplica solo a las cabezas de tarea porque, al cuantizarlas también, especializaciones separadas del mismo asset discrepaban en decisiones de edición y de registros anidados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento de entidades nombradas planas y anidadas, con grupos de etiquetas y prompts de tarea.
- Clasificación de texto monoetiqueta y multietiqueta, con varios grupos de etiquetas.
- Extracción conjunta de entidades y relaciones.
- Extracción de registros estructurados: campos de texto, clase y enumerados, objetos anidados y listas, números, fechas y horas interpretados como valores.
- Campos calculados mediante `$calculate`: sumas, diferencias y ratios sobre números presentes en el texto.
- Edición de texto: corrección ortográfica, corrección gramatical y reescrituras guiadas por instrucciones, con 48 funciones que comparten pesos.
- Generación de embeddings de texto para búsqueda o agrupamiento.
- Ejecución de varias tareas en un solo pase sobre el mismo texto.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Extracción de entidades en documentos empresariales en dispositivo: el modelo identifica personas, organizaciones, fechas e importes en contratos o facturas sin enviar el texto a un servidor, gracias a sus hasta 4096 tokens de ventana y a la ejecución local en Core AI.
- Estructuración de registros a partir de correos o formularios: convierte texto libre en objetos con campos tipados (texto, enumerados, números, fechas, listas anidadas), adecuado para poblar bases de datos internas en apps de iOS o macOS.
- Clasificación multietiqueta de tickets de soporte: asigna varias categorías y grupos de etiquetas en un solo pase, lo que permite enrutar incidencias dentro de una aplicación sin backend.
- Extracción de relaciones para grafos de conocimiento locales: obtiene pares entidad-relación de notas o artículos y construye índices consultables en el dispositivo.
- Corrección y reescritura de texto en editores: las cabezas de edición con 48 funciones compartidas permiten corregir ortografía y gramática o aplicar reescrituras instruidas manteniendo el contenido en el dispositivo.
- Cálculo de campos derivados en documentos financieros: la operación `$calculate` permite obtener sumas, diferencias y ratios directamente de los números detectados en el texto, útil en la validación de facturas o extractos.
- Búsqueda semántica local: los embeddings de texto generados por el modelo alimentan índices vectoriales en la app sin salir del dispositivo.
- Anonimización previa a registros: la detección de entidades permite localizar y enmascarar datos personales antes de almacenar o sincronizar texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la variante int8 pasa la misma validación que la variante FP16, con desviaciones de hasta 0,006 respecto al modelo upstream en lugar de 0,003.

## Requisitos de hardware

- El asset GPU principal ocupa 1,43 GB; el repositorio completo pesa 2,9 GB.
- El BiLSTM de palabras para CPU ocupa 25 MB en FP32.
- Los assets de mezcla por longitud son ligeros (20-80 KB cada uno) y no contienen pesos.
- Requiere hardware Apple con Core AI: iOS 27+ o macOS 27+.
- No está pensado para GPU de servidor como A100, H100 o RTX 4090; el formato `.aimodel` no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La latencia y el throughput no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiFormer 0.4B v1.5 H8 CoreAI (este) | aproximadamente 0,4B | hasta 4096 | assets Core AI | Apache 2.0 | Hugging Face |
| smdesai/GLiFormer-0.4B-v1.5-FP16-CoreAI | aproximadamente 0,4B | hasta 4096 | assets Core AI | Apache 2.0 | Hugging Face |
| knowledgator/gliformer-0.4b-v1.5 | aproximadamente 0,4B | no disponible | safetensors (upstream) | Apache 2.0 | Hugging Face |

La variante FP16 del mismo port es la alternativa más directa: ofrece la mayor fidelidad respecto al upstream (desviaciones de hasta 0,003 frente a 0,006) a cambio de un 14 % más de tamaño de descarga y caché. El modelo upstream es la referencia para despliegues fuera de Core AI.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado otros idiomas.
- Es un modelo de extracción y clasificación, no un generador de texto libre; las tareas de edición están limitadas a las 48 funciones con pesos compartidos.
- Riesgo de alucinación en la extracción de campos: los valores calculados y los registros estructurados deben validarse en producción, especialmente con entradas fuera de dominio.
- La cuantización int8 de las cabezas de tarea introduce desviaciones de hasta 0,006 respecto al upstream; si se requiere máxima fidelidad, debe usarse la variante FP16.
- Dependencia estricta de Core AI y de iOS 27+ o macOS 27+, lo que excluye su uso en servidores Linux o GPUs no Apple.
- El modelo requiere lógica de host para las etapas dependientes de datos (gathering de palabras, codificación de etiquetas y esquemas, selección de spans y pares, decodificación); no es un pipeline autónomo.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribución a Knowledgator y a los autores de GLiFormer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smdesai/GLiFormer-0.4B-v1.5-H8-CoreAI
- Modelo base upstream: https://huggingface.co/knowledgator/gliformer-0.4b-v1.5
- Variante FP16 del mismo port: https://huggingface.co/smdesai/GLiFormer-0.4B-v1.5-FP16-CoreAI
- Repositorio de código de GLiFormer: https://github.com/Knowledgator/GLiFormer
- Sitio de Knowledgator: https://knowledgator.com
