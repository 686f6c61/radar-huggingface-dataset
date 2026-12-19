# sfxnz/DeepSeek-V4.1-Flash-1017-EXL3

## Resumen
`sfxnz/DeepSeek-V4.1-Flash-1017-EXL3` es un empaquetado cuantizado en formato EXL3 del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicado por el usuario `sfxnz`. Se trata de una cuantización de tipo MoE (mixture of experts) con un promedio exacto de 2,70 bits por peso (bpw) mediante codificación EXL3 MCG (trellis con K entero en {2, 3, 4} por capa y grupo de proyección), calibrada con Hessianos de activación reales. El objetivo declarado es permitir la inferencia del modelo en dos nodos NVIDIA DGX Spark (GB10) en modo tensor-parallel 2, ya que el modelo nativo en MXFP4/MXFP8 ocupa unos 510 GB y no cabe en la memoria unificada de dos Spark.

Solo se recodifican los expertos enrutados; el resto de tensores (incluido `lm_head` en MXFP8, el drafter DSpark/MTP y las tablas Engram, que residen en NVMe en tiempo de servicio) conservan sus tipos originales. El repositorio ocupa 405 GB y se distribuye con licencia MIT, etiquetado para vLLM y con pipeline `image-text-to-text`, lo que indica que el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de DeepSeek-V4.1-Flash-1017, con drafter DSpark/MTP y tablas Engram externas en NVMe |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (configuracion release); ventana de servicio de 500.000 tokens en las pruebas de rendimiento |
| Tipos de cuantizacion | EXL3 MCG trellis con K entero en {2, 3, 4} (2,70 bpw promedio en expertos enrutados); `lm_head` en MXFP8; resto de tensores en dtype original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 405 GB, con dos shards Engram de ~95 GiB cada uno; descarga mediante Hugging Face xet) |

## Arquitectura y entrenamiento
El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1017`, una arquitectura MoE multimodal (pipeline `image-text-to-text`). Esta versión concreta es una cuantización post-entrenamiento: los expertos enrutados se recodifican con EXL3 MCG (trellis de cuantización con K entero variable por capa y grupo de proyección), calibrada con Hessianos de activación reales y con K asignado según la sensibilidad medida del modelo oficial 1017. El promedio resultante es de 2,70 bpw. El `lm_head` se mantiene en MXFP8 y los expertos del drafter DSpark/MTP y el resto de tensores conservan sus dtypes originales. Las tablas Engram permanecen en NVMe durante la inferencia.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La innovación técnica destacable de este empaquetado es la reducción del tamaño a 405 GB para que quepa en dos DGX Spark (GB10) con tensor-parallel 2 sobre ConnectX RoCE, algo imposible con los formatos nativos MXFP4/MXFP8 (~510 GB).

## Capacidades
- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) verificado en las pruebas del autor (97,5% de acierto en la auditoría de think).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`; la auditoría reporta "vision Red").
- Razonamiento matemático: GSM8K con 98% de acierto en las pruebas del autor.
- Conocimiento general: MMLU con 92,54% (211/228) en la auditoría.
- Tool calling / function calling: 22/22 llamadas con argumentos exactos y 8/8 casos sin llamada, según las pruebas del autor.
- Recuperación de información en contexto largo (needle): 9/9 en 8k, 32k y 128k; 3/3 en 256k y 500k; 3/3 en 1M en la configuración release.
- Decodificación especulativa mediante drafter DSpark/MTP con verificación adaptativa (k=5 en 1-2 sesiones, k=3 en 3-4).
- Capacidades multilingües: no disponible.

## Casos de uso
- Inferencia local de un MoE multimodal de gran tamaño en dos DGX Spark: el empaquetado EXL3 de 2,70 bpw permite servir el modelo en tensor-parallel 2 sobre dos nodos GB10 con ConnectX RoCE, algo que los formatos nativos (~510 GB) no permiten por límite de memoria unificada.
- Asistente de razonamiento con modo de pensamiento: el modelo mantiene un 97,5% de acierto en la auditoría de think y 98% en GSM8K, por lo que es adecuado para tareas de razonamiento matemático y de varios pasos en entornos locales.
- Automatización con tool calling: con 22/22 llamadas con argumentos exactos y 8/8 casos sin llamada, puede integrarse en pipelines de agentes que invocan funciones externas.
- Análisis de documentos largos: la ventana de servicio de 500.000 tokens y la caché KV de 3.038.615 tokens (8 GiB en FP8, factor 6,08x) permiten procesar documentos extensos y conversaciones multi-turno con contexto muy largo; las pruebas de needle superan 256k, 500k y 1M tokens.
- Procesamiento de imágenes con texto asociado: el pipeline `image-text-to-text` y la auditoría de visión permiten tareas de descripción, extracción de información y preguntas sobre imágenes.
- Servicio de API compatible con OpenAI: el recetario del autor levanta vLLM con TP=2 y un gateway de API DeepSeek en `http://<head>:8000/v1`, utilizable como backend local para aplicaciones existentes.
- Evaluación e investigación de cuantización: el repositorio incluye recetas reproducibles con auditorías de calidad (NLL 0,14583, KL servida 0,0260 frente al 1017 nativo sin cuantizar) útiles para estudiar el impacto de EXL3 MCG en modelos MoE.

