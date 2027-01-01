# Tiendat88/multilingual-e5-large-instruct-mlx-6bit

## Resumen

`Tiendat88/multilingual-e5-large-instruct-mlx-6bit` es una conversion comunitaria a cuantizacion de 6 bits en formato MLX del modelo de embeddings `intfloat/multilingual-e5-large-instruct`, pensada para ejecutar busqueda semantica en equipos con chip Apple Silicon (Mac). No es un modelo generativo: es un encoder de frases que produce representaciones vectoriales normalizadas para tareas de similitud semantica y recuperacion de informacion.

El modelo base emplea una arquitectura XLM-RoBERTa y cubre mas de 90 idiomas. Esta variante reduce el peso del repositorio a 455 MB frente a los 1,12 GB del original, manteniendo una fidelidad muy alta: la similitud coseno media con los embeddings del modelo original es de 0,9984. La conversion es obra de un autor comunitario (Tiendat88) y no esta afiliada a los autores originales de intfloat.

Su relevancia practica radica en que permite desplegar un encoder multilingue de calidad en portatiles Apple sin GPU dedicada, con perdida minima de rendimiento en recuperacion (97,2 de nDCG@10 en XQuAD vietnamita frente a 97,3 del original). La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder tipo transformer) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien variante comunitaria de 8 bits |
| Idiomas soportados | Mas de 90 idiomas (multilingue), incluyendo es, en, fr, de, zh, ar, hi, vi, entre otros |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base `intfloat/multilingual-e5-large-instruct` es un encoder XLM-RoBERTa afinado para generar embeddings de texto con instrucciones, orientado a tareas de recuperacion y similitud semantica. Produce un vector por texto mediante mean pooling sobre la salida del ultimo estado oculto, normalizado a norma unitaria. La inferencia sigue un preprocesado con prefijo de instruccion para consultas (por ejemplo, "Instruct: Given a web search query, retrieve relevant passages that answer the query") y sin prefijo para los pasajes.

Sobre el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no hay informacion en la documentacion disponible; la model card remite a la pagina de `intfloat/multilingual-e5-large-instruct` para esos detalles. La innovacion tecnica de esta ficha concreta es la cuantizacion a 6 bits en MLX realizada por la comunidad, que reduce el tamano a 455 MB y conserva una similitud coseno media de 0,9984 respecto al original, con una caida de 0,1 puntos de nDCG@10 en el benchmark mostrado.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline `sentence-similarity`).
- Soporte de recuperacion con instrucciones (formato "Instruct: ... Query: ...").
- Cobertura multilingue en mas de 90 idiomas, con evaluacion publicada en vietnamita.
- Mean pooling sobre tokens con mascara de atencion para secuencias de hasta 512 tokens.
- No es un modelo generativo: no produce texto, codigo ni razonamiento libre.
- No soporta tool calling, function calling ni comportamiento de agente.
- No incluye vision, audio ni modalidades adicionales.

## Casos de uso

- Busqueda semantica local en Mac: desplegar un indice de embeddings sobre documentos propios y ejecutar consultas por similitud coseno sin conexion, aprovechando los 455 MB y la ejecucion en Apple Silicon mediante `mlx-embeddings`.
- Recuperacion aumentada (RAG) en portatiles: integrar el modelo como encoder de recuperacion para RAG en local, generando embeddings de pasajes y consultas con el prefijo de instruccion y almacenando vectores normalizados.
- Deduplicacion y agrupamiento de textos multilingues: calcular similitudes por pares para detectar documentos duplicados o casi duplicados entre idiomas, gracias a las representaciones normalizadas.
- Busqueda juridica o documental en vietnamita: la model card reporta 92,1 de nDCG@10 en el benchmark Zalo Legal, lo que lo hace adecuado para indice de articulos legales en ese idioma.
- Comprobacion de similitud entre preguntas de un FAQ multilingue: comparar preguntas de usuarios con patrones almacenados para dirigirlas a respuestas predefinidas.
- Clasificacion zero-shot por prototipos: generar embeddings de etiquetas o descripciones de categorias y asignar textos nuevos por vecino mas cercano, sin entrenamiento adicional.
- Filtrado semantico en pipelines de revision de contenido: calcular la distancia entre nuevas piezas y un conjunto de ejemplos conocidos para priorizar revisiones.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son evaluaciones en vietnamita (XQuAD vi y muestra de Zalo Legal), con textos truncados a 512 tokens:

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (intfloat/multilingual-e5-large-instruct) | 1,12 GB | 97,3 | 92,1 | – |
| MLX 8-bit | 595 MB | 97,2 | 92,6 | 0,9999 |
| MLX 6-bit | 455 MB | 97,2 | 92,1 | 0,9984 |

