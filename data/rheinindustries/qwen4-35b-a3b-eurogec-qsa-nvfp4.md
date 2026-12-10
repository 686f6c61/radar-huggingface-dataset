# RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4

## Resumen

Qwen4-35B-A3B-EuroGEC-QSA-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, especializado en corrección gramatical y traducción para 12 lenguas europeas mediante un ajuste fino denominado QSA (adaptación de solo 10 capas Full QSA). Lo publica RheinIndustries, que parte del checkpoint NVFP4 de RadixArk y le injerta quirúrgicamente el adaptador PEFT de su especialista EuroGEC, preservando intactos los pesos cuantizados del backbone.

El modelo resuelve dos tareas concretas: corrección gramatical multilingüe con salida estructurada en JSON explicado y traducción directa entre pares de lenguas europeas sin pasar por el inglés. Su relevancia radica en que consigue igualar o superar al modelo completo en BF16 (70 GB) ocupando solo unos 31 GiB de VRAM y ejecutándose en una única RTX 5090, gracias a una integración sin error de cuantización sobre los pesos adaptados.

Arquitectura MoE de tipo qwen4_moe con 56.823.261.843 parámetros totales (etiquetado comercial como 35B-A3B), pipeline image-text-to-text, ventana de contexto no disponible en la información proporcionada, licencia Apache 2.0 y pesos en safetensors con cuantización NVFP4/FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE transformer, base Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre comercial indica A3B, ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloques de expertos enrutados), FP8 (tabla N-gram de 20.5B), BF16 (tensores QSA adaptados) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 56.823 millones de parámetros totales. Sobre el checkpoint NVFP4 de RadixArk (que ya incluye 40 bloques de expertos enrutados en NVFP4 y una tabla N-gram de 20.5B parámetros en FP8), RheinIndustries injerta 50 tensores BF16 procedentes de un adaptador LoRA de 7,4 MB entrenado sobre 10 capas Full QSA. El proceso de fusión quirúrgica deja los grupos cuantizados sin modificar (0 grupos alterados de 41) y 6 de las 11 shards byte-idénticas por SHA-256 al checkpoint original.

El ajuste fino se orienta a EuroGEC (corrección gramatical) sobre el dataset RheinIndustries/EuroGEC-Real-12L y, de forma indirecta, a traducción europea (EuroMT-Clean-12L). La innovación principal es la preservación de la alineación del drafter MTP3 nativo: al adaptar solo el 0,011% de los pesos, la decodificación especulativa multi-token sigue funcionando con precisión, lo que se traduce en 309 tok/s por usuario en una RTX 5090. La actualización del 7 de diciembre de 2026 incorpora los pesos MTP oficiales de Alibaba (31 tensores mtp.*), con verificación de identidad bit-exacta del backbone.

## Capacidades

- Generación de texto multilingüe en 12 lenguas europeas (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano).
- Corrección gramatical con salida en JSON explicado (formato "Explained JSON"), con 98,3% de JSON válido según el autor.
- Traducción directa entre pares de lenguas europeas sin pivotar por inglés (66 pares, 132 direcciones).
- Razonamiento general retenido: código, hechos, lógica y matemáticas (95,0% de retención en el set de 40 ítems del autor).
- Procesamiento image-text-to-text según el pipeline declarado (capacidad multimodal heredada del modelo base, no detallada en la información).
- Decodificación especulativa nativa con MTP3 (multi-token prediction) para acelerar la inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Corrección gramatical en producción editorial: el modelo devuelve el texto corregido junto con una explicación estructurada en JSON (F0.5 de 0,7470 y 98,3% de JSON válido), lo que permite integrarlo en CMS y herramientas de revisión que necesitan mostrar al usuario qué se cambió y por qué.
- Traducción intraeuropea directa: con 61,12 chrF++ en 66 pares, es adecuado para flujos de localización entre lenguas como polaco-checo o sueco-neerlandés sin pasar por inglés, reduciendo pérdida de matices y latencia.
- Asistencia a la escritura multilingüe: desplegado en una RTX 5090 a 309 tok/s por usuario, puede servir a correctores interactivos en tiempo real con latencia de 7,62 ms por token.
- Normalización de textos en pipelines de datos: la baja tasa de sobreedición en texto limpio (7,8%) lo hace apto para preprocesar corpus multilingües sin degradar el contenido correcto.
- Traducción y corrección en atención al cliente: para empresas que operan en varios países europeos, permite unificar la calidad lingüística de respuestas en 12 idiomas desde un único modelo servido en una GPU consumer.
- Servicio de bajo coste en hardware único: con SGLang y ~31,2 GiB de VRAM, encaja en despliegues de una sola RTX 5090 para equipos pequeños o prototipos, con batching hasta C=16 a 261,7 tok/s agregados.
- Evaluación lingüística automatizada: la salida JSON explicada facilita registrar métricas de calidad de corrección por idioma en sistemas de control de calidad continuo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre 1.036 filas de test público bloqueado:

