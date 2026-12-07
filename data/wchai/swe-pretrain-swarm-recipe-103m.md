# wchai/swe-pretrain-swarm-recipe-103m

## Resumen

`wchai/swe-pretrain-swarm-recipe-103m` es un checkpoint de 103M parámetros no de embedding (152,9M totales) perteneciente a la escalera de modelos "swarm recipe" del proyecto SWE-PreTrain, desarrollado por el autor independiente wchai. El modelo está entrenado desde cero para tareas de agente de programación sobre repositorios de software: inspección de código, ejecución de tests y emisión de llamadas a herramientas en formato JSON. Su relevancia radica en que es un modelo muy pequeño, con licencia MIT y contexto de 32.768 tokens, pensado como pieza de una familia escalonada (22,8M, 103M, 341M, 905M) que permite estudiar el efecto de la escala en tareas agénticas de ingeniería de software.

La arquitectura es una Inkling 2 Mini de un solo paso (`loop_num_passes = 1`), con atención híbrida deslizante/completa en proporción 5:1, ventana de 1.024 tokens, convoluciones cortas causales de 4 tomas, Block Attention Residuals y MLPs SwiGLU con softcap. Incorpora un tokenizador propio byte-level BPE de 32.768 tokens (`CopyTikTok`) y embeddings DualSurface plegados. El entrenamiento cubre una época sobre la mezcla SWE-PreTrain, con 119.943 pasos y 62.884.675.584 tokens procesados.

El modelo no es de propósito general: está especializado en el bucle agéntico de resolución de issues (system prompt de agente, turnos de usuario, etiquetas think, llamadas a herramientas y respuestas de herramientas). Se distribuye como `state_dict` de PyTorch en float32 junto con un paquete propio (`swe-pretrain`) para carga e inferencia, además de una variante en formato `transformers` en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini de un solo paso (transformer causal con atención híbrida 5:1 deslizante/completa, convoluciones cortas causales de 4 tomas, Block Attention Residuals) |
| Parametros totales | 152.901.121 (152,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict float32 de PyTorch, `weights_only=True`) + `config.json` + `custom_tok.json`; variante `model.safetensors` en el repo `wchai/swe-pretrain-swarm-recipe-103m-hf` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Inkling 2 Mini con un único paso de cómputo por capa. Consta de 12 capas con dimensión oculta de 768 y MLP intermedio de 2.688; la atención tiene 12 cabezas de consulta y 4 cabezas KV con dimensión de cabeza 64. La atención es híbrida en proporción 5:1 entre deslizante y completa, con ventana de 1.024 tokens y extensión relativa de 1.024, e incluye attention sinks por cabeza, proyecciones de retardo relativo y recorte L2 de Q/K/rel. Además incorpora convoluciones cortas causales de 4 tomas (estáticas y dinámicas), una SmearGate aislada por `<eos>`, Block Attention Residuals con `block_size = 3`, SublayerScale(2.0, 0.5) y MLPs SwiGLU con softcap (`gate_cap = 4.0`, `up_cap = 25.0`). Los embeddings DualSurface están plegados y la cabeza LM no está atada a los embeddings.

El entrenamiento se realizó desde cero durante una época sobre la mezcla SWE-PreTrain, con 119.943 pasos y 62.884.675.584 tokens. No se documentan en la información disponible detalles sobre composición exacta del dataset, uso de RLHF o DPO, ni innovaciones de decodificación especulativa. El tokenizador es un byte-level BPE propio de 32.768 tokens (`CopyTikTok` con `SystemBodyMacro`), descrito como sin pérdida.

## Capacidades

- Generación de texto orientada a conversaciones de agente de programación con formato de cabeceras `start_header_id`/`end_header_id` y `<|eot_id|>`.
- Emisión de llamadas a herramientas en JSON dentro de etiquetas `tool_call`, con argumentos evaluados mediante la métrica AgenticBPB.
- Razonamiento multi-paso dentro de un bucle agéntico (inspección de repositorio, ejecución de tests, respuesta a fallos), con turnos de pensamiento delimitados por etiquetas think.
- Comprensión y generación de código en el contexto de resolución de issues de repositorios.
- Contexto largo de 32.768 tokens, adecuado para volcar fragmentos de repositorio y trazas de herramientas.
- Capacidad multilingüe limitada: solo se declara inglés.
- No se documentan capacidades de visión, audio ni modo thinking extendido más allá de las etiquetas think del formato de sesión.

## Casos de uso

- Agente de resolución de issues en CI: el modelo puede recibir el enunciado de un issue y trazas de tests fallidos y emitir llamadas a herramientas para inspeccionar ficheros y proponer parches, integrándose en un pipeline que valide los cambios con la suite de tests.
- Evaluación de escalado de modelos agénticos: al formar parte de una escalera con checkpoints de 22,8M, 341M y 905M, sirve para estudiar cómo evoluciona el rendimiento en SWE-bench Verified y AgenticBPB con el tamaño, manteniendo arquitectura y datos constantes.
- Generación de argumentos de herramientas en entornos con recursos limitados: su tamaño reducido (152,9M totales) permite desplegarlo en CPU o GPU de gama baja para prototipar bucles agénticos antes de pasar a modelos mayores.
- Investigación sobre tokenizadores de código: el tokenizador `CopyTikTok` byte-level BPE de 32.768 tokens puede evaluarse de forma aislada en tareas de compresión y modelado de código y JSON de herramientas.
- Filtrado y puntuación de sesiones agénticas: la utilidad `score` del paquete `swe-pretrain` permite calcular bits por byte sobre un split de desarrollo y usar el modelo como scorer para seleccionar o depurar trayectorias.
- Docencia y experimentación reproducible: al ser MIT y entrenarse desde cero con receta publicada, es adecuado para reproducir experimentos de preentrenamiento especializado en software engineering en clústeres pequeños.
- Base para fine-tuning específico de dominio: con licencia permisiva y pesos en float32, puede ajustarse con SFT o DPO sobre un conjunto propio de interacciones con herramientas, aunque no se documenta soporte oficial para ello.

