# SciTools/embedding

## Resumen

SciTools/embedding es un repositorio de distribucion de modelos de embedding orientado a la busqueda semantica de codigo en la herramienta Understand. No contiene un modelo propio entrenado por SciTools, sino dos modelos de terceros empaquetados y verificados: bge-small-en-v1.5 (BAAI, ingles) y granite-embedding-107m-multilingual (IBM, multilingue). El repositorio actua como punto unico de descarga en formatos GGUF y ONNX para el ecosistema de Understand.

El proposito es permitir a los usuarios buscar en su base de codigo por significado en lugar de por coincidencia exacta de palabras clave. Los modelos generan vectores de 384 dimensiones con pooling CLS y una ventana de 512 tokens, suficiente para fragmentos de codigo y documentacion tecnica. La relevancia actual radica en que facilita el despliegue local de busqueda semantica sin depender de APIs externas, con pesos empaquetados en GGUF para servidores compatibles con embeddings.

El repositorio ocupa 0,3 GB e incluye pesos en GGUF (F16 y Q8_0) y ONNX, con metadatos del Hub que indican 33.212.160 parametros totales. La licencia es compuesta (MIT y Apache 2.0) y refleja la licencia de cada modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelos BERT-like de embedding) |
| Parametros totales | 33.212.160 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 (GGUF), Q8_0 (GGUF), ONNX |
| Idiomas soportados | Ingles (bge-small-en-v1.5); multilingue: ingles, arabe, checo, aleman, espanol, frances, italiano, japones, coreano, neerlandes, portugues y chino (granite-embedding-107m-multilingual) |
| Licencia | MIT (bge-small-en-v1.5) y Apache 2.0 (granite-embedding-107m-multilingual) |
| Formato de pesos | GGUF, ONNX |

## Arquitectura y entrenamiento

Los dos modelos incluidos son encoders transformer disenados para extraccion de caracteristicas (feature-extraction). bge-small-en-v1.5 es un modelo pequeno de BAAI de la familia BGE, entrenado para recuperacion y similitud semantica en ingles; el repositorio no documenta el numero de tokens de entrenamiento ni el proceso de ajuste. granite-embedding-107m-multilingual es un modelo de IBM de 107 millones de parametros orientado a recuperacion multilingue, con licencia Apache 2.0.

La innovacion tecnica del repositorio no esta en el entrenamiento, sino en la conversion y verificacion: el GGUF de bge-small-en-v1.5 se convirtio con `convert_hf_to_gguf.py` de llama.cpp y sus vectores coinciden con la implementacion de referencia (similitud coseno 1.00000). Se documenta una diferencia critica de pooling: la ruta ONNX usa mean pooling mientras que el GGUF usa CLS pooling, por lo que los indices construidos con un formato no son comparables con los del otro. El GGUF de granite-embedding-107m-multilingual se toma sin modificar del repositorio de bartowski.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion.
- Vectores de 384 dimensiones con pooling CLS.
- Ventana de 512 tokens por fragmento.
- Busqueda por significado en bases de codigo (caso principal de Understand).
- Soporte multilingue en 12 idiomas con granite-embedding-107m-multilingual.
- Servido local mediante servidores compatibles con embeddings (GGUF con `--embeddings`) y via ONNX.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica de codigo en IDE o herramienta de escritorio: indexar funciones, clases y comentarios como vectores de 384 dimensiones y recuperar fragmentos relevantes por descripcion en lenguaje natural, sin depender de coincidencias exactas.
- Asistente de documentacion tecnica: generar embeddings de manuales y guias para responder consultas de desarrolladores mediante recuperacion aumentada (RAG) local.
- Indexacion de repositorios en CI: ejecutar el modelo en GGUF Q8_0 durante la integracion continua para mantener un indice semantico actualizado del codigo.
- Busqueda multilingue en bases de codigo y documentacion: usar granite-embedding-107m-multilingual para consultas en espanol, frances, aleman o chino sobre contenido tecnico.
- Deduplicacion y agrupacion de fragmentos: comparar embeddings para detectar codigo o documentacion duplicada mediante similitud coseno.
- Clasificacion y enrutado de incidencias: generar embeddings de tickets y asignarlos a categorias o equipos por proximidad vectorial.
- Despliegue offline en entornos air-gapped: los pesos estan disponibles en GGUF y ONNX con espejo en S3/CloudFront, lo que permite operar sin acceso a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para ambos modelos en F16 o Q8_0; el repositorio completo ocupa 0,3 GB en disco.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o integrada moderna.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF y `--embeddings` (el README menciona ullama), runtime ONNX para la ruta legacy.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Idiomas | Licencia |
|---|---|---|---|---|---|
| bge-small-en-v1.5 (incluido) | ~33 M | 512 | 384 | Ingles | MIT |
| granite-embedding-107m-multilingual (incluido) | 107 M | 512 | 384 | 12 idiomas | Apache 2.0 |
| BAAI/bge-base-en-v1.5 | no disponible en la informacion | no disponible | no disponible | Ingles | MIT |
| all-MiniLM-L6-v2 | no disponible en la informacion | no disponible | no disponible | Ingles | Apache 2.0 |

La comparativa se limita a los modelos documentados en el repositorio; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- Incompatibilidad de indices entre formatos: el ONNX usa mean pooling y el GGUF CLS pooling; mezclar indices de ambos produce resultados no comparables.
- Contexto limitado a 512 tokens: fragmentos mas largos deben dividirse, lo que puede perder contexto entre trozos.
- bge-small-en-v1.5 solo cubre ingles; para otros idiomas debe usarse granite-embedding-107m-multilingual.
- Licencia compuesta: cada archivo hereda la licencia de su modelo de origen (MIT o Apache 2.0); revisar antes de redistribuir.
- Riesgo de recuperacion imprecisa en consultas muy tecnicas o con identificadores exactos, donde la busqueda por palabras clave puede ser superior.
- El repositorio depende de conversiones de terceros (llama.cpp, bartowski); cambios en los modelos originales no se reflejan automaticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SciTools/embedding
- Modelo original bge-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo original granite-embedding-107m-multilingual: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Conversion GGUF de granite: https://huggingface.co/bartowski/granite-embedding-107m-multilingual-GGUF
- Espejo S3/CloudFront: https://builds.scitools.com/ai/bge-small-en-v1.5-f16.gguf
- Espejo S3/CloudFront: https://builds.scitools.com/ai/granite-embedding-107m-multilingual-Q8_0.gguf
- Espejo S3/CloudFront: https://builds.scitools.com/ai/bge-small-en-v1.5.onnx
- Espejo S3/CloudFront: https://builds.scitools.com/ai/bge-small-en-v1.5-tokenizer.json
