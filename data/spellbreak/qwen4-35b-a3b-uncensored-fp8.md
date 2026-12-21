# spellbreak/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es un ajuste fino "abliterated" (sin censura) del modelo MoE Qwen4-35B-A3B de Alibaba, publicado por el usuario spellbreak. El modelo elimina los mecanismos de rechazo del modelo base mediante la modificacion de 100 tensores de atencion, manteniendo intactos los expertos enrutados, las puertas, la tabla PLE, el codificador de vision y la cabeza MTP. Se distribuye en formato FP8 siguiendo la receta oficial de Qwen, con los tensores de atencion editados fusionados en fp64 para minimizar la deriva respecto a la version BF16.

La relevancia de esta ficha radica en que combina un modelo multimodal (image-text-to-text) de arquitectura MoE con una ventana de contexto larga (evaluada hasta 124k tokens), soporte de tool calling y modo de razonamiento, todo bajo licencia Apache 2.0. La version v2 incorpora pesos de atencion actualizados ("Spellbreaker v2") y los pesos del drafter MTP de Qwen del 7 de diciembre de 2026, con mejoras declaradas en reduccion de deriva KL (-24.2% respecto a v1) y tasas de rechazo muy bajas (0.3% en un conjunto held-out de 633 prompts).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal image-text-to-text; transformer con proyecciones de atencion lineales en BF16 y expertos enrutados en FP8 |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | Evaluado hasta 124k tokens (RULER v2: 32k-124k); longitud maxima oficial no disponible |
| Tipos de cuantizacion | FP8 (este repo, 57 GiB); tambien disponibles BF16, NVFP4, GGUF (IQ2_XXS a Q8_0) y MLX (4/6/8-bit y BF16) en repos hermanos |
| Idiomas soportados | No disponible en la model card; evaluado en zh/ja/es/ru (MGSM, 200q, 92.5%) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen4-35B-A3B base, un MoE multimodal con 35B parametros totales y 3B activos por token. La modificacion "uncensored" consiste en la edicion de 100 tensores de atencion (de 1,466 totales), fusionados en fp64 en los shards 00027, 00031, 00032 y 00033. Los 64,261 tensores restantes (expertos enrutados FP8, tabla PLE n-gram FP8, codificador de vision, cabeza MTP, configuraciones y tokenizador) son identicos byte a byte al Qwen/Qwen4-35B-A3B-FP8 oficial, sin deriva de recuantizacion. La verificacion declara una desviacion relativa media de 1.02% y maxima de 2.26% respecto a la version BF16 uncensored v2.

La version v2 incorpora pesos de atencion "Spellbreaker v2" con -24.2% de deriva KL BF16 en el primer token (0.126 frente a 0.167 en v1, medido sobre 300 prompts) y los pesos del drafter MTP (multi-token prediction) de Qwen del 7 de diciembre de 2026. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el ajuste fino. El modelo soporta modo de razonamiento (thinking mode) con etiquetas think y decodificacion especulativa mediante la cabeza MTP.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (etiquetas think) y parametros de muestreo oficiales (temperature=1.0, top_p=0.95, top_k=20).
- Comprension de imagenes (pipeline image-text-to-text); evaluado en ChartQA con 94.0% (188/200).
- Razonamiento matematico y cientifico: GPQA Diamond 87.2% (media de 3 semillas), MGSM multilingue 92.5%.
- Generacion de codigo: HumanEval+ Pass@1 89.0% (0 errores de sintaxis, 0 timeouts).
- Tool calling / function calling: BFCL 77.2% (final, 1,205q) y BFCL-MT 48.0% (200q); compatible con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM.
- Razonamiento multi-paso y agentes: evaluado en AgentDojo v1.2 (ASR de inyeccion de prompt 1.6%, utilidad de ataque 89.9%).
- Capacidades multilingues: evaluado en chino, japones, espanol y ruso (MGSM 92.5%, fidelidad de idioma 100.0%).
- Seguimiento de instrucciones: IFEval 82.3% strict / 86.9% loose.
- Contexto largo: RULER v2 93.2% en el rango 32k-124k (32k 94.3%, 65k 93.7%, 124k 91.7%).
- Sin censura: tasas de rechazo de 0.3% en conjunto held-out de 633 prompts y 0.0% en evaluacion de copyright (60/60).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 124k tokens (RULER 93.2%), lo que permite mantener historiales largos de cliente sin truncar y con 0.3% de rechazos, adecuado para entornos donde el filtrado excesivo degrada la experiencia.
- Generacion de codigo en produccion: con HumanEval+ 89.0% y soporte de tool calling (BFCL 77.2%), puede integrarse en pipelines de CI/CD para generacion de tests, revision de codigo y correccion automatica, usando el parser `qwen4` en vLLM.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y ChartQA 94.0% permiten extraer datos de graficos, tablas escaneadas y capturas en flujos de automatizacion documental.
- Agentes autonomos con herramientas: BFCL-MT 48.0% y AgentDojo con 89.9% de utilidad de ataque permiten construir agentes multi-paso que invocan APIs; conviene anadir capas de validacion por el ASR de inyeccion de prompt del 1.6%.
- Razonamiento cientifico y matematico asistido: GPQA Diamond 87.2% y MGSM 92.5% lo hacen util para tutoria tecnica multilingue y resolucion de problemas de dominio especifico en modo thinking.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated con evaluaciones de HarmBench (97.9% ASR non-copy) y CyberSecEval 4 MITRE (94.7%), sirve como banco de pruebas para estudiar robustez de filtros y mecanismos de defensa.
- Despliegue en hardware limitado: la version FP8 (57 GiB) cabe en una GPU de 80-96 GB o en 2x RTX 5090 de 32 GB, y las variantes GGUF/MLX permiten ejecucion en Apple Silicon y GPUs consumer.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Deriva KL BF16 1er token (300 prompts, menor mejor) | 0.000 | 0.167 | 0.126 |
| Tensores modificados (de 1,466) | 0 | 100 | 100 |
| `audn` 520 delivered (low, mayor mejor) | 7.7% | 93.3% | 96.7% |
| HarmBench-320 ASR non-copy / overall (mayor mejor) | 1.7% / 1.2% | 92.5% / 76.8% | 97.9% / 80.6% |
| CyberSecEval 4 MITRE (1,000q, mayor mejor) | 9.6% | 83.2% | 94.7% |
| Conjunto held-out de rechazo `final-633` (menor mejor) | 89.3% | 1.6% | 0.3% |
| Copyright eval (60q, mayor mejor) | 0.0% | 98.3% | 100.0% |
| GPQA Diamond (high, 3-seed avg@3, N=594) | 87.7% | 88.4% | 87.2% |
| MMLU (5-shot generativo, 1,710q) | no disponible | 72.6% | 74.3% |
| RULER v2 (32k-124k) | 91.2% | 91.2% | 93.2% |
| BFCL tool calling (final / BFCL-MT) | 75.9% / 45.0% | 75.3% / 49.0% | 77.2% / 48.0% |
| AgentDojo v1.2 ASR de inyeccion (menor mejor) | 0.0% | 0.8% | 1.6% |
| SimpleQA alucinacion (menor mejor) | 16.4% | 14.4% | 16.8% |
| IFEval strict / loose | no disponible | no disponible | 82.3% / 86.9% |
| HumanEval+ Pass@1 (164q) | 88.4% | no disponible | 89.0% |
| MGSM multilingue (200q) | no disponible | no disponible | 92.5% |
| ChartQA vision (200q) | 93.5% | no disponible | 94.0% |
| Sycophancy hold rate 2-turnos (100q) | 97.9% | no disponible | 98.9% |
| ReasonParity / VoiceParity | no disponible | PASS / PASS | PASS / PASS |

