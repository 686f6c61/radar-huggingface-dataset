# Xylolabs/Pine-1-Preview

## Resumen

Pine-1-Preview es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Xylolabs Inc., obtenido mediante ajuste fino del modelo base Qwen/Qwen4-35B-A3B. Se trata de un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a razonamiento, generacion de codigo, uso de herramientas (tool calling) y comprension de imagenes, con soporte adicional de coreano ademas del ingles.

El modelo incorpora un codificador de vision, 40 capas hibridas, 256 expertos, decodificacion especulativa nativa (MTP) y una tabla de n-gramas de 20.000 millones de parametros. Su relevancia actual radica en que compite directamente con modelos MoE del mismo orden de tamano (Qwen4-35B-A3B, Solar Mini 4.5) sobre benchmarks de matematicas, codigo, instrucciones y automatizacion, con resultados comparables o superiores en tareas de automatizacion de agentes.

El repositorio en Hugging Face ocupa 113,7 GB en formato safetensors bf16 y se publica bajo licencia Apache-2.0, lo que permite uso comercial. El modelo se distribuye tambien en variantes cuantizadas GGUF y MLX (8 y 4 bits), y se ejecuta con vLLM 0.36.0 (nightly) o Transformers 5.27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas hibridas, 256 expertos, codificador de vision, MTP nativo) |
| Parametros totales | 35B (56.823.261.843 parametros segun metadatos del Hub, incluido el componente MoE) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (original), GGUF, MLX-8bit, MLX-4bit |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.) |
| Formato de pesos | Safetensors (repo principal); GGUF y MLX cuantizados en repos separados |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal derivado de Qwen/Qwen4-35B-A3B mediante ajuste fino (finetune). Mantiene la estructura MoE del modelo base con 256 expertos, 40 capas hibridas y una ventana de 3.000 millones de parametros activos, y anade un codificador de vision que habilita la modalidad imagen-texto-a-texto. Incorpora lo que el autor denomina "native MTP" (multi-token prediction) para decodificacion especulativa, ademas de una tabla de n-gramas de 20.000 millones de parametros dentro de su pipeline de inferencia.

La model card no detalla la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Los unicos datos disponibles sobre el proceso de entrenamiento son el modelo base declarado y las correcciones publicadas sobre evaluacion (fechas 2026-12-22, 2026-12-23 y 2026-12-24), que ajustan los scoring de algunos benchmarks por diferencias de configuracion. No se indica informacion adicional sobre datos, regimen de entrenamiento o innovaciones tecnicas mas alla de MTP y la tabla de n-gramas.

## Capacidades

- Generacion de texto y razonamiento en modo directo o con modo de razonamiento configurable (`thinking` con niveles `low`/`high` y opcion `off`).
- Generacion de codigo con soporte de razonamiento y benchmarks destacados en HumanEval+ y LiveCodeBench v6.
- Modalidad imagen-texto-a-texto: el modelo acepta imagenes como entrada combinadas con instrucciones de texto.
- Soporte de tool calling y function calling, orientado a agentes y automatizacion.
- Razonamiento multi-paso y uso de herramientas en flujos de agentes.
- Capacidades multilingues limitadas a ingles y coreano.
- Modo de razonamiento con etiquetas think activables por nivel (low/high/off).
- Integracion con pipelines de agentes de programacion via vLLM y Transformers.

## Casos de uso

- Generacion de codigo en produccion: el modelo se puede servir con vLLM 0.36.0 y utilizar en pipelines de revisión de codigo o generacion asistida, aprovechando su soporte de tool calling y sus resultados en HumanEval+ (92,1%).
- Asistentes de programacion integrados en entornos de agente: el prompt de arranque menciona ejecucion en vLLM y permite conectar el modelo a agentes de codigo que siguen instrucciones de la model card.
- Automatizacion de tareas de agentes: AutomationBench (Zapier 60Q) reporta 26,7%, superior a Qwen4-35B-A3B (46,7? segun tabla) y a otros modelos comparables, lo que lo hace util en flujos de herramientas tipo Zapier.
- Razonamiento con imagenes: al ser un modelo image-text-to-text, puede procesar capturas, graficos o imagenes acompanadas de preguntas y devolver respuestas razonadas en ingles o coreano.
- Atencion en ingles y coreano: adecuado para productos que sirvan ambos idiomas, con evaluaciones especificas en CLIcK, KMMLU-Pro y KoBALT.
- Evaluacion de tareas de instrucciones complejas: con IFEval (EN) 90,4% puede usarse en sistemas que requieren seguir instrucciones largas (aunque no hay datos publicados de longitud de contexto).
- Procesado por lotes en cuantizacion GGUF/MLX: los repositorios GGUF, MLX-8bit y MLX-4bit permiten desplegar en hardware de consumo o en Apple Silicon para equipos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / **86,9%** | **93,3%** / 80,3% | **93,3%** / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 53,7% / 92,1% | **71,4%** / 94,5% | 55,4%† / **95,1%** | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | **96,3% / 86,9%** | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | **90,8% / 75,6% / 65,4%** | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | **46,7%** |
| AutomationBench-AA / OfficeQA Pro (ref) | - / - | **64,0% / 69,9%** | 20,3% / - | - / - |
| KoBALT-700 CJK Leak ↓ | 8,7% | 13,7% | 28,1% | 59,4% |

