# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantización mixta en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario steampunque. El modelo base es un modelo MoE (mixture of experts) con capacidad de visión y entrenamiento mediante RL, con 56.376.690.560 parámetros totales según los metadatos del Hub y aproximadamente 3.000 millones de parámetros activos por token. La cuantización aplica niveles de precisión distintos por capa (mínimo Q4_K, con capas Q5_K y Q6_K) para reducir el tamaño del fichero a 33,6 GB manteniendo un PPL de 7,5.

La principal relevancia de esta ficha es práctica: la cuantización mixta está dimensionada para permitir la ejecución con descarga completa en una GPU de 24 GB de VRAM, dejando margen para el proyector multimedia y la ventana de contexto. Incluye una capa MTP (multi-token prediction) de ~0,5B parámetros y un tensor de embeddings por capa de ~20B parámetros (~10 GB) cuantizado en Q4_0 o Q8_0 según la variante.

El modelo incluye además ficheros mmproj para procesar entradas de imagen y texto y generar texto. Existe una variante Q8_E_H (43,9 GB) con los embeddings por capa en Q8_0, destinada al mismo esquema de capas. El repositorio ocupa 112,0 GB y acumula 13.300 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capa MTP y embeddings por capa (según model card: "vision capable moe RL model"); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos Hub); variante Q4_E_H cuantizada en 33,6 GB |
| Parametros activos | ~3B A3B (según denote del nombre del modelo base) |
| Longitud de contexto | Hasta 360k+ tokens en configuraciones de prueba (NKV 360k+) |
| Tipos de cuantizacion | Cuantización mixta por capa: Q4_K (mínimo), Q5_K, Q6_K, Q4_0 (embeddings por capa), F16/F32; variante Q8_E_H con Q8_0 por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para multimodal) |

## Arquitectura y entrenamiento

El modelo Qwen4-35B-A3B es un modelo MoE activado en 3B parámetros con capacidad de visión y entrenamiento mediante RL, según la model card del autor de la cuantización. Incluye una capa MTP (multi-token prediction) de ~0,5B parámetros y un tensor de embeddings por capa (~20B parámetros, ~10 GB) que debe cargarse en RAM para obtener buen rendimiento de generación. Los detalles sobre composición del dataset de entrenamiento, número de tokens y fases de RLHF/DPO no están disponibles en la información proporcionada.

