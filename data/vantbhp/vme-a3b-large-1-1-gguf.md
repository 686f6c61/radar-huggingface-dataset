# vantbhp/VME-A3B-Large-1.1-GGUF

## Resumen

VME-A3B-Large-1.1 es un modelo de lenguaje de tipo híbrido Mamba-2 + Mixture of Experts (MoE) desarrollado por el autor independiente vantbhp dentro de la familia VME-1.1, orientada a educación y STEM en vietnamita e inglés. Cuenta con 31.577.940.288 parámetros totales (aproximadamente 30B-A3B, es decir, unos 3B activos por token) y está construido sobre la arquitectura Nemotron-3 según la propia model card. El repositorio que nos ocupa es la versión cuantizada en GGUF para llama.cpp, con dos variantes principales: Q4_K_M (23 GB) e IQ4_XS (17 GB).

La particularidad técnica de esta publicación es que preserva en F32 todos los tensores de estado del SSM de Mamba (`ssm_a`, `ssm_d`, `ssm_dt`, `ssm_conv1d`), algo poco habitual en cuantizaciones GGUF y que el autor justifica por el impacto que la cuantización de estos tensores tiene sobre la calidad. La variante IQ4_XS está pensada para caber en una única GPU de consumo de 24 GB manteniendo esa precisión F32 en los estados SSM.

