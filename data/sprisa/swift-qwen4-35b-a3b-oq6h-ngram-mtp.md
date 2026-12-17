# sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp es un checkpoint cuantizado en formato oQh (v2, trellis) de 6 bits del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de razonamiento eficiente de Qwen/Qwen4-35B-A3B realizado por UkisAI y publicado por el usuario sprisa. Se distribuye en formato MLX (safetensors) para su uso en oMLX 0.8.6rc2 o superior, y no es compatible con mlx-lm, mlx-vlm ni versiones anteriores de oMLX.

Su rasgo diferencial frente a la variante oQ6h estándar es que la tabla de embeddings n-gram de Qwen4 (20.500 millones de valores indexados por pares y triples de tokens recientes) se conserva en precisión BF16 original en lugar de cuantizarse a 6 bits. Esto reduce la divergencia KL respecto a BF16 un 7 % (9 % en código) sin coste adicional de memoria cuando se activa SSD N-gram Offload, a cambio de 23 GB más de disco (71,6 GB frente a 48,5 GB).

El paquete incluye el modelo de lenguaje, la tabla n-gram, el codificador de visión y la cabeza de predicción multi-token (MTP), lo que habilita decodificación especulativa tipo Lightning MTP en oMLX. Está pensado para desarrolladores que ejecutan el modelo en hardware Apple Silicon con memoria unificada y necesitan minimizar la deriva respecto al modelo base en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) con tabla de embeddings n-gram y cabeza MTP; cuantización oQh trellis v2 |
| Parámetros totales | 35B (según el nombre del modelo; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | oQ6h (6 bits, grupo 32, precisión oQh); tabla n-gram en BF16; cabeza MTP en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh v2, 128 shards para la tabla n-gram |
| Librería | mlx (requiere oMLX >= 0.8.6rc2) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Tamaño en disco | 71,6 GB |
| Memoria en carga (SSD N-gram Offload activo) | 30,1 GB (medido) |
| Memoria en carga (tabla n-gram en RAM) | 71,1 GB (medido), más KV cache y buffers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) al que Qwen4 añade una tabla de búsqueda n-gram de 20.500 millones de valores. Para cada token, el modelo consulta varias filas indexadas por pares y triples de tokens recientes y las suma a su estado oculto cerca del inicio de la red. Dado que no hay multiplicación matricial contra la tabla, oMLX puede mantenerla en SSD y leer únicamente las filas necesarias por token (256 bytes por consulta, menos de 1 MB/s a velocidades normales de decodificación).

La cuantización se construyó a partir de sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp sustituyendo su tabla n-gram de 6 bits por la tabla BF16 del checkpoint fuente ukisai/Swift-Qwen4-35B-A3B. Solo cambian los 128 shards de la tabla y sus 128 entradas en `config.json`; el resto de tensores es idéntico byte a byte. La sensibilidad se midió sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit y la calibración usó la imatrix `oqe_code_multilingual` (384 muestras de 512 tokens, 99,95 % de expertos enrutados activos). El informe completo se incluye como `oq_imatrix_report.json`.

El modelo base Swift es un fine-tune de razonamiento eficiente de UkisAI entrenado y evaluado con esfuerzo de razonamiento `xhigh`. Se recomienda activar MTP para decodificación especulativa y Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y esfuerzo configurable (`xhigh` recomendado).
- Procesamiento de imagen y texto (`image-text-to-text`): incluye codificador de visión.
- Razonamiento en código y matemáticas, con calibración específica sobre un imatrix multilingüe de código.
- Decodificación especulativa mediante la cabeza MTP incluida (Lightning MTP en oMLX).
- Consultas n-gram exactas en BF16 para reducir la deriva respecto al modelo original.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (soporte de tool calling no confirmado en la información disponible).
- Capacidades multilingües: no disponibles como dato explícito, aunque la imatrix de calibración es multilingüe.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 30,1 GB de memoria con SSD N-gram Offload activo, lo que permite ejecutar un MoE de 35B en equipos con memoria unificada de 32 GB o más (con margen para KV cache y buffers).
- Asistentes de código en el editor: la calibración con imatrix de código multilingüe y la baja KL en código (0,027) lo hacen adecuado para autocompletado y generación de funciones en flujos locales tipo IDE.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Razonamiento de alta exigencia con decodificación especulativa: activando MTP se acelera la generación en tareas de razonamiento `xhigh` donde la latencia por token es crítica.
- Evaluación de cuantizaciones: útil como referencia para investigadores que comparan derivas KL entre esquemas de cuantización (oQ6h, oQ8e, MLX-8bit) sobre el mismo modelo base.
- Despliegue en entornos con disco SSD rápido y memoria limitada: la tabla n-gram en SSD permite servir el modelo con 41 GB menos de RAM que la variante en memoria, manteniendo la precisión BF16 de la tabla.
- Investigación en arquitecturas con memoria n-gram: permite estudiar el impacto de la tabla n-gram exacta frente a cuantizada en tareas de código y prosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación de GPQA-Diamond está pendiente; hay una ejecución de una sola semilla en curso con el harness de UkisAI (error estándar aproximado de ±2,5 puntos).

