# raahemnabeel/qwen3-vl-embedding-8b

## Resumen

`raahemnabeel/qwen3-vl-embedding-8b` es un port para hardware Tenstorrent (Blackhole: p100, p150, p300, p300x2, p150x2 y p150x4) del modelo multimodal de embeddings `Qwen/Qwen3-VL-Embedding-8B` del equipo Qwen, con los pesos sin modificar. Convierte texto, imagenes, capturas de pantalla, video o combinaciones de ellos en un unico vector L2-normalizado de 4096 dimensiones en un espacio compartido, con dimensiones Matryoshka reducibles hasta 64. Se sirve mediante una API HTTP estilo OpenAI en el endpoint `/v1/embeddings`.

El modelo resuelve tareas de recuperacion en primera etapa, clustering y clasificacion sobre contenido multimodal, y esta pensado para combinarse con `Qwen3-VL-Reranker-8B` en una segunda etapa de reordenacion. No es un modelo generativo: su pipeline es `feature-extraction`.

Es relevante ahora porque permite desplegar un modelo de embeddings multimodal de 8B parametros sobre aceleradores Tenstorrent en lugar de GPU NVIDIA, con una fidelidad numerica frente a la referencia de Hugging Face medida en coseno medio de 0.9977 sobre un conjunto fijo de 81 entradas y con rendimiento de reordenacion equivalente o superior en los subconjuntos evaluados (NDCG@10 de 91.87 frente a 91.83 en MTEB reranking en ingles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL; stack Qwen3-VL con torre de vision ViT Qwen3.6 para Blackhole) |
| Parametros totales | 8B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (las entradas que superan ese limite devuelven error 400); presupuesto de pixel de 7680 tokens para video |
| Tipos de cuantizacion | no disponible (el paquete usa pesos convertidos para TTNN; no se especifican formatos de cuantizacion) |
| Idiomas soportados | 30+ idiomas en texto (segun la model card); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (checkpoint original de Hugging Face mas pesos convertidos para TTNN; tamano del repo 1.0 GB) |

## Arquitectura y entrenamiento

El paquete es un port a TTNN del modelo `Qwen/Qwen3-VL-Embedding-8B` del equipo Qwen, con pesos sin modificar. La implementacion vive en `models/autoports/qwen_qwen3_vl_embedding_8b` dentro del stack compartido `models/autoports/qwen_qwen3_vl_reranker_8b`, y la torre de vision corresponde al ViT Qwen3.6 de Blackhole del bundle Ornith-1.5. El modelo produce embeddings multimodales en un espacio compartido: cada entrada (texto, imagen, video o mezcla) se proyecta a un vector L2-normalizado de 4096 dimensiones, con soporte de dimensiones Matryoshka (se toman los primeros valores y se re-normalizan) hasta 64 dimensiones.

El modelo base se sirve en el commit `2c4565515e0f265c6511776e7193b22c0968ddc7` de `Qwen/Qwen3-VL-Embedding-8B`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. En el plano de despliegue, cada chip Tenstorrent contiene una copia completa del modelo, por lo que el escalado entre chips es de paralelismo de datos: mas chips implican mas entradas por segundo, no un modelo mas grande.

## Capacidades

- Generacion de embeddings multimodales: texto, imagenes, capturas de pantalla, video o mezclas de ellos en un unico espacio vectorial de 4096 dimensiones.
- Dimensiones Matryoshka reducibles de 64 a 4096, con re-normalizacion de los valores iniciales.
- Instrucciones por peticion (`instruction`) para separar el tratamiento de consultas y documentos en recuperacion.
- Entradas por lotes de 1 a 1000 elementos por peticion.
- Imagenes en cualquier formato PIL, en base64 o como URL `data:image/...;base64,`, hasta 16 imagenes por entrada.
- Video en base64 (mp4, webm y otros) con parametro `fps`, hasta 64 fotogramas (presupuesto oficial de 7680 tokens de pixel), o como lista de fotogramas en base64.
- Formato de codificacion de salida `float` o `base64` (float32 little-endian).
- Capacidades multilingues: 30+ idiomas en texto.
- Soporte de codigo como dominio de embedding.
- No es un modelo generativo: no hay chat, tool calling ni razonamiento multi-paso.

## Casos de uso

