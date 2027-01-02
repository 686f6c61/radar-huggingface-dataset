# Xylolabs/WeMM-Embedding-Omni-9B-MLX-5bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-5bit es una cuantizacion en formato MLX del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a recuperacion de informacion y similitud semantica entre textos, con vectores de 4096 dimensiones que pueden truncarse a 256 y 64 dimensiones.

La particularidad de esta build es que emplea cuantizacion afin con grupos de 64: las proyecciones gate y up de la FFN usan 5 bits y el resto de pesos cuantizados usan 6 bits. El resultado es un archivo de pesos de 6.046.465.136 bytes (6,24% menor que la build MLX de 6 bits de Xylolabs y 28,30% menor que la de 8 bits).

Esta variante incluye unicamente la torre de texto: no admite entradas de imagen, video ni audio. Esta orientada a equipos que trabajen en entornos Apple con el framework MLX y necesiten un modelo de embeddings compacto de aproximadamente 6 GB, manteniendo un nDCG@10 en SciFact (4096 dimensiones) de 71,88, ligeramente superior al BF16 de referencia (71,70).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en los tags; solo torre de texto) |
| Parametros totales | No disponible (el recuento de parametros de la fuente no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixed 5/6-bit (cuantizacion afin con grupos de 64; gate y up de la FFN a 5 bits, resto a 6 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano de repo 6,1 GB |

## Arquitectura y entrenamiento

La model card de esta build no detalla la arquitectura interna ni el procedimiento de entrenamiento del modelo base. Los metadatos indican que se trata de un modelo de la familia qwen3_5 y que su uso es feature-extraction: genera embeddings a partir del estado oculto del ultimo token especial `` (id 248077), normalizados L2 en float32. Las dimensiones de salida son 4096, o 256 y 64 mediante truncado seguido de normalizacion.

La cuantizacion se aplica con MLX sobre el modelo base tencent/WeMM-Embedding-Omni-9B en la revision `933e6effc473c65757727bc549102b4d4a275a27`. Se incluye la licencia Apache-2.0 original junto con un NOTICE que indica que los pesos fueron modificados mediante cuantizacion. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto de 4096 dimensiones, con truncado nativo a 256 y 64 dimensiones.
- Recuperacion de informacion y busqueda semantica (evaluada en SciFact con nDCG@10).
- Calculo de similitud entre consultas y documentos mediante producto escalar de embeddings normalizados.
- Formato de entrada uniforme para consultas y documentos, sin instruccion adicional; documentos con titulo como `title + " " + texto`.
- Extraccion de caracteristicas (pipeline feature-extraction) en entornos MLX.
- No soporta vision, video ni audio: solo se incluye la torre de texto.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Busqueda semantica sobre corpus documentales: indexar documentos con embeddings de 4096 dimensiones y recuperar los mas afines a una consulta; la evaluacion en SciFact (300 consultas, 5.183 documentos) respalda el rendimiento en este escenario.
- Sistemas RAG en entornos Apple Silicon: la build MLX permite generar embeddings localmente en macOS sin GPU NVIDIA, con un uso de memoria de aproximadamente 6 GB.
- Deduplicacion y agrupacion de textos: calcular embeddings normalizados y usar el producto escalar para detectar documentos casi identicos o agrupar por similitud.
- Clasificacion por vecino mas cercano: usar los embeddings como caracteristicas de entrada para clasificadores ligeros sobre dominios especificos.
- Filtrado y recomendacion de contenidos: recuperar articulos, noticias o fichas similares a partir de una consulta en lenguaje natural con titulo y cuerpo.
- Versionado compacto en memoria: emplear las salidas truncadas a 256 o 64 dimensiones cuando el almacenamiento de vectores sea un cuello de botella, con perdida moderada de nDCG@10 (68,69 y 58,64 frente a 71,88).

## Benchmarks y rendimiento

Resultados de recuperacion en SciFact (300 consultas, 5.183 documentos), nDCG@10 en porcentaje y similitud coseno media frente al BF16:

| Pesos | Bytes | nDCG@10 4096d | nDCG@10 256d | nDCG@10 64d | Coseno medio al BF16 |
|---|---:|---:|---:|---:|---:|
| Esta build: MLX mixed 5/6-bit | 6.046.465.136 | 71,883947 | 68,690916 | 58,644787 | 0,998186 |
| Xylolabs MLX 6-bit | 6.449.118.001 | 71,822732 | 68,410653 | 58,836229 | 0,998508 |
| Xylolabs MLX 8-bit | 8.432.776.252 | 71,615808 | 68,574809 | 58,367078 | 0,999739 |
| Tencent GGUF Q4_K_M | 9.146.322.240 | 70,722090 | 68,641664 | 57,543020 | 0,995657 |
| aiohow MLX 6-bit (incluye pesos de medios) | 10.725.486.418 | 71,987252 | 68,535486 | 58,234912 | 0,998510 |
| aiohow MLX 8-bit (incluye pesos de medios) | 12.455.114.226 | 71,571492 | 68,737169 | 58,381207 | 0,999741 |
| BF16 | 18.941.147.978 | 71,703984 | 68,461788 | 58,270033 | 1,000000 |

Esta build supera al BF16 en +0,18, +0,23 y +0,37 puntos de nDCG en 4096, 256 y 64 dimensiones respectivamente, y queda 0,19 puntos por debajo de la build MLX de 6 bits en 64 dimensiones. Las mediciones se realizaron con MLX sobre GPU NVIDIA en Linux.

## Requisitos de hardware

- Memoria para pesos: aproximadamente 6 GB, mas memoria de trabajo para el lote; el archivo de pesos mide 6.046.465.136 bytes.
- Entorno previsto: MLX, con versiones indicadas en la model card (mlx==0.33.0, mlx-lm==0.32.2) y dependencias tokenizers y huggingface_hub.
- GPU: no se detallan modelos recomendados. Las mediciones de la model card se hicieron con MLX sobre GPU NVIDIA bajo Linux, aunque MLX esta orientado a Apple Silicon.
- No cabe en GPU consumer con menos de 6 GB de VRAM; requiere al menos ~6 GB mas memoria de trabajo del lote.
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el metodo documentado es la carga mediante el modulo `wemm_mlx` (`load`, `encode`) tras `snapshot_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Build | Bytes (pesos) | nDCG@10 4096d | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Esta build MLX mixed 5/6-bit | 6,05 GB | 71,88 | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs MLX 6-bit | 6,45 GB | 71,82 | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs MLX 8-bit | 8,43 GB | 71,62 | Apache-2.0 | Hugging Face (Xylolabs) |
| Tencent GGUF Q4_K_M | 9,15 GB | 70,72 | Apache-2.0 | Hugging Face (Tencent) |
| aiohow MLX 6-bit (con medios) | 10,73 GB | 71,99 | No disponible | Hugging Face (aiohow) |
| BF16 | 18,94 GB | 71,70 | Apache-2.0 | Hugging Face (Tencent) |

La comparativa se limita a builds del mismo modelo base; no se dispone de datos de modelos de embeddings alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo torre de texto: no admite imagen, video ni audio. Si el caso de uso requiere multimodalidad, esta build no sirve.
- El recuento de parametros del repositorio no esta verificado, por lo que no debe inferirse tamano de pesos ni VRAM a partir de el.
- Tasas de alucinacion no aplican directamente al tratarse de un modelo de embeddings, pero la calidad de recuperacion depende del dominio; la evaluacion solo cubre SciFact.
- Idiomas soportados no disponibles: no se garantiza rendimiento multilingue.
- Longitud de contexto no disponible: no se puede planificar el truncado de documentos largos a partir de la informacion publicada.
- El truncado a 256 y 64 dimensiones reduce el nDCG@10 (68,69 y 58,64 frente a 71,88), por lo que conviene validar el equilibrio almacenamiento/precision en el dominio de uso.
- La licencia Apache-2.0 permite uso comercial, pero la model card exige conservar el LICENSE y el NOTICE que indica que los pesos fueron modificados por cuantizacion.
- Depende de MLX: el despliegue en servidores Linux con GPU NVIDIA no sigue el camino estandar documentado (la model card documento mediciones en ese entorno, pero la carga habitual es MLX).
- El texto de la model card indica "MLX mixed 5/6-bit" mientras que los tags del repositorio incluyen "6-bit"; conviene verificar la configuracion de cuantizacion antes de integrarlo.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad sobre esta build.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-5bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Datos de evaluacion (CSV e intervalos emparejados): carpeta 59-evidence-0600 del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
