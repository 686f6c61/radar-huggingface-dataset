# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet

## Resumen

Selenite-Qwen3.8-27B-Facet es un checkpoint multimodal comprimido derivado de Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), producido por Tsotchke Corporation mediante su pipeline de compresión GeoRefine. El modelo conserva las capacidades de texto, imagen y vídeo del modelo base, pero almacena los pesos en el contenedor unificado autodescriptivo GLC (`.glcu`, cabecera `GLC-UNI1`), reduciendo el peso en disco de 54,713 GB en BF16 a 20,944 GB, un 61,7 % menos (factor 2,6124x) a una media de 5,4726 bits por peso sobre 1.184 tensores.

La innovación principal es que los kernels CUDA del runtime `glc-uni-runtime` decodifican los pesos de ancho de bloque 16 (BW16) directamente durante la multiplicación matriz-vector, sin materializar matrices BF16 densas en memoria de GPU. Esto mantiene la VRAM residente de pesos en los 20,944 GB comprimidos, lo que permite ejecutar un modelo de 27B con contexto de 32K en una sola GPU de 24 GB, frente a los 80 GB que exige el padre en BF16. La verificación de ida y vuelta confirmó reconstrucción bit-exacta en 1.184 de 1.184 tensores en 640,24 segundos.

El modelo se distribuye con licencia Apache-2.0, está pensado para despliegue en producción con requisitos de VRAM ajustados y forma parte de la familia de releases Selenite, que incluye variantes como Clear (restauración sin pérdida) y Abliterated-Clear.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.8-27B (torre visual + 64 capas de lenguaje, GQA con 16 capas de atención completa, 4 cabezas KV, dimensión de cabeza 256) |
| Parámetros totales | 27B (modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 262.144 tokens (presupuestos KV calculados a 32K, 128K y 262K) |
| Tipos de cuantización | BW16 (ancho de bloque 16, media de 5,4726 bits por peso); KV cache GLC K4/V4 group-32; pesos no comprimidos en normas, embeddings, adaptadores y torre visual |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor GLC unificado (`.glcu`, cabecera `GLC-UNI1`); runtime C17/CUDA/HIP/Eshkol v1.4.0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer multimodal con torre visual (`model.visual.*`, 333 tensores) y 64 capas de lenguaje (`L00` a `L63`). La atención usa grouped-query attention con 16 capas de atención completa, 4 cabezas KV y dimensión de cabeza 256, lo que da un coste de KV cache de 64 KiB por token en BF16 sin comprimir. El checkpoint no se ha reentrenado: es una compresión del padre, y la información disponible no detalla el dataset de entrenamiento original ni si hubo RLHF o DPO.

La contribución técnica es el pipeline GeoRefine: 400 matrices de pesos de lenguaje se almacenan en BW16 y se decodifican al vuelo en la GEMV, mientras que 451 tensores de lenguaje (normas, embeddings, adaptadores) y 333 tensores de la torre visual se guardan sin comprimir. El codec `glc_kv_cache` K4/V4 group-32 comprime la KV cache 3,56x con similitud coseno de 0,99175 frente a atención FP32 y error máximo fusionado de 3,58e-7. El kernel de decodificación BW16 logra 0,1034 ms en una NVIDIA A100, 1,37x más rápido que cuBLAS BF16.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y vídeo (pipeline `image-text-to-text`), con la torre visual intacta.
- Capacidades de código y matemáticas del padre (no cuantificadas en la información disponible).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Razonamiento agéntico multi-paso: no confirmado explícitamente en la información disponible.
- Multilingüismo: no disponible.
- Decodificación con KV cache comprimida GLC K4/V4, que reduce el coste de contexto largo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Despliegue de un modelo de 27B en una sola GPU de 24 GB: con contexto de 32K el footprint combinado de pesos y KV es de 21,548 GB, lo que permite servir el modelo en tarjetas consumer de gama alta o en instancias cloud económicas donde el padre BF16 requeriría 80 GB.
- Procesamiento de documentos largos con contexto de 128K o 262K: el codec KV comprimido mantiene el footprint en 23,360 GB y 25,776 GB respectivamente, habilitando análisis de contratos, informes o bases de código extensas en hardware de 32-48 GB.
- Análisis de imagen y vídeo en pipelines de moderación o descripción automática: la torre visual se conserva sin comprimir, por lo que las capacidades multimodales del padre permanecen operativas.
- Asistentes conversacionales de atención al cliente: la ventana de contexto larga y la compresión KV permiten mantener historiales extensos sin disparar la VRAM del servidor.
- Investigación en compresión de modelos: el repositorio incluye recibos de verificación (`trackb_lossless_5p5bpw_sae64_receipt.json`, `trackb_glcu_pack_receipt.json`) y métricas de supervivencia de características SAE que sirven como referencia reproducible para estudiar cuantización de bajo bit.
- Entornos con restricciones de memoria en GPU: el runtime nativo C17/CUDA/HIP permite integrar la decodificación en aplicaciones propias sin depender de frameworks de alto nivel.
- Verificación de integridad en producción: los ficheros `SHA256SUMS` y los recibos criptográficos permiten validar el bundle antes de cargarlo.

## Benchmarks y rendimiento

| Métrica | Valor medido | Ámbito y referencia |
|---|---|---|
| Capas SAE decisorias superadas | 63 de 63 (0 fallos) | Umbral pre-registrado >= 0,975 en L1-L63 |
| Supervivencia SAE mínima | 0,9787 (+0,0037 sobre el umbral) | Capa L1, 131.070 tokens, FP32 |
| Supervivencia SAE mediana | 0,9881 | Capas L1-L63, 131.070 tokens, FP32 |
| Supervivencia SAE media | 0,9889 | Capas L1-L63, 131.070 tokens, FP32 |
| Supervivencia SAE capa L64 | 0,9458 | Telemetría no decisoria |
| Ida y vuelta bit-exacta | 1.184 de 1.184 tensores (640,24 s) | 400 BW16, 451 sin comprimir, 333 visión |
| Kernel de decodificación BW16 | 0,1034 ms (1,37x más rápido que cuBLAS BF16) | GEMV vectorizado de cuatro warps, NVIDIA A100 |
| Kernel GQA fusionado GLC-KV | 0,99175 coseno, 3,58e-7 error máximo | K4/V4 group-32, geometría GQA de Qwen3.8-27B |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 20,944 GB (footprint comprimido residente).
- VRAM con contexto de 32K: 21,548 GB, cabe en una GPU de 24 GB.
- VRAM con contexto de 128K: 23,360 GB, requiere GPU de 24 GB o superior.
- VRAM con contexto de 262K: 25,776 GB, requiere GPU de 32 GB o 48 GB.
- GPU recomendadas: NVIDIA A100 (usada en las mediciones de kernels), arquitecturas CUDA 80, 86, 89, 90 y 120 según las flags de compilación del runtime.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB (p. ej. RTX 4090) para contexto de hasta 32K; para 262K se necesita una GPU de 32-48 GB.
- Opciones de despliegue: runtime nativo `glc-uni-runtime` (C17/CUDA/HIP/Eshkol v1.4.0); la información no confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: kernel de decodificación BW16 de 0,1034 ms por operación GEMV en A100; no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Footprint de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Facet | 27B | hasta 262K | 20,944 GB (BW16) | Apache-2.0 | Hugging Face + runtime GeoRefine |
| Qwen/Qwen3.8-27B (padre) | 27B | hasta 262K | 54,713 GB (BF16) | según modelo base (no disponible) | Hugging Face |
| Selenite-Qwen3.8-27B-Clear | 27B | no disponible | 36,314 GB (1,530696x menor, sin pérdida) | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros desarrolladores del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La compresión BW16 introduce pérdida: la supervivencia SAE mínima es 0,9787 y la capa L64 queda en 0,9458, por debajo del umbral de 0,975; puede haber degradación sutil en tareas sensibles a las representaciones internas.
- La KV cache comprimida K4/V4 tiene similitud coseno de 0,99175 frente a FP32, no reconstrucción exacta; en contextos muy largos el error puede acumularse.
- El modelo requiere el runtime propietario `glc-uni-runtime` para cargar el contenedor `.glcu`; no es compatible directamente con transformers, vLLM, llama.cpp ni Ollama según la información disponible.
- No se han publicado evaluaciones de calidad de tarea (MMLU, HumanEval, GSM8K) que permitan cuantificar la degradación frente al padre en uso real.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación inherente al modelo base, no caracterizado en esta ficha.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B antes de producción.
- El repositorio tiene 61 descargas y 4 likes en el momento de la consulta; es un artefacto reciente con adopción limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine/tree/release/v1.1.1/glc-uni-runtime
- Variante Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Variante Abliterated-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
