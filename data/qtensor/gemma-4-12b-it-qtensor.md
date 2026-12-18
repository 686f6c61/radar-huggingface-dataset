# Qtensor/gemma-4-12b-it-qtensor

## Resumen

QTensor v0.03 (`V3-Pro`) es una compresión multimodal FP8 del modelo `google/gemma-4-12B-it` desarrollada por Qtensor/ZeroFold. Se trata de una cuantización *training-free* y sin reentrenamiento: los pesos originales de Gemma 4 12B (11.977.699.376 parámetros según los metadatos del Hub) se comprimen a `float8_e4m3fn` por canal de salida, manteniendo los proyectores multimodales (visión y audio) en BF16 nativo dentro del mismo checkpoint safetensors.

El objetivo declarado es ejecutar el modelo completo —incluida la parte multimodal— dentro de un presupuesto de VRAM de 12 GiB en GPUs de consumo, con 0 GiB de RAM de host. La ficha del autor reporta 11.255 GiB estáticos y un pico de 11.956 GiB con grafo CUDA dual a 4K de contexto. El pipeline es `any-to-any` (texto, imagen y audio), la librería es `transformers` con código personalizado (`qtensor_gemma4_unified`) y requiere kernels Triton para el camino rápido, con *fallback* a PyTorch portable.

