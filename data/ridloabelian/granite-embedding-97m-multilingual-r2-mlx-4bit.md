# ridloabelian/granite-embedding-97m-multilingual-r2-mlx-4bit

## Resumen

`ridloabelian/granite-embedding-97m-multilingual-r2-mlx-4bit` es un port a MLX en cuantizacion de 4 bits (`group_size=32`) del modelo de embeddings `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM. El autor del port es el usuario de Hugging Face `ridloabelian` y el modelo base pertenece a la familia Granite de IBM. Su proposito es generar embeddings de texto L2-normalizados de 384 dimensiones para tareas de recuperacion y busqueda semantica multilingue.

La relevancia de esta variante concreta es de despliegue: reduce el archivo de pesos original en BF16 (185,86 MB) a 58,11 MB, un 3,20x menos, y permite ejecutar el encoder en Apple Silicon mediante MLX con una latencia de 9,71 ms por lote de 12 textos en un Apple M4 Pro de 24 GB, frente a 28,14 ms del modelo de referencia en PyTorch FP32 sobre CPU (2,90x de mejora). La perdida de fidelidad medida es de una similitud coseno media de 0,987886 respecto a la referencia FP32.

El modelo conserva las caracteristicas del base: arquitectura ModernBERT con atencion de ventana deslizante local de 128 tokens y atencion global alternada, ventana de contexto de 32.768 tokens, soporte declarado de mas de 200 idiomas (etiquetados en la ficha: en, id, ar, fr, de, es, ja y zh) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con atencion local de ventana deslizante de 128 tokens alternada con atencion global, SwiGLU (silu), comprension de RoPE dual global/local (frecuencias 150000.0 y 160000.0) |
| Parametros totales | 97,44 millones (en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4 bits con `group_size=32` (version publicada); el autor documenta tambien 8 bits con `group_size=64` y FP16 en su tabla de benchmarks, no publicados en este repo |
| Idiomas soportados | Multilingue; 200+ idiomas en el modelo base, con etiquetas explicitas para en, id, ar, fr, de, es, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), con implementacion propia en `granite_modernbert_mlx.py` |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT orientado a extraccion de caracteristicas (`feature-extraction`) en modo solo codificador. El port en MLX incluye una implementacion autocontenida (`granite_modernbert_mlx.py`) que reproduce la atencion de ventana deslizante local con `local_attention=128` alternada con capas de atencion global, el uso de dos frecuencias de RoPE distintas para las capas locales y globales (150000.0 y 160000.0), bloques feed-forward con activacion SwiGLU (`silu`) y una mascara de atencion segura para precision FP16. La salida es un embedding de 384 dimensiones L2-normalizado obtenido del token CLS.

La cuantizacion aplicada es de 4 bits con `group_size=32`, lo que rebaja los pesos a 58,11 MB. El autor indica que el proceso de cuantizacion se valido con una recarga limpia desde disco umbral exacto ("clean disk reload round-trip"), comparando recuperacion por pares entre variantes. Sobre los datos de entrenamiento (tokens, composicion del corpus, etapas de ajuste como RLHF o DPO) la informacion disponible no proporciona datos: son los del modelo base de IBM, no los del port. No se documentan innovaciones de entrenamiento adicionales a las heredadas del modelo base.

## Capacidades

- Generacion de embeddings de texto densos de 384 dimensiones con normalizacion L2, para similitud coseno y busqueda vectorial.
- Recuperacion y ranking de fragmentos (retrieval) sobre documentos largos, gracias al contexto de 32.768 tokens.
- Busqueda semantica multilingue en mas de 200 idiomas segun el modelo base, con cobertura declarada de en, id, ar, fr, de, es, ja y zh.
- Clustering y clasificacion no supervisada mediante la similitud de embeddings.
- Deduplicacion de documentos y deteccion de similitud parafrastica.
- Inferencia en Apple Silicon optimizada mediante MLX, con soporte de cuantizacion de 4 bits.
- No soporta generacion de texto autoregresiva, tool calling, agentes, razonamiento multi-paso ni vision/audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica multilingue en un catalogo de productos o base documental: se indexan los chunks con embeddings de 384 dimensiones y se consulta por similitud coseno; los 32.768 tokens de contexto permiten indexar documentos extensos sin partir en exceso el texto.
- RAG en local sobre Apple Silicon: al ocupar 58,11 MB de pesos y soportar MLX, se puede ejecutar el encoder dentro de un portatil con chip M-series sin depender de GPU dedicada ni de la nube, con latencias de unos 9,71 ms por lote de 12 textos.
- Deteccion de duplicados y near-duplicates multilingues en el tratamiento de un corpus (por ejemplo, articulos en ingles, frances y arabe que describen el mismo hecho), usando el umbral de similitud coseno.
- Clustering tematico de tickets o feedback de usuario multilingue antes de asignarlos a equipos de soporte; la L2-normalizacion facilita el uso directo de k-means o agrupamiento jerarquico sobre los vectores.
- Re-ranking dentro de un pipeline de recuperacion hibrida: se obtienen candidatos con una busqueda lexical (BM25) y se reordenan con los embeddings del modelo, aprovechando el rendimiento de inferencia en CPU Apple.
- Herramienta de exploracion semantica en una aplicacion de escritorio para macOS: la implementacion autocontenida en un unico archivo `granite_modernbert_mlx.py` reduce las dependencias y facilita empaquetarla.
- Evaluacion comparativa de calidad de embeddings entre cuantizaciones: el autor documenta que la variante 4-bit (`gs=32`) mantiene 6/6 de precision pairwise contra la referencia FP32, lo que permite validar el impacto de cuantizar antes de desplegar en produccion.

## Benchmarks y rendimiento

El autor publica comparativas de paridad numerica y latencia medidas sobre un lote de 12 frases multilingues (indonesio, arabe, ingles, frances, japones y codigo Python) con MLX 0.33.0 frente a referencia PyTorch 2.16.0 FP32 sobre CPU, en un Apple M4 Pro de 24 GB:

| Variante | Tamano de pesos | Latencia lote (12 textos) | Speedup vs PT CPU | Similitud coseno media vs PT FP32 | Coseno minimo vs PT FP32 | Precision pairwise |
|---|---|---|---|---|---|---|
| PyTorch FP32 (CPU) | 185,86 MB (archivo BF16) | 28,14 ms | 1,00x | 1,000000 | 1,000000 | 6/6 |
| MLX FP16 | 185,86 MB | 9,57 ms | 2,94x | 0,999999 | 0,999999 | 6/6 |
| MLX 8-bit (`gs=64`) | 98,76 MB | 9,68 ms | 2,91x | 0,999937 | 0,999901 | 6/6 |
| MLX 4-bit (`gs=64`) | 52,30 MB | 9,67 ms | 2,91x | 0,982156 | 0,971172 | 6/6 |
| MLX 4-bit (`gs=32`, publicado) | 58,11 MB | 9,71 ms | 2,90x | 0,987886 | 0,980908 | 6/6 |

Estos datos miden paridad numerica y latencia, no calidad de tarea (MTEB u otros). No se han publicado resultados de benchmarks de calidad de recuperacion o clasificacion en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 58,11 MB de pesos en la cuantizacion 4-bit `gs=32`; el autor reporta 185,86 MB para las variantes FP16 y BF16.
- Hardware objetivo: Apple Silicon con MLX; los benchmarks se han medido en un Apple M4 Pro de 24 GB de memoria unificada.
- GPU dedicadas (NVIDIA/AMD): no disponible, el repo solo incluye formato MLX, no GGUF ni safetensors estandar.
- Cabe en una GPU de consumo: no aplica en su formato MLX; el modelo base tiene un tamano de 97,44 M de parametros, pero no se dispone de datos de despliegue en GPU de consumo para este port.
- Opciones de despliegue: MLX (`pip install mlx`), con la implementacion `granite_modernbert_mlx.py` incluida en el repo y carga mediante `snapshot_download` de `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,71 ms por lote de 12 textos en M4 Pro 24 GB con MLX 0.33.0; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notes |
|---|---|---|---|---|---|---|
| `ridloabelian/granite-embedding-97m-multilingual-r2-mlx-4bit` (este) | 97,44 M | 32.768 tokens | 200+ | Apache-2.0 | MLX 4-bit | Port comunitario, 58,11 MB, solo Apple Silicon |
| `ibm-granite/granite-embedding-97m-multilingual-r2` | 97,44 M | 32.768 tokens | 200+ | Apache-2.0 | safetensors BF16 (185,86 MB) | Modelo base oficial de IBM, multiplataforma |
| `ridloabelian/granite-embedding-97m-multilingual-r2-mlx-4bit` variante 8-bit (`gs=64`) | 97,44 M | 32.768 tokens | 200+ | Apache-2.0 | MLX 8-bit | Documentada por el autor (98,76 MB, coseno medio 0,999937), no publicada en este repo |
| Modelos de embeddings multilingues de ~100M alternativos | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

