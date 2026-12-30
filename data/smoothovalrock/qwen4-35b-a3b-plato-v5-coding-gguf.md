# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Coding-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario smoothovalrock. Se trata de una variante ajustada (denominada Plato v5.6 Agentic-Unlooped y v5.5 Coding) orientada a generación de código, razonamiento agéntico, tool calling y eficiencia de tokens, distribuida en la escalera de cuantización Unsloth Dynamic v3.5 (UD3.5) con niveles Q4_K_XL, IQ4_XS, IQ3_XXS e IQ2_XXS. El repositorio ocupa 247,2 GB e incluye múltiples checkpoints y un LoRA opcional de 2,09 MiB para alternar el comportamiento de rechazo.

El modelo base es un híbrido de 35 000 millones de parámetros totales con 3000 millones activos (MoE de 256 expertos), combinando Gated DeltaNet y QSA Sparse Attention en proporción 3:1, Hyper-Connections de 4 flujos, un módulo MTP integrado en el bloque 40 y una tabla Per-Layer Engram de 20 500 millones de parámetros. La cuantización busca hacer viable la inferencia en GPU de consumo (16-24 GB de VRAM) apoyándose en la carga diferida de la tabla PLE desde RAM del sistema o NVMe, con decodificación especulativa mediante MTP.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con contexto de hasta 8K-16K tokens en hardware modesto (RX 7900 XTX, GPUs de 24 GB, Mac de 24-64 GB), manteniendo capacidades de agente, tool calling multi-turno y código en producción. La licencia es mixta: los pesos base siguen bajo Apache-2.0 y los deltas propios del autor bajo MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 3:1 Gated DeltaNet + QSA Sparse Attention, MoE de 256 expertos, 4-Stream Hyper-Connections, MTP en blk.40 |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (MoE, según nomenclatura) |
| Longitud de contexto | Hasta 16 384 tokens verificados en configuración de ejemplo; 8192 recomendado en GPU de 16 GB |
| Tipos de cuantizacion | GGUF Unsloth Dynamic v3.5: Q4_K_XL, IQ4_XS, IQ3_XXS, IQ2_XXS (más F16 promovido en repo hermano) |
| Idiomas soportados | en (inglés) |
| Licencia | MITNC-1.0 para deltas propios; Apache-2.0 para pesos base Qwen4-35B-A3B |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de Gated DeltaNet (atención lineal recurrente) con QSA Sparse Attention en una proporción 3:1, sobre un MoE de 256 expertos con 3B activos. Incluye 4-Stream Hyper-Connections, un módulo MTP (Multi-Token Prediction) integrado en el bloque 40 y una tabla Per-Layer Engram de 20,5B parámetros que puede residir en CPU o en NVMe mediante carga diferida. El ajuste Plato v5.6 Agentic-Unlooped y v5.5 Coding aplica deltas quirúrgicos, destilación y evaluaciones propias del autor (Clifford Swartz). No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; estos datos figuran como no disponibles.

La innovación técnica más destacable de la versión cuantizada es el uso combinado de MTP como borrador especulativo (`--spec-type draft-mtp --spec-draft-n-max 2`) y la carga diferida de PLE (`--lazy-mode on`, `-ot per_layer_token_embd=CPU`), que reduce el uso de RAM del host de 4464 MiB a 1799 MiB en modo NVMe y sostiene velocidades de 135,7 tok/s frente a 82,7 tok/s sin MTP en una RX 7900 XTX. También se ofrece un LoRA de rango 2 en FP32 (2,09 MiB) para activar o desactivar rechazos en tiempo de ejecución.

## Capacidades

- Generación de texto y código en inglés, con especial énfasis en tareas de programación (HumanEval+, MATH-500).
- Razonamiento matemático (MATH-500 verificado en las cuantizaciones indicadas).
- Tool calling y function calling con soporte multi-turno (hasta 100 % estricto en 32/32 pruebas con IQ4_XS).
- Flujos agénticos multi-paso y unlooped (ejecución sin bucles de repetición según la nomenclatura Plato v5.6 Agentic-Unlooped).
- Modo de razonamiento eficiente en tokens (etiquetas think) orientado a reducir consumo de contexto.
- Decodificación especulativa nativa mediante MTP integrado en blk.40.
- Compatibilidad con formatos de plantilla Jinja (`--jinja`).
- Gestión de contexto largo hasta 16K tokens con cuantización IQ2_XXS en configuraciones específicas.
- Capacidad de operar con tabla PLE descargada a CPU o NVMe para liberar VRAM.

## Casos de uso

- Asistente de código en IDE local: el modelo puede completar y revisar código en inglés con soporte de HumanEval+ (hasta 87,20 % en IQ4_XS), ejecutándose en una GPU de 24 GB sin depender de la nube. Es adecuado por su cuantización agresiva y el soporte de llama.cpp.
- Agente de automatización de tareas con tool calling: gracias al soporte multi-turno verificado (100 % estricto con IQ4_XS), se puede integrar en flujos donde el modelo invoque funciones, APIs o comandos y encadene varias llamadas sin romper el contexto.
- Pipeline de CI/CD con revisión de parches: el modelo puede analizar diffs y sugerir correcciones en un runner con 24 GB de VRAM o en Mac de 36-64 GB, aprovechando el formato GGUF y la integración con Ollama y LM Studio.
- Servidor de inferencia en estación de trabajo con GPU de consumo: con `llama-server` y MTP, alcanza 286-290 tok/s en IQ4_XS, suficiente para servir a varios desarrolladores en red interna mediante la API compatible con OpenAI de llama.cpp.
- Evaluación y prototipado de agentes en investigación: permite probar arquitecturas MoE híbridas (DeltaNet + atención dispersa) en hardware asequible sin renunciar al tool calling, útil para reproducir experimentos de agentes unlooped.
- Despliegue en Mac de 24 GB o más: el modelo cabe en Apple Silicon de 24-64 GB con IQ2_XXS y PLE en RAM unificada, sirviendo para asistentes personales de código o copilotos locales sin GPU dedicada.
- Alternancia de comportamiento en tiempo de ejecución: el LoRA opcional de 2,09 MiB permite activar o desactivar el modo de rechazo en producción sin recargar los pesos, útil para entornos con políticas de contenido cambiantes.