Es relevante ahora porque propone una alternativa a las cuantizaciones GGUF de `llama.cpp` que preserva los proyectores multimodales (que en las variantes GGUF citadas no están incluidos) y reduce el consumo de VRAM frente a `Q8_0`, a costa de un throughput de decodificación notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "unified" (Gemma 4 Unified): 48 capas de atención (40 de ventana deslizante + 8 globales con `k_eq_v`) y 48 bloques FFN GeGLU; proyectores de visión y audio *encoder-free* |
| Parametros totales | 11.977.699.376 (metadatos del Hub); 328 proyecciones lineales cuantizadas a FP8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la evaluación se realizó con caché de hasta 4.608 posiciones (prompts CoT de 4K) y `-c 8192` en la comparativa con llama.cpp |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) por canal de salida en atención y FFN; proyectores multimodales (11 tensores, 99,91 MiB) en BF16 nativo; `lm_head` en INT8 con grupo 64 y pesos atados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | Safetensors (checkpoint fragmentado, 12,1 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it` (revisión fijada `43c9d014b231474fa7212dbb48a762566c2b255d`), un transformer multimodal con 48 capas de atención —40 de ventana deslizante y 8 globales con la variante `k_eq_v`— y 48 bloques FFN GeGLU, lo que suma 328 proyecciones lineales. La parte multimodal es *encoder-free*: 11 tensores de proyección de parches de visión (`embed_vision`) y de audio en ventanas de 40 ms (`embed_audio`) permanecen en BF16 nativo dentro del mismo checkpoint, sin necesidad de un archivo `mmproj` separado.

La cuantización es de tipo PTQ sin calibración ni QAT: todas las proyecciones lineales se comprimen a `float8_e4m3fn` por canal de salida. El autor reporta una divergencia KL media de 0,0833 frente al BF16 exacto, con 95,36% de coincidencia top-1 y 8/8 de coincidencia en el siguiente token. Los kernels Triton incluyen una GEMV fusionada para el `lm_head` INT8 con grupo 64 (916 GB/s, 95,4% del pico GDDR7 de una RTX 5080), GEMV Split-K para FP8 (833-857 GB/s en frío), RMSNorm con `tl.sqrt_rn` IEEE para las 339 capas `Gemma4UnifiedRMSNorm` (289 con peso y 50 sin peso) y un decodificador opcional con doble grafo CUDA estático (`DualStaticGraphDecoderV3`) que cubre el relleno (< 1024) y la ventana deslizante rodante (>= 1024). Para prefill con lote (M > 1), GPUs con `sm < 80` y CPU, hay *fallback* automático a descompresión PyTorch portable.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento controlable mediante la plantilla de chat (por defecto `enable_thinking=False`).
- Entrada multimodal imagen-texto y audio-texto (pipeline `any-to-any`), con proyectores de visión y audio en BF16.
- Generación de código y matemáticas: la evaluación del autor cubre HumanEval y MATH-500 niveles 3-5.
- Conversaciones multi-turno con caché de contexto larga (hasta 4.608 posiciones en las pruebas de estrés).
- Decodificación greedy determinista verificada (paridad 100/100 en el grafo dual; paridad 216/216 de IDs de token frente a `llama-server /tokenize`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen, audio y texto en el mismo pipeline y mantiene conversaciones multi-turno con caché de hasta 4K posiciones, lo que permite adjuntar capturas o notas de voz sin un servidor de visión separado.
- Asistente de código en estación de trabajo: con 49/50 en HumanEval (98%), puede integrarse en un IDE local sobre una GPU de 12-16 GiB sin depender de la nube, usando el *fallback* PyTorch para prefill por lotes.
- Razonamiento matemático asistido: 83/100 en MATH-500 niveles 3-5 con decodificación greedy y modo de pensamiento desactivado; útil para tutores o verificadores de ejercicios con trazas de hasta 4K tokens.
- Análisis de documentos escaneados: al conservar los proyectores de visión en BF16, se puede extraer texto y estructura de facturas o formularios dentro del mismo presupuesto de 12 GiB, sin archivo `mmproj` adicional.
- Transcripción y análisis de audio en edge: el proyector de audio de 40 ms en BF16 permite resumir o clasificar grabaciones cortas en dispositivos con GPU de consumo.
- Despliegue en entornos con RAM de host limitada: el autor reporta 0 GiB de RAM de host, lo que lo hace apto para contenedores o servidores donde la memoria del sistema es el cuello de botella (frente a 1,04 GiB de `Q8_0` en llama.cpp).
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible (cohorte determinista de 100 problemas MATH-500, 50 HumanEval y 5 prompts CoT de 4K) para medir el impacto de FP8 frente a GGUF Q8_0 y Q4_K_XL.

## Benchmarks y rendimiento

Datos del autor en RTX 5080, decodificación greedy (`do_sample=False`, `top_k=1`, `seed=42`), caché KV en `f16`/`bf16` sin cuantizar, `enable_thinking=False` y paridad 1:1 de tokens de entrada (216/216).

| Variante | Runtime | Multimodal | VRAM estática (GiB) | Pico 4K (GiB) | RAM host (GiB) | Decode bs=1 (tok/s) | MATH-500 (100) | HumanEval (50) | Estabilidad 4K CoT |
|---|---|---|---|---|---|---|---|---|---|
| V3-Pro (esta release, todo FP8) | PyTorch + Triton + DualCG | Sí (11 params BF16) | 11,255 | 11,956 (11,656 eager) | 0,000 | 36,92 (49,77 a 512) | 83/100 (83%) | 49/50 (98%) | 5/5 (0 bucles, 0 NaN) |
| G12-Q8_0 (unsloth GGUF) | llama.cpp CUDA 13.5 | No (solo texto) | 12,771 | 12,785 | 1,036 | 60,60 | 79/100 (79%) | 49/50 (98%) | 5/5 (0 bucles, 0 NaN) |
| G12-UD-Q4_K_XL (unsloth GGUF) | llama.cpp CUDA 13.5 | No (solo texto) | 7,834 | 7,849 | 0,684 | 91,95 | 82/100 (82%) | 49/50 (98%) | 4/5 (0 bucles, 0 NaN) |
| V3-Compact-NVFP4 (ablación interna, no publicada) | PyTorch + Triton + DualCG | Sí (11 params BF16) | 8,060 | 8,972 (8,594 eager) | 0,000 | 38,22 (58,43 a 512) | 75/100 (75%) | 49/50 (98%) | 4/5 (0 bucles, 0 NaN) |

Notas de metodología del autor: el throughput de V3-Pro depende del ancho de ranura de la caché (49,77 tok/s a 512 ranuras, 39,86 tok/s en MATH-500 a 2.688 ranuras, 36,92 tok/s en 4K CoT a 4.608 ranuras; 18,40 tok/s en modo eager sin grafo CUDA). La comparativa con `llama.cpp` usa `b13171` con `-ngl 99 -c 8192 -np 1`.

## Requisitos de hardware

- VRAM estimada: 11,255 GiB estáticos y 11,956 GiB de pico con grafo CUDA dual a 4K de contexto (11,656 GiB en modo eager). El autor declara 0 GiB de RAM de host.
- GPU recomendadas: RTX 5080 (16 GiB GDDR7) es la plataforma de referencia; cualquier GPU con >= 12 GiB de VRAM efectiva y `sm >= 80` (Ampere o posterior) puede usar los kernels Triton. En GPUs con `sm < 80` y en CPU se activa el *fallback* PyTorch portable.
- GPU de consumo: sí cabe en RTX 5080, RTX 4080/4090 (16/24 GiB) y RTX 3090 (24 GiB); en GPUs de 12 GiB exactos el margen es mínimo (11,956 GiB de pico).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoModelForImageTextToText` y código personalizado (`trust_remote_code`); kernels Triton obligatorios para el camino rápido; no hay conversión GGUF publicada para esta variante.
- Latencia y throughput: 36,92 tok/s en decodificación pura con caché de 4.608 ranuras, 49,77 tok/s con 512 ranuras y 18,40 tok/s en modo eager, todo en RTX 5080 con lote 1. No hay datos de throughput para prefill por lotes ni para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | VRAM pico 4K (GiB) | Decode (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| QTensor gemma-4-12b-it-qtensor (V3-Pro) | 11,98 B (FP8) | No disponible (evaluado a 4.608) | Sí (visión + audio) | 11,956 | 36,92 | Apache 2.0 | Hugging Face, 33 descargas |
| unsloth/gemma-4-12B-it-GGUF Q8_0 | 12 B (Q8_0) | No disponible | No (sin `mmproj`) | 12,785 | 60,60 | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-12B-it-GGUF UD-Q4_K_XL | 12 B (4 bits dinámico) | No disponible | No (sin `mmproj`) | 7,849 | 91,95 | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base BF16) | 11,98 B | No disponible | Sí | No disponible (superior a 12 GiB) | No disponible | Licencia Gemma 4 | Hugging Face |

La ventaja de V3-Pro es la preservación multimodal dentro de 12 GiB; su desventaja es el throughput, entre 1,6 y 2,5 veces inferior al de las variantes GGUF de texto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base `google/gemma-4-12B-it`.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks reportados son de matemáticas y código con decodificación greedy, no de fidelidad factual.
- Limitaciones de contexto e idioma: no se declara longitud máxima de contexto ni lista de idiomas; las pruebas solo cubren hasta 4.608 posiciones.
- Licencia: Apache 2.0 en el Hub, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial del modelo base antes de producción.
- Dependencia de kernels Triton y de código personalizado (`qtensor_gemma4_unified`): el camino rápido requiere `sm >= 80`; por debajo o en CPU se degrada a PyTorch portable con mayor consumo de memoria y menor velocidad.
- El throughput de decodificación cae con el ancho de la caché (36,92 tok/s a 4.608 ranuras frente a 49,77 tok/s a 512), lo que penaliza contextos largos.
- La cuantización es PTQ sin calibración: el autor reporta 0,0833 de KL media, pero no hay evaluación de tareas multimodales ni de idiomas distintos del inglés.
- La ablación NVFP4 muestra que bajar a 4 bits en FFN degrada MATH-500 a 75%, por lo que no se recomienda reducir más la precisión sin reevaluar.
- El repositorio tiene 33 descargas y 0 likes: es una release reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Release companion E2B: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/gemma-4-12B-it-GGUF
