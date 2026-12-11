# philbert440/rh-embed-1-MLX-4bit

## Resumen

rh-embed-1-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo de embeddings philbert440/rh-embed-1, un embedder multimodal de texto y vision de aproximadamente 0,85 mil millones de parametros. Lo desarrolla el usuario philbert440 y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. Su funcion principal es generar representaciones vectoriales densas (embeddings) de 1024 dimensiones para texto e imagenes, orientadas a sistemas de memoria de agentes y recuperacion semantica.

El modelo base se presenta como un "Multimodal Vision + Text Agent Memory Embedder", es decir, un embedder concebido para indexar y recuperar recuerdos en agentes conversacionales, con soporte de vision. Esta cuantizacion reduce el peso en disco a 615,4 MB (18 archivos) manteniendo una paridad de coseno de 0,979288 de media y 0,971548 en el peor caso frente a la referencia PyTorch en FP32 para texto, y 0,978067 para vision multimodal.

Es relevante para desarrolladores que despliegan pipelines de recuperacion en equipos Mac con memoria unificada, ya que permite ejecutar un embedder multimodal local sin GPU dedicada, con un coste de precision acotado y documentado. La cuantizacion usa afin de 4 bits con group_size=64, lo que arroja 5,863 bits por peso de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + modelo de lenguaje, familia qwen3_5) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, group_size=64 (5,863 bpw de media); existe variante 8 bits y GGUF f16/q8_0/q6_k/q5_k_m/q4_k_m |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 18 archivos, 615,4 MB |

## Arquitectura y entrenamiento

El modelo base rh-embed-1 es un embedder multimodal que combina una torre de vision con un modelo de lenguaje de la familia qwen3_5, del que se extrae el estado oculto del ultimo token, se normaliza en L2 y se usa como vector de 1024 dimensiones. El modelo soporta embeddings Matryoshka, de modo que el vector puede truncarse a 512 o 256 dimensiones reduciendo el coste de almacenamiento e indexacion. La extraccion del vector se realiza sobre el estado oculto del ultimo token tras el paso por el modelo de lenguaje.

Esta version concreta es una cuantizacion, no un reentrenamiento: aplica cuantizacion afin de 4 bits con group_size=64 sobre los pesos del modelo base (revision fijada eff5d10aaef87d95b6d462273a17236dbd432c50). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada. La model card indica que la paridad se verifico en vivo con mlx-vlm tanto en texto como en vision, y que para una paridad practicamente sin perdida (coseno 0,9998) debe usarse la variante MLX-8bit.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones (estado oculto del ultimo token, normalizado en L2).
- Embeddings multimodales de vision: procesa imagenes mediante la torre de vision y produce vectores comparables en el mismo espacio.
- Soporte de embeddings Matryoshka: truncado a 512 o 256 dimensiones manteniendo utilidad semantica.
- Orientado a memoria de agentes: indexacion y recuperacion de recuerdos en sistemas de agentes.
- Ejecucion nativa en Apple Silicon mediante mlx-vlm.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida son vectores.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Memoria de agentes conversacionales: el embedder indexa turnos previos y fragmentos de contexto para recuperarlos por similitud semantica, adecuado por su diseno especifico como "Agent Memory Embedder" y su vector de 1024 dimensiones.
- Busqueda semantica local en Mac: desplegado con mlx-vlm sobre memoria unificada, permite construir un indice vectorial de documentos sin GPU dedicada, con 615,4 MB de pesos en disco.
- Recuperacion aumentada (RAG) en ingles: genera embeddings de fragmentos de documentacion tecnica para alimentar un pipeline RAG, con contexto de recuperacion basado en coseno.
- Indexacion de capturas y documentos escaneados: al ser multimodal, permite buscar por similitud entre texto e imagenes en un mismo espacio vectorial.
- Clasificacion y deduplicacion semantica: los vectores permiten agrupar o deduplicar entradas similares (por ejemplo, issues o tickets) mediante distancia coseno.
- Prototipado en portatiles Apple Silicon: al ser una cuantizacion 4 bits verificada con paridad de coseno superior a 0,97, sirve para iterar rapidamente en desarrollo antes de pasar a la version 8 bits o BF16 en produccion.
- Sistemas de recomendacion basados en contenido: embeddings de texto e imagen para calcular similitud entre items y preferencias del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de paridad frente a la referencia PyTorch FP32:

