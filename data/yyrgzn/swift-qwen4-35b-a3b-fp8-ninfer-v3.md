# yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3

## Resumen

Swift-Qwen4-35B-A3B-FP8-ninfer-v3 es un artefacto de inferencia en formato `.ninfer` v3 para el motor NInfer, generado a partir del checkpoint BF16 de `ukisai/Swift-Qwen4-35B-A3B`, un finetune de razonamiento eficiente del modelo Qwen4-35B-A3B de Qwen. El modelo subyacente emplea una arquitectura MoE híbrida con 40 capas que alternan 3 capas de atención lineal Gated DeltaNet y 1 capa de atención dispersa, 256 expertos enrutados de anchura 512 con selección top-8 más un experto compartido, y una torre de visión. Su contexto nativo alcanza 1.048.576 tokens.

La relevancia de este artefacto radica en su ruta de cuantización: convierte directamente el checkpoint BF16 a FP8 E4M3 con escalado por filas en una sola etapa, evitando la doble cuantización (FP8 oficial → decodificar → recuantizar). Las proyecciones de texto y los expertos MoE enrutados y compartidos se almacenan en FP8 y se ejecutan de forma nativa en tensor cores sm_89, mientras que el resto de componentes permanecen en BF16 sin pérdida. El finetune Swift reporta mejoras sobre el modelo base de aproximadamente un 54,2% menos de tokens de pensamiento en Terminal-Bench 2.1 con +7,0 pp de precisión (70,11% → ~77,12%), +7,1 pp en LiveCodeBench, +1,3 pp en AIME 2026 y +1,2 pp en DeepSWE v1.1.