## Benchmarks y rendimiento

Datos publicados en la model card para la escalera swarm recipe. AgenticBPB es bits por byte UTF-8 sobre argumentos JSON de llamadas a herramientas en el split público de desarrollo de 495 sesiones (menor es mejor). SWE-bench Verified se mide a temperatura 0,7 sobre un arnés offline alineado.

| Modelo | No embedding | Total | Dev AgenticBPB | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---:|---|---|
| swarm-recipe-22.8m | 22,8M | 56,3M | 0,13159 | 3,30% (3/91, K=1); 1,32% pass@1 / 6,59% pass@5 (K=5) | no evaluado |
| **swarm-recipe-103m** | **102,6M** | **152,9M** | **0,10609** | **8,79% (8/91, K=1); 7,91% pass@1 / 25,27% pass@5 (K=5)** | **no evaluado** |
| swarm-recipe-341m | 341,1M | 408,2M | 0,08638 | 25,27% (23/91) | 5,58% (27/484) |
| swarm-recipe-905m | 905,4M | 1.039,6M | 0,07955 | 37,36% (34/91) | 8,88% (43/484) |

Desglose del split de desarrollo (495 sesiones) para el checkpoint de 103M:

| Métrica | Valor | Descripción |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,10609 | Bits por byte UTF-8 en argumentos JSON de llamadas a herramientas |
| `bpb_tool_call` | 0,09631 | Spans completos `tool_call` |
| `bpb` | 0,11138 | Todos los tokens de salida del asistente excluyendo etiquetas think iniciales |
| `bpb_reply` | 0,22109 | Texto de respuesta no relacionado con herramientas y `<|eot_id|>` de cierre |
| `bpb_all` | 0,24921 | Todos los tokens de la sesión (sistema, usuario, pensamiento, herramientas) |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,6 GB para los pesos (152,9M parámetros × 4 bytes), más overhead de activaciones y caché KV, que con 32.768 tokens de contexto puede ser significativo en función de la implementación.
- GPU recomendadas: cualquier GPU CUDA con al menos 2-4 GB de VRAM para contexto corto; en GPU Hopper (H100) se habilitan kernels FlashAttention-3 y Triton de forma automática.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU con `use_fast_kernels=False` o `SWE_PRETRAIN_NO_FAST_KERNELS=1`.
- Opciones de despliegue: paquete oficial `swe-pretrain` (`swe_pretrain.models.load`), carga directa con `torch.load(..., weights_only=True)` y, para la variante `-hf`, `transformers` con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | No embedding | Total | Contexto | Dev AgenticBPB | SWE-bench Verified subset91 | Licencia |
|---|---:|---:|---:|---:|---|---|
| swarm-recipe-22.8m | 22,8M | 56,3M | no disponible | 0,13159 | 3,30% (3/91, K=1) | MIT |
| **swarm-recipe-103m** | **102,6M** | **152,9M** | **32.768** | **0,10609** | **8,79% (8/91, K=1)** | **MIT** |
| swarm-recipe-341m | 341,1M | 408,2M | no disponible | 0,08638 | 25,27% (23/91) | MIT |
| swarm-recipe-905m | 905,4M | 1.039,6M | no disponible | 0,07955 | 37,36% (34/91) | MIT |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, familias tipo Qwen o SmolLM) no está disponible en la información proporcionada, ya que no se aportan resultados comparables en las mismas métricas agénticas.

## Limitaciones y advertencias

- Modelo especializado: entrenado exclusivamente para el bucle agéntico de SWE-PreTrain; su rendimiento en tareas generales de texto o código fuera de ese formato no está documentado y probablemente sea limitado.
- Solo inglés: no se declara soporte de otros idiomas, incluido el castellano.
- Riesgo de alucinación: al ser un modelo de 103M no de embedding, su capacidad de razonamiento y de generar parches correctos es limitada; el pass@1 en SWE-bench Verified subset91 es del 7,91%, por lo que requiere validación externa de los cambios propuestos.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre una mezcla específica de sesiones de ingeniería de software, puede heredar sesgos de ese corpus.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, el autor no ofrece garantías ni soporte.
- Dependencia de código propio: la carga e inferencia requieren el paquete `swe-pretrain` o `trust_remote_code=True` en la variante `-hf`; no hay integración documentada con ecosistemas estándar de serving.
- Contexto efectivo: aunque la ventana es de 32.768 tokens, la atención híbrida usa ventana deslizante de 1.024 en la mayoría de capas, lo que puede degradar el recuerdo de información muy lejana dentro del contexto.
- Sin datos de benchmarks generales (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-103m
- Variante en formato transformers: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-103m-hf
- Repositorio SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