| Metrica | rh-embed-1-MLX-4bit | Notas |
|---|---|---|
| Tamano en disco | 615,4 MB | 18 archivos, verificados en SHA256SUMS |
| Paridad coseno texto 1024d (media / minimo) | 0,979288 / 0,971548 | Estado oculto del ultimo token normalizado en L2 |
| Paridad coseno vision multimodal 1024d | 0,978067 | Verificado con get_input_embeddings + torre de vision |
| Cuantizacion | 4 bits afin, group_size=64 | 5,863 bpw de media |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 615,4 MB en 4 bits; con overhead de ejecucion en MLX se puede asumir un consumo de memoria unificado en torno a 1-2 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: Apple Silicon (serie M1, M2, M3, M4 y superiores) mediante mlx-vlm; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; para CUDA habria que usar la variante GGUF con llama.cpp u otra variante del modelo base.
- Opciones de despliegue: mlx-vlm (via oficial), y para el modelo base, SentenceTransformers, GGUF con llama.cpp y variantes MLX 8 bits.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| rh-embed-1-MLX-4bit | 852.985.920 | no disponible | Si (vision + texto) | Apache-2.0 | MLX, Apple Silicon |
| rh-embed-1 (BF16) | 852.985.920 | no disponible | Si (vision + texto) | Apache-2.0 | safetensors, SentenceTransformers |
| rh-embed-1-MLX-8bit | 852.985.920 | no disponible | Si (vision + texto) | Apache-2.0 | MLX, Apple Silicon |
| rh-embed-1-GGUF | 852.985.920 | no disponible | Si (vision + texto) | Apache-2.0 | GGUF, llama.cpp |

No se dispone de datos de rendimiento comparativo con otros embedders de la misma categoria en la informacion proporcionada; las alternativas listadas son variantes del mismo modelo base con distinta cuantizacion y plataforma.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: la paridad coseno frente a FP32 es de 0,979 de media y 0,971 en el peor caso; para aplicaciones sensibles a la precision debe usarse la variante MLX-8bit (coseno 0,9998) o el modelo BF16.
- Solo ingles: la etiqueta de idioma es "en"; no se garantiza calidad en otros idiomas.
- Modelo no generativo: no produce texto, codigo ni razonamiento; solo vectores. No debe confundirse con un LLM.
- Plataforma restringida: depende de MLX y Apple Silicon; no es directamente usable en CUDA sin recurrir a otras variantes.
- Riesgo de sesgo y alucinacion: no se documentan evaluaciones de sesgo; al ser un embedder, el riesgo se traslada a la recuperacion (falsos positivos por similitud coseno alta entre fragmentos no relacionados).
- Contexto maximo no documentado: se desconoce la longitud de secuencia soportada, lo que limita el diseno de pipelines de indexacion de documentos largos.
- Ecosistema muy incipiente: 0 descargas y 0 likes en el momento de la consulta; el modelo base y sus variantes proceden de un unico autor, sin validacion externa publicada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rh-embed-1-MLX-4bit
- Modelo base BF16 / SentenceTransformers: https://huggingface.co/philbert440/rh-embed-1
- Variante GGUF: https://huggingface.co/philbert440/rh-embed-1-GGUF
- Variante MLX 8 bits: https://huggingface.co/philbert440/rh-embed-1-MLX-8bit
- Companion Memory Worker (rivet-1): https://huggingface.co/philbert440/rivet-1
- Pagina del proyecto: https://rivethub.ai/rh-embed-1.html
