# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear

## Resumen

Selenite-Qwen4-35B-A3B-Abliterated-Clear es una variante "abliterated" (sin mecanismos de rechazo) del checkpoint multimodal Qwen/Qwen4-35B-A3B, publicada por Tsotchke Corporation el 15 de diciembre de 2026. El modelo base es un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos, con 40 capas, 256 expertos enrutados, vision multimodal, Per-Layer Embeddings y Multi-Token Prediction. Esta version concreta ha sido sometida a un proceso de abliteracion (Heretic v2.1.0, Trial 47) y empaquetada con compresion sin perdida GeoRefine BCTX v2.

El checkpoint resultante ocupa 74,55 GB en el repositorio frente a los 113,68 GB del BF16 restaurado (factor 1,5249x), lo que permite servirlo en una unica GPU de 96 GB con 26,16 GiB de margen. Se distribuye en un formato comprimido propietario que requiere georefine-runtime >=3.9.0 y una decodificacion bit-exacta a safetensors BF16 antes de usar vLLM, SGLang, Transformers, MLX o llama.cpp.

Su relevancia radica en que combina tres elementos poco habituales: una ventana nativa de 1M tokens, preservacion de los 31 cabezales de decodificacion especulativa `mtp.*` (1.466/1.466 tensores verificados) y la eliminacion de rechazos (0/100 segun el autor, KL = 0,1727), todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE, 40 capas, 256 expertos enrutados, Per-Layer Embeddings, Multi-Token Prediction) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1M tokens (nativa, segun el autor) |
| Tipos de cuantizacion | BF16 (bit-exact, sin cuantizacion con perdida); empaquetado BCTX v2 sin perdida; familia MLX E4M8 en Metal |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | BCTX v2 empaquetado (requiere georefine-runtime >=3.9.0) que restaura a safetensors BF16 estandar |

Datos adicionales: tamano del repositorio 74,5 GB (74,55 GB comprimidos, 113,68 GB restaurados en BF16); pipeline `image-text-to-text`; libreria `transformers`; 233 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados que activa unicamente 3B de los 35B parametros por token, lo que reduce el coste de inferencia manteniendo la capacidad de representacion. Incluye capacidades multimodales (entrada de imagen y texto), Per-Layer Embeddings y cabeceras de Multi-Token Prediction, un mecanismo de decodificacion especulativa que predice varios tokens por paso. Los 31 cabezales `mtp.*` se conservan intactos tras el postprocesado.

El postentrenamiento aplicado por Tsotchke Corporation no es un finetune supervisado clasico, sino un proceso de abliteracion con Heretic v2.1.0 (Trial 47): se modifican las direcciones de los pesos asociadas al rechazo de peticiones, reportando 0/100 respuestas de rechazo y una divergencia KL de 0,1727 respecto al modelo original. Sobre esa version se aplica una compresion GeoRefine BCTX v2 declarada como lossless (0 bit flips, factor 1,5249x) verificada bit a bit en los 1.466 tensores. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y conocimiento general (etiquetas `reasoning`, `conversational`).
- Generacion y edicion de codigo, con resultados declarados de 92,5% pass@1 en HumanEval (N=40, ejecucion real).
- Razonamiento matematico (GSM8K 90,62% exact match en modo greedy).
- Vision: pipeline `image-text-to-text`, con soporte de entrada de imagenes junto a texto.
- Uso agentico: etiquetas `agentic` y soporte de MTP para decodificacion especulativa; la model card no detalla tool calling explicitamente.
- Multilingue: ingles, chino y otros idiomas (etiqueta `multilingual`).
- Contexto muy largo: ventana nativa de 1M tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Modo sin rechazos (abliterated): no aplica filtros de rechazo segun el autor (0/100 refusals), lo que permite generar contenido que el modelo original rechazaria.
- Decodificacion especulativa con los 31 cabezales `mtp.*` conservados para acelerar la generacion.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno largas con historial completo y documentos de soporte adjuntos sin truncar.
- Generacion de codigo en produccion: el 92,5% de pass@1 en HumanEval y la arquitectura MoE activando 3B parametros lo hacen viable como asistente de codigo en pipelines de CI/CD con latencia contenida.
- Analisis de documentos legales o academicos: el contexto de 1M tokens permite procesar informes completos o libros en una sola pasada para resumen, extraccion y preguntas sobre el contenido.
- Revision de codigo y analisis de repositorios: el modelo multimodal puede procesar capturas de interfaz o diagramas junto a texto y codigo en tareas de depuracion.
- Investigacion sobre alineacion y seguridad: la variante abliterated es un objeto de estudio util para medir el efecto de la eliminacion de rechazos sobre utilidad, sesgo y seguridad, comparandola con el modelo base.
- Generacion de contenido creativo sin restricciones: para escritura creativa, worldbuilding o guiones donde el filtrado del modelo original limita la salida.
- Razonamiento sobre conjuntos de datos privados de gran volumen: el modelo, desplegado en vLLM sobre una GPU de 96 GB, puede servir como motor de analisis interno sin enviar datos a terceros.
- Evaluacion de cuantizacion y compresion: el paquete BCTX v2 permite comparar la inferencia bit-exact BF16 frente a variantes cuantizadas (por ejemplo la version Facet de 32,09 GiB).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente, `verified: false`):

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| ARC-Challenge | test, N=200 | Accuracy | 94,0% |
| MMLU | test, N=200 estratificado | Accuracy | 79,5% |
| HumanEval | test, N=40, ejecucion real | pass@1 | 92,5% |
| GSM8K | test, N=64, greedy, 1024 tokens | Exact Match | 90,62% |

