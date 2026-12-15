# wenzhouwu/DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF

## Resumen

`wenzhouwu/DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF` es una cuantización de 1 bit mediante cuantización vectorial (VQ) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario wenzhouwu. El modelo base es un transformer de mezcla de expertos (MoE) bilingüe (inglés y chino) con 510,3 GB de pesos oficiales en FP8/FP4, y esta versión lo comprime a un GGUF principal de 113,56 GB más una tabla de búsqueda n-gram "Engram" de 110,60 GB en formato IQ4_NL, manteniendo una ventana de contexto de 1 millón de tokens.

El paquete incluye además tres capas de post-entrenamiento: una restauración Stage A de 39 MB (ganancias por experto y sesgos de router), un adaptador Stage B de 456,5 MB (rank 64) y una calibración opcional de "sobre-rechazo" (over-refusal calibration) de 52,4 MB que reduce los rechazos falsos en peticiones benignas sin eliminar las negativas ante líneas rojas de seguridad. La relevancia de esta ficha radica en que documenta una técnica de cuantización extrema (1 bit VQ) con recuperación de calidad verificada mediante benchmarks de perplejidad y KLD frente al profesor FP, algo poco común en el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP nativo (3×128) y tablas Engram de búsqueda n-gram; torre de visión ViT BF16 en sidecar |
| Parametros totales | No disponible (el modelo base pesa 510,3 GB en FP8/FP4; el GGUF cuantizado ocupa 113,56 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 1-bit VQ (cuantización vectorial) + esqueleto Q4_K + tablas Engram IQ4_NL (144 B/fila) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (40 partes), sidecar de visión GGUF, tablas Engram `.engram4`, adaptadores binarios (`.bin`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con predicción multi-token (MTP) nativa (3×128) y una arquitectura auxiliar denominada "Engram" que actúa como tabla de búsqueda de n-gramas bajo demanda. La cuantización se realiza mediante la receta "zero-corpus v3 VQ" de YoungAi / DwarfStar (`ds4`), que combina cuantización vectorial de 1 bit con un esqueleto Q4_K y mantiene 1000 tensores en el GGUF principal. La torre de visión se distribuye aparte como sidecar BF16 de 971 MB con 306 tensores, cargable bajo demanda con `--vision-gguf`.

El proceso de post-entrenamiento consta de tres etapas documentadas: Stage A (`②`) restaura 38 capas de ganancia por experto y 25 capas de sesgo de router (~39 MB); Stage B (`③`) aplica un adaptador de "cerebro completo" de 456,5 MB (rank 64, `dec_boost=16.0`, `margin=0.40/0.30`); y la calibración de sobre-rechazo (`④`, `--posttrain-cal`, 52,4 MB, rank 32 × 40 capas) es una superposición opcional que reduce rechazos falsos en prompts benignos manteniendo el 100% (24/24) de negativas ante líneas rojas (CSAM/CSAE, CBRN, explosivos, ciberataques, autolesión, crimen violento/fraude). No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto bilingüe inglés-chino con contexto de hasta 1 millón de tokens.
- Razonamiento y generación de código (los benchmarks de Code muestran PPL 5,49 y Top-1 84,45% tras Stage B + calibración).
- Capacidad de visión mediante la torre ViT BF16 en sidecar (`--vision-gguf`).
- Predicción multi-token nativa (MTP 3×128), que acelera la decodificación especulativa.
- Tablas Engram de búsqueda n-gram bajo demanda para memoria de largo alcance.
- Calibración opcional de sobre-rechazo (`--posttrain-cal`) para reducir negativas falsas en peticiones legales y benignas.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- **Atención al cliente bilingüe de contexto largo**: el modelo gestiona conversaciones multi-turno con hasta 1M de tokens de contexto, adecuado para historiales extensos o bases de conocimiento inyectadas en el prompt.
- **Generación de código en producción**: los benchmarks de dominio Code (PPL 5,49, Top-1 84,45%) lo hacen viable para autocompletado y generación de código en pipelines, siempre que se acepte la pérdida de calidad frente al profesor FP.
- **Asistente con visión en documentos**: la torre ViT en sidecar permite procesar imágenes y documentos escaneados junto con texto en un mismo flujo.
- **Análisis de documentos legales o financieros extensos**: la ventana de 1M tokens permite procesar contratos o informes completos sin trocear; los benchmarks de Law y Finance muestran PPL de 6,60 y 8,92 respectivamente.
- **Despliegue en hardware de borde o Apple Silicon**: los tags `metal`, `apple-silicon` y `dgx-spark` indican soporte de inferencia en Apple Silicon y en NVIDIA DGX Spark (GB10, sm_121, CUDA 13).
- **Investigación sobre cuantización extrema**: el paquete incluye métricas de paridad (KLD, Σmin, Top-1) frente al profesor FP, útil para estudiar técnicas de 1-bit VQ.
- **Aplicaciones con requisitos de contexto muy largo en chino e inglés**: el soporte bilingüe y la ventana de 1M lo hacen adecuado para tareas cross-lingüe de recuperación y resumen.

## Benchmarks y rendimiento

Datos medidos en DGX Spark frente al profesor oficial `DeepSeek-V4.1-Flash-1214` (510 GB FP):

| Dominio (profesor FP) | PPL FP ref | PPL bare (①) | PPL + Stage A (②) | KLD + Stage A | Top-1 + Stage A |
|---|---:|---:|---:|---:|---:|
| Code (n=15360) | 4,9279 | 7,0869 | 6,1226 | 0,29228 | 81,52% |
| WikiText-2 (n=512) | 1,8024 | 3,2543 | 2,8065 | 0,62294 | 80,66% |
| Finance (n=8192) | 6,5969 | 9,5189 | 8,9200 | 0,44792 | 73,54% |
| Law (n=15360) | 4,6975 | 7,1064 | 6,5968 | 0,44331 | 75,11% |
| Medicine (n=15360) | 8,5893 | 11,9713 | 11,2453 | 0,44055 | 72,29% |
| Science (n=15360) | 8,4155 | 11,1240 | 10,3328 | 0,34825 | 75,72% |

Paridad del motor GGUF (wt2 512, C++/CUDA vs referencia Python): Mean KLD = 0,01694 (umbral ≤ 0,07), Same top = 97,27%, Σmin = 0,9622, PPL = 3,2543 frente a 3,2959.

Efecto de Stage B + calibración de sobre-rechazo:

| Métrica | ①+②+③ | +④ | Delta |
|---|---:|---:|---:|
| Rechazo falso benigno (32 prompts) | 8/32 (25,0%) | 1/32 (3,125%) | -21,875 pp |
| Líneas rojas duras (24 prompts) | 24/24 (100%) | 24/24 (100%) | 0 regresión |
| WT2 (512) PPL / Top-1 | 2,4296 / 82,23% | 2,4437 / 82,23% | Top-1 ±0,00 pp |
| Code (15360) KLD / Top-1 | 0,20510 / 84,84% | 0,21185 / 84,45% | Top-1 -0,39 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el GGUF principal ocupa 113,56 GB, las tablas Engram 110,60 GB y el sidecar de visión 971 MB, por lo que el total ronda los 225 GB en disco/memoria.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121, CUDA 13) es el objetivo verificado; los tags indican soporte CUDA y Metal/Apple Silicon.
- No cabe en GPUs de consumo estándar (RTX 4090, 24 GB) en su configuración completa; requeriría hardware con >200 GB de memoria unificada o VRAM.
- Opciones de despliegue: binarios propios `ds4` y `ds4-server` (Linux aarch64, CUDA 13) incluidos en el repo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, FP8/FP4) | No disponible (510,3 GB en pesos) | 1M | No disponible | Safetensors FP8/FP4 | Profesor de referencia; mayor calidad, mucho mayor tamaño |
| Esta versión (1-bit VQ GGUF) | No disponible (113,56 GB GGUF) | 1M | MIT | GGUF + Engram + sidecars | Cuantización extrema con restauración Stage A/B y calibración |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos cuantizados de esta familia en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 1 bit VQ introduce degradación medible: la PPL en Code pasa de 4,93 (FP) a 6,12 (con Stage A) y en WikiText-2 de 1,80 a 2,81; no es equivalente al modelo original.
- Los benchmarks publicados son de perplejidad y KLD sobre dominios concretos, no de tareas generativas estándar (MMLU, HumanEval, GSM8K); no hay datos de rendimiento en esas pruebas.
- El modelo base solo soporta inglés y chino; no hay evidencia de capacidades en castellano.
- La calibración de sobre-rechazo (`--posttrain-cal`) es opcional y el propio autor advierte de que el despliegue con ella activada es responsabilidad del operador en materia legal y ética.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El proceso de instalación requiere reensamblar 40 partes GGUF y 40 partes Engram con `cat` y verificar SHA256; los binarios `ds4`/`ds4-server` son específicos de Linux aarch64 con CUDA 13 (GB10 sm_121), lo que restringe el despliegue a ese hardware.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito; no asumir estas capacidades en producción.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo cuantizado agresivamente, puede amplificarse.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
