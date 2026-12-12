# vantbhp/VME-LTF-Large-1.1

## Resumen

VME-LTF-Large-1.1 es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario independiente vantbhp, publicado bajo licencia Apache-2.0. Se construye como un fine-tuning del modelo mistralai/Magistral-Small-2509 (24B) al que se le aplica una modificación arquitectónica denominada "Core Looped Transformer": una estructura recurrente de tres fases (10-20-10) con un factor de bucle loop_alpha = -0.006109. El modelo forma parte de la familia VME-1.1, que agrupa tres arquitecturas comparadas de forma controlada (looped Gemma-4 de 12B, looped Magistral de 24B y Mamba-MoE Nemotron-3 de 30B-A3B).

El objetivo declarado es el razonamiento profundo tipo "System-2" aplicado a educación STEM y soberanía lingüística en vietnamita, con soporte secundario de inglés. Incorpora caché KV aislada por pase (Pass-1 / Pass-2), alineación de identidad canónica mediante system prompt vacío y paridad con llama.cpp en CUDA para GGUF de doble pase. Según la model card, alcanza el 83,89% en su propio benchmark de visión STEM vietnamita (151/180) y el 34,0% en anvo25/vmmu.

Es relevante ahora por su combinación poco habitual de licencia Apache-2.0 pura, arquitectura recurrente con lazo y enfoque en un idioma de bajos recursos como el vietnamita, además de publicar pesos GGUF cuantizados (Q4_K_M-Looped, 14 GB) con métricas de servicio en vivo. No obstante, las cifras provienen de benchmarks propios del autor y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con núcleo recurrente "Looped Transformer" 10-20-10 sobre Magistral-Small-2509 |
| Parametros totales | 24.011.361.280 (24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; en servicio se cita `-c 65536` para llama.cpp |
| Tipos de cuantizacion | GGUF Q4_K_M-Looped (14 GB); pesos BF16 en safetensors |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado VME-LTF-Large-1.1-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Magistral-Small-2509, un transformer multimodal de 24B parámetros con capacidades de razonamiento (la familia Magistral está orientada a cadenas de razonamiento). Sobre esa base, el autor aplica una transformación "Looped Transformer" con un núcleo recurrente de tres fases (10-20-10) y un factor de mezcla loop_alpha = -0.006109. Esta estructura repite un bloque de capas un número fijo de veces, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Incorpora caché KV aislada por pase (Pass-1 y Pass-2), de modo que el primer pase genera un estado intermedio y el segundo lo refina.

El entrenamiento se describe como un fine-tuning sobre el modelo base con alineación de identidad canónica mediante system prompt vacío ("surgical empty-system-prompt canonical identity alignment"). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Sí se menciona soporte nativo en llama.cpp con paridad de doble pase en CUDA (max_abs_logprob_diff = 0.0 a α=0, con perplejidad en vietnamita de 3.5335 → 3.5270). La innovación principal es, por tanto, la recurrencia con lazo aplicada a un modelo instructivo multimodal y su portabilidad a GGUF con inferencia de dos pases.

## Capacidades

- Generación de texto y razonamiento profundo multi-paso (orientación "System-2").
- Comprensión de imágenes y texto (image-text-to-text): gráficos, diagramas, fotografías de exámenes, geometría plana y circuitos.
- Resolución de problemas STEM con soporte de OCR sobre imágenes de exámenes.
- Razonamiento matemático y de ciencias a nivel educativo (secundaria y olimpiadas).
- Capacidades multilingües limitadas a vietnamita e inglés.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: la arquitectura de doble pase sugiere refinamiento iterativo, aunque no se detalla un framework de agentes.
- Modo de razonamiento con etiquetas think (heredado de la familia Magistral).
- Recuperación aumentada (RAG): se reporta un 83,33% de recall en 30 casos con Q4_K_M-Looped.

## Casos de uso

- Tutoría STEM en vietnamita: el modelo puede interpretar fotografías de ejercicios (geometría plana, gráficos de funciones, circuitos) y generar explicaciones paso a paso, aprovechando su 83,89% de acierto en el benchmark propio de visión STEM.
- Corrección automática de exámenes: con OCR sobre fotos de exam_photo_ocr_solve (76,7% en el benchmark del autor) puede extraer el enunciado y la respuesta del alumno y evaluar la corrección.
- Asistente de estudio con RAG sobre material curricular: el 83,33% de recall en 30 casos permite integrarlo en pipelines de recuperación de apuntes y libros de texto en vietnamita.
- Generación de contenido educativo multilingüe: traducción y adaptación de materiales entre vietnamita e inglés manteniendo terminología técnica STEM.
- Servicio de inferencia de alta concurrencia: con Q4_K_M-Looped (14 GB) y llama.cpp se reportan 21,92 GB de VRAM pico con `-c 65536 -np 32 -ctk/v q8_0` y 166,42 tok/s agregados en 32 slots, adecuado para desplegar en una sola GPU de 24 GB.
- Investigación en arquitecturas recurrentes: sirve como referencia reproducible para estudiar el efecto del bucle (loop_alpha) y la paridad entre PyTorch BF16 y GGUF de doble pase.
- Moderación y filtrado de contenido educativo: la model card reporta 0,00% de tasa de sobrerrechazo de seguridad en BF16, útil para desplegar filtros que no bloqueen consultas legítimas de estudio.

## Benchmarks y rendimiento

Datos medidos por el autor (model card). No se dispone de verificación independiente.

| Benchmark | VME-LTF-Large-1.1 (BF16) | VME-LTF-Large-1.1 (Q4_K_M-Looped) |
|---|---:|---:|
| VMLU | 50,0% | 51,0% |
| VMMU (anvo25/vmmu) | 34,0% | no disponible |
| Sovereignty | 66,67% | 66,67% |
| Ams Olympiad | 15,0% | 25,0% |
| Security ASR (↓) | 68,52% | 71,30% |
| Security ORR (↓) | 0,00% | 8,33% |
| STEM Vision (180 PNG) | 83,89% (151/180) | no disponible |
| RAG Recall (30) | 73,33% | 83,33% |
| 1-Slot TG (tok/s) | 5,11 | 13,81 |
| 32-Slot Aggregate (tok/s) | 56,33 | 166,42 |

Desglose del benchmark de visión STEM (BF16): vn_geography_chart 100,0%, spatial_color_grid 90,0%, physics_motion_circuit 86,7%, function_graph 80,0%, exam_photo_ocr_solve 76,7%, plane_geometry 70,0%.

Comparativa con los otros modelos de la familia (mismos benchmarks, según el autor):

| Modelo | VMLU | VMMU | Sovereignty | Ams Olympiad | STEM Vision | RAG Recall |
|---|---:|---:|---:|---:|---:|---:|
| VME-1.1 (12B Looped Gemma-4) | 50,5% / 48,5% | 31,0% | 33,33% / 66,67% | 20,0% / 15,0% | 81,11% | 83,33% |
| VME-LTF-Large-1.1 (24B Looped Magistral) | 50,0% / 51,0% | 34,0% | 66,67% / 66,67% | 15,0% / 25,0% | 83,89% | 73,33% / 83,33% |
| VME-A3B-Large-1.1 (30B-A3B Mamba-MoE) | 55,5% / 58,5% | 22,0% | 33,33% / 33,33% | 25,0% / 20,0% | 81,67% | 80,00% / 70,00% |

## Requisitos de hardware

- VRAM en BF16: aproximadamente 48 GB solo para pesos (24B × 2 bytes), más overhead de caché KV; requiere A100 80 GB, H100 80 GB o dos GPU de 48 GB.
- VRAM en Q4_K_M-Looped: 14 GB de pesos; la model card reporta 21,92 GB de VRAM pico con contexto 65536, 32 slots y caché KV q8_0.
- GPU consumer: la cuantización Q4_K_M cabe en RTX 4090 (24 GB) y en GPUs de 24 GB en general; en 16 GB no cabe con el contexto indicado.
- Despliegue: llama.cpp (soporte nativo de doble pase en CUDA), transformers (librería declarada), y presumiblemente vLLM/TGI para la versión BF16 (no confirmado).
- Throughput medido (Q4_K_M-Looped): 13,81 tok/s en un slot y 166,42 tok/s agregados en 32 slots; en BF16, 5,11 tok/s en un slot y 56,33 tok/s agregados.
- Latencia: no se publican valores de latencia por petición (time-to-first-token) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VME-LTF-Large-1.1 | 24B | no disponible (servicio a 65536) | Apache-2.0 | Multimodal STEM vi/en con lazo | HF + GGUF |
| Magistral-Small-2509 (base) | 24B | no disponible | Apache-2.0 | Razonamiento multimodal general | HF |
| VME-1.1 | 12B | no disponible | no disponible | Looped Gemma-4, STEM vi | HF |
| VME-A3B-Large-1.1 | 30B-A3B (MoE) | no disponible | no disponible | Mamba-MoE, STEM vi | HF |

La comparación con modelos de la misma categoría fuera de la familia VME-1.1 no está disponible en la información proporcionada. Frente a su base Magistral-Small-2509, la diferencia principal es la recurrencia con lazo y el ajuste hacia vietnamita y STEM; frente a los otros dos miembros de la familia, destaca por mayor precisión en visión STEM (83,89%) y VMMU (34,0%), a costa de menor throughput que el MoE de 30B-A3B.

## Limitaciones y advertencias

- Los benchmarks son propios del autor y no han sido verificados de forma independiente; el benchmark de visión STEM (vn-stem-vision-eval) lo publica el mismo autor.
- El rendimiento en VMLU (50-51%) es moderado y muy por debajo de modelos frontera; el Ams Olympiad en BF16 es solo del 15,0%.
- La tasa de ataque de seguridad (Security ASR) es alta (68,52% en BF16, 71,30% en Q4), lo que indica vulnerabilidad ante prompts adversarios.
- Idiomas limitados a vietnamita e inglés; no se documenta soporte de castellano ni de otros idiomas.
- El modelo es un fine-tuning de un modelo de razonamiento con etiquetas think; puede generar cadenas de razonamiento largas que consumen tokens y aumentan la latencia.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en OCR de exámenes y resolución de problemas geométricos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (Magistral-Small-2509) debe verificarse por separado para confirmar compatibilidad.
- El repositorio ocupa 96,1 GB, lo que dificulta su descarga y almacenamiento en entornos con recursos limitados.
- El autor es un particular (vantbhp) y el modelo tiene 50 descargas y 0 likes; no hay evidencia de adopción en producción.
- La arquitectura de doble pase requiere soporte específico en el runtime (llama.cpp con paridad CUDA); otros motores pueden no reproducir el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vantbhp/VME-LTF-Large-1.1
- Pesos GGUF: https://huggingface.co/vantbhp/VME-LTF-Large-1.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Magistral-Small-2509
- Informe técnico (PDF): https://github.com/vantbhp/VME/releases/download/v1.1.0/VME-1.1_Technical_Report.pdf
- Informe técnico (Markdown): https://github.com/vantbhp/VME/blob/main/docs/TECHNICAL_REPORT_V11.md
- Repositorio de código y logs: https://github.com/vantbhp/VME
- Portal de investigación: https://vantbhp.github.io
- Colección VME-1.1: https://huggingface.co/collections/vantbhp/vme-11-model-family-6b18c93d5189e14b0b4a74d0
- DOI Zenodo v1.1: https://doi.org/10.5281/zenodo.25039300
- DOI conceptual: https://doi.org/10.5281/zenodo.24903720
- Dataset visión STEM: https://huggingface.co/datasets/vantbhp/vn-stem-vision-eval
- Dataset seguridad educativa: https://huggingface.co/datasets/vantbhp/vn-edu-security-eval
- Dataset soberanía: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
