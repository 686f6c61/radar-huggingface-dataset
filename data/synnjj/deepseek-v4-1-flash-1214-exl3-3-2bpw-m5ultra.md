# SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra es una cuantización de precisión mixta del modelo DeepSeek-V4.1-Flash-1214, realizada por el usuario SynnJJ mediante ExLlamaV3 1.7.4 y empaquetada para ejecutarse en un Apple Mac Studio con chip M5 Ultra y 256 GB de memoria unificada. El modelo base es un transformer de arquitectura DeepSeek V4.1 con mezcla de expertos (MoE), torre de visión y un drafter especulativo nativo de tres capas denominado DSpark.

La cuantización combina expertos enrutados en EXL3 de 3,0 a 4,0 bpw con proyecciones densas, expertos compartidos y proyecciones Engram en FP8 nativo, logrando una media de 3,2598 bpw en el decodificador enrutado y un total de pesos cableados de 212,8 GiB tras aplicar el script de alineación lean. El repositorio ocupa 243,3 GB e incluye la torre de visión completa en BF16/F32 y el drafter DSpark, mientras que las tablas Engram de 203 GB se empaquetan en SSD NVMe para no consumir RAM.

Su relevancia radica en que demuestra que un modelo MoE de gran escala con capacidades de visión, razonamiento y contexto de hasta 1M de tokens puede ejecutarse localmente en hardware Apple Silicon con rendimientos de decodificación de 57 a 112 tok/s según el contexto, algo inédito para modelos de esta categoría en plataformas consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con drafter especulativo DSpark de 3 capas y torre de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en 1 slot; 358.400 tokens en 2 slots |
| Tipos de cuantizacion | EXL3 mul1 (3,0-4,0 bpw) para expertos enrutados; FP8 nativo (F8_E4M3 + E8M0) para densas/compartidas/Engram; BF16 para embeddings; BF16/F32 para visión; FP8/MXFP4 para DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 + FP8 mixto) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos con 40 capas identificadas en el desglose de cuantización (capas 0 a 39), donde los expertos enrutados se distribuyen en tres niveles de precisión según su sensibilidad: las capas 0, 1, 38 y 39 se mantienen a 4,0 bpw; las capas 2, 3, 4, 8, 14, 20, 36 y 37 a 3,5 bpw; y las 28 capas restantes a 3,0 bpw, sin ninguna capa en 2 bits. Las proyecciones densas de atención, expertos compartidos, indexador, compresor y `engram.wkv` conservan el FP8 nativo original (671 tensores, 6,41 GiB), y el LM head se cuantiza a 8,0 bpw compartido con la cabeza del drafter.

La cuantización se realizó con ExLlamaV3 1.7.4 sobre un conjunto de calibración multidominio de 250 x 2048 muestras (código, OpenR1-Math, tool calling y texto general) usando `--moe_affinity_eps 0.01`, `--scaled_hessian` y `refit_scales`. El drafter DSpark de tres capas (`mtp.0..2`, 2.401 tensores, 7,38 GiB) permite decodificación especulativa con bloques de 5 tokens y rejection sampling en Metal. Las tablas Engram (`layers.{1,14}.engram.embed`, 203 GB en bruto) se empaquetan en SSD mediante `tf-dsv41-engram-pack` para no consumir RAM. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M de tokens.
- Razonamiento con modo thinking activable (etiquetas think) y esfuerzo máximo configurable.
- Generación de código en escenarios agénticos, validado en sesiones reales de Claude Code de 33K-122K de contexto y 38 turnos.
- Capacidades de visión: pipeline image-text-to-text con torre de visión BF16/F32 y aligner incluidos, con TTFT de 0,65 s para imágenes BF16.
- Decodificación especulativa nativa mediante drafter DSpark de 3 capas con rejection sampling en Metal.
- Soporte de tool calling y function calling, presente en el conjunto de calibración.
- Razonamiento matemático (OpenR1-Math en calibración) y needle-in-a-haystack a 16K.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación agéntico local: el modelo mantiene sesiones de hasta 122K de contexto con 88,3 tok/s de media, adecuado para integrarse en flujos tipo Claude Code sin depender de la nube.
- Análisis de documentos extensos: con 1M de tokens en un slot y 57 tok/s de decodificación, permite procesar libros completos, bases de código o expedientes legales en una sola pasada.
- Atención al cliente automatizada: la ventana de 350K en dos slots paralelos permite gestionar conversaciones multi-turno con historial extenso y prompt caching de 4 GiB.
- Procesamiento de imágenes con descripción y razonamiento: la torre de visión integrada permite tareas image-text-to-text con TTFT sub-segundo, útil para accesibilidad o moderación de contenido.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el rendimiento de 112 tok/s en código corto lo hacen viable para revisión automática y generación de tests.
- Investigación en IA local: sirve como banco de pruebas para estudiar decodificación especulativa, cuantización mixta EXL3/FP8 y arquitecturas MoE en Apple Silicon.
- Servidor de inferencia privado en LAN: el autor recomienda ejecución headless con límite cableado de 237 GiB, apto para entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

