# ric-fulop/Muse-Glimmer-1.5-RLM-Kit

## Resumen

Muse-Glimmer-1.5-RLM-Kit es un kit de despliegue y configuración, publicado por el usuario ric-fulop, que permite ejecutar en Apple Silicon el modelo multimodal Stock Muse-Glimmer-1.5-30B de Meta (exportado en formato ExecuTorch INT4 con Metal y decodificación especulativa DFlash-2). No aporta pesos propios: descarga la exportación oficial QAD INT4 `.pte` desde el repositorio `meta-models/Muse-Glimmer-1.5-30B-ExecuTorch` mediante `muse-inference pull glimmer_1_5`.

El kit añade tres capas de uso: una CLI de Recursive Language Model (`rlm-run`) con REPL de Python persistente y llamadas paralelas `llm_query_batched` sobre ficheros, carpetas, logs y PDFs; integración con Prime Agent v0.10.10+ y una skill `llm-batch` con `python_repl`, `apply_patch`, `bash` y visión nativa; e instaladores para Macs de 16, 24, 32-48 y 64-128 GB, además de configuración para Prime Agent, T3 Code, OpenResearch/OpenCode, Pi y VS Code.

Su relevancia radica en que el autor documenta que el rendimiento en tareas de contexto largo depende más del harness (RLM con agregación map-reduce) que de ajustar los pesos: sobre 345 tareas en 6 pilares, el modelo Stock con harness supera al prompting directo en hasta +32,5 puntos porcentuales en OOLONG-128K, y también supera a su propio checkpoint afinado v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida 3:1 sliding-window-2048 (SWA-2048) / global-NoPE; decodificación especulativa DFlash-2 |
| Parametros totales | 30B (según nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (el kit menciona alternativas MoE con poda REAP, sin detallar) |
| Longitud de contexto | Ventana local de 2.048 tokens en el 75% de capas; el kit documenta uso con corpus de 32K a 10M+ tokens mediante RLM |
| Tipos de cuantizacion | INT4 QAD (Quantization-Aware Distillation) en exportación ExecuTorch Metal; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (del kit); licencia del modelo base no disponible en la información proporcionada |
| Formato de pesos | ExecuTorch `.pte` (Apple Silicon Metal); no se distribuyen safetensors ni GGUF en este kit |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros con un esquema de atención mixto: tres de cada cuatro capas aplican atención de ventana deslizante de 2.048 tokens (SWA-2048) y el resto usan atención global sin codificación posicional (NoPE). Esta configuración explica el comportamiento observado en el kit: volcar 100K+ tokens densos en un único forward pass provoca deriva en tareas de conteo y correlación entre registros (40,0% exacto en OOLONG-128K en modo directo).

El kit emplea la exportación oficial de Meta cuantizada con QAD (Quantization-Aware Distillation) en INT4 para Metal, combinada con decodificación especulativa DFlash-2. El autor reporta tasas de aceptación del borrador de 5,06-5,40 tokens por paso con los pesos Stock, que su fine-tune v1 elevó a 5,61-6,11. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con visión nativa (evaluada en MMMU-Pro con 10 opciones).
- Razonamiento y agregación sobre contexto largo mediante Recursive Language Model: REPL de Python persistente y `llm_query_batched` en paralelo sobre ficheros, carpetas, logs y PDFs.
- Tool calling y agentes: integración con Prime Agent v0.10.10+ (llamadas de herramienta ATEM), herramientas `python_repl`, `apply_patch` y `bash`, con compactación de contexto.
- Sub-llamadas asíncronas ligeras mediante la skill `llm-batch` (`await llm_batch(...)`).
- Generación de código y tareas de ingeniería evaluadas en BigCodeBench.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Modos de razonamiento configurables (`reasoning_effort` medium en la raíz, low en sub-llamadas).
- Soporte de clientes: Prime Agent, T3 Code (ACP local nativo), OpenResearch/OpenCode, Pi, VS Code y gestión de `LaunchAgent` en macOS.

## Casos de uso

- Auditoría de carpetas de PDFs, contratos o papers: `rlm-run` recorre los documentos y reparte consultas en paralelo con `llm_query_batched`, evitando la deriva del forward pass único; el kit reporta +32,5 pp en OOLONG-128K frente al prompting directo.
- Clasificación y conteo exacto sobre logs o reseñas masivas: el REPL de Python permite contar, agregar y verificar resultados de forma determinista sobre 32K-10M+ tokens, tarea donde el modo directo cae al 40,0% exacto.
- Síntesis entre documentos (needle synthesis): el patrón map-reduce del RLM combina fragmentos de varios ficheros en una respuesta única, con +16,7 pp en documentos LongBench-v2 más allá de la ventana.
- Asistente de programación interactivo en terminal: Prime Agent con `apply_patch` y `bash` permite editar repositorios y ejecutar tests; en BigCodeBench logra 58,0% con 0 fallos de cero-herramientas, aunque con mayor latencia (167s frente a 85s en directo).
- Preguntas rápidas sobre capturas o imágenes: el pipeline image-text-to-text con visión nativa obtiene 81,25% en MMMU-Pro (10 opciones), adecuado para consultas de un solo turno desde VS Code o Pi.
- Chat y generación de código de un solo fichero: el modo directo con OpenCode, Pi o VS Code es preferible para Q&A corto, refactorización y lluvia de ideas por su menor sobrecarga (100-500 tokens de prompt frente a 3-6 turnos de REPL).
- Despliegue local en Macs de gama variada: los perfiles para 64-128, 32-48, 24 y 16 GB permiten usar el modelo en local o en modo thin-client según la memoria disponible.

## Benchmarks y rendimiento

Evaluación pareada de 345 tareas en 6 pilares sobre DGX Spark con vLLM y DFlash-2, con `reasoning_effort` medium en raíz y low en sub-llamadas:

| Pilar | n | Stock Direct | Stock + Harness | v1 Fine-Tune + Harness | Stock+Harness vs Direct |
|---|---:|---:|---:|---:|---:|
| OOLONG-32K (exact / soft) | 40 | 47,5% / 53,7% | 77,5% / 79,4% | 62,5% / 66,5% | +30,0 pp (p=0,0042) |
| OOLONG-128K (exact / soft) | 40 | 40,0% / 43,0% | 72,5% / 78,0% | 45,0% / 49,0% | +32,5 pp (p=0,00024) |
| LongBench-v2 (short / >win) | 60 | 61,7% (66,7 / 56,7) | 71,7% (70,0 / 73,3) | 58,3% (46,7 / 70,0) | +10,0 pp (+16,7 pp >win) |
| BigCodeBench (Prime Agent) | 50 | 60,0% (85s) | 58,0% (167s, 0 zero-tool) | 50,0% (80s, 8 zero-tool) | -2,0 pp (ns) |
| MMMU-Pro 10-opt Vision | 80 | 81,25% (65/80) | 81,25% (65/80) | 81,25% (65/80) | 0,0 pp |
| UncheatableEval BPB (menor mejor) | 75 | 0,4945 | 0,4945 | 0,4993 (+0,98%) | 0,0% |

## Requisitos de hardware

- Perfiles de memoria documentados por el kit: Macs de 64-128 GB, 32-48 GB, 24 GB y 16 GB (este último en modo thin-client o con alternativas MoE podadas con REAP o modelos densos).
- Cuantización INT4 QAD en Metal, pensada para Apple Silicon; no se indica VRAM estimada exacta ni tamaño en disco.
- GPU recomendadas: Apple Silicon (Metal) para el kit; los benchmarks se ejecutaron en DGX Spark con vLLM, lo que indica soporte de despliegue en GPU NVIDIA aunque sin especificar modelos concretos.
- Opciones de despliegue: `muse-inference` (descarga y ejecución del `.pte`), ExecuTorch con backend Metal, vLLM (empleado en la evaluación), Prime Agent, T3 Code, OpenResearch/OpenCode, Pi y VS Code.
- Latencia observada en BigCodeBench: 85s en modo directo frente a 167s con Prime Agent; no se publican cifras de throughput.
- Tokens por paso con decodificación especulativa DFlash-2: 5,06-5,40 con pesos Stock y 5,61-6,11 con el fine-tune v1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Stock + este kit | 30B | SWA-2048 en 75% de capas; uso RLM hasta 10M+ tokens | OOLONG-128K 72,5% exacto; MMMU-Pro 81,25%; BigCodeBench 58,0% | Apache 2.0 (kit); base no disponible | Hugging Face (kit y exportación ExecuTorch de Meta) |
| ric-fulop/MIT-CBA-Glimmer1.5-LONGCONTEXT (v1) | 30B | Igual que el base | OOLONG-128K 45,0% exacto; BigCodeBench 50,0% | no disponible | Hugging Face, vía `--custom-repo` |
| Muse-Glimmer-1.5-30B Direct (sin harness) | 30B | Igual que el base | OOLONG-128K 40,0% exacto; BigCodeBench 60,0%; MMMU-Pro 81,25% | no disponible | Repositorio base de Meta |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es `en`, sin soporte multilingüe declarado.
- Riesgo de deriva en contexto largo: con el 75% de capas en ventana de 2.048 tokens, el forward pass directo sobre 100K+ tokens degrada el conteo y la correlación entre registros; el kit exige usar RLM para esos casos.
- El harness no siempre mejora: en BigCodeBench el modo directo obtiene 60,0% frente a 58,0% con Prime Agent y menor latencia (85s frente a 167s); en tareas cortas añade 3-6 turnos de REPL innecesarios.
- El fine-tune v1 del autor empeora resultados (hasta -27,5 pp en OOLONG-128K) e interfiere con el tool calling ATEM; se desaconseja para producción.
- La licencia Apache 2.0 corresponde al kit; la licencia del modelo base Muse-Glimmer-1.5-30B no está indicada en la información disponible y debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: es un kit reciente y sin validación comunitaria.
- Los benchmarks provienen del propio autor y se ejecutaron en DGX Spark con vLLM, no en Apple Silicon con Metal, por lo que el rendimiento en Mac puede diferir.
- No se publican datos de sesgos, tasas de alucinación ni evaluación de seguridad.

## Enlaces

- Hugging Face del kit: https://huggingface.co/ric-fulop/Muse-Glimmer-1.5-RLM-Kit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Exportación ExecuTorch oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
- Fine-tune v1 del autor: https://huggingface.co/ric-fulop/MIT-CBA-Glimmer1.5-LONGCONTEXT
- Paper citado (Compositional Generalizers): https://www.alphaxiv.org/pdf/2611.28298?page=8
- Referencia arXiv adicional: arxiv:2510.13999 (sin enlace directo en la información proporcionada)