- Recuperacion en primera etapa sobre corpus mixtos: indexar texto, imagenes y paginas de documento en un unico indice vectorial y consultar con texto o imagen; la ventana de 8192 tokens y las dimensiones Matryoshka permiten ajustar coste de almacenamiento y precision.
- Reordenacion en dos etapas: emparejar este modelo con `Qwen3-VL-Reranker-8B` para reordenar los candidatos recuperados, un patron habitual en pipelines RAG multimodales.
- Busqueda de imagenes por descripcion textual: emitir la consulta con `instruction` y los documentos sin ella, usando el endpoint `/v1/embeddings` con entradas de tipo imagen.
- Clustering y clasificacion de documentos: agrupar paginas escaneadas, capturas o articulos por similitud coseno en el espacio compartido, sin necesidad de OCR previo.
- Busqueda sobre video: indexar fotogramas muestreados a 1 fps (hasta 64 fotogramas por entrada) y recuperar clips relevantes mediante consultas de texto o imagen.
- Deteccion de duplicados y deduplicacion de catalogos multimodales: comparar embeddings de 64 a 4096 dimensiones para identificar elementos repetidos entre texto e imagenes.
- Recuperacion de codigo y documentacion tecnica: el modelo cubre el dominio de codigo en el mismo espacio que el texto natural, util para buscar fragmentos en repositorios junto a su documentacion.
- Escalado horizontal en infraestructura Tenstorrent: con un perfil `p300x2` (cuatro chips) se obtiene aproximadamente cuatro veces el rendimiento de un `p150`, lo que permite servir cargas de indexacion masivas.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Este paquete | Referencia HF | Tamano |
|---|---|---:|---:|---:|
| Conjunto fijo de 81 entradas | Coseno a HF fp32 (media / min) | 0.9977 / 0.9926 | 1 | 81 entradas |
| Consultas de texto (con instruccion) | Coseno (media / min) | 0.9984 / 0.9971 | no disponible | 24 |
| Consultas de imagen | Coseno (media / min) | 0.9950 / 0.9944 | no disponible | 5 |
| Textos (10 idiomas) | Coseno (media / min) | 0.9993 / 0.9986 | no disponible | 20 |
| Codigo | Coseno (media / min) | 0.9991 / 0.9989 | no disponible | 8 |
| Imagenes | Coseno (media / min) | 0.9960 / 0.9926 | no disponible | 20 |
| Videos | Coseno (media / min) | 0.9960 / 0.9943 | no disponible | 4 |
| MTEB reranking, ingles (SciDocsRR + AskUbuntuDupQuestions, subconjunto), ranking por coseno | NDCG@10 | 91.87 | 91.83 | 60 de 60 grupos |
| MIRACL reranking, subconjunto de / ja / ar, ranking por coseno | NDCG@10 | 98.50 | 97.95 | 45 de 45 grupos |
| ViDoRe v3 (HR + computer science), paginas de documento | no disponible (dato truncado en la informacion proporcionada) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Hardware soportado: Tenstorrent Blackhole en los perfiles `p100`, `p150` (por defecto), `p300`, `p300x2`, `p150x2` y `p150x4`. No se menciona soporte para GPU NVIDIA ni Apple.
- Memoria: no se indica VRAM; el requisito de memoria es la propia del acelerador Tenstorrent, con una copia completa del modelo por chip. Se exige montar 1 GB de hugepages en `/dev/hugepages-1G` y disponer de unos 20 GB de disco libre para el checkpoint y sus pesos convertidos.
- Escalado: `p300` (dos chips de una placa) ofrece aproximadamente el doble de rendimiento que `p150`; `p300x2` (QuietBox 2, dos placas, cuatro chips) ofrece aproximadamente el cuadruple.
- Perfiles equivalentes: `p100` usa el mismo codigo y pesos por chip que `p150`, con velocidad similar.
- Despliegue: `tt serve raahemnabeel/qwen3-vl-embedding-8b` (requiere Tenstorrent CLI `tt`, instalable con `uv tool install tenstorrent`, y Docker) o `tt-model serve` sin el CLI; en `p100` hay que anadir `--profile p100`. El servidor escucha en el puerto 20000 (o el siguiente libre) y expone `POST /v1/embeddings`, `GET /health` y `GET /v1/models`.
- Arranque: la primera ejecucion compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`. `GET /health` devuelve 503 hasta que el modelo esta caliente o mientras un chip esta caido.
- Latencia y throughput: no se proporcionan cifras absolutas; solo relaciones relativas entre perfiles. Cada chip mantiene copia completa del modelo, por lo que el rendimiento escala de forma aproximadamente lineal con el numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `raahemnabeel/qwen3-vl-embedding-8b` | 8B | 8192 tokens | Embedding multimodal, port Tenstorrent | apache-2.0 | Hugging Face, despliegue TTNN en Blackhole |
| `Qwen/Qwen3-VL-Embedding-8B` | 8B | no disponible | Embedding multimodal | apache-2.0 | Hugging Face (referencia original) |
| `Qwen3-VL-Reranker-8B` | 8B | no disponible | Reranker multimodal (segunda etapa) | no disponible | Hugging Face; comparte stack con este port |

No se dispone de datos de otros modelos de embeddings multimodales de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no mantiene conversaciones, no hace tool calling ni razonamiento multi-paso.
- Las entradas que exceden los 8192 tokens devuelven error 400; los videos estan limitados a 64 fotogramas (presupuesto de 7680 tokens de pixel).
- Las URLs no se aceptan por defecto: el servidor rechaza URLs salvo que se defina `QWEN3VL_RERANKER_ALLOW_URLS=1`, lo que implica un riesgo de seguridad si se habilita en produccion.
- El servidor HTTP en el puerto 20000 expone las formas de peticion y respuesta propias del modelo, no una API de chat compatible con OpenAI; solo `/v1/embeddings` sigue el formato de OpenAI.
- Requiere hardware Tenstorrent Blackhole, Docker y hugepages de 1 GB montadas en `/dev/hugepages-1G`; no hay ruta documentada para GPU convencional.
- La primera puesta en marcha tarda varios minutos por la compilacion de kernels.
- La fidelidad numerica frente a la referencia fp32 no es exacta: el minimo de similitud coseno observado en el conjunto fijo es 0.9926, por lo que puede haber diferencias menores en rankings muy ajustados.
- El modelo es una distribucion derivada de terceros (`raahemnabeel`), no una publicacion oficial de Qwen; la licencia apache-2.0 debe verificarse frente a la del modelo base antes de uso comercial.
- No hay informacion sobre sesgos, tasa de alucinacion (no aplica en un modelo de embeddings, aunque si posibles errores de recuperacion) ni cobertura exacta de idiomas.
- El resultado de ViDoRe v3 esta incompleto en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raahemnabeel/qwen3-vl-embedding-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Repositorio de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
