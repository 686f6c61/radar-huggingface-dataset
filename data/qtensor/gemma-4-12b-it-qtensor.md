# Qtensor/gemma-4-12b-it-qtensor

## Resumen

QTensor v0.03 (V3-Pro) es una compresión FP8 multimodal del modelo google/gemma-4-12B-it, desarrollada por ZeroFold y publicada bajo el identificador Qtensor/gemma-4-12b-it-qtensor. Se trata de una cuantización sin reentrenamiento (training-free) que convierte las 48 capas de atención y los 48 bloques GeGLU FFN (328 proyecciones lineales en total) a float8_e4m3fn por canal de salida, manteniendo los proyectores multimodales de visión y audio en BF16 nativo. El objetivo es ejecutar el modelo completo dentro de un envelope de 12 GiB de VRAM en GPU, con 0.000 GiB de RAM de host.

El modelo conserva la arquitectura del base: un transformer multimodal unificado (gemma4_unified) con 11.977.699.376 parámetros, capaz de procesar texto, imagen y audio en un pipeline any-to-any. La compresión se apoya en kernels Triton personalizados (GEMV fusionado, RMSNorm IEEE-accurate, decodificación con Dual CUDA Graph) y ofrece fallbacks portables a PyTorch para prefill batcheado, GPUs antiguas (sm < 80) y CPU.

Su relevancia actual radica en que permite desplegar un modelo multimodal de 12B en GPUs de consumo con 12 GiB (por ejemplo, RTX 5080) sin sacrificar los proyectores de visión y audio, algo que las alternativas GGUF text-only no ofrecen. La licencia publicada es apache-2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (gemma4_unified), 48 capas de atención (40 sliding-window + 8 globales k_eq_v) y 48 bloques GeGLU FFN |
| Parametros totales | 11.977.699.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks usan cachés de hasta 4.608 slots) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) por canal de salida en atención y FFN; proyectores multimodales en BF16; fallback a desquantización PyTorch |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (license_link apunta a los términos de Gemma 4 de Google) |
| Formato de pesos | safetensors (checkpoint shardeado, sin archivo mmproj separado) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it (revisión fijada 43c9d014b231474fa7212dbb48a762566c2b255d) y aplica una compresión FP8 sin QAT ni reentrenamiento. Las 48 capas de atención (40 de ventana deslizante y 8 globales con k_eq_v) y los 48 bloques GeGLU FFN, que suman 328 proyecciones lineales, se cuantizan a float8_e4m3fn por canal de salida. Los 11 tensores de proyección de los proyectores encoder-free de visión (embed_vision) y audio a 40 ms (embed_audio), 99,91 MiB en total, permanecen en bfloat16 nativo dentro del mismo checkpoint shardeado.