El artefacto ocupa 34,84 GiB (37.410.548.480 bytes) y contiene 1296 objetos tensoriales. Está publicado bajo licencia Apache-2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (3 Gated DeltaNet lineal + 1 atención dispersa), 256 expertos enrutados top-8 + 1 compartido, PLE n-gram embedding, bloque MTP 2B, torre de visión |
| Parametros totales | 35B (según denominación del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | FP8 E4M3 row-scaled (361 objetos), BF16 (864 objetos), FP32 (60 objetos), GGUF Q8_0 (4 objetos), Q8 g32 fp16 (1 objeto) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (artefacto propietario del motor NInfer); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura `Qwen4ExpForCausalLM` (`qwen4_moe`) con tamaño oculto 2048 y 40 capas que repiten un patrón de 3 capas de atención lineal Gated DeltaNet seguidas de 1 capa de atención dispersa. El bloque MoE contiene 256 expertos enrutados de anchura 512 con selección top-8 más un experto compartido. Incluye un embedding n-gram hasheado (PLE), un bloque MTP (multi-token prediction) de 2B y una torre de visión. El artefacto incorpora el bloque MTP propio del finetune y no incluye componente drafter DFlash2.

La conversión se realizó en una sola etapa (BF16 → FP8) con Python 3.11.18, torch 2.15.0+cpu, `--device cpu`, en aproximadamente 45 minutos (2691,7 s) el 12 de diciembre de 2026. Se utilizó el conversor del fork ninfer-all con la receta `qwen3_8_flash_next_q8` y el override `qw4fp8ovr.py`, el mismo archivo empleado por el artefacto oficial `Qwen4-35B-A3B-FP8-bf16src`. El motor incorpora la adaptación FP8 A8 para sm_89 del PR #796 de ninfer-all (rama `pr/sm89-fp8-a8-qwen4-a3b`, commits `bf52e2590` + `eb8afa008`). La ruta de una sola etapa se validó con una comparación A/B frente a la ruta de dos etapas: MATH-500 (100 problemas difíciles) 87% = 87%, C-Eval (60 problemas) 93,3% = 93,3%, cero discrepancias verdaderas.

Los datos de entrenamiento del finetune Swift (composición del dataset, número de tokens, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (el finetune reduce aproximadamente un 54,2% los tokens de pensamiento en Terminal-Bench 2.1 manteniendo precisión).
- Razonamiento matemático y de código: mejoras reportadas en AIME 2026 (+1,3 pp), LiveCodeBench (+7,1 pp) y DeepSWE v1.1 (+1,2 pp).
- Capacidades de visión mediante la torre de visión incluida en el artefacto.
- Soporte multilingüe en inglés y chino.
- Multi-token prediction (MTP) mediante bloque de 2B parámetros para decodificación acelerada.
- Contexto largo de hasta 1.048.576 tokens.
- No se documenta explícitamente soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Razonamiento matemático de alta dificultad: el modelo reporta mejoras en AIME 2026 y MATH-500 (87% en 100 problemas difíciles), adecuado para pipelines de resolución de problemas matemáticos con verificación posterior.
- Generación de código en producción: con +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1, puede integrarse en flujos de autocompletado, revisión y generación de parches, ejecutándose en tensor cores sm_89 con FP8 nativo.
- Agentes de terminal y automatización de tareas: la mejora de ~54,2% en tokens de pensamiento con +7,0 pp de precisión en Terminal-Bench 2.1 lo hace adecuado para agentes que ejecutan comandos y resuelven tareas de sistema con menor coste de razonamiento.
- Análisis de documentos extensos: el contexto nativo de 1.048.576 tokens permite procesar repositorios completos, libros o expedientes largos en una sola ventana sin troceado.
- Asistencia multimodal con visión: la torre de visión integrada permite tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Atención al cliente bilingüe (inglés/chino): conversaciones multi-turno con contexto largo y razonamiento eficiente para reducir latencia y coste por consulta.
- Despliegue en infraestructura con GPUs sm_89: al ejecutar FP8 nativo en tensor cores sm_89, es adecuado para entornos con GPUs de arquitectura Ada (por ejemplo, RTX 4090 o L40S) donde se busca aprovechar la cuantización FP8 sin recompilar a BF16.

## Benchmarks y rendimiento

Los datos disponibles provienen de las evaluaciones reportadas por el autor del finetune (registros en `UkisAI/Swift-Qwen4-35B-A3B-evals`):

| Benchmark | Base | Swift (finetune) | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1 (precisión) | 70,11% | ~77,12% | +7,0 pp |
| Terminal-Bench 2.1 (tokens de pensamiento, mediana) | referencia | ~54,2% menos | reducción |
| LiveCodeBench | no disponible | no disponible | +7,1 pp |
| AIME 2026 | no disponible | no disponible | +1,3 pp |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp |
| MATH-500 (100 problemas difíciles) | 87% (ruta de una etapa) | 87% (ruta de dos etapas) | 0 |
| C-Eval (60 problemas) | 93,3% (ruta de una etapa) | 93,3% (ruta de dos etapas) | 0 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto: 34,84 GiB en disco (37.410.548.480 bytes). La VRAM necesaria para inferencia será al menos del orden del tamaño del artefacto más overhead de KV cache y buffers de activación; no se proporciona una cifra exacta de VRAM en la información disponible.
- GPU recomendadas: arquitectura sm_89 (Ada Lovelace) para aprovechar los tensor cores FP8 nativos, por ejemplo RTX 4090 o L40S. No se documentan requisitos para A100/H100 en la información disponible.
- No cabe en GPUs consumer de gama media; el tamaño de 34,84 GiB excede la VRAM de una RTX 4090 (24 GB) en una sola tarjeta, por lo que requeriría múltiples GPUs o descarga parcial a RAM/CPU.
- Motor de despliegue: NInfer (formato `.ninfer` v3). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FP8-ninfer-v3 | 35B (A3B activos) | 1.048.576 | Apache-2.0 | `.ninfer` v3 | Artefacto FP8 para NInfer sm_89 |
| Qwen4-35B-A3B (base) | 35B (A3B activos) | 1.048.576 | no disponible en la información | BF16 | Modelo base oficial de Qwen |
| ukisai/Swift-Qwen4-35B-A3B | 35B (A3B activos) | 1.048.576 | Apache-2.0 (gated) | BF16 | Finetune de razonamiento eficiente |
| Qwen4-35B-A3B-FP8-bf16src | 35B (A3B activos) | 1.048.576 | no disponible en la información | `.ninfer` v3 | Artefacto oficial FP8 con la misma receta |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está acoplado al motor NInfer (`.ninfer` v3); no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI.
- La ruta FP8 nativa requiere GPUs sm_89; en otras arquitecturas el rendimiento o la compatibilidad no están documentados.
- La tabla PLE n-gram no forma parte del artefacto y debe proporcionarse en tiempo de ejecución.
- El artefacto no incluye componente drafter DFlash2; el bloque MTP del finetune se conserva con expertos en GGUF Q8_0.
- El modelo base `ukisai/Swift-Qwen4-35B-A3B` está marcado como gated en Hugging Face, lo que puede afectar la redistribución o el acceso.
- La licencia Apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base Qwen4-35B-A3B y del finetune gated.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.
- Idiomas limitados a inglés y chino; el rendimiento en otros idiomas no está evaluado.
- El artefacto tiene 5 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- No se documenta soporte de tool calling ni de agentes en la información disponible, aunque el finetune reporta mejoras en Terminal-Bench 2.1.

## Enlaces

- Hugging Face: https://huggingface.co/yyrgzn/Swift-Qwen4-35B-A3B-FP8-ninfer-v3
- Modelo base del finetune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Evaluaciones del finetune: https://github.com/UkisAI/Swift-Qwen4-35B-A3B-evals
- Motor NInfer: https://github.com/iamwavecut/ninfer-all
- PR de adaptación sm_89 FP8 A8: https://github.com/iamwavecut/ninfer-all/pull/796