## Benchmarks y rendimiento

Los datos publicados en la model card provienen del autor y corresponden a configuraciones específicas:

| Benchmark | IQ2_XXS (16 GB config) | IQ4_XS (24 GB config) | Notas |
|---|---|---|---|
| HumanEval+ | 85,37 % | 87,20 % | Medido por el autor |
| MATH-500 | 92,40 % | 94,60 % (95,60 % en v5.5) | Medido por el autor |
| Multi-turn tools (estricto) | 96,88 % | 100,00 % (32/32) | Medido por el autor |
| Velocidad con MTP | 244 tok/s (setup 16 GB + RAM) | 286-290 tok/s | Depende del hardware |
| Velocidad sin MTP (referencia) | 82,7 tok/s en RX 7900 XTX | No disponible | Config NVMe en 16 GB |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ2_XXS requiere 13,03 GiB de VRAM a 8K de contexto (11,86 GiB de tronco + PLE en CPU/NVMe); IQ4_XS requiere aproximadamente 20,6 GiB a 8K de contexto (19,36 GiB de tronco + 10,73 GiB de PLE en CPU).
- GPU recomendadas: RX 7900 XTX (verificada en configuración de 16 GB con NVMe), GPUs de 24 GB (RTX 4090/3090/Titan) para IQ4_XS, GPUs de 32 GB o más para Q4_K_XL, y Mac con Apple Silicon de 24 GB (IQ2_XXS) o 36-64 GB (IQ4_XS).
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con IQ4_XS o IQ2_XXS, en GPUs de 16 GB con IQ2_XXS usando NVMe para PLE, y en Mac de 24 GB en adelante.
- Opciones de despliegue: llama.cpp / llama-server con soporte de MTP y `--jinja`; Ollama y LM Studio (tags del repo); vLLM y TGI no están mencionados en la model card.
- Latencia y throughput estimados: 135,7 tok/s con draft-mtp y NVMe en RX 7900 XTX (16 GB config) frente a 82,7 tok/s sin MTP; 244 tok/s en la configuración de 16 GB + 32 GB de RAM; 286-290 tok/s en IQ4_XS sobre GPU de 24 GB; el uso de `--lazy-mode on` reduce la RAM del host de 4464 MiB a 1799 MiB en NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5-Coding-GGUF (este) | 35B totales / 3B activos | Hasta 16K | 87,20 % HumanEval+ / 94,60 % MATH-500 / 100 % tools (IQ4_XS) | MITNC-1.0 + Apache-2.0 base | Hugging Face, GGUF, llama.cpp, Ollama, LM Studio |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible en la ficha | Apache-2.0 | Hugging Face (según referencia base) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | No disponible | No disponible | Apache-2.0 (layout) | Hugging Face (referenciado) |
| Plato v5 Heretic Uncensored (repo hermano) | 35B / 3B | No disponible | No disponible | MITNC-1.0 | Hugging Face (referenciado) |

No se dispone de datos de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está destinado principalmente a inglés; no se garantiza rendimiento multilingüe, y las evaluaciones no cubren otros idiomas.
- Los benchmarks publicados provienen del autor y son de validación propia; no hay resultados de terceros ni comparaciones independientes.
- Las cuantizaciones agresivas (IQ2_XXS, IQ3_XXS) pueden degradar ligeramente las capacidades de razonamiento y tool calling frente a IQ4_XS o Q4_K_XL; verificar en producción.
- El recuento de parámetros figura como no verificado en el repositorio y no debe inferirse el uso de VRAM a partir de la nomenclatura del modelo.
- Licencia mixta: los deltas propios están bajo MITNC-1.0 (MIT con cláusula "No Claude"), lo que puede suponer restricciones de uso específicas; los pesos base son Apache-2.0. Revisar el fichero LICENSE antes de uso comercial.
- La tabla PLE de 20,5B parámetros puede residir en CPU o NVMe; descuidar `-ot per_layer_token_embd=CPU` o `--lazy-mode on` incrementa el consumo de RAM y puede provocar OOM en máquinas de 16 GB.
- El modo de rechazo puede alternarse mediante un LoRA opcional; el comportamiento por defecto no está documentado explícitamente, por lo que conviene probar ambos estados en entornos sensibles.
- No se documentan sesgos conocidos, datos de entrenamiento ni política de alucinación; el autor no proporciona información sobre composición del dataset ni proceso de alineamiento.
- Existen múltiples checkpoints en el repositorio (v5.6 Agentic-Unlooped y v5.5 Coding); asegurarse de seleccionar el archivo y cuantización correctos para la versión de llama.cpp utilizada.

## Enlaces

- Repositorio principal: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Deltas y reportes canónicos: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Hermano sin censura: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Repo slim de 16 GB (UD3.5 IQ2_XXS): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artículo arXiv referenciado: arxiv:2604.16027
