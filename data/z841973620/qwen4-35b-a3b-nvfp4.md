# Z841973620/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Z841973620. Se trata de una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo Qwen4-35B-A3B, una arquitectura MoE con capacidades multimodales de imagen a texto. El repositorio aplica técnicas de cuantización agresivas para reducir el peso del modelo de los aproximadamente 93 GB en BF16 hasta unos 33,57 GiB, manteniendo los componentes críticos en mayor precisión.

La cuantización emplea el formato NVFP4 (FP4 E2M1) para los expertos enrutados y la tabla PLE n-gram, MXFP8 para las proyecciones densas y W4A16 NVFP4 para la torre visual. El objetivo es hacer desplegable un modelo de 46.583 millones de parámetros totales en hardware con memoria limitada, como un DGX Spark o un Jetson AGX Thor, manteniendo una ventana de contexto de hasta 1M tokens.

Es relevante ahora porque demuestra un pipeline de cuantización mixta listo para producción con vLLM, incluyendo decodificación especulativa mediante cabezas MTP y un formato de embedding PLE optimizado que reduce el componente más grande del modelo de 41 GB a unos 11,5 GB. La licencia Apache 2.0 facilita su uso comercial, aunque el carácter "uncensored" del modelo base plantea consideraciones éticas importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (imagen-texto a texto) con atención híbrida, tabla PLE n-gram y cabezas MTP |
| Parametros totales | 46.583.032.467 |
| Parametros activos | 35B-A3B según nomenclatura (aproximadamente 3B activos); dato exacto no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la configuración de ejemplo |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, tabla PLE, fc2 visual W4A16), MXFP8 W8A8-dynamic (proyecciones densas), BF16 (MTP, lm_head, embeddings, routers, norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con serialización modelopt / MIXED_PRECISION (hf_quant_config.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 256 expertos por capa en las capas enrutadas, lo que suma 30.720 matrices de expertos (92.160 tensores). Incorpora atención lineal y atención estándar (linear_attn / self_attn), un indexador, expertos compartidos (shared_expert) y mecanismos de "hyper-connection". Una característica singular es la tabla PLE n-gram de la primera capa, con 160.003.584 filas y 128 dimensiones, que en BF16 ocuparía unos 41 GB y constituye el componente más grande del modelo. También incluye cabezas MTP (multi-token prediction) para decodificación especulativa.

El proceso de cuantización, realizado con modelopt 0.48.0, aplica NVFP4 weight-only a los expertos enrutados con activaciones NVFP4 dinámicas, MXFP8 W8A8-dynamic a 403 módulos densos (320 del lado del lenguaje y 83 de la torre visual) y W4A16 NVFP4 a los 27 módulos fc2 de la torre visual. Las escalas se fijan mediante reglas deterministas sin calibración de activaciones: escala global amax/2688 y escalas de bloque E4M3(amax/16/(6·g)). La tabla PLE se cuantiza a NVFP4 con escala global única s2 = amax_table/(448·6) y escalas de bloque cada 16 elementos, logrando un error relativo de 0,0951 y una similitud coseno de 0,9955. Los pesos resultantes ocupan 11 shards (model×6, ple×3, visual×1, mtp×1) con 94.132 tensores y unos 33,57 GiB. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text permite procesar imágenes junto con texto de entrada.
- Razonamiento multi-paso: soporta el parser de razonamiento qwen4 en vLLM, lo que indica capacidad de modo de pensamiento estructurado.
- Tool calling / function calling: la configuración de ejemplo activa `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Decodificación especulativa mediante cabezas MTP (3 tokens especulativos en el ejemplo), que acelera la generación.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modelo "uncensored/abliterated": se han eliminado los mecanismos de rechazo, por lo que responde sin las restricciones de seguridad habituales del modelo original.

## Casos de uso

- Procesamiento de documentos extensos con imágenes: la ventana de 1M tokens permite analizar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola pasada.
- Asistencia técnica con contexto largo: conversaciones multi-turno que acumulan historial extenso sin truncamiento, gracias a la ventana de 1M tokens y al prefix caching de vLLM.
- Extracción de información estructurada de capturas y formularios: el pipeline image-text-to-text posibilita convertir imágenes de documentos en datos estructurados mediante tool calling.
- Despliegue en hardware de borde: el tamaño de 33,57 GiB y la configuración de ejemplo para DGX Spark o Jetson AGX Thor lo hacen viable en dispositivos con memoria unificada limitada.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo, siempre en entornos controlados.
- Pipelines de agentes con razonamiento multi-paso: la combinación de parser de razonamiento qwen4, tool calling y decodificación especulativa MTP permite construir agentes que planifican y ejecutan acciones con baja latencia.
- Servicio de inferencia de alto rendimiento: la integración con vLLM 0.32.0, caché KV en NVFP4 y prefix caching permite servir múltiples peticiones concurrentes (max-num-seqs 8) con throughput razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso del modelo es de unos 33,57 GiB; con caché KV en NVFP4 y contexto de 1M tokens, los requisitos de memoria crecen significativamente según el número de secuencias concurrentes.
- GPU recomendadas: la configuración de ejemplo apunta a un único DGX Spark (memoria unificada de 128 GB) o Jetson AGX Thor; no se especifican GPUs de datacenter como A100 o H100, aunque el formato NVFP4 está optimizado para arquitecturas Blackwell.
- Cabe en GPU consumer: no disponible; el tamaño de 33,57 GiB supera la VRAM de la mayoría de GPUs consumer actuales (24 GB en RTX 4090), por lo que requiere memoria unificada o múltiples GPUs.
- Opciones de despliegue: vLLM 0.32.0 con CUDA 13.0 y Python 3.12 (imagen docker.841973620.net:8888/build/vllm:0.32.0-cu130-py3.12), con soporte de `--kv-cache-dtype nvfp4`, `--speculative-config` con MTP y `--engram-config`.
- Latencia y throughput: no disponibles; la decodificación especulativa con 3 tokens MTP sugiere una mejora de velocidad frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 46.583 M | 1M | NVFP4/MXFP8 mixta | Apache 2.0 | Hugging Face, 45 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| Qwen4-35B-A3B (original, presumiblemente) | no disponible | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": se han removido los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ofensivo o ilegal; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la cuantización agresiva a FP4 puede degradar la calidad respecto al modelo en BF16.
- La cuantización de la tabla PLE a NVFP4 introduce un error relativo de 0,0951; aunque la similitud coseno es alta (0,9955), puede afectar a tareas sensibles a representaciones de embeddings.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe equilibrado.
- Requiere versiones muy específicas de vLLM (0.32.0), CUDA 13.0 y el formato de lectura `Qwen4ExpPLENvFp4EmbeddingMethod`; la portabilidad a otros motores de inferencia (llama.cpp, Ollama, TGI) no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero el carácter uncensored puede incumplir políticas de plataformas y normativas locales sobre contenido.
- Repositorio con solo 45 descargas y 0 likes: ecosistema reducido, sin validación comunitaria extensa.
- El contexto de 1M tokens con caché KV en NVFP4 exige memoria considerable; el rendimiento real en hardware de borde puede degradarse con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio de vLLM (referencia de despliegue): no disponible en la información proporcionada
- Paper o blog del modelo original Qwen4: no disponible en la información proporcionada
