# Qntology/GravityOCR-KO-gguf

## Resumen

GravityOCR-KO-gguf es un paquete de cuantizaciones GGUF y componentes de runtime para el modelo de OCR multimodal `trillionlabs/GravityOCR-KO`, publicado por el usuario Qntology. El modelo base es un sistema de image-to-text especializado en reconocimiento óptico de caracteres con un decodificador de lenguaje de aproximadamente 375 millones de parámetros y un codificador visual CogViT. Este repositorio empaqueta el decodificador en Q8_0 y Q4_K, el proyector visual en BF16 exacto y una cabeza auxiliar denominada GLM-SigLiT V4.0 orientada a la detección de regiones de formulario.

La relevancia del paquete reside en su enfoque en la verificación criptográfica de pesos y en la provisión de varios niveles de cuantización calibrada (imatrix más GPTQ BlockHessian) para GPUs NVIDIA de distintas generaciones, incluyendo rutas NVFP8 para Ada/Hopper y NVFP4 para Blackwell. El bundle está pensado para despliegue en hardware modesto: el benchmark publicado se ejecuta en una RTX 3050 con 8 GB de VRAM.

El modelo soporta ocho idiomas declarados (coreano, inglés, chino, japonés, francés, español, alemán y ruso) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. La fecha de creación del repositorio (noviembre de 2026) y su volumen de descargas (2638) indican una adopción temprana moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-to-text con codificador visual CogViT y decodificador de lenguaje GLM-OCR |
| Parametros totales | 375.552.000 (decodificador de lenguaje, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K, NVFP8, NVFP4, BF16 (proyector visual), BonsaiQ2 (ternario) |
| Idiomas soportados | ko, en, zh, ja, fr, es, de, ru, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador y proyector visual), safetensors (cabeza SigLiT) |

## Arquitectura y entrenamiento

El modelo base combina un codificador visual CogViT con un decodificador de lenguaje de tipo GLM-OCR. El repositorio incluye el proyector visual `mmproj-gocr-bf16.gguf` con 347 tensores BF16 preservados exactamente, y una cabeza auxiliar `siglit_head.safetensors` de 5,86 MB que implementa una arquitectura dual-backbone GLM-SigLiT V4.0 con doble backbone y evaluación por frases (maxp=384). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica principal del paquete es el sistema de cuantización calibrada: los pesos cuantizados se generan en una sola pasada desde los pesos BF16 originales (commit `bc0e10545a`) y se calibran con 64 recortes de entrenamiento estrictamente fuera de muestra, aplicando GPTQ con Cholesky BlockHessian (B ≤ 256) sobre proyecciones NVFP8/NVFP4. El runtime incluye rutas de ejecución CUDA diferenciadas por tamaño de batch: para M ≤ 8 usa kernels matvec fusionados con decodificación ALU sin ramas; para 8 < M ≤ 16 usa tile16 F32 en chip; y para M > 16 despacha a GEMM de Tensor Cores W8A16/W4A16 BF16. El codificador visual y la cabeza SigLiT ejecutan LayerNorm Chan-Welford, RoPE 2D fusionado y normalización L2 de forma nativa en GPU.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) en imágenes, con salida image-to-text.
- Procesamiento multilingüe en ocho idiomas: coreano, inglés, chino, japonés, francés, español, alemán y ruso.
- Detección y evaluación de regiones de formulario mediante la cabeza GLM-SigLiT V4.0 (AUC de hasta 0,997 en el conjunto `out/forms_test`).
- Extracción de texto estructurado de documentos y formularios.
- Ejecución en GPU NVIDIA con rutas optimizadas por arquitectura (sm_75, sm_80, sm_86, sm_89, sm_90, sm_100+).
- Soporte de cuantización ternaria BonsaiQ2 como modo de rescate de alta compresión.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de formularios administrativos: la cabeza SigLiT V4.0 está específicamente calibrada y evaluada sobre recortes de formularios (`out/forms_test`), lo que la hace adecuada para detectar y extraer campos estructurados en documentos oficiales.
- Procesamiento de facturas y documentos comerciales: el paquete incluye calibración sobre `out/biz_med_legal_train`, orientada a documentos de negocio, médicos y legales, lo que permite su uso en pipelines de contabilidad y gestión documental.
- OCR multilingüe en atención al cliente: con soporte para ocho idiomas, puede procesar capturas de pantalla y documentos de usuarios en distintos mercados sin necesidad de modelos separados por idioma.
- Despliegue en estaciones de trabajo con GPU de gama media: el benchmark publicado en RTX 3050 (8 GB) con 218,99 ms por recorte demuestra viabilidad en hardware consumer para volúmenes moderados de digitalización.
- Extracción de texto en dispositivos con restricciones de VRAM: la variante NVFP4 reduce el decodificador a 437,49 MiB de VRAM, permitiendo ejecución en GPUs Blackwell con memoria limitada.
- Integración en pipelines de archivado documental: el formato GGUF y las rutas CUDA/ROCm/Vulkan facilitan el despliegue con runtimes ligeros en servidores heterogéneos.
- Verificación de integridad en producción: todos los archivos están verificados criptográficamente contra el commit `bc0e10545a`, lo que permite auditorías de reproducibilidad en entornos regulados.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en RTX 3050 (sm_86, CUDA 13.3) sobre 218 recortes de `out/forms_test`:

| Variante | Tamano total (MiB) | VRAM decodificador (MiB) | NLL | Coincidencia TF | Greedy 64 |
|---|---:|---:|---:|---:|---:|
| Referencia Q8_0 + BF16 | 1.510,23 | — | 0,02064 | 100,00% | 64/64 |
| pyramid (por defecto) | 1.123,60 | 589,77 | -0,00035 (Δ) | 100,00% | 64/64 (71,00 s) |
| nvfp8 (sm_89/90) | 1.095,37 | 561,52 | -0,00076 (Δ) | 99,94% | 63/64 (66,01 s) |
| nvfp4 (sm_100+) | 971,34 | 437,49 | +0,00203 (Δ) | 99,60% | 63/64 (65,80 s) |
| bonsai (ternario) | 904,53 | 377,51 | +0,16340 (Δ) | 94,69% | 34/64 (69,01 s) |

Benchmark del codificador visual (CogViT + GLM-SigLiT en GPU, 16 recortes de `out/diverse_eval`):

| Ruta | Total (16 recortes) | Latencia por recorte | Diferencia GPU-CPU max_abs |
|---|---:|---:|---:|
| Antes (vis_ops=0) | 3567,05 ms | 222,94 ms | 4,40e-6 |
| Después (vis_ops=1) | 3503,91 ms | 218,99 ms | 3,24e-6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el decodificador: 589,77 MiB (pyramid), 561,52 MiB (NVFP8), 437,49 MiB (NVFP4), 377,51 MiB (BonsaiQ2).
- Tamaño total del bundle: entre 904,53 MiB (bonsai) y 1.510,23 MiB (referencia Q8_0 + BF16), incluyendo proyector visual y sidecar.
- GPU validadas: RTX 3050 (sm_86) en los benchmarks publicados. Rutas específicas para sm_75 (fallback FP16), sm_80+ (BF16 Tensor Cores), sm_89/sm_90 (NVFP8) y sm_100+ (NVFP4).
- Cabe en GPUs consumer: sí, con 8 GB de VRAM es suficiente para todas las variantes publicadas.
- Opciones de despliegue: runtime propio basado en candle con soporte CUDA, ROCm y Vulkan; los archivos GGUF son compatibles con el ecosistema GGUF estándar, aunque el runtime específico del paquete es necesario para las rutas NVFP8/NVFP4 y SigLiT.
- Latencia medida: 218,99 ms por recorte en RTX 3050 para el codificador visual; 71,00 s para 64 recortes en modo greedy con la variante pyramid.
- Throughput: no disponible de forma agregada; se puede estimar en torno a 4,5 recortes por segundo en la ruta visual para RTX 3050.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `trillionlabs/GravityOCR-KO` es el referente directo, pero no se han publicado especificaciones de alternativas de OCR con las que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo está especializado en OCR y evaluación de formularios; no se documentan capacidades de razonamiento general, generación de código ni matemáticas.
- La longitud de contexto no está especificada, lo que impide garantizar el procesamiento de documentos de gran tamaño en una sola pasada.
- Los sesgos del modelo base no están documentados; al tratarse de un OCR multilingüe, puede presentar diferencias de precisión entre idiomas no cuantificadas en la información disponible.
- Riesgo de alucinación en la transcripción de texto: no se han publicado métricas de fidelidad carácter a carácter más allá de la coincidencia greedy sobre 64 recortes.
- La variante BonsaiQ2 muestra una degradación significativa (NLL +0,16340, 34/64 en greedy), por lo que no es recomendable para producción sin validación específica.
- Las rutas NVFP8 y NVFP4 requieren GPUs Ada/Hopper o Blackwell respectivamente; en arquitecturas anteriores se recurre a las variantes Q8_0 o pyramid.
- El paquete depende de un runtime propietario (candle con extensiones propias) para las rutas optimizadas; la portabilidad a otros motores de inferencia GGUF estándar no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base `trillionlabs/GravityOCR-KO` de forma independiente.
- El repositorio no ha recibido "likes" y tiene un volumen de descargas moderado, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qntology/GravityOCR-KO-gguf
- Modelo base: https://huggingface.co/trillionlabs/GravityOCR-KO
- Cabeza GLM-SigLiT: https://huggingface.co/Qntology/GravityOCR-KO-GLM-SigLiT
