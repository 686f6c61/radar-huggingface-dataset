# renatoschust/agentmujo-qwen3.5-9b-bos-lora

## Resumen

AgentMujo Qwen3.5-9B BOS es un adaptador LoRA para el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario renatoschust dentro de la línea de trabajo agentmujo-training. Su propósito es especializar el modelo base en tareas de function calling y razonamiento agéntico en bosnio (código ISO `bs`), incluyendo la emisión de llamadas a herramientas en un dialecto XML canónico definido por el proyecto. El adaptador se entrenó sobre un subconjunto equilibrado de 32.660 filas del dataset agentmujo-joint-01.

El modelo resuelve el problema de que el formato de tool calling no queda instalado de forma fiable cuando el ajuste LoRA no toca la capa de embeddings. Para ello, el adaptador incluye `embed_tokens` entre sus objetivos, lo que permite que el formato se aprenda también en la ruta de embeddings. El entrenamiento se realizó en un solo GCD de AMD MI250X (LUMI-G) con ROCm 7.2, con un pico de VRAM de 22,33 GB y una duración de unos 81 minutos.

La relevancia actual del modelo es doble: por un lado, valida empíricamente la hipótesis de que incluir los embeddings en el LoRA es necesario para instalar formatos estructurados; por otro, demuestra que es viable entrenar adaptadores de 9B en hardware AMD con ROCm, sin depender de GPUs NVIDIA. El adaptador pesa aproximadamente 2,56 GB, incluyendo la copia completa de `embed_tokens`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B); adaptador LoRA sobre proyecciones q/k/v/o/gate/up/down y embed_tokens |
| Parametros totales | No disponible (el modelo base es de 9B; el adaptador LoRA r=64 añade parámetros no cuantificados en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó max_length 2048) |
| Tipos de cuantizacion | No disponible en este release (el autor menciona GGUF Q8_0 como paso siguiente) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repo ocupa 2,6 GB e incluye embed_tokens completo (~2,56 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (commit `c20223623576`) mediante PEFT. La configuración LoRA es r=64, alpha=128, dropout 0,05, con `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y `embed_tokens` como módulos objetivo. `lm_head` queda excluido porque TRL 1.x lo rechaza (el log-prob pasa directamente por `lm_head.weight`), y `modules_to_save` está desactivado. La inclusión de `embed_tokens` es la innovación central: prueba la hipótesis de que el formato no se instala si el LoRA no toca los embeddings; en una T4 la ruta de embeddings provocó OOM tres veces, mientras que en un GCD de MI250X de 64 GB pasa sin problema.

El entrenamiento usó el dataset agentmujo-joint-01 (split `joint_v0.43`), un subconjunto equilibrado de 32.660 filas que combina ejemplos de function calling, agentic, verificación y seguridad con núcleos limitados de bosnio, conocimiento, RAG y código. Se realizaron 200 pasos de optimizador con batch efectivo 16, learning rate 1e-4 con decaimiento coseno, bf16, gradient checkpointing y max_length 2048. La pérdida de entrenamiento quedó en 1,011 (último log 0,783), la de evaluación en 1,290 y la precisión de token en evaluación en 0,734. El entrenamiento duró 4.878 segundos (~81 minutos) en 1 GCD de MI250X con ROCm 7.2 y un pico de 22,33 GB de VRAM.

## Capacidades

- Generación de llamadas a herramientas en formato XML canónico `<tool_call><function=...>` (5/5 en la prueba de formato).
- Function calling en bosnio con herramientas como `service_status`, `disk_usage`, `process_list`, `network_status`, `port_check` y `package_install`.
- Razonamiento agéntico de múltiples pasos orientado a terminal y operaciones de sistema.
- Verificación y seguridad dentro del pipeline agéntico (componentes del dataset de entrenamiento).
- Capacidades de conocimiento, RAG y código en bosnio, aunque con subconjuntos limitados en el dataset.
- Soporte de tool calling estructurado según el dialecto definido en `configs/tools.yaml` del proyecto agentmujo-training.
- No se documentan capacidades de visión, audio ni modo thinking en este adaptador.

## Casos de uso

- Automatización de operaciones en terminal en bosnio: el modelo emite llamadas `service_status`, `process_list` o `disk_usage` en el dialecto XML esperado, lo que permite integrarlo en un agente que ejecute comandos y devuelva resultados estructurados.
- Asistente de soporte técnico en bosnio: con el formato de tool calling estable, puede gestionar consultas que requieran comprobar puertos (`port_check`), estado de red (`network_status`) o instalar paquetes (`package_install`) dentro de un flujo de atención al usuario.
- Agente de administración de sistemas: la combinación de razonamiento multi-paso y llamadas a herramientas permite encadenar comprobaciones (estado del servicio, uso de disco, procesos) antes de proponer una acción correctiva.
- Generación de código y scripts en bosnio: aunque el subconjunto de coding está limitado, el adaptador conserva la capacidad del modelo base para producir fragmentos de código con instrucciones en bosnio.
- RAG sobre documentación técnica en bosnio: el subconjunto de RAG del dataset permite usar el modelo para responder preguntas ancladas a documentos, con la ventaja de que puede invocar herramientas de búsqueda si se le proporcionan.
- Evaluación de pipelines agénticos: al estar publicado con un `format_probe.json` reproducible, sirve como referencia para comparar si otros adaptadores instalan o no el formato de tool calling.
- Investigación sobre LoRA y embeddings: el adaptador es un caso de estudio controlado para medir el efecto de incluir `embed_tokens` en los objetivos LoRA sobre la estabilidad del formato.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Format probe (5 prompts de `joint_v0.43/valid`) | 5/5 llamadas canónicas `<tool_call><function=...>` | Prueba de formato con `benchmark/system_spec_bs.txt` |
| Pérdida de entrenamiento | 1,011 (último log 0,783) | 200 pasos |
| Pérdida de evaluación | 1,290 | Split de validación |
| Precisión de token en evaluación | 0,734 | Split de validación |
| ScreenSpot-Pro (línea computer-use, no este adaptador) | 1.355/1.581 = 85,71 % | Benchmark publicado con predicciones por ítem (DOI 10.5281/zenodo.24732632) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni del gate completo AgentMujo-Bench (48 casos) para este adaptador en la información disponible.

## Requisitos de hardware

- VRAM para entrenamiento: 22,33 GB de pico en 1 GCD de AMD MI250X (64 GB) con ROCm 7.2; en una T4 la ruta de embeddings provocó OOM en tres intentos.
- VRAM para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo de 9B en bf16, se estima en torno a 18-20 GB para el modelo fusionado en bf16, y menos con cuantización (no publicada en este release).
- GPU recomendadas: AMD MI250X (validada), y por tamaño, GPUs con al menos 24 GB para bf16 (A100, H100, RTX 4090, L40S). No hay validación publicada en NVIDIA para este adaptador concreto.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en bf16 con el modelo fusionado, y en GPUs de 16 GB solo con cuantización, que aún no está publicada.
- Opciones de despliegue: transformers + PEFT (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador. El autor prevé publicar GGUF Q8_0 con `convert_hf_to_gguf.py --no-mtp` y `llama-quantize Q8_0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMujo Qwen3.5-9B BOS LoRA (este) | 9B (base) + LoRA r=64 | No disponible (entrenado a 2048) | Function calling y agentic en bosnio | Apache-2.0 | Adaptador LoRA y pesos fusionados bf16 |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista multilingüe | Apache-2.0 | Pesos completos |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | 9B | No disponible | Bosnio, cuantizado Q8, sin modo thinking | No disponible | GGUF Q8 |
| agentmujo-qwen3-vl-30b-a3b-lora | 30B (MoE, 3B activos) | No disponible | Agéntico multimodal | No disponible | Adaptador LoRA |

La comparación directa con alternativas de la misma categoría (adaptadores LoRA agénticos en bosnio) no está disponible más allá de los modelos de la propia línea agentmujo.

## Limitaciones y advertencias

- Entrenamiento muy corto: 200 pasos equivalen a aproximadamente 0,1 epoch sobre 32.660 muestras; la pérdida seguía bajando, por lo que el adaptador está infraentrenado.
- El formato es estable en la prueba de 5 prompts, pero no se ha ejecutado el gate completo AgentMujo-Bench de 48 casos.
- No hay GGUF Q8 en este release, lo que limita el despliegue en entornos con llama.cpp u Ollama.
- El adaptador está especializado en bosnio; su rendimiento en otros idiomas no está documentado y probablemente degrade respecto al modelo base.
- `lm_head` no forma parte de los objetivos LoRA, lo que puede limitar la adaptación de la distribución de salida.
- Riesgo de alucinación inherente al modelo base, no evaluado en este adaptador.
- Sesgos: no documentados; el dataset incluye subconjuntos de seguridad, pero no se publica un análisis de sesgos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El adaptador incluye `embed_tokens` completo (~2,56 GB), lo que aumenta el tamaño del repo y complica la fusión con el modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/shaban2024/agentmujo-joint-01
- Repo de entrenamiento: https://github.com/gamai-io/agentmujo-training
- Prueba de formato: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora/blob/main/format_probe.json
- Pesos fusionados bf16: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos
- Datos de entrenamiento: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-lumi-data
- Modelo relacionado (VL 30B A3B): https://huggingface.co/renatoschust/agentmujo-qwen3-vl-30b-a3b-lora
- Versión fechada: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-2026-11-05
- GGUF: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-gguf
- Modelo de partida: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Benchmark computer-use: https://github.com/gamai-io/cua
- DOI ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
