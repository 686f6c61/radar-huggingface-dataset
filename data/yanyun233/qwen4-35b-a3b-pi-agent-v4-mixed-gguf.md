# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF

## Resumen

Qwen4-35B-A3B Pi-Agent v4 Mixed GGUF es una cuantización en formato GGUF de un modelo de lenguaje multimodal de arquitectura MoE (Mixture of Experts) derivado de Qwen4-35B-A3B. Lo publica el usuario Yanyun233 en Hugging Face como un merge de varios modelos: la base Qwen/Qwen4-35B-A3B, el fine-tune ukisai/Swift-Qwen4-35B-A3B y dos adaptadores LoRA orientados a agentes (jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA y AtomicChat/Qwen4-35B-A3B-Pi-LoRA). El resultado es un modelo afinado para function calling, uso agéntico y tareas de razonamiento, con soporte de visión.

La ficha cubre la variante v4 publicada bajo el identificador Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF, aunque la model card describe principalmente la edición v5.0 (Swift Edition) con benchmarks declarados por el autor. El modelo está pensado para ejecutarse en llama.cpp, Strata, Ollama y LM Studio, con cuantizaciones mixtas (IQ3_S, IQ4_XS, Q4_K_M, Q4_K_L, Q6_K) y un proyector visual BF16 compartido. Su relevancia actual radica en que ofrece capacidades agénticas y multimodales en un MoE de 35B con solo 3B de parámetros activos, lo que permite despliegues en hardware de consumo con RAM suficiente.