El modelo es relevante para quien necesite desplegar localmente un modelo de ~30B con mezcla de expertos y estado SSM, con foco en vietnamita y contextos de educación, y con cifras de throughput publicadas por el autor (hasta 287,65 tok/s en un solo slot y 671,92 tok/s agregados con 32 slots en Q4_K_M). La licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE (Nemotron-3 según la model card) |
| Parametros totales | 31.577.940.288 (~30B) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | Hasta 32.768 tokens en las pruebas publicadas (`-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (23 GB), IQ4_XS (17 GB); estados SSM en F32 |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La arquitectura combina capas Mamba-2 (modelo de espacio de estados, SSM) con capas de mezcla de expertos, siguiendo el diseño Nemotron-3 indicado en la model card. El modelo tiene 31.577.940.288 parámetros totales pero activa aproximadamente 3B por token, lo que reduce el coste computacional de inferencia frente a un transformer denso del mismo tamaño. La cuantización GGUF mantiene en F32 los tensores de estado del SSM (`ssm_a`, `ssm_d`, `ssm_dt`, `ssm_conv1d`), decisión que el autor presenta como clave para no degradar la calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona una comparación controlada de tres arquitecturas (VME-1.1, VME-LTF-Large-1.1 y VME-A3B-Large-1.1) con resultados medidos, y remite a un informe técnico en PDF y a los registros JSON en el repositorio de GitHub, pero los detalles de preentrenamiento no se detallan en la información proporcionada. El modelo base incluye capacidades multimodales (visión STEM), pero la versión GGUF sin `mmproj` es solo texto.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés.
- Razonamiento con modo de pensamiento (la model card menciona etiquetas think y advierte de que truncar a 64 tokens dentro de ellas degrada el resultado de VMLU al 3,5%).
- Capacidades STEM orientadas a educación, evaluadas con benchmarks propios de visión STEM y VMLU.
- Recuperación aumentada (RAG): el autor reporta 80,00% de recall en BF16 y 70,00% en Q4_K_M sobre un conjunto de 30 casos.
- Evaluación de seguridad educativa (security ASR/ORR) según los conjuntos de datos publicados.
- Multimodalidad (visión STEM) disponible únicamente en el modelo base BF16, no en este GGUF sin `mmproj`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en una GPU de consumo de 24 GB: la variante IQ4_XS (17 GB) cabe en una RTX 3090 o RTX 4090 manteniendo los estados SSM en F32, lo que permite ejecutar un modelo de ~30B con activación de ~3B sin infraestructura de datacenter.
- Servicio de inferencia multi-usuario en llama.cpp: con Q4_K_M y 32 slots el autor reporta 671,92 tok/s agregados y 0 peticiones fallidas, adecuado para un endpoint interno con decenas de usuarios concurrentes.
- Tutoría educativa en vietnamita: el modelo está entrenado y evaluado con VMLU y conjuntos STEM vietnamitas, por lo que encaja en asistentes de estudio para ese idioma con contexto de hasta 32K tokens.
- Generación de material STEM: con 81,67% en el benchmark de visión STEM (en BF16) y buen rendimiento en VMLU, sirve para generar explicaciones y ejercicios de matemáticas y ciencias, aunque la versión GGUF es solo texto.
- Sistemas RAG sobre documentación: el recall reportado (70% en Q4_K_M sobre 30 casos) permite usar el modelo como generador final en pipelines de recuperación con contexto largo.
- Evaluación de seguridad y filtrado de contenido educativo: los conjuntos `vn-edu-security-eval` y los resultados ASR/ORR (0,00% ORR en BF16) sugieren uso en tareas de moderación o clasificación de seguridad en entornos educativos.
- Prototipado e investigación de arquitecturas híbridas Mamba-MoE: al ser GGUF con estados SSM en F32, es útil para reproducir las mediciones del informe técnico en hardware asequible.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (familia VME-1.1, mediciones propias):

| Modelo | Precisión | VMLU | VMMU | Sovereignty | Ams Olympiad | Sec. ASR | Sec. ORR | STEM Vision (180 PNG) | RAG Recall (30) | 1-Slot TG | 32-Slot Agg |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VME-1.1 (12B Looped Gemma-4) | BF16 / Q4_K_M-Looped | 50,5% / 48,5% | 31,0% / — | 33,33% / 66,67% | 20,0% / 15,0% | 62,96% / 51,85% | 16,67% / 16,67% | 81,11% (146/180) | 83,33% / 83,33% | 10,95 / 26,08 | 203,88 / 379,80 |
| VME-LTF-Large-1.1 (24B Looped Magistral, Apache-2.0) | BF16 / Q4_K_M-Looped | 50,0% / 51,0% | 34,0% / — | 66,67% / 66,67% | 15,0% / 25,0% | 68,52% / 71,30% | 0,00% / 8,33% | 83,89% (151/180) | 73,33% / 83,33% | 5,11 / 13,81 | 56,33 / 166,42 |
| VME-A3B-Large-1.1 (30B-A3B Mamba-MoE Nemotron-3) | BF16 / Q4_K_M (F32 SSM) | 55,5%* / 58,5%* | 22,0% / — | 33,33% / 33,33% | 25,0% / 20,0% | 59,26% / 64,81% | 0,00% / 8,33% | 81,67% (147/180) | 80,00% / 70,00% | 184,15 / 287,65 | 735,23 / 671,92 |

\* VMLU medido sobre el mismo split de 200 ítems de `tridm/VMLU` con `max_tokens=512`; truncar a 64 tokens dentro de las etiquetas think reduce el resultado al 3,5%. Las seis ejecuciones de serving registraron 0 peticiones fallidas y 0 fugas de CJK en RAG.

Métricas de serving específicas de este GGUF Q4_K_M: 25,37 GB de VRAM pico con `-c 32768 -np 32`, TTFT de 173,88 ms, 287,65 tok/s en 1 slot y 671,92 tok/s agregados en 32 slots.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere ~25,37 GB pico con contexto de 32K y 32 slots; IQ4_XS (17 GB) está diseñado para caber en una GPU de 24 GB.
- GPU recomendadas: para IQ4_XS, RTX 3090, RTX 4090 o L4/A10 de 24 GB; para Q4_K_M con 32K de contexto, GPU de 32 GB o superior (A100 40 GB, H100, L40S) o reparto entre varias GPUs.
- Cabe en GPU de consumo: sí, IQ4_XS en 24 GB; Q4_K_M en 24 GB solo reduciendo contexto o número de slots.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); no se confirma compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: TTFT 173,88 ms, 287,65 tok/s en 1 slot y 671,92 tok/s agregados en 32 slots para Q4_K_M (mediciones del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Punto fuerte | Disponibilidad |
|---|---|---|---|---|---|
| VME-A3B-Large-1.1 | ~30B totales, ~3B activos (Mamba-2 + MoE) | 32K en pruebas | NVIDIA Open Model License | Mayor VMLU (58,5% en Q4_K_M) y mayor throughput agregado (671,92 tok/s) | GGUF en HF |
| VME-LTF-Large-1.1 | 24B (Looped Magistral) | No disponible | Apache-2.0 | Mejor VMMU (34,0%) y mejor STEM Vision (83,89%) | HF |
| VME-1.1 | 12B (Looped Gemma-4) | No disponible | No disponible | Mejor RAG Recall (83,33%) y menor huella | HF |

No se dispone de comparación con modelos externos a la familia VME (por ejemplo, otros MoE de ~30B) en la información proporcionada.

## Limitaciones y advertencias

- La versión GGUF sin `mmproj` es solo texto: no conserva las capacidades de visión STEM del modelo base BF16.
- El rendimiento en VMLU depende fuertemente de `max_tokens`: con truncado a 64 tokens dentro de las etiquetas think cae al 3,5%, por lo que hay que configurar presupuestos de generación suficientes.
- Los benchmarks son mediciones propias del autor sobre conjuntos publicados por él mismo; no hay validación independiente en la información disponible.
- Idiomas limitados a vietnamita e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La licencia NVIDIA Open Model License impone condiciones al uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada.
- El modelo tiene 138 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- El autor no detalla el dataset de entrenamiento ni las fases de alineación, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/vantbhp/VME-A3B-Large-1.1-GGUF
- Modelo base: https://huggingface.co/vantbhp/VME-A3B-Large-1.1
- Colección VME-1.1 Model Family: https://huggingface.co/collections/vantbhp/vme-11-model-family-6b18c93d5189e14b0b4a74d0
- Informe técnico (PDF): https://github.com/vantbhp/VME/releases/download/v1.1.0/VME-1.1_Technical_Report.pdf
- Informe técnico (Markdown): https://github.com/vantbhp/VME/blob/main/docs/TECHNICAL_REPORT_V11.md
- Repositorio de código y logs: https://github.com/vantbhp/VME
- Portal de investigación: https://vantbhp.github.io
- DOI Zenodo v1.1: https://doi.org/10.5281/zenodo.25039300
- DOI Zenodo conceptual: https://doi.org/10.5281/zenodo.24903720
- Dataset visión STEM: https://huggingface.co/datasets/vantbhp/vn-stem-vision-eval
- Dataset seguridad educativa: https://huggingface.co/datasets/vantbhp/vn-edu-security-eval
- Dataset soberanía: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