Nota: los tamanos de muestra son reducidos (N entre 40 y 200), por lo que la varianza de estas cifras es alta y no son comparables con evaluaciones completas. El autor reporta tambien 0/100 rechazos y KL = 0,1727 frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 69,43 GiB en BF16 restaurado (113,68 GB en disco), con 26,16 GiB de margen sobre una GPU de 96 GB. Requiere al menos 96 GB de VRAM o descargar a CPU/offload; el espacio en disco es de 74,55 GB para el paquete comprimido y 113,68 GB tras la restauracion (187 GB en total si se conservan ambos).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, configuracion verificada por el autor). Apple M2 Ultra con 192 GB de RAM unificada via Metal/MLX (familia Clear).
- GPU de consumo: no cabe en GPUs consumer de 24-48 GB en BF16. Para entornos de 48 GB o Apple de 64 GB el autor recomienda la variante Selenite-Qwen4-35B-A3B-Abliterated-Facet (32,09 GiB de VRAM, 0/20 rechazos, 98,44% GSM8K, 92,5% HumanEval).
- Opciones de despliegue: el paquete requiere `georefine-runtime>=3.9.0` y el script `package/decoder/pack_qwen4_clear_bctx.py` para restaurar safetensors BF16; despues se sirve con vLLM, SGLang, Transformers, MLX o llama.cpp. La model card muestra un ejemplo con `vllm serve ... --dtype bfloat16`.
- Latencia y throughput: no se publican cifras medias de latencia ni tokens por segundo. El uso de MTP y de la arquitectura MoE (3B activos) reduce el coste por token, pero no hay numeros disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Abliterated-Clear | 35B totales / 3B activos | 1M | ARC 94%, MMLU 79,5%, HumanEval 92,5%, GSM8K 90,62% (muestras pequenas) | Apache 2.0 | HF, empaquetado BCTX v2 |
| Selenite-Qwen4-35B-A3B-Abliterated-Facet | 35B / 3B activos | no disponible | 0/20 refusals, GSM8K 98,44%, HumanEval 92,5% | Apache 2.0 | HF, 32,09 GiB VRAM |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B activos | 1M | no disponible | Apache 2.0 | HF |
| Otros modelos de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las tres variantes de la familia Qwen4-35B-A3B conocidas a partir de la informacion disponible. No se dispone de datos de benchmarks de modelos de terceros de la misma categoria en esta ficha.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dano, ilegal o sesgado. No es apto para despliegues de cara al publico sin filtros adicionales de entrada y salida.
- La KL de 0,1727 frente al modelo base indica que la distribucion de salida se ha desplazado; el rendimiento puede degradarse en algunas tareas respecto al original, especialmente en casos que requieren adherencia estricta a politicas.
- Los benchmarks declarados usan muestras muy pequenas (N=40 a N=200) y estan marcados como no verificados. No son fiables para comparaciones finas.
- Alucinacion: no hay datos de tasas de alucinacion; el modelo hereda las limitaciones del base. Se recomienda validacion humana en tareas de codigo y matematicas en produccion.
- Restricciones tecnicas: el paquete BCTX v2 no se carga directamente con `from_pretrained`; requiere decodificacion con georefine-runtime >=3.9.0 y un verificador de SHA-256 del `manifest.json` (hash declarado en la model card). Es una dependencia externa no estandar que anade una capa de vendor lock-in para el despliegue.
- Requisitos de hardware elevados: 96 GB de VRAM en BF16, fuera del alcance de la mayoria de equipos de desarrollo; la ruta viable es la variante Facet o cuantizacion adicional (no incluida en este repo).
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; este modelo es una obra derivada de Qwen/Qwen4-35B-A3B, por lo que aplican tambien las condiciones del modelo base.
- Idiomas: el soporte declarado cubre principalmente ingles y chino; no hay evaluacion disponible para castellano, por lo que su calidad en espanol es incierta.
- La model card esta en formato parcialmente truncado en la informacion disponible; algunos detalles tecnicos (distribucion de capas, datos de entrenamiento) no se pueden confirmar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Facet (48 GB / 64 GB Mac): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet
- Sitio del autor: https://tsotchke.org