La licencia es Apache 2.0 y los idiomas declarados son chino (zh) e inglés (en). El repositorio ocupa 595,6 GB e incluye múltiples variantes de cuantización, además de scripts de preparación y documentación de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, con soporte multimodal (vision) |
| Parametros totales | 35B (según el identificador del modelo; no verificado en la información proporcionada) |
| Parametros activos | 3B (según el identificador A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q4_K_L, Q6_K (GGUF mixto); también MLX 4-bit y NVFP4 en otras variantes |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Strata / Ollama / LM Studio); MLX 4-bit; NVFP4 (Basalt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B activos por token. Sobre esa base se aplica un merge en FP32 de dos líneas de fine-tuning: ukisai/Swift-Qwen4-35B-A3B (fine-tune completo o adaptado) y dos LoRA orientados a agentes (jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA v5.0 rev 7b44f1f1 y AtomicChat/Qwen4-35B-A3B-Pi-LoRA, capa L39 en q/v_proj). El merge se realiza antes de la cuantización, de modo que las cuantizaciones GGUF preservan la combinación de pesos.

La model card menciona el uso de imatrix para las cuantizaciones mixtas, una técnica que ajusta la precisión por capa según la importancia de los pesos. También se incluye un proyector visual BF16 compartido (mmproj) para entrada de imágenes, y se referencia una tabla PLE (probablemente "Per-Layer Embeddings" o similar) externa que debe descargarse por separado en los flujos de Strata. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento y respuesta a preguntas de dominio científico (GPQA-Diamond) y matemáticas (MATH-200).
- Generación de código (LiveCodeBench v6, HumanEval+) con modo de esfuerzo configurable (effort=high, xhigh).
- Function calling y tool calling, evaluado en BFCL v3 con escenarios paralelos y parallel_multiple.
- Seguimiento de instrucciones estricto (IFEval en modo strict, thinking=none).
- Capacidades multimodales de imagen a texto mediante el proyector mmproj BF16.
- Modo "uncensored" disponible como variante separada (v5.0-Uncensored) frente a la variante Standard.
- Soporte de agentes y razonamiento multi-paso, orientado por los LoRA Pi-Agent.
- Compatibilidad con harness-adapter según las etiquetas del repositorio.
- Etiquetas think mencionadas en la model card para modos de razonamiento.

## Casos de uso

- Automatización de agentes con function calling: el modelo está afinado específicamente para invocar herramientas y encadenar llamadas paralelas (BFCL v3 con 91,5 de accuracy en la variante Uncensored), lo que lo hace adecuado para orquestadores de agentes que necesitan seleccionar y ejecutar APIs de forma fiable.
- Asistentes de código en pipelines de CI/CD: con un Pass@1 de 88,4 en HumanEval+ y 53,14 en LiveCodeBench v6, puede integrarse en revisión de código, generación de tests o corrección automática de parches dentro de flujos de integración continua.
- Atención al cliente multilingüe (zh/en): el soporte nativo de chino e inglés y el seguimiento de instrucciones estricto (IFEval 80,96 en Uncensored Q4_K_M) permiten gestionar conversaciones multi-turno con reglas de negocio claras.
- Análisis de documentos con imágenes: gracias al proyector visual mmproj BF16, puede procesar capturas, diagramas o formularios escaneados junto con texto, útil en extracción de datos de facturas o tickets.
- Razonamiento científico y matemático asistido: con 85,86 en GPQA-Diamond y 80,5 en MATH-200 (Q4_K_M), sirve como apoyo en tutoría técnica, resolución de problemas de física o química y verificación de cálculos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (19,56 GB) y el uso de Strata con expertos en RAM permiten ejecutar el modelo en equipos como una RTX 4060 Laptop de 8 GB con 32 GB de RAM, según la guía del autor.
- Evaluación comparativa de variantes Standard vs Uncensored: el repositorio ofrece ambas ramas con métricas separadas, lo que facilita elegir el equilibrio entre filtros de contenido y rendimiento según el caso de uso.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card (no verificados). Corresponden a la edición v5.0 Swift Edition, no a la v4 del identificador del repositorio.

| Benchmark | Variante / Cuantización | Métrica | Valor |
|---|---|---|---|
| LiveCodeBench v6 (175, effort=high) | v5.0-Standard Q6_K | Pass@1 | 53,14 |
| LiveCodeBench v6 (175, effort=high) | v5.0-Uncensored Q4_K_M | Pass@1 | 50,86 |
| GPQA-Diamond (198, xhigh, max_tokens=81920) | v5.0-Standard Q6_K | Accuracy | 85,86 |
| GPQA-Diamond (198, xhigh, max_tokens=81920) | v5.0-Uncensored Q4_K_M | Accuracy | 85,35 |
| C-Eval (260, 52 asignaturas ZH) | v5.0-Standard Q4_K_M | Accuracy | 94,23 |
| MATH-200 | v5.0-Standard Q4_K_M | Accuracy | 80,5 |
| BFCL v3 (400, parallel + parallel_multiple) | v5.0-Uncensored Q4_K_L / Q6_K | Accuracy | 91,5 |
| BFCL v3 (400, parallel + parallel_multiple) | v5.0-Standard IQ4_XS | Accuracy | 90,5 |
| IFEval (541 prompts, strict, thinking=none) | v5.0-Uncensored Q4_K_M | Prompt Strict | 80,96 |
| IFEval (541 prompts, strict, thinking=none) | v5.0-Standard Q6_K | Prompt Strict | 78,0 |
| HumanEval+ (164, EvalPlus) | v5.0-Standard Q6_K / Q4_K_L y Uncensored Q4_K_M / Q4_K_L | Pass@1 | 88,4 |

No se han publicado resultados de benchmarks específicos para la variante v4 en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los tamaños de disco indicados por el autor son 19,56 GB para Q4_K_M y 11,52 GB para el archivo PLE-Q4 asociado, más 903 MB del mmproj BF16. El autor aclara que son tamaños en disco, no requisitos de VRAM.
- GPU recomendadas: no se especifican modelos concretos de datacenter (A100, H100). El autor menciona una configuración probada con RTX 4060 Laptop de 8 GB y 32 GB de RAM usando Strata con expertos en CPU.
- Cabe en GPU de consumo: sí, según la guía del autor, en configuraciones como RTX 4060 Laptop 8 GB + 32 GB RAM con cuantizaciones Q4_K_M o Q6_K y el flujo Strata CPU/GPU MoE.
- Opciones de despliegue: llama.cpp, Strata, Ollama, LM Studio, ROCm (Linux), mlx-lm / OXIL (Apple Silicon, variante MLX 4-bit) y Basalt NVFP4 (NVIDIA Blackwell).
- Latencia y throughput: no disponible. El autor advierte que la tabla de velocidad mencionada corresponde a una única configuración probada de v5-Uncensored Q4_K_M y no es garantía para otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Pi-Agent v4 (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF, MLX, NVFP4 | Merge con LoRA Pi-Agent, multimodal, variantes Standard y Uncensored |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible en la información | No disponible | Modelo base sin fine-tuning agéntico |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible en la información | No disponible | Fine-tune previo al merge |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | Adaptador LoRA | No disponible | No disponible en la información | LoRA | Adaptador agéntico v5.0 |
| AtomicChat/Qwen4-35B-A3B-Pi-LoRA | Adaptador LoRA | No disponible | No disponible en la información | LoRA | Adaptador agéntico (L39 q/v_proj) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks declarados corresponden a la edición v5.0 y están marcados como no verificados; no hay datos específicos de la variante v4.
- El repositorio ocupa 595,6 GB, lo que implica una descarga y gestión de almacenamiento considerables si se quieren probar varias cuantizaciones.
- Los archivos GGUF no incluyen la tabla PLE externa; es necesario descargarla por separado y emparejarla correctamente, lo que añade complejidad al despliegue.
- Los snippets automáticos del Hub con `:Q4_K_M` no distinguen entre Standard y Uncensored ni descargan la tabla PLE, según advierte el autor; hay que seleccionar los nombres exactos de archivo.
- La variante Uncensored elimina o relaja filtros de contenido, lo que puede ser inapropiado para aplicaciones en producción con requisitos de moderación.
- Idiomas soportados limitados a chino e inglés; no se declara soporte para español ni otros idiomas.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni si hubo alineamiento con RLHF o DPO.
- El rendimiento en hardware distinto al probado por el autor (RTX 4060 Laptop 8 GB + 32 GB RAM) no está garantizado.
- Al ser un merge de múltiples fuentes (base + fine-tune + dos LoRA), la trazabilidad de comportamiento y la reproducibilidad exacta del entrenamiento son limitadas.

## Enlaces

- Repositorio Hugging Face (v4): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Repositorio Hugging Face (v5 Mixed GGUF, referenciado en la model card): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Variante MLX 4-bit Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Standard-MLX-4bit
- Variante MLX 4-bit Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit
- Tabla PLE Q4 (Strata): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Repositorio GitHub del proyecto: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Guía Windows / Strata CPU-GPU MoE: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/WINDOWS.md
- Guía de runtimes (llama.cpp / ROCm): https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/RUNTIME.md
- Script de preparación Strata v5: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF/blob/main/scripts/prepare_strata_v5.py
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA AtomicChat/Qwen4-35B-A3B-Pi-LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
