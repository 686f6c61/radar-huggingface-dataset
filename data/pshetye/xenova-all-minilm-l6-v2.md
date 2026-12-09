# pshetye/Xenova-all-MiniLM-L6-v2

## Resumen

`pshetye/Xenova-all-MiniLM-L6-v2` es un espejo (mirror) sin modificaciones del repositorio `Xenova/all-MiniLM-L6-v2`, una conversión a ONNX del modelo `sentence-transformers/all-MiniLM-L6-v2` de Sentence Transformers. El autor del espejo es pshetye y lo mantiene con el único propósito de que la plataforma TinyBench.Tools pueda descargar los ficheros de forma fiable, verificándolos mediante SHA-256. No introduce ningún cambio en los pesos, el tokenizador ni la configuración original.

El modelo subyacente es un transformer encoder de tipo BERT destilado (MiniLM), diseñado para generar embeddings de frases de 384 dimensiones. Se utiliza habitualmente para búsqueda semántica, similitud entre frases, clustering y como componente de sistemas RAG. Su tamaño reducido (unos 22,5 MB en la versión ONNX cuantizada incluida en este repositorio) lo hace adecuado para inferencia en CPU y entornos con recursos limitados.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una aportación técnica, sino de un artefacto de distribución. El repositorio incluye únicamente el fichero ONNX cuantizado y el tokenizador, no la model card original completa ni los pesos en otros formatos. Cualquier evaluación de capacidades debe remitirse al modelo original de Sentence Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM destilado) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo original all-MiniLM-L6-v2 tiene aproximadamente 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo original admite hasta 256 tokens de entrada) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 22.972.370 bytes) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) y tokenizer.json |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura ni el proceso de entrenamiento de este repositorio, que es un espejo byte a byte de `Xenova/all-MiniLM-L6-v2`. El modelo subyacente, `sentence-transformers/all-MiniLM-L6-v2`, es un encoder transformer de 6 capas derivado de MiniLM mediante destilacion de conocimiento, con embeddings de 384 dimensiones y entrenado con objetivos de similitud contrastiva para producir representaciones de frases. La conversion a ONNX la realizo el equipo de Xenova (Transformers.js) para permitir inferencia en JavaScript y en entornos sin PyTorch.

Este repositorio concreto no aporta innovaciones tecnicas: solo redistribuye el fichero `onnx/model_quantized.onnx` y el `tokenizer.json` de la revision `751bff37182d3f1213fa05d7196b954e230abad9`, verificados con SHA-256. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del espejo no los incluye.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y busqueda vectorial.
- Codificacion de pares de frases para tareas de re-ranking y deteccion de duplicados.
- Uso como encoder en pipelines de recuperacion aumentada (RAG) sobre corpus pequenos o medianos.
- Ejecucion en CPU y en navegador mediante ONNX Runtime y Transformers.js.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.
- Capacidades multilingues: no disponible en la informacion proporcionada (el modelo original esta orientado principalmente al ingles).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de texto y recuperar los mas similares a una consulta mediante distancia coseno sobre los embeddings de 384 dimensiones.
- Deduplicacion de registros: comparar embeddings de titulos o descripciones para detectar entradas duplicadas en bases de datos con umbrales de similitud configurables.
- Componente de recuperacion en RAG: usar el modelo como retriever ligero en pipelines donde el coste de un modelo mayor no esta justificado, ejecutandolo en CPU junto a un LLM generador.
- Clasificacion de tickets de soporte: agrupar consultas por similitud semantica y asignarlas a colas o agentes segun el cluster mas cercano.
- Filtrado de contenido en el navegador: al estar en formato ONNX cuantizado, puede ejecutarse del lado del cliente con Transformers.js para tareas de moderacion o recomendacion sin enviar datos al servidor.
- Evaluacion comparativa de embeddings (benchmarking): util como referencia base en TinyBench.Tools para contrastar la calidad de otros modelos de embedding sobre el mismo corpus.
- Deteccion de similitud en catalogos de productos: emparejar descripciones de productos entre proveedores distintos para consolidar inventarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero ONNX cuantizado ocupa unos 22,5 MB y la inferencia cabe holgadamente en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no necesarias. En caso de usarse, cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) aceleraria el procesamiento por lotes.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (CPU, navegador, dispositivos de borde).
- Opciones de despliegue: ONNX Runtime, Transformers.js, sentence-transformers (cargando el modelo original), y servidores de embeddings compatibles con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pshetye/Xenova-all-MiniLM-L6-v2 (este) | no disponible (aprox. 22,7 M en el original) | no disponible (256 tokens en el original) | ONNX cuantizado | Apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | aprox. 22,7 M | 256 tokens | PyTorch, safetensors | Apache-2.0 | Hugging Face |
| Xenova/all-MiniLM-L6-v2 | aprox. 22,7 M | 256 tokens | ONNX, varios | Apache-2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | aprox. 33 M | 512 tokens | PyTorch, ONNX | MIT | Hugging Face |

Los datos de la columna de modelos alternativos provienen del conocimiento general y no de la informacion proporcionada; conviene verificarlos en sus respectivas model cards antes de tomar decisiones.

## Limitaciones y advertencias

- Es un espejo de distribucion, no un modelo mantenido por su autor original; las actualizaciones dependen de la revision fijada y no se espera mantenimiento activo.
- Solo incluye el fichero ONNX cuantizado y el tokenizador; no contiene los pesos en safetensors ni la model card original completa (esta en la carpeta `original/`).
- No sirve para generacion de texto; usarlo fuera de tareas de embeddings produce resultados sin sentido.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos cortos o ambiguos.
- El modelo original esta orientado principalmente al ingles; el rendimiento en castellano puede ser inferior al de modelos multilingues especificos.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion a los autores originales.
- Para produccion, conviene verificar el SHA-256 de los ficheros descargados, tal como hace TinyBench, y fijar la revision concreta para evitar cambios inesperados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/Xenova-all-MiniLM-L6-v2
- Modelo original convertido: https://huggingface.co/Xenova/all-MiniLM-L6-v2/tree/751bff37182d3f1213fa05d7196b954e230abad9
- Modelo base de Sentence Transformers: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Plataforma TinyBench.Tools: https://tinybench.tools
