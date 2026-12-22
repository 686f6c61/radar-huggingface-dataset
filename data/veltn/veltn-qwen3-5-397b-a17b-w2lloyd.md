# Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd

## Resumen
VELTN-Qwen3.5-397B-A17B-W2Lloyd es una cuantización del modelo Qwen3.5-397B-A17B-FP8 de Qwen, publicada por el usuario Veltn bajo el motor propietario VELTN W2-Lloyd ULTRA. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE híbrida, 397B parámetros totales y 17B activos (403,4B incluyendo el codificador de visión), con una ventana de contexto declarada de 262K a 1M tokens.

El objetivo de esta versión es reducir el peso del modelo base: pasa de 806,8 GB en BF16 (6,61x de compresión) y de 407,0 GB en FP8 (3,34x) a 122,00 GB (113,62 GiB) repartidos en 94 shards. El autor declara una retención de fidelidad de pesos del 96,20% (coseno 0,9620) y una reducción del 43,3% frente a cuantizaciones estándar de 4 bits.

Es relevante porque permite ejecutar un modelo de 397B parámetros con 17B activos en hardware muy inferior al que exigiría el BF16 original, aunque el formato de pesos es propietario (.npz con un loader propio `veltn_loader.py`) y no es directamente compatible con los runtimes estándar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida multimodal (image-text-to-text), tipo `qwen3_5_moe` |
| Parametros totales | 397B (403,4B incluyendo visión) |
| Parametros activos | 17B |
| Longitud de contexto | 262K–1M tokens |
| Tipos de cuantizacion | VELTN W2-Lloyd ULTRA (mixed-precision adaptativo propietario); repo base en FP8 |
| Idiomas soportados | en, zh, fa |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (94 shards) con loader propio `veltn_loader.py`; exportable a safetensors mediante `export_safetensors()` |

## Arquitectura y entrenamiento
La arquitectura subyacente es Qwen3.5-397B-A17B en su variante FP8, un modelo MoE híbrido multimodal con 397B parámetros totales y 17B activos por token, que procesa texto e imagen y admite contextos de 262K a 1M tokens. El modelo base es de Qwen y está publicado con licencia Apache 2.0.

Sobre ese base, Veltn aplica una cuantización propietaria denominada W2-Lloyd ULTRA, descrita como mixed-precision adaptativo con protección por capas de las rutas de enrutamiento (routing), las vías multimodales y los caminos de atención. El autor indica que el proceso es "data-free" (sin dataset de calibración, por lo que no hay sobreajuste a datos de calibración), que incluye recuperación de error residual y guardrails de calidad por tensor, y que soporta de forma nativa MoE fusionado. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO: esos datos pertenecen al modelo base y no se detallan en la model card de esta cuantización.

## Capacidades
- Generación de texto y razonamiento multi-turno con ventanas de contexto de 262K a 1M tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.5 (no se detallan benchmarks en la información disponible).
- Soporte multilingüe declarado para inglés, chino y persa (en, zh, fa).
- Compatibilidad con arquitectura MoE fusionada de forma nativa en el motor VELTN.
- Exportación de shards a safetensors en FP16 y reconstrucción en PyTorch mediante `VeltnShardLoader`.
- No se documenta en la model card soporte explícito de tool calling, function calling, modo thinking ni agentes; dichas capacidades dependerían del modelo base y no están confirmadas aquí.

## Casos de uso
- Despliegue de un modelo de 397B parámetros en clústeres con menos memoria: al ocupar 122 GB frente a 806,8 GB en BF16, permite servir el modelo en nodos con 2–4 GPUs de 80 GB en lugar de exigir un clúster mucho mayor.
- Asistencia multimodal de documentos: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con texto, aprovechando el contexto de hasta 1M tokens para procesar lotes grandes de páginas.
- Análisis de código y repositorios extensos: la ventana de 262K–1M tokens permite cargar ficheros o conjuntos de ficheros completos y razonar sobre ellos en una sola pasada.
- Investigación en cuantización extrema: el repo sirve como referencia reproducible para estudiar el impacto de una compresión de ~6,61x frente a BF16 con fidelidad declarada del 96,2%.
- Evaluación comparativa de motores de cuantización: útil para comparar W2-Lloyd ULTRA frente a Q2_K, AWQ o GPTQ en términos de tamaño y fidelidad.
- Aplicaciones en inglés, chino y persa: el soporte declarado de estos tres idiomas cubre escenarios de atención al cliente o generación de contenido en esos mercados.
- Experimentación en entornos de investigación con presupuesto de VRAM limitado: al poder reconstruir shards individuales en FP16 bajo demanda, se pueden inspeccionar capas concretas sin cargar el modelo completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de compresión y fidelidad de pesos:

