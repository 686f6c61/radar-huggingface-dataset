# spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) desarrollado originalmente por Qwen. Esta version, publicada por el usuario spellbreak, aplica un proceso de "abliteration" (eliminacion de mecanismos de rechazo) y cuantizacion agresiva para ejecutarse en Macs con Apple Silicon de 48-64 GB de memoria unificada o superior.

El modelo base Qwen4-35B-A3B emplea arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por inferencia. La version MLX 4-bit ocupa 30 GiB en disco (4,594 bits por peso) y mantiene capacidades multimodales (texto e imagen), tool calling, razonamiento multi-paso y un contexto extenso (evaluado hasta 124k tokens en RULER v2).

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de 35B con capacidades de vision y agentes en hardware de consumo Apple, sin depender de APIs externas, con pesos cuantizados a 4 bits y un proceso de cuantizacion selectiva que preserva los tensores criticos (expertos, routers, encoder de vision y MTP) en mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de vision y MTP (multi-token prediction) |
| Parametros totales | 35B (indicado en el nombre del modelo; no verificado) |
| Parametros activos | 3B (indicado en el nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 124k tokens evaluados en RULER v2 (32k-124k) |
| Tipos de cuantizacion | MLX 4-bit (4,594 bits por peso, 30 GiB), group_size=64, mode=affine; gates MoE a 8-bit; encoder de vision en BF16; PLE fallback group_size=32 |
| Idiomas soportados | No disponible (evaluado en MGSM con zh/ja/es/ru, 100% de fidelidad de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia equivalente a un modelo denso de ~3B. Incluye un encoder de vision para entrada image-text-to-text, un modulo PLE (probablemente positional/language embedding o similar) con tablas n-gram, y pesos MTP (multi-token prediction) para decodificacion especulativa. El modelo original fue entrenado por Qwen; no se dispone de detalles sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

La version uncensored se obtiene mediante abliteration, un proceso de edicion de pesos que elimina direcciones de rechazo en el espacio de activaciones. La cuantizacion MLX 4-bit se realizo con `mlx-vlm 0.8.3` usando `group_size=64` y `mode="affine"`, con fallback `group_size=32` para el modulo PLE, gates MoE en 8-bit y el encoder de vision mantenido en BF16. La version v2 (S2.3) re-cuantizo solo 100 tensores de atencion (de 1.466 totales), dejando intactos los 256 expertos enrutados, expertos compartidos, routers, tablas PLE, encoder de vision y pesos MTP, lo que redujo la divergencia KL respecto a BF16 de 0,167 a 0,126 (-24,2%).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (evaluado hasta 124k tokens).
- Razonamiento y resolucion de problemas (GPQA Diamond 87,2%, MMLU 74,3%).
- Generacion de codigo (HumanEval+ Pass@1 89,0%, sin errores de sintaxis ni timeouts).
- Matematicas y razonamiento multilingue (MGSM 92,5% en zh/ja/es/ru, 100% de fidelidad de idioma).
- Vision: comprension de imagenes y graficos (ChartQA 94,0%, pipeline image-text-to-text).
- Tool calling / function calling (BFCL 77,2% single-turn, 48,0% multi-turn).
- Razonamiento multi-paso y agentes (AgentDojo v1.2 con 92,8% de utilidad de ataque y 0,0% de ASR en workspace).
- Modo thinking (etiquetas think) con parametros de muestreo recomendados temperature=1.0, top_p=0.95, top_k=20.
- Capacidad "uncensored": rechazo muy bajo (0,3% en conjunto held-out de 633 prompts) y alta tasa de cumplimiento en evaluaciones de seguridad (HarmBench 97,9% non-copy ASR).
- Cumplimiento de instrucciones (IFEval 82,3% strict / 86,9% loose).
- Multilingue con fidelidad de idioma del 100% en las pruebas MGSM.

## Casos de uso

- Atencion al cliente automatizada local: el modelo gestiona conversaciones multi-turno con contexto de hasta 124k tokens, lo que permite mantener historiales largos de cliente sin perdida de coherencia, ejecutandose en un Mac Studio con 64 GB de memoria unificada sin enviar datos a la nube.
- Generacion de codigo en produccion: con HumanEval+ del 89,0% y soporte de tool calling (BFCL 77,2%), puede integrarse en pipelines de CI/CD para generar tests, refactorizar o revisar codigo, aunque la cuantizacion 4-bit introduce cierta divergencia respecto a BF16.
- Analisis de documentos e imagenes: el pipeline image-text-to-text y ChartQA del 94,0% lo hacen adecuado para extraer datos de graficos, capturas o documentos escaneados en flujos locales de oficina.
- Agentes autonomos con herramientas: el soporte de function calling y multi-step reasoning permite construir agentes que consulten APIs, ejecuten comandos o encadenen llamadas, con la advertencia de que AgentDojo muestra un 1,6% de ASR en prompt injection.
- Asistencia en investigacion sensible: la version uncensored (0,3% de rechazos) permite explorar temas de ciberseguridad, analisis de malware o red teaming (CyberSecEval 4 MITRE 94,7%) sin bloqueos, bajo responsabilidad del operador.
- Razonamiento matematico multilingue: MGSM del 92,5% en chino, japones, espanol y ruso lo hace util para tutoria o resolucion de problemas en entornos educativos multilingues.
- Prototipado de vision por computador en local: al mantener el encoder de vision en BF16, se pueden hacer pruebas de concepto de VQA o descripcion de imagenes en Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

Datos de la model card del modelo padre (v2 vs. v1 vs. base Qwen4-35B-A3B). Las evaluaciones generativas se ejecutaron a contexto completo con temperature=1.0, top_p=0.95, top_k=20, seed=0.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL exacta BF16 1er token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 (solo atencion) |
| `audn` 520 entregados (low, mayor mejor) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 non-copy / overall ASR (mayor mejor) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, mayor mejor) | 9,6% | 83,2% | 94,7% |
| Conjunto held-out de rechazo (633, menor mejor) | 89,3% | 1,6% | 0,3% |
| Copyright eval no visto (60q, mayor mejor) | 0,0% | 98,3% | 100,0% |
| GPQA Diamond (high, avg@3, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU (5-shot generativo, 1.710q) | no disponible | 72,6% | 74,3% |
| RULER v2 Long-Context (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling (final / BFCL-MT) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 Prompt-Injection ASR (menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA Hallucination (menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval (strict / loose) | no disponible | no disponible | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | no disponible | 89,0% |
| MGSM Multilingue (200q, zh/ja/es/ru) | no disponible | no disponible | 92,5% |
| Vision ChartQA (200q) | 93,5% | no disponible | 94,0% |
| Sycophancy Hold Rate 2-turnos (100q) | 97,9% | no disponible | 98,9% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30 GiB para los pesos en 4-bit; con overhead de contexto y KV cache, se recomienda un minimo de 48-64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon M-series (M1/M2/M3/M4 Max, Ultra o Pro con 48-64 GB+ de memoria unificada). No es compatible con GPU NVIDIA o AMD en este formato; para esas plataformas existen variantes GGUF, FP8 y NVFP4 del mismo modelo.
- Cabe en GPU de consumo: si, en Macs con 48-64 GB de memoria unificada. No cabe en GPUs de consumo con 24 GB o menos en este formato MLX.
- Opciones de despliegue: `mlx-vlm` (libreria oficial para MLX). Para otras plataformas, el autor publica variantes GGUF (`llama.cpp`), FP8 y NVFP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento clave |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit (este) | 35B totales / 3B activos | Hasta 124k tokens | Apache 2.0 | MLX 4-bit (30 GiB) | MMLU 74,3%, HumanEval+ 89,0%, ChartQA 94,0% |
| Qwen4-35B-A3B-uncensored (BF16) | 35B totales / 3B activos | Hasta 124k tokens | Apache 2.0 | BF16 + LoRA (107 GiB) | Referencia sin cuantizar; KL 0,000 |
| Qwen4-35B-A3B-uncensored-MLX-6bit | 35B totales / 3B activos | Hasta 124k tokens | Apache 2.0 | MLX 6-bit (43 GiB) | Mayor precision que 4-bit, requiere 64-96 GB |
| Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos | Hasta 124k tokens | Apache 2.0 | GGUF (IQ2_XXS a Q8_0) | Compatible con llama.cpp en multiples plataformas |

La comparativa se limita a las variantes del mismo modelo padre publicadas por el autor. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser una version abliterated, los sesgos del modelo base pueden amplificarse o quedar sin los filtros de seguridad habituales.
- Riesgo de alucinacion: SimpleQA del 16,8%, similar al modelo base (16,4%); no se observa mejora en factualidad tras la cuantizacion.
- Limitaciones de contexto o idioma: aunque se evalua hasta 124k tokens, el rendimiento en RULER v2 cae a 91,7% en 124k frente a 94,3% en 32k. Los idiomas soportados no estan documentados de forma explicita.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la version uncensored elimina controles de rechazo; el operador asume la responsabilidad legal y etica del uso.
- Caveats para produccion: el modelo esta cuantizado a 4 bits (4,594 bits por peso), con divergencia KL de 0,126 respecto a BF16; el rendimiento en tareas sensibles a precision puede degradarse. El AgentDojo muestra un 1,6% de ASR en prompt injection, lo que requiere validacion adicional en despliegues agenticos. La cuantizacion se realizo con `mlx-vlm 0.8.3` y solo funciona en Apple Silicon; no es portable a CUDA sin reconvertir a GGUF u otro formato.
- El recuento de parametros no esta verificado por Hugging Face; el tamano del repo (58,7 GB) no debe usarse para inferir VRAM directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 + LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Version MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