La innovación técnica principal es el kernel Triton de GEMV fusionado con Group-64 INT8 para el lm_head atado, que alcanza 916 GB/s (95,4% del pico GDDR7 de una RTX 5080) y sustituye la desquantización BF16 por chunks, reduciendo 1,52 GiB de VRAM GPU y 2,55 GiB de memoria combinada GPU+host frente a Q8_0 GGUF. Además, las 339 capas Gemma4UnifiedRMSNorm (289 con peso y 50 sin peso) usan un kernel Triton con tl.sqrt_rn IEEE-accurate, y el decodificador DualStaticGraphDecoderV3 gestiona grafos estáticos para relleno (< 1024) y ventana deslizante (>= 1024) con paridad greedy verificada 100/100. La divergencia KL media frente a BF16 exacto es de 0,0833, con 95,36% de top-1 y 8/8 de coincidencia en el siguiente token.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking opcional (enable_thinking) en la plantilla de chat del modelo base.
- Razonamiento matemático: 83/100 en MATH-500 niveles 3-5 en la evaluación interna.
- Generación de código: 49/50 en HumanEval en la evaluación interna.
- Procesamiento de imagen: proyectores de visión en BF16 nativo, pipeline image-text-to-text.
- Procesamiento de audio: proyector de audio a 40 ms en BF16 nativo.
- Pipeline any-to-any: entrada y salida multimodal unificada.
- Soporte de tool calling y function calling: heredado del modelo base (no detallado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en GPU de consumo con 12 GiB de VRAM y 0 GiB de RAM de host.

## Casos de uso

- Asistente multimodal en estación de trabajo con GPU de consumo: el modelo cabe en una RTX 5080 (11,956 GiB de pico a 4K) y procesa imagen, audio y texto en un solo pipeline, adecuado para prototipos de asistentes locales sin servidor dedicado.
- Análisis de documentos con imágenes: al conservar los proyectores de visión en BF16, puede extraer información de capturas, diagramas o formularios y responder en texto, con contexto de hasta 4.608 slots en las pruebas.
- Transcripción y comprensión de audio de reuniones: el proyector de audio a 40 ms permite resumir o responder preguntas sobre clips cortos, integrándose en flujos de notas automáticas.
- Razonamiento matemático asistido: con 83% en MATH-500 niveles 3-5, es útil para tutores o verificadores de problemas que requieren cadenas de razonamiento largas (hasta 4.096 tokens nuevos en las pruebas).
- Generación de código en pipelines de CI/CD: con 98% en HumanEval y decodificación estable a 4K, puede generar parches o tests en un runner con GPU, aunque el throughput (36,92 tok/s a caché 4.608) limita su uso a tareas por lotes.
- Despliegue edge con restricción de memoria: al no consumir RAM de host y mantener 11,255 GiB estáticos, encaja en entornos con memoria unificada limitada o contenedores con cuotas estrictas de VRAM.
- Evaluación comparativa de cuantizaciones: sirve como referencia FP8 multimodal frente a GGUF Q8_0 y Q4_K_XL para decidir el trade-off entre VRAM, velocidad y calidad en producción.

## Benchmarks y rendimiento

Resultados de la comparación auditada en RTX 5080 con decodificación greedy (do_sample=False, top_k=1, seed=42), cohorte de 100 problemas MATH-500 niveles 3-5 (max_new_tokens=2048), 50 problemas HumanEval (max_new_tokens=512) y 5 prompts CoT de 4K (max_new_tokens=4096):

| Variante | Runtime | Multimodal | VRAM estatica (GiB) | Pico 4K (GiB) | RAM host (GiB) | Decode bs=1 (tok/s) | MATH-500 | HumanEval | CoT 4K |
|---|---|---|---|---|---|---|---|---|---|
| V3-Pro (esta release) | PyTorch + Triton + DualCG | Si (11 params BF16) | 11,255 | 11,956 (11,656 eager) | 0,000 | 36,92 (49,77 a 512) | 83/100 | 49/50 | 5/5 |
| G12-Q8_0 (unsloth GGUF) | llama.cpp CUDA 13.5 | No (solo texto) | 12,771 | 12,785 | 1,036 | 60,60 | 79/100 | 49/50 | 5/5 |
| G12-UD-Q4_K_XL (unsloth GGUF) | llama.cpp CUDA 13.5 | No (solo texto) | 7,834 | 7,849 | 0,684 | 91,95 | 82/100 | 49/50 | 4/5 |
| V3-Compact-NVFP4 (ablation interna, no publicada) | PyTorch + Triton + DualCG | Si (11 params BF16) | 8,060 | 8,972 (8,594 eager) | 0,000 | 38,22 (58,43 a 512) | 75/100 | 49/50 | 4/5 |

Notas de metodología: el throughput de V3-Pro depende del ancho de slot de la StaticCache (49,77 tok/s a 512 slots, 39,86 tok/s a 2.688 slots, 36,92 tok/s a 4.608 slots; 18,40 tok/s en eager sin CUDA Graph). Se verificó paridad 1:1 de tokenización (216/216) entre AutoTokenizer y llama-server. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,255 GiB estáticos, 11,656 GiB de pico eager y 11,956 GiB de pico con Dual CUDA Graph a caché 4.608; 0,000 GiB de RAM de host.
- GPU recomendadas: RTX 5080 (validada, GDDR7, 95,4% de pico en el kernel lm_head); GPUs con sm >= 80 para kernels Triton; en sm < 80 cae a desquantización PyTorch portable.
- Cabe en GPU de consumo: sí, en RTX 5080 (16 GiB) y GPUs con al menos 12 GiB efectivos; no cabe en GPUs de 8-10 GiB.
- Opciones de despliegue: transformers con AutoModelForCausalLM y AutoModelForImageTextToText, kernels Triton, DualStaticGraphDecoderV3; fallback a PyTorch para prefill batcheado (M > 1) y CPU; no es compatible directamente con llama.cpp (formato safetensors FP8 propio).
- Latencia y throughput: 36,92 tok/s en decodificación pura a caché 4.608, 49,77 tok/s a 512 slots, 39,86 tok/s en MATH-500; 18,40 tok/s en eager sin CUDA Graph.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | VRAM pico 4K | MATH-500 | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|---|
| QTensor gemma-4-12b-it (V3-Pro) | 11,98B | No disponible | Si (vision + audio) | 11,956 GiB | 83% | 98% | apache-2.0 | safetensors FP8 |
| unsloth gemma-4-12B-it Q8_0 | 11,98B | No disponible | No (solo texto) | 12,785 GiB | 79% | 98% | No disponible | GGUF |
| unsloth gemma-4-12B-it UD-Q4_K_XL | 11,98B | No disponible | No (solo texto) | 7,849 GiB | 82% | 98% | No disponible | GGUF |
| QTensor gemma-4-e2b-it | No disponible | No disponible | Si | < 4 GiB (edge) | No disponible | No disponible | No disponible | safetensors |

Frente a las alternativas GGUF, V3-Pro es la única que preserva visión y audio, con menor VRAM que Q8_0 pero mayor que Q4_K_XL, y con throughput inferior a ambas variantes llama.cpp (36,92 frente a 60,60 y 91,95 tok/s).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base google/gemma-4-12B-it.
- Riesgo de alucinación: no cuantificado en la model card; la divergencia KL media de 0,0833 frente a BF16 implica una degradación medible aunque pequeña.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no está indicada; los benchmarks usan hasta 4.608 slots de caché. Los idiomas soportados no están disponibles.
- Restricciones de licencia: la etiqueta indica apache-2.0, pero el license_link remite a los términos de Gemma 4 de Google, lo que puede imponer condiciones adicionales para uso comercial; conviene verificar antes de producción.
- Throughput limitado: 36,92 tok/s en decodificación pura a caché 4.608 y 18,40 tok/s sin CUDA Graph, inferior a llama.cpp Q8_0 (60,60 tok/s).
- Dependencia de hardware: los kernels Triton requieren sm >= 80; en GPUs antiguas o CPU se usa el fallback PyTorch, con menor rendimiento.
- Prefill batcheado (M > 1) cae a desquantización PyTorch portable, lo que puede reducir el throughput en cargas con prompts largos o batch.
- El modelo base está fijado a una revisión concreta (43c9d014b231474fa7212dbb48a762566c2b255d); cambios en el base no están cubiertos.
- Sin descargas ni likes en el Hub en el momento de la ficha (0/0), lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Release companion edge: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- GGUF de referencia Q8_0: https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