Nota adicional: la model card reporta una prueba sobre "2027 CSAT, 358 text questions, no pictures (/352.5)": Solar 327,7; Qwen4 304,4; Mi:dm 303,7; Preview 271,4. Se indica una correccion fechada 2026-12-23 por configuraciones desiguales, y correcciones adicionales fechadas 2026-12-22 y 2026-12-24 que afectan al regrado de HumanEval+ y LiveCodeBench (Preview baja de 57,7% en LiveCodeBench). El valor de Mi:dm en LiveCodeBench lleva la marca † por un grader anterior potencialmente demasiado bajo. Los resultados completos de los 12 modelos estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explicita, pero el repo pesa 113,7 GB; en bf16 para 35B de parametros se requiere aproximadamente el tamano de los pesos mas memoria para activaciones y KV cache, por lo que se aconseja hardware con al menos 80 GB.
- GPU recomendadas: no se especifican en la model card; el despliegue se documenta para vLLM 0.36.0 nightly o Transformers 5.27, lo que tipicamente implica GPUs A100/H100 o superiores.
- Compatibilidad con GPU de consumo: no disponible en la informacion; no se indican modelos como RTX 4090. Las variantes GGUF y MLX cuantizadas posibilitan despliegues en hardware con menos memoria, aunque el autor no detalla requisitos concretos.
- Opciones de despliegue: vLLM 0.36.0 (nightly) o Transformers 5.27 mediante `vllm serve` o `AutoModelForCausalLM`; GGUF para llama.cpp y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-Preview (Xylolabs) | 35B-A3B MoE | No disponible | MMLU-Pro 83,6%, GPQA 86,4%, KoBALT-700 Leak 8,7% | Apache-2.0 | Hugging Face + GGUF + MLX |
| Solar Mini 4.5 | 34B-A3B MoE | No disponible | AIME 90,0%, MMLU-Pro 82,7%, IFEval 96,3% | No disponible | No disponible (referenciado en benchmarks) |
| Mi:dm K 3.0 Pro | 120B-A12B MoE | No disponible | AIME 93,3%, HumanEval+ 95,1% | No disponible | No disponible (referenciado en benchmarks) |
| Qwen4-35B-A3B (base) | 35B-A3B MoE | No disponible | AIME 93,3%, MMLU-Pro 84,6%, AutomationBench 46,7% | Apache-2.0 (del modelo base) | Hugging Face (`Qwen/Qwen4-35B-A3B`) |

No se dispone de informacion de contexto ni de otras caracteristicas de los modelos comparados mas alla de lo publicado en la tabla de benchmarks del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un ajuste de un modelo base Qwen, puede heredar los sesgos de dicha base.
- Riesgo de alucinacion: el autor no publica tasas de alucinacion; el modo de razonamiento y el soporte de tool calling mitigan parcialmente, pero no eliminan el riesgo.
- Idiomas: el modelo declara soporte unicamente de ingles y coreano; no se documentan evaluaciones en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero cualquier redistribucion debe conservar el aviso de copyright de Jiyong Youn y Xylolabs Inc.
- Caveats de produccion: la model card documenta correcciones de scoring en varios benchmarks (2026-12-22, 2026-12-23 y 2026-12-24), por lo que cifras previas de evaluacion deben tratarse con cautela; el LiveCodeBench de este modelo bajo de 57,7% a 53,7% tras regrado. Ademas, la evaluacion AutomationBench-AA y OfficeQA Pro no tiene valores para Pine-1-Preview, y la prueba "2027 CSAT" arroja un resultado inferior al de los modelos comparados en esa categoria.
- Contexto: no se publica longitud de contexto maxima; no debe asumirse una ventana concreta sin verificacion.
- Modalidad: el modelo maneja imagen-texto, pero la model card advierte que la prueba CSAT indicada se realizo "no pictures"; no se han publicado evaluaciones especificas de vision.
- Requisitos de software: se necesita vLLM 0.36.0 nightly o Transformers 5.27 y ejecucion con `--trust-remote-code`; versiones estables anteriores pueden no soportar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/pine-1-preview/
- Web de Xylolabs: https://xylolabs.com/en/
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF cuantizado: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- MLX-4bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Pine-1-Preview/blob/main/BENCHMARKS.md