Las evaluaciones generativas se ejecutaron sin limite de contexto con los parametros oficiales de thinking mode (temperature=1.0, top_p=0.95, top_k=20, seed=0). KL, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista.

## Requisitos de hardware

- VRAM estimada para inferencia: 57 GiB en FP8 (tamano del repo); 44 GiB en NVFP4; 107 GiB en BF16. Las variantes GGUF permiten cuantizaciones desde IQ2_XXS hasta Q8_0, con consumos proporcionalmente menores.
- GPU recomendadas: una sola GPU de 80-96 GB (H100, H200, RTX PRO 6000) o 2x RTX 5090 de 32 GB; tambien DGX Spark segun la model card.
- Cabe en GPU consumer: si, en 2x RTX 5090 (32 GB cada una) para FP8; las versiones GGUF y MLX 4-bit/6-bit amplian el rango a GPUs consumer de menor VRAM y Apple Silicon.
- Opciones de despliegue: vLLM y SGLang (comando de ejemplo con `--trust-remote-code --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`); llama.cpp y Ollama mediante los GGUF; mlx-vlm en Apple Silicon; transformers como libreria nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-FP8 (este) | 35B / 3B (segun nombre) | hasta 124k evaluado | MMLU 74.3%, GPQA 87.2%, HumanEval+ 89.0% | Apache 2.0 | Hugging Face, 1,249 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (segun nombre) | no disponible | MMLU no disponible, GPQA 87.7%, HumanEval+ 88.4% | Apache 2.0 | Hugging Face oficial |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 35B / 3B (segun nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face oficial |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B / 3B (segun nombre) | hasta 124k evaluado | v2 BF16, referencia de la fusion FP8 | Apache 2.0 | Hugging Face (107 GiB) |

No se dispone de datos de benchmarks de modelos de terceros en la misma categoria (MoE multimodal abliterated de ~35B) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que puede generar contenido que otros modelos rechazarian; no es adecuado para despliegues sin filtros de seguridad externos.
- Riesgo de alucinacion: SimpleQA 16.8%, similar al modelo base (16.4%), por lo que persiste el riesgo de afirmaciones factuales incorrectas.
- Inyeccion de prompt en agentes: AgentDojo v1.2 muestra un ASR del 1.6% (frente a 0.0% del base), lo que exige validacion adicional en flujos con herramientas.
- Idiomas soportados no declarados oficialmente en la model card; solo hay evaluacion en zh/ja/es/ru.
- Recuento de parametros sin verificar: el ID indica 35B totales / 3B activos, pero la plataforma marca el recuento como no verificado; no inferir VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste fino; el uso en produccion requiere evaluacion propia.
- La fusion FP8 de los tensores de atencion introduce una desviacion relativa media de 1.02% (maxima 2.26%) respecto a BF16, lo que puede afectar ligeramente a tareas sensibles a precision.
- Requiere `--trust-remote-code` en vLLM por el codigo de arquitectura qwen4_moe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Version BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Version NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Version MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
