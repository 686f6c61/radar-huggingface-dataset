# TheAiCollectiveART/Qwen4-35b-a3b-Anywhere

## Resumen

Qwen4-35b-a3b-Anywhere es un paquete de pesos cuantizados y un motor de inferencia en C11 con SIMD (la librería `qmxy-avx2`, también denominada FEQ v4.5) publicado por TheAiCollective.art sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es ejecutar el modelo multimodal completo —56.823B parámetros totales en BF16, unos 105.84 GiB— en hardware de consumidor con tan solo 8 GiB de RAM, incluidos portátiles de doble núcleo de 2017, mediante cuantización agresiva (NVQ2F-68, 2.125 bits por peso) y una gestión de memoria apoyada en SSD NVMe.

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos, además de una torre de visión de 27 capas y tablas Engram (128/128). La distribución añade técnicas propias del autor: codecs en registro SIMD (`vpshufb`/`vtbl`), decodificación especulativa con cabezal borrador MTP (`eDRAM 65K`), enrutamiento `CANP-Route` con compartición de expertos intralote y escalado de norma preservada (Eq. 4, inspirado en arXiv:2612.13386), además de caché de prefijo inactiva (`WARM`).

Su relevancia radica en que demuestra inferencia local de un modelo MoE multimodal de gran tamaño en equipos sin GPU dedicada, con una ruta de escalado automático que aprovecha por completo la RAM en sistemas de 16–64 GiB. Sin embargo, el proyecto es muy reciente (creado el 19 de diciembre de 2026), tiene escasa tracción en Hugging Face (0 descargas, 1 like) y sus optimizaciones están documentadas mediante informes internos del propio autor que no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas × 256 expertos) con torre de visión de 27 capas y tablas Engram (128/128) |
| Parámetros totales | 56.823 B (56.823.000.000 aproximadamente) |
| Parámetros activos | No disponible (el nombre del base sugiere A3B, pero la model card no confirma la cifra exacta de parámetros activos) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantización | NVQ2F-68 (2.125 bpw), VQ4_256, BHDR-8 |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack de pesos propietario FEQ/NVQ2F-68 para motor `qmxy-avx2` (C11/SIMD); tamaños de repo de 68.5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 40 capas y 256 expertos por capa (10.240 expertos en total) con capacidad multimodal `image-text-to-text`, torre de visión de 27 capas y 128 tablas Engram. La model card indica que todos los expertos y capas están presentes ("zero pruned experts"), sin prunning ni capas eliminadas.

Este repositorio es una cuantización post-entrenamiento (PTQ) del base, no un modelo entrenado desde cero: no se documentan datos de entrenamiento, tokens, composición del dataset ni si hubo RLHF/DPO. Las innovaciones son de inferencia y cuantización: el codec NVQ2F-68 con 16 libros de códigos de 16×2D en registros SIMD (`2.86×` en el kernel y `2.0–2.1×` extremo a extremo del MoE según el autor); decodificación especulativa MTP con borrador `eDRAM 65K` (cobertura del 98,90 % del vocabulario y verificación exacta de 248.320 filas); memoria LRU pura con orden LBA ascendente (63,1 % de acierto, −34,5 % de lecturas NVMe); enrutamiento CANP-Route con Eq. 4 de norma preservada (−40–44 % de lecturas NVMe); y LMSP con GEMM 3×4, `WARM` inactivo y `DFly2`/`DFlash2` (prefill de 366 tokens de 43,05 s a 14,10 s, equivalente a `3.05×`).

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto).
- Capacidades de visión a través de la torre de visión de 27 capas del modelo base.
- Razonamiento y matemáticas en un nivel no especificado; el autor reporta un examen interno de 8 ítems con 8/8 aciertos en v3.0 `eq4_k6`.
- Modo "no-think" citado en las pruebas (la card menciona etiquetas think como opción).
- Multilingüe (inglés, chino y otros).
- Decodificación especulativa nativa (MTP) integrada en el motor.
- Ejecución en CPU con SIMD AVX2/FMA/F16C y ARM64 NEON; soporte declarado para macOS, Linux, Windows y Android.
- No se documenta soporte explícito de tool calling, function calling ni agentes.

## Casos de uso

- **Asistente visual local en portátil sin GPU:** el paquete permite describir o analizar imágenes con el modelo completo en equipos de 8 GiB de RAM, útil en escenarios con privacidad estricta donde no se pueden subir imágenes a servicios en la nube.
- **Procesamiento de documentos escaneados offline:** al soportar entrada imagen-texto y ejecutarse en CPU, se puede integrar en flujos de digitalización en entornos sin conexión o con aislamiento.
- **Investigación sobre cuantización extrema y gestión de memoria:** es un caso de estudio para estudiar inferencia MoE desde SSD NVMe con codecs SIMD, enrutamiento adaptativo y decodificación especulativa.
- **Despliegue en hardware heredado (edge AI):** la card cita un MacBook Pro de 2017 con i5-7267U y 8 GiB donde el modelo alcanza 6,40–7,04 tok/s de decodificación, viable para prototipos y usuarios con equipos antiguos.
- **Puesta a punto de motores de inferencia en C:** el código de FEQ y sus informes de benchmark sirven para validar técnicas como CANP-Route o caché LRU de prefijos antes de llevarlas a otros motores (aunque no se documenta su licencia).
- **Evaluación multimodal en idiomas inglés y chino:** uso en traducción o resumen de imágenes con descripciones en ambos idiomas, siempre que se asuma la falta de verificación independiente de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de referencia estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo aporta métricas internas del motor en su MacBook Pro de 2017 (i5-7267U, 2C/4T, 8 GiB, NVMe) y un "examen" propio de 8 ítems:

| Variante del motor | Decodificación pico | Mediana emparejada | Acierto caché / lecturas NVMe | Examen (8 ítems) |
|---|---|---|---|---|
| Baseline (Run 1) | 0,416 tok/s | — | — | — |
| FEQ v1.0 (VQ4_256 + BHDR-8) | 3,968 tok/s | 2,946 tok/s | — | 5/8 |
| FEQ v2.0 (NVQ2F-68) | 4,718 tok/s | 3,978 tok/s | 52,0 % / 20,91 GiB | 6/8 |
| FEQ v3.0 `eq4_k6` | 6,100 tok/s | 3,458 tok/s | 61,8 % / 7,44 GiB | 8/8 |
| FEQ v3.0 `canp_m6` | 6,400 / 7,043 tok/s | 3,443 tok/s | 71,4 % / 7,90 GiB | 7/8 |

Según la card, LMSP y la versión v4.2–v4.5 reducen un prefill de 366 tokens de 43,05 s a 14,10 s (`25,95 tok/s`) y mejoran la decodificación un 25,8 %, siempre según las pruebas del propio autor. No hay comparativa con otros modelos publicada.

## Requisitos de hardware

- **VRAM/RAM para inferencia:** el autor declara ejecución en 8 GiB de RAM (sin GPU) con el motor FEQ; en equipos de 16–64 GiB el sistema fija pesos en RAM y calienta prefijos (`HOT_PREWARM` 85–100 %).
- **GPU recomendadas:** no se especifican modelos; el motor sondea Metal, CUDA y ROCm, por lo que habría soporte genérico de GPU, pero sin cifras de rendimiento publicadas.
- **¿Cabe en GPU de consumo?** El paquete de pesos ocupa 68,5 GB en disco; en BF16 el base son ~105,84 GiB. Con cuantización NVQ2F-68 (2,125 bpw) el peso cuantizado en memoria sería de aproximadamente 6–11 GB, pero no se documenta explícitamente la huella en VRAM ni su viabilidad en tarjetas de consumo.
- **Despliegue:** motor propio `qmxy-avx2` (C11/SIMD) con `autotune.py`, scripts de benchmark y pruebas; no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni cuantizaciones GGUF.
- **Latencia y throughput:** en el i5-7267U de 2017 se reportan 6,40–7,04 tok/s de decodificación pico, mediana emparejada de ~3,44–3,46 tok/s y prefill de 366 tokens en 14,10 s (`25,95 tok/s`). No hay datos para otros tier de hardware en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-a3b-Anywhere (este) | 56,823 B totales | No disponible | Métricas internas del motor (hasta 7,043 tok/s en i5-7267U, 8 GiB) | Apache-2.0 | HF, repo 68,5 GB, creado 19-12-2026, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,823 B totales (~105,84 GiB BF16) | No disponible | No disponible en la información dada | No disponible | HF (modelo base) |
| Alternativas de otros proveedores | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay disponibles en la información proporcionada otros modelos comparables de la misma categoría (MoE multimodal de ~35B activos / ~57B totales con cuantización para CPU) sobre los que contrastar parámetros, contexto y licencia.

## Limitaciones y advertencias

- Proyecto muy reciente (creado el 19-12-2026) con 0 descargas y 1 like; sin verificación independiente de sus afirmaciones.
- Todos los benchmarks que aporta el autor son internos (examen de 8 ítems y microbenchmarks del motor), no estándares; no se puede evaluar calidad frente a otras cuantizaciones.
- El paquete (68,5 GB de repo, motor FEQ) es propio y no estándar: no hay conversión documentada a GGUF ni compatibilidad con motores establecidos, lo que complica la producción.
- La licencia Apache-2.0 se aplica al repo, pero la licencia y condiciones de uso del motor FEQ/CANP-Route/LMSP no se detallan en la información disponible; conviene verificarla antes de uso comercial.
- El modelo base Qwen4-35B-A3B es un MoE con 256 expertos por capa; la card afirma no haber podado expertos, pero las cifras de calidad tras cuantizar a 2,125 bpw (NVQ2F-68) no están verificadas fuera del autor.
- Riesgo de alucinación no cuantificado; las respuestas del modelo base en visión y multilingüe deben validarse.
- Idiomas documentados: inglés y chino, más multilingüe genérico; no se lo incluye el español en la lista de idiomas declarados.
- No hay indicios de soporte de tool calling/agentes ni de una longitud de contexto declarada, lo que limita su uso en pipelines complejos sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheAiCollectiveART/Qwen4-35b-a3b-Anywhere
- Modelo base: Qwen/Qwen4-35B-A3B (referencia en el campo `base_model`, sin URL directa en la información disponible)
- Artículo referenciado (Eq. 4 "Watch Your Norms", Ebing y Glavaš): https://arxiv.org/abs/2612.13386 (arXiv:2612.13386)
- Informes internos del autor citados en la model card (rutas relativas, no se proporcionan URL absolutas): `benchmarks/nvq2f68_2026-12-20/REPORT.md`, `benchmarks/feq_v2_2026-12-21/REPORT.md`, `benchmarks/feq_v2_1_2026-12-21/REPORT.md`, `benchmarks/feq_v3_0_2026-12-21/REPORT.md`, `docs/SPEC.md`, `tests/test_device_autotune.py`
- Otros enlaces (blogs, repos, demos) no disponibles en la información proporcionada.