| Metrica | Valor |
|---|---|
| Huella BF16 / FP16 de referencia | 806,8 GB |
| Huella FP8 de referencia | 407,0 GB |
| Cuantizacion estandar 4-bit (INT4 / MXFP4) | 215,0 GB |
| Huella VELTN W2-Lloyd ULTRA | 122,00 GB (113,62 GiB) |
| Reduccion frente a BF16 | 84,9% (6,61x) |
| Reduccion frente a FP8 | 70,0% (3,34x) |
| Reduccion frente a 4-bit estandar | 43,3% (1,76x) |
| Fidelidad de pesos (coseno) | 96,20% (0,9620) |

No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 122,00 GB (113,62 GiB) en disco, por lo que se necesita al menos esa cantidad de memoria para cargar todos los pesos, más overhead de activaciones y KV cache (que con contexto de 262K–1M tokens puede ser muy elevado).
- GPU recomendadas: no hay recomendaciones oficiales en la model card. Por tamaño, encaja en configuraciones con 2–4 GPU de 80 GB (A100 80GB, H100 80GB, H200) o en GPUs de mayor capacidad.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 48 GB; se requeriría descarga parcial de shards o un enfoque de offload, no documentado.
- Opciones de despliegue: el repo usa el loader propietario `veltn_loader.py` (librería `veltl`) y el runtime VELTN-BioMind, que el autor indica que permanece en Private Preview. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor menciona que el runtime VELTN-BioMind es de "alto rendimiento", sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-Qwen3.5-397B-A17B-W2Lloyd | 397B total / 17B activos | 262K–1M | .npz, 122 GB | Apache 2.0 | Hugging Face (loader propietario) |
| Qwen3.5-397B-A17B-FP8 (base) | 397B total / 17B activos | 262K–1M | FP8, 407 GB | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B (BF16) | 397B total / 17B activos | 262K–1M | BF16, 806,8 GB | Apache 2.0 | Hugging Face |
| VELTN-GLM-5.3-753B-W2Lloyd | 753B total / 40B activos | no disponible | .npz, ~215 GB | no disponible en la información | Hugging Face |
| VELTN-Qwen4-35B-A3B-W2Lloyd | 57B total / 3B activos | no disponible | .npz, ~26,5 GB | no disponible en la información | Hugging Face |

No se dispone de comparativas de rendimiento (benchmarks) frente a estos modelos; la comparación se limita a tamaño, parámetros y licencia.

## Limitaciones y advertencias
- La cuantización es propietaria y el formato de pesos es `.npz` con un loader propio; no es compatible de forma directa con vLLM, llama.cpp, Ollama, TGI ni con el ecosistema estándar de safetensors sin exportación previa.
- El runtime VELTN-BioMind está en Private Preview, según la propia model card, lo que limita el despliegue en producción a usuarios con acceso.
- La fidelidad declarada del 96,20% en coseno no equivale a una evaluación de calidad en tareas; no hay benchmarks que confirmen el impacto real de la cuantización en razonamiento, código o multimodalidad.
- Riesgo de alucinación: no evaluado en la información disponible; es una característica heredada del modelo base y no se han publicado mediciones tras la cuantización.
- Sesgos conocidos: no documentados en la model card.
- Cobertura lingüística limitada a inglés, chino y persa según los metadatos; no se declara soporte de español.
- La licencia Apache 2.0 del repo aplica a los pesos derivados, pero el motor de cuantización y el runtime son propietarios y su licencia de uso no se detalla.
- El contexto declarado de hasta 1M tokens implica un coste de KV cache muy elevado; no se aportan cifras de memoria necesaria para contextos largos.
- El repositorio tiene 518 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- VELTN-K3-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3-2.8T-W2Lloyd
- VELTN-GLM-5.3-753B-W2Lloyd: https://huggingface.co/Veltn/VELTN-GLM-5.3-753B-W2Lloyd
- VELTN-Qwen4-35B-A3B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd
- VELTN-Qwen3.8-2.4T-A95B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.8-2.4T-A95B-W2Lloyd
- VELTN-K3.1-Pro-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3.1-Pro-2.8T-W2Lloyd