Rendimiento medido en Mac Studio M5 Ultra (256 GB, GPU de 80 núcleos) con TensorFold, `--context 358400 --parallel 2 --prompt-cache-gib 4 --vision --thinking`, T=1.0, top_p=1.0, top_k=0, DSpark bloque 5:

| Carga | Contexto | Decode (tok/s) | Prefill (tok/s) |
|---|---|---|---|
| Código corto | 0K | 112 | - |
| Razonamiento (thinking on) | 0K | 80,7 | - |
| 16K + needle | 16K | 97,6 | 2.199 (7,3 s) |
| 128K | 128K | 76,2 | 2.246 (57 s) |
| 274K | 274K | 73,0 | 2.092 (131 s) |
| 982K (~1M, 1 slot) | 982K | 57,0 | 1.502 (654 s) |
| Visión (imagen BF16) | 203 tok | 103,5 | 0,65 s TTFT |

La latencia por ronda crece aproximadamente +1,3 ms por cada 100K tokens de contexto. Sesiones reales de Claude Code (33K-122K de contexto, 38 turnos) promediaron 88,3 tok/s con pico de 111,2 tok/s. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 256 GB en Mac Studio M5 Ultra con límite cableado recomendado de 237 GiB (`sudo sysctl iogpu.wired_limit_mb=242688`).
- Pesos cableados: 212,8 GiB tras aplicar `scripts/make_lean_fp8mix.py` (219,1 GiB sin aplicar).
- Drafter DSpark: 7,4 GiB adicionales.
- Buffers KV/scratch: 5,8 GiB para 2 slots de 350K; 7,4 GiB para 1 slot de 1M.
- RAM libre resultante: 10-12 GiB a 350K con 2 slots; ~6,7 GiB a 1M con 1 slot, sin swap.
- Almacenamiento: 243,3 GB de repositorio más espacio en SSD NVMe para las tablas Engram empaquetadas (203 GB en bruto).
- GPU recomendadas: Apple M5 Ultra de 80 núcleos (validado); M3 Ultra y otros chips Apple Silicon de 256 GB aparecen en las etiquetas pero sin datos de rendimiento publicados.
- Opciones de despliegue: TensorFold (`zig build dsv41-metal-serve`, requiere Zig 0.17.0 exacto y herramientas Metal de Xcode); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 57-112 tok/s en decode y 1.502-2.246 tok/s en prefill según contexto, en el hardware validado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base DeepSeek-V4.1-Flash-1214 sería el referente natural, pero no se han incluido sus especificaciones ni resultados de benchmarks en la información disponible.

## Limitaciones y advertencias

- Requiere hardware muy específico: Apple Silicon con 256 GB de memoria unificada; no es desplegable en GPU convencionales ni en equipos consumer de menor capacidad.
- Dependencia de TensorFold (fork comunitario de ashhart/TensorFold) y de Zig 0.17.0 exacto; la versión 0.17.1 falla en `build.zig`.
- Las tablas Engram de 203 GB deben empaquetarse manualmente en SSD NVMe; sin ese paso el modelo no cabe en memoria.
- El autor recomienda ejecución headless; usar el escritorio del Mac simultáneamente obliga a reducir el límite cableado a 230-232 GiB y a configurar `--parallel 1 --context 131072 --prompt-cache-gib 0`.
- La cuantización a 3,0-4,0 bpw puede degradar la calidad frente al modelo base en FP8/BF16; no se han publicado evaluaciones comparativas de calidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero el modelo base podría tener condiciones adicionales no detalladas aquí.
- Repositorio con solo 194 descargas y 1 like: ecosistema de soporte muy limitado y sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- TensorFold (fork SynnJJ): https://github.com/SynnJJ/TensorFold
- TensorFold (original ashhart): https://github.com/ashhart/TensorFold
- Vídeo comparativo web vs local: https://huggingface.co/SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra/resolve/main/assets/dsv41_web_vs_local_m5ultra_comparison.mp4
- Imagen de portada: https://huggingface.co/SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra/resolve/main/assets/comparison_preview.png