La comparativa se limita al ecosistema del propio proyecto: no se dispone en la informacion entregada de benchmarks ni de fichas de otros modelos de embeddings de tamano similar con los que confrontar.

## Limitaciones y advertencias

- Es un port comunitario (autor `ridloabelian`, 0 descargas y 0 likes en el momento de los datos), no un release oficial de IBM; no hay garantia de mantenimiento ni de soporte.
- La cuantizacion de 4 bits introduce una perdida medible de fidelidad: similitud coseno media de 0,987886 y minima de 0,980908 respecto a la referencia FP32, frente a 0,999999 en FP16. Para tareas sensibles a umbrales de similitud conviene re-validar el umbral.
- Es un modelo exclusivamente de extraccion de caracteristicas: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- La ventana de 32.768 tokens esta limitada por la arquitectura ModernBERT; los documentos que la superen deben fragmentarse.
- No se proporcionan datos sobre sesgos por idioma o dominio; al ser un modelo multilingue heredado del base, el comportamiento en idiomas con poca representacion puede degradarse.
- El formato MLX solo se ejecuta en Apple Silicon; emplearlo en servidores Linux con GPU requiere reconvertir al formato del modelo base.
- No se publican resultados de tareas de calidad (MTEB, MIRACL u similares) en la informacion disponible; la evaluacion del autor se centra en paridad numerica y latencia.
- Licencia Apache-2.0: permite uso comercial con obligaciones de atribucion y aviso de licencia; verificar en el modelo base si existen condiciones adicionales.

## Enlaces

- Repositorio Hugging Face del port: https://huggingface.co/ridloabelian/granite-embedding-97m-multilingual-r2-mlx-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Libreria MLX: no disponible enlace especifico en la informacion proporcionada
- Paper, blog o demo del autor del port: no disponible en la informacion proporcionada