Nota de la model card: XQuAD vi usa 600 consultas sobre 240 pasajes; Zalo Legal usa 400 consultas sobre una muestra de 2.000 articulos extraidos de un corpus de 61.425, por lo que las puntuaciones no son comparables con rankings publicos. Solo se midio vietnamita. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- Pesos en disco: 455 MB en cuantizacion de 6 bits; el formato MLX esta disenado para memoria unificada de Apple Silicon.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos y overhead de activaciones, cabe holgadamente en equipos con 8 GB de memoria unificada o superiores.
- GPU recomendadas: no requiere GPU dedicada; el objetivo es Apple Silicon (series M). No hay datos de compatibilidad con A100, H100 ni RTX 4090, porque MLX apunta a hardware Apple.
- Cabe en hardware de consumo: si, en Mac con chip Apple Silicon.
- Libreria de despliegue: `mlx-embeddings` (con `mlx.core` y el tokenizador de `transformers`). No hay indicacion de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Licencia | Disponibilidad / formato | Rendimiento relevante |
|---|---|---|---|---|---|
| Tiendat88/multilingual-e5-large-instruct-mlx-6bit | 455 MB | 512 tokens | MIT | MLX / safetensors | 97,2 nDCG@10 en XQuAD vi |
| Tiendat88/multilingual-e5-large-instruct-mlx-8bit | 595 MB | 512 tokens | MIT | MLX / safetensors | 97,2 nDCG@10 en XQuAD vi; coseno 0,9999 con el original |
| intfloat/multilingual-e5-large-instruct (original) | 1,12 GB | 512 tokens | MIT | transformers, safetensors | 97,3 nDCG@10 en XQuAD vi |

No hay en la informacion disponible otros encoders multilingues comparables medidos en los mismos benchmarks; los datos de MMLU u otros no estan disponibles.

## Limitaciones y advertencias

- Sesgos: no se documentan en la informacion disponible, pero como modelo multilingue entrenado con datos web puede heredar sesgos de idioma y de dominio.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder de embeddings; su fallo se manifiesta como recuperaciones semanticamente pobres o similares erroneas, no como texto inventado.
- Limite de contexto: 512 tokens; los textos mas largos se truncaran, lo que puede degradar la calidad de la representacion.
- Cobertura evaluada: solo se han publicado metricas en vietnamita; el rendimiento en espanol u otros idiomas no esta medido en esta ficha.
- Uso de prefijos: para consultas se debe aplicar el prefijo de instruccion; omitirlo cambia el resultado.
- Licencia: MIT, la misma del original, por lo que permite uso comercial; debe citarse el modelo original segun sus propias indicaciones.
- Conversión comunitaria: no cuenta con garantia ni mantenimiento de los autores originales; debe verificarse la integridad de los pesos antes de produccion.
- Requiere MLX: la ejecucion practica esta ligada a entorno Apple; no se documenta funcionamiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/multilingual-e5-large-instruct-mlx-6bit
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Variante 8-bit: https://huggingface.co/Tiendat88/multilingual-e5-large-instruct-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
