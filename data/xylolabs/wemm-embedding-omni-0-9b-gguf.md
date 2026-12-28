# Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-0.9B (commit `aa2036093999`), publicada por Xylolabs para su uso directo en llama.cpp. Incluye los pesos de embedding del modelo principal y un archivo de proyeccion multimodal (`WeMM-Embedding-Omni-0.9B-mmproj-F16.gguf`, 0,20 GB) para entradas de imagen, ademas de un script auxiliar (`wemm_embed.py`) que implementa la extraccion de la etiqueta `` y la normalizacion BF16 con pooling de prefijos Matryoshka (MRL).

El modelo esta disenado para generacion de embeddings de texto e imagen, orientado a recuperacion semantica, busqueda por similitud y tareas de feature-extraction. Su valor diferencial es la combinacion de multimodalidad (texto + imagen) en un unico modelo de codificador con tamano reducido (alrededor de 0,9B parametros nominales, 752.145.216 parametros de pesos completos segun metadatos del Hub), lo que permite ejecutarlo en GPU de consumo.

Es relevante ahora porque la cuantizacion de Xylolabs mantiene una fidelidad muy alta respecto al modelo BF16 incluso en dimensiones reducidas (64, 128, 256, 512, 1024) gracias al diseno MRL: la variante Q8_0-XXL alcanza una similitud coseno media de 0,99987 frente a BF16 en 1.024 dimensiones con cuantizacion int8 de 1.112.937.728 bytes, y la variante Q4_K_M-XL mantiene 0,99461 en la misma dimension con un archivo de 848.072.768 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (embeddings multimodales, formato GGUF via llama.cpp) |
| Parametros totales | 752.145.216 (pesos completos segun metadatos del Hub; el nombre nominal indica ~0,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; ejemplo oficial de servicio con `-c 8192` y referencia a 32K en GPU de 8 GB |
| Tipos de cuantizacion | Q8_0-XXL, Q8_0-XL, Q6_K-XL, Q4_K_M-XL, Q8_0, Q5_K_M, Q2_K (mmproj en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluidos en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre los datos de entrenamiento en la informacion proporcionada. La model card indica que este repositorio es una cuantizacion GGUF del original `tencent/WeMM-Embedding-Omni-0.9B` (commit `aa2036093999`) destinada a llama.cpp, que expone un modelo de embeddings multimodales con soporte para texto e imagen (el audio requiere el runtime original de WeMM-Embedding, no incluido).

La innovacion tecnica del paquete es doble. Por un lado, se ofrecen cuantizaciones con `imatrix` para preservar la fidelidad del embedding frente al modelo BF16 de referencia, verificada con 2.170 textos en dimensiones 64, 256 y 1024 y con SciFact (300 consultas). Por otro, los textos son procesados con pooling de prefijos Matryoshka (MRL): `wemm_embed.py` extrae la etiqueta `` y aplica normalizacion BF16, permitiendo dimensiones de salida 64, 128, 256, 512 o 1024 sin reentrenamiento. La proyeccion multimodal F16 permite anadir imagen mediante `--mmproj`.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y similitud coseno.
- Embeddings de imagen mediante el mmproj F16 (0,20 GB) en una sola pasada.
- Pooling de prefijos Matryoshka (MRL) con dimensiones seleccionables: 64, 128, 256, 512 y 1024.
- Compatibilidad con `llama-server` y `llama.cpp` en modo `--embeddings --pooling last`.
- Soporte de peticiones multimodales mixtas usando un marcador de media (`LLAMA_MEDIA_MARKER='<__media__>'`).
- Integracion con el script oficial `wemm_embed.py` (requiere `numpy` y `pillow`).
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni agentes; su pipeline es `feature-extraction`.
- Audio no soportado en este repo (se remite al runtime upstream de WeMM-Embedding).

## Casos de uso

- Busqueda semantica sobre corpus en produccion: el modelo codifica consultas y documentos a 1024, 256 o 64 dimensiones segun el equilibrio coste/recuperacion deseado, y puede servirse con `llama-server` y `-c 8192` para lotes moderados.
- Recuperacion multimodal (imagen-texto): con el `mmproj-F16` y el marcador `<__media__>`, se embebe texto y una imagen en el mismo espacio, permitiendo buscar fotos por descripcion textual o viceversa.
- Re-ranking de resultados: usarse como codificador en una segunda etapa sobre los top-k de un indice BM25 o de un retriever ligero, aprovechando la fidelidad del cuantizado Q8_0 frente a BF16 (coseno 0,99987 en 1024 dims).
- Deduplicacion y deteccion de duplicados casi-identicos en catalogo de imagenes o articulos: la version Q4_K_M-XL con 0,848 GB conserva un coseno de 0,99461 con BF16, suficiente para deduplicacion de umbral alto.
- Clasificacion zero-shot por prototipos: se calculan embeddings de etiquetas y se asigna la clase por vecino mas cercano, sin entrenar cabecera.
- Sistemas de recomendacion basados en contenido: vectores de 128 o 256 dimensiones para indexar productos y calcular similitud en una base vectorial compacta (ahorro de memoria de 4 a 8 veces frente a 1024 dims).
- Recuperacion cientifica: el modelo se ha evaluado en SciFact, por lo que es aplicable a busqueda en literatura biomedica con nDCG@10 de 0,7727 en Q8_0-XXL.
- Despliegue en entornos con VRAM limitada: la variante Q2_K ocupa 422.118.464 bytes para servidores de baja memoria, aceptando la perdida de calidad (coseno 0,88301 en 1024 dims).

## Benchmarks y rendimiento

La model card publica dos evaluaciones: similitud coseno media frente a BF16 sobre 2.170 textos en dimensiones 1024, 256 y 64, y recuperacion SciFact (300 consultas).

| Cuantizacion | Tamano (bytes) | Coseno 1024 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 1.112.937.728 | 0,99987 | 0,99989 | 0,99992 | 0,7727 | 0,9020 |
| Q8_0-XL | 1.030.362.368 | 0,99982 | 0,99985 | 0,99990 | 0,7710 | 0,9003 |
| Q6_K-XL | 904.843.328 | 0,99934 | 0,99947 | 0,99966 | 0,7670 | 0,8930 |
| Q4_K_M-XL | 848.072.768 | 0,99461 | 0,99579 | 0,99734 | 0,7706 | 0,9003 |
| Q8_0 | 811.574.528 | 0,99958 | 0,99967 | 0,99979 | 0,7694 | 0,8997 |
| Q5_K_M | 577.790.016 | 0,99622 | 0,99709 | 0,99822 | 0,7682 | 0,8936 |
| Q2_K | 422.118.464 | 0,88301 | 0,90772 | 0,94098 | 0,6887 | 0,8172 |

No se publican benchmarks tipo MMLU, HumanEval o GSM8K (no aplican a un modelo de embeddings). Las cifras de SciFact muestran que la caida de calidad es despreciable hasta Q4_K_M-XL y se acentua en Q2_K (por debajo de 4,5 bits por peso, segun la propia model card, para entornos con restricciones de memoria).

## Requisitos de hardware

- VRAM estimada: la model card indica que `Q8_0` cabe en una GPU de 8 GB con contexto de 32K; Q8_0-XXL ocupa 1,11 GB de pesos, por lo que requiere alrededor de 2-3 GB de VRAM con contexto de 8K, mas el `mmproj-F16` (0,20 GB) si se procesan imagenes.
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada; por tamano cabe en cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) y no necesita A100/H100.
- Ejecucion en CPU: viable con llama.cpp dado el tamano de 0,42-1,11 GB, aunque la card no da cifras de latencia.
- Opciones de despliegue: `llama-server` de llama.cpp (build b13072, Linux x86-64) con `--embeddings --pooling last -ngl 99`; la integracion con `llama-cpp-python`, Ollama o vLLM no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles. La card no publica cifras de tokens por segundo ni de vectores por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs WeMM-Embedding-Omni-0.9B-GGUF | 752.145.216 pesos | no disponible | Texto + imagen | Apache-2.0 | GGUF | Cuantizado desde tencent/WeMM-Embedding-Omni-0.9B; MRL 64-1024 |
| tencent/WeMM-Embedding-Omni-0.9B | ~0,9B nominal | no disponible | Texto + imagen (+ audio segun el upstream) | Apache-2.0 | safetensors (no confirmado en la informacion) | Modelo base BF16 de referencia |
| Otros modelos de embeddings 0,9B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos fiables en la informacion proporcionada para establecer comparacion directa |

La comparativa con alternativas concretas de la misma categoria (por ejemplo, codificadores de embedding ligeros) no se puede completar con datos verificados en la informacion disponible, por lo que se deja marcada como "no disponible".

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni razona; solo produce vectores. No dispone de tool calling ni de agentes.
- La extraccion correcta requiere usar `wemm_embed.py` (etiqueta `` y normalizacion BF16) y pooling `last`; un uso con pooling distinto puede degradar la calidad de los embeddings.
- El audio no esta soportado en esta cuantizacion; se necesita el runtime upstream de WeMM-Embedding.
- Los idiomas soportados no se especifican en la model card; no se puede garantizar cobertura multilingue sin evaluacion propia.
- La cuantizacion Q2_K (0,42 GB) baja el coseno medio a 0,88301 en 1024 dimensiones y el nDCG@10 de SciFact a 0,6887; la propia card la recomienda solo para entornos con restricciones de memoria. Para produccion se recomienda Q4_K_M-XL o superior.
- No se documentan sesgos ni evaluaciones de alucinacion para este modelo; al ser un codificador de embeddings, el riesgo de alucinacion aplica a las respuestas aguas abajo que usen los vectores.
- La licencia Apache-2.0 permite uso comercial sin regalias, con las obligaciones standard de atribucion y NOTICE.
- La longitud de contexto maxima no esta confirmada: la card menciona 32K para Q8_0 en GPU de 8 GB y usa 8K en el ejemplo, sin fijar el limite del modelo en el repositorio.

## Enlaces

- Hugging Face del repositorio GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-0.9b-gguf/
- Documentacion de benchmarks: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/accuracy.csv
- Manifest de archivos: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/NOTICE
- Script de embeddings: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/resolve/main/wemm_embed.py
- Proyeccion multimodal: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/resolve/main/WeMM-Embedding-Omni-0.9B-mmproj-F16.gguf
- Binarios de llama.cpp (build b13072): https://github.com/ggml-org/llama.cpp/releases/download/b13072/llama-b13072-bin-ubuntu-x64.tar.gz