## Benchmarks y rendimiento

Rendimiento medido en 2× DGX Spark con la imagen `e22-perf7` (2026-12-04):

| Metrica | e22-perf7 (actual) | e21-perf6 | e20-perf5 |
|---|---|---|---|
| Decode prosa C1 (L.A.I.L 512 tok, t=0.2) | 41,2 tok/s | 40,9 tok/s | 39,4-42,2 tok/s |
| Greedy prosa / estructurado C1 | 53,9 / 120,9 tok/s (pico 59,3 / 124,2) | 50,6 / 103,2 tok/s | 51,7 / 105,5 tok/s |
| Agregado C4 (4 flujos, prosa / estructurado) | 102,4 / 279,3 tok/s | 101,9 / 274,2 tok/s | 98,1-107,1 / 275,3-276,2 tok/s |
| Prefill en frio (4K / 16K / 64K) | 2.684 / 4.059 / 4.499-4.572 tok/s | 2.632 / 3.550 / 3.876-3.888 tok/s | 2.405 / 3.326 / 3.568-3.661 tok/s |
| TTFT en frio con prompt corto | 91,0 / 118,1 ms (min 89,1 ms) | 103,6 / 119,2 ms | 135,3 ms |
| Capacidad de cache KV (ventana 500K, batch 8192) | 3.038.615 tokens (8,0 GiB FP8, 6,08x) | 2.278.965 tokens (6,0 GiB, 4,56x) | 2.278.965 tokens (6,0 GiB, 4,56x) |
| Arranque en frio | 66,0 s listo / 82,3 s total @ 8 GiB | 80,5 s listo | 91,3 s listo |

Calidad (auditoria completa `e22-perf7`): NLL 0,14583; GSM8K 98%; think 97,5%; MMLU 92,54% (211/228); tool calls 100%; needle 9/9; vision Red; KL servida 0,0260 frente al 1017 nativo sin cuantizar; 0/0 errores de sanitizer; soak de 1,024M tokens superado.

## Requisitos de hardware
- Dos nodos NVIDIA DGX Spark (GB10) en tensor-parallel 2, enlazados por cable directo ConnectX RoCE (por defecto `HEAD_IP=10.100.8.1`, `WORKER_HOST=spark2`, interfaz `enp1s0f1np1`, RoCE dual-rail `rocep1s0f1,roceP2p1s0f1`).
- Unos 450 GB de disco libre por nodo; los dos shards Engram ocupan ~95 GiB cada uno y residen en NVMe durante el servicio.
- Docker y `hf` (o `huggingface-cli`) en ambos nodos, y SSH sin contraseña del head al worker.
- No cabe en GPU de consumo: el empaquetado está pensado para 2× DGX Spark y requiere la imagen `dsv41-flash-exl3-sm121:e22-perf7`; las wheels estándar de vLLM y ExLlamaV3 no cargan este modelo.
- Despliegue mediante vLLM (TP=2) con el recetario del autor (`./run.sh`), que construye la imagen, descarga el pack en ambos nodos y levanta vLLM más el gateway de API DeepSeek; parada con `./stop.sh`.
- Rendimiento y latencia: ver la tabla de benchmarks (41,2 tok/s en prosa C1, 53,9 / 120,9 tok/s greedy, TTFT mínimo de 89,1 ms, arranque en frío de 66,0 s listo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 (este) | no disponible (MoE, 405 GB en EXL3 2,70 bpw) | hasta 1.048.576 tokens | GSM8K 98%, MMLU 92,54%, 41,2 tok/s en 2× DGX Spark | MIT | Hugging Face (110 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (nativo) | no disponible | no disponible | KL servida 0,0260 frente a este pack | no disponible | Hugging Face (modelo base) |
| Versiones nativas MXFP4/MXFP8 del 1017 | no disponible (~510 GB) | no disponible | no disponible | no disponible | no cabe en 2× DGX Spark UMA |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Es una cuantización de 2,70 bpw: la auditoría reporta una KL servida de 0,0260 frente al 1017 nativo sin cuantizar, lo que implica una degradación pequeña pero medible respecto al modelo original.
- Requiere hardware muy específico (2× DGX Spark GB10 con ConnectX RoCE) y una imagen Docker concreta (`e22-perf7`); las wheels estándar de vLLM y ExLlamaV3 no cargan el modelo, y la imagen anterior `canonical-e14` no soporta K mixto.
- La descarga depende de Hugging Face xet: no debe definirse `HF_HUB_DISABLE_XET`, y los shards Engram (~95 GiB cada uno) exigen ~450 GB de disco libre por nodo.
- Las tablas Engram permanecen en NVMe durante el servicio, por lo que el rendimiento depende del almacenamiento local.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no se han publicado evaluaciones específicas en la información proporcionada).
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes derivados deben verificarse por separado.
- Los benchmarks de calidad del autor proceden de conjuntos reducidos (MMLU 4×57 = 228 preguntas, GSM8K-100, needle 9/9), por lo que deben interpretarse con cautela.

## Enlaces
- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Recetario de despliegue (2× DGX Spark, vLLM TP=2): https://github.com/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw-vLLM-2x-DGX-Spark
- Descarga: `hf download sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 --revision 2.7bpw-mcg-hq`