La cuantización MP (mixed precision) aplica niveles distintos por capa según un mapeo explícito: las capas 0 y 37 usan Q5_K_6666, las capas 39 y finales Q6_K_8666, y la mayoría Q4_K_6554 o Q4_K_5554. El autor indica que el esquema se optimizó para prácticamente el 100% de éxito en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. Se requiere una versión de llama.cpp con corrección para evitar SEGV al fusionar QKV (PR #33853 del repositorio ggml-org/llama.cpp). Para especulación eficiente se recomienda usar la capa MTP embebida con bloques de draft de tamaño fijo ND, y no el draft convencional, por el esquema de atención del modelo que requiere rollback de contexto.

## Capacidades

- Generación de texto, razonamiento y código (se incluyen prompts de prueba tipo human eval y gold coin).
- Procesamiento multimodal de imágenes y texto mediante el fichero mmproj del repositorio.
- Soporte de especulación mediante la capa MTP embebida (~0,5B parámetros).
- Capacidad de ejecución con ventanas de contexto muy largas (360k+ tokens según configuración de prueba).
- Modo conversacional (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- No se dispone de datos sobre tool calling, function calling, agentes o idiomas adicionales.

## Casos de uso

- Atención al cliente multirretorno con documentos extensos: el modelo puede mantener conversaciones con contexto de 360k+ tokens, útil para resumir o consultar contratos, manuales o historiales extensos en una sola ventana sin truncamiento agresivo.
- Análisis de documentos escaneados e imágenes: con el proyector mmproj incluido, se puede usar para extraer información estructurada de capturas, formularios y diagramas en flujos documentales automáticos.
- Razonamiento sobre código en entornos con VRAM limitada: la variante Q4_E_H cabe en 24 GB de VRAM y permite revisar repositorios grandes combinando el backend llama.cpp con muestreo greedy.
- Generación especulativa de bajo coste: la capa MTP embebida permite acelerar la decodificación sin un draft model externo, adecuada para despliegues solitarios en una sola GPU 4070 en local.
- Offload parcial a CPU de expertos: con `-ot exps=CPU -ngl 99` y suficiente RAM (recomendado 48 GB, aunque el autor sugiere que 32 GB puede funcionar), se puede servir el modelo con tasa de generación razonable en estaciones de trabajo sin GPUs de datacenter.
- Investigación reproducible sobre cuantización mixta: el repositorio publica la definición exacta de capas y flags de llama.cpp, útil para reproducir o adaptar esquemas MP en otros modelos MoE.

## Benchmarks y rendimiento

| Quant | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 32,9e9 | no disponible | quant de ggml.org |
| Q4_E_H | 33,6e9 | 7,5 | MP por capas, embeddings Q4_0, embedding Q5_K, output Q6_K, con MTP ~0,5B |
| Q8_E_H | 43,9e9 | 7,5 | MP por capas, embeddings Q8_0, embedding Q5_K, output Q6_K, con MTP ~0,5B |

Rendimiento estimado por el autor en un 9900K (128 GB de RAM) + RTX 4070 (12 GB de VRAM) con offload de expertos en CPU, Q4_E_H sin MTP, QKV F16, NKV 360k+:

| Configuracion | Gen tps | PP tps | Comentario |
|---|---|---|---|
| 4070 + 9900K CPU expert offload | 30 | 110 | `--lazy-mode off --load-mode mmap+mlock` |

No se han publicado resultados de benchmarks en la información disponible más allá de los arriba indicados.

## Requisitos de hardware

- VRAM estimada: ~24 GB para descarga completa del Q4_E_H (incluyendo margen para proyector multimedia y contexto); Q8_E_H podría requerir más VRAM o configuraciones híbridas.
- GPU recomendadas: RTX 4090 (24 GB) para descarga completa; RTX 4070 (12 GB) con offload de expertos en CPU funciona según el autor; GPUs de datacenter (A100, H100) no constan probadas.
- ¿Cabe en GPU consumer?: sí, Q4_E_H cabe completamente en una RTX 4090/3090 de 24 GB; con 12 GB de VRAM hay que hacer offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (backend GGUF, con corrección PR #33853), configuración `-ot exps=CPU -ngl 99`, `--lazy-mode off` y `--load-mode mmap+mlock`. Ollama/vLLM/TGI no constan probados.
- RAM del sistema: 48 GB recomendados para mmap sin estrés; 32 GB podría servir; el tensor PLE de ~20B parámetros debe cargarse en RAM.
- Latencia y throughput: ~30 tokens/s en generación y ~110 tokens/s en prompt processing con 4070 + 9900K (offload de expertos, sin MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B | no disponible | no disponible | Apache 2.0 | HF original de Qwen |
| Q4_K_M (ggml.org) | cuantizado en 32,9e9 | no disponible | no disponible | Apache 2.0 (hereda base) | GGUF estándar |
| Q4_E_H (esta ficha) | cuantizado en 33,6e9 | 360k+ | 7,5 | Apache 2.0 | este repo |
| Q8_E_H (esta ficha) | cuantizado en 43,9e9 | 360k+ | 7,5 | Apache 2.0 | este repo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (MoE ~3B activos) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado en la información disponible; debe validarse con pruebas en producción.
- El tensor PLE de ~20B parámetros requiere ~10 GB de RAM y puede provocar paginación de disco si no se configura correctamente (`--lazy-mode off` y `--load-mode mmap+mlock`).
- Se espera un error de `mlock alloc failed` al cargar; es fatal a efectos informativos pero el autor indica que puede ignorarse.
- La fusión QKV puede provocar SEGV en versiones de llama.cpp sin la corrección PR #33853.
- Requiere contexto con capacidad de rollback para especulación eficiente; aumenta los requisitos de VRAM.
- Idioma de soporte: no disponible; no se garantiza calidad multilingüe en castellano sin validación propia.
- Licencia Apache 2.0 heredada del base; deben revisarse restricciones de uso comercial del modelo Qwen original.
- La model card no documenta composición de datos de entrenamiento ni sesgos conocidos.
- Los ficheros MMProj requieren llama.cpp con soporte multimodal experimental; la madurez en producción no está verificada.

## Enlaces

- Repo esta cuantización: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR llama.cpp (fix QKV fusion): https://github.com/ggml-org/llama.cpp/pull/33853
- Prompts de prueba goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompts de prueba humaneval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