Sí se publica la deriva respecto a BF16 mediante divergencia KL forzada por profesor sobre 32.768 tokens retenidos (8 ficheros de la biblioteca estándar de Python y 8 artículos de WikiText-2, 2.048 tokens cada uno, fuera de los datos de calibración):

| Métrica | Este modelo (oQ6h-ngram) | sprisa oQ6h | sprisa oQ8e | ukisai MLX-8bit | ukisai MLX-6bit |
|---|---|---|---|---|---|
| Memoria (SSD N-gram Offload on) | 30,1 GB | 30,1 GB | 38,1 GB | n/a | n/a |
| Tamaño en disco | 71,6 GB | 48,5 GB | 62,1 GB | 61,6 GB | 47,7 GB |
| KL media, código | 0,027 | 0,029 | 0,025 | 0,031 | 0,052 |
| KL media, prosa | 0,022 | 0,023 | 0,021 | 0,024 | 0,036 |
| KL media, total | 0,024 | 0,026 | 0,023 | 0,028 | 0,044 |
| KL p99 | 0,38 | 0,42 | 0,36 | 0,41 | 0,72 |
| Acuerdo top-1 con BF16 | 95,7 % | 95,6 % | 95,9 % | 95,4 % | 94,3 % |
| Perplejidad (BF16: 2,971) | 2,975 | 2,985 | 2,983 | 2,983 | 3,001 |

Frente a oQ6h, la tabla exacta reduce la KL un 7 % (9 % en código) y fue inferior en 15 de los 16 documentos, cerrando aproximadamente la mitad de la brecha entre oQ6h y oQ8e con 8 GB menos de memoria cuando la tabla permanece en SSD.

## Requisitos de hardware

- Memoria: 30,1 GB medidos con SSD N-gram Offload activo (más KV cache y buffers de ejecución); 71,1 GB si la tabla n-gram se carga en memoria.
- Disco: 71,6 GB de pesos; se recomienda SSD rápido para el offload de la tabla n-gram (lecturas de 256 bytes por consulta, menos de 1 MB/s en decodificación normal).
- Hardware objetivo: Apple Silicon con memoria unificada; el autor menciona un M5 Ultra como plataforma de referencia. No hay datos de GPU NVIDIA/AMD porque el formato oQh v2 es específico de oMLX/MLX.
- Cabe en equipos consumer de Apple Silicon con 32 GB o más de memoria unificada activando el offload; con 64 GB o más puede mantenerse la tabla en RAM.
- Despliegue: exclusivamente oMLX 0.8.6rc2 o superior. No es compatible con mlx-lm, mlx-vlm ni versiones anteriores de oMLX.
- Latencia y throughput: no disponibles. El autor indica que el offload de la tabla añade lecturas de SSD despreciables frente al coste de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria (offload on) | Disco | KL media vs BF16 | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (oQ6h-ngram) | 35B / 3B activos | No disponible | 30,1 GB | 71,6 GB | 0,024 | Apache 2.0 |
| sprisa oQ6h | 35B / 3B activos | No disponible | 30,1 GB | 48,5 GB | 0,026 | Apache 2.0 |
| sprisa oQ8e | 35B / 3B activos | No disponible | 38,1 GB | 62,1 GB | 0,023 | Apache 2.0 |
| ukisai MLX-8bit | 35B / 3B activos | No disponible | No disponible | 61,6 GB | 0,028 | Apache 2.0 |
| ukisai MLX-6bit | 35B / 3B activos | No disponible | No disponible | 47,7 GB | 0,044 | Apache 2.0 |

La comparativa se limita a variantes de cuantización del mismo modelo base; no se dispone de datos de modelos alternativos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, con el riesgo de seguridad que implica.
- Compatibilidad restringida: solo funciona en oMLX 0.8.6rc2 o superior; mlx-lm, mlx-vlm y versiones anteriores de oMLX no pueden cargarlo.
- Sin offload de la tabla n-gram, el modelo necesita unos 71 GB de memoria, lo que lo hace inviable en equipos de 32-64 GB.
- El formato oQh v2 es propietario de oMLX; no hay soporte en ecosistemas estándar como llama.cpp, vLLM o TGI.
- Los benchmarks estándar (GPQA-Diamond, MMLU, HumanEval) no están publicados; la única evaluación disponible es la deriva KL frente a BF16.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación; se heredan las limitaciones del modelo base Qwen4-35B-A3B y del fine-tune Swift, no detalladas aquí.
- El modelo está entrenado para esfuerzo de razonamiento `xhigh`; usarlo con otros ajustes puede degradar la calidad de forma no medida.
- Licencia Apache 2.0 permite uso comercial, pero el código de tokenizador y chat ejecutado bajo Trust Remote Code debe auditarse antes de desplegarlo en producción.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y no está verificado en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ6h de referencia: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Variante oQ8e: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Build MLX-8bit de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Build MLX-6bit de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-6bit
- oMLX: https://github.com/jundot/omlx
- Configuraciones de benchmark de UkisAI: https://github.com/UkisAI/Benchmark_configs
- Builds de Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-mtp y https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