| Benchmark | Base NVFP4 (32 GB) | P0 Full BF16 (96 GB) | P0-NVFP4 (1x RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 12 lenguas (Clean OE ↓) | 0,4375 (40,6%) | 0,6975 (8,9%) | 0,7282 (7,8%) |
| Explained JSON F0.5 (JSON valido) | 0,5405 (83,3%) | 0,7382 (91,7%) | 0,7470 (98,3%) |
| EuroMT 66 pares chrF++ (X↔Y / EN↔X) | 60,59 (59,59 / 65,81) | 61,14 (60,04 / 66,88) | 61,12 (60,10 / 66,42) |
| Retencion general (40 items) | 77,5% | 97,5% | 95,0% |
| Velocidad usuario unico MTP3 (GEC / JSON / MT) | 303,0 / 278,5 / 245,5 tok/s | — | 309,0 / 265,9 / 265,1 tok/s |
| Velocidad batch sin especulacion | 171,8 (C=8: 382,2) | — | 174,2 (C=16: 261,7) |

El model-index oficial declara además Edit F0.5 de 0,7192, Clean Over-Edit Rate de 0,0556 y Explained JSON Corrected F0.5 de 0,7429 sobre EuroGEC-Real-12L, y chrF++ de 61,69 (66 pares) y 60,53 (X↔Y no inglés) sobre EuroMT-Clean-12L.

## Requisitos de hardware

- VRAM estimada: ~31,2 GiB con MTP3 en configuración interactiva (C ≤ 4) y ~29,9 GiB en batching sin especulación (C ≥ 8).
- GPU recomendadas: RTX 5090 (32 GiB, sm120/Blackwell) como objetivo principal; cualquier GPU Blackwell con soporte NVFP4.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GiB; en GPUs con menos VRAM requeriría offload o cuantización adicional no documentada.
- Despliegue: SGLang con `--ple-offload-embedding --ple-offload-backend pinned`, `--mem-fraction-static 0.91`, `--mamba-full-memory-ratio 0.50` y decodificación especulativa NEXTN con 3 pasos. Compatible con transformers.
- Latencia y throughput: 7,62 ms de ITL y 309,0 tok/s p50 en GEC (τ = 2,58); 265,9 tok/s en JSON y 265,1 tok/s en traducción; 174,2 tok/s en batch sin especulación, hasta 382,2 tok/s agregados con C=8 en el base.
- Advertencia de despliegue: no configurar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` en 32 GiB con MTP3 según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EuroGEC F0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroGEC-QSA-NVFP4 | 56,8B totales | no disponible | 0,7282 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base NVFP4) | 56,8B totales | no disponible | 0,4375 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EuroGEC-QSA (BF16) | 56,8B totales | no disponible | 0,6975 | Apache 2.0 | Hugging Face |

La comparación con especialistas GEC de otros fabricantes (p. ej. modelos dedicados tipo GECToR o LLM ajustados para corrección) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); conviene reproducirlos antes de tomar decisiones de producción.
- El ajuste fino cubre solo 12 lenguas europeas; el rendimiento fuera de ese conjunto no está documentado.
- La ventana de contexto no se especifica, lo que impide planificar tareas de documento largo.
- La especialización en corrección y traducción puede degradar el comportamiento general: la retención medida es del 95,0% frente al 97,5% del BF16 completo.
- Riesgo de sobreedición en texto ya correcto: aunque bajo (7,8%), no es nulo y puede alterar estilo o registro en textos limpios.
- El despliegue óptimo depende de hardware Blackwell con NVFP4 y de SGLang con MTP3; en otras configuraciones el rendimiento y la huella de VRAM pueden diferir.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los checkpoints intermedios (RadixArk, Alibaba) deben cumplir sus propias condiciones.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la explicación JSON de correcciones; se recomienda validación sintáctica y semántica posterior.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4
- Adaptador PEFT origen: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Checkpoint NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Código, motor Rust+CUDA y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
