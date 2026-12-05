# vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V1-BF16

## Resumen

Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V1-BF16 es un ajuste por refuerzo (RL) del modelo Qwen3.8-Flash-Next de Qwen, publicado por el usuario vosldtgbj en Hugging Face. Se trata del checkpoint V1 del experimento de Orenda `exp_013_qwen38_swe_gen`, un entrenamiento con aprendizaje por refuerzo síncrono y colocalizado orientado a agentes de ingeniería de software (SWE agents). El modelo se exporta en formato safetensors con precisión BF16 y conserva la arquitectura `qwen4_exp` del checkpoint ascendente.

El objetivo del entrenamiento es mejorar el comportamiento del modelo como política de agente en tareas de ingeniería de software reales: los rollouts se generaron con frameworks de agentes como Mini-SWE-Agent v2, OpenCode, Claude Code y Codex, y las recompensas provienen de verificadores binarios por tarea. Tras una sola actualización AdamW (48 trayectorias de rollout de 3 grupos de tareas), el modelo apenas se ha desplazado respecto a su modelo base, por lo que sus capacidades esenciales siguen siendo las de Qwen3.8-Flash-Next.

Es relevante para desarrolladores que investigan entrenamiento de agentes con RL (por su trazabilidad completa: provenance, checksums, hiperparámetros) y para quien quiera estudiar el pipeline de Orenda. Con 179.999.981.459 parámetros y un tamaño de repositorio de 360 GB, es un modelo de escala muy grande que requiere infraestructura de datacenter. No se han publicado evaluaciones de benchmarks independientes para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (transformer con componente MoE) |
| Parametros totales | 179.999.981.459 (~180.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en los rollouts de entrenamiento) |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16; no hay otras variantes) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | qwen-community-1.0 (licencia other; se incluye el aviso de copyright de Qwen) |
| Formato de pesos | safetensors (360 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, fijado al commit `812d96e10a0dd82b69d749e68693698cf6c36daa`, y mantiene su arquitectura `qwen4_exp`: un transformer con tronco de texto y router MoE entrenables, además de componentes auxiliares congelados (tabla de búsqueda n-gram PLE, indexadores QSA, pesos de visión y el componente de multi-token prediction). La presencia de pesos de visión y del pipeline image-text-to-text en los tags indica que el modelo base es multimodal, aunque este finetune se centró en tareas de texto e ingeniería de software.

El entrenamiento se realizó con RL síncrono colocalizado: Harbor y AgentENV ejecutaron tareas de ingeniería de software en entornos aislados, con Mini-SWE-Agent v2, OpenCode, Claude Code y Codex asignados a los slots de rollout, y recompensas binarias de verificadores por tarea. Los rollouts se generaron con Miles y SGLang (12 motores de inferencia SGLang), y la actualización del modelo BF16 se hizo con Miles y Megatron sobre 48 GPU NVIDIA H200, usando un objetivo al estilo MiMo-V2.6 Equation 1, recompensas centradas dentro de la tarea, ratios de importancia por token y Rollout Routing Replay. Los hiperparámetros fueron AdamW con learning rate 1e-6 sin warmup, betas (0.9, 0.98), epsilon 1e-8, weight decay 0.1 y clipping de gradiente a 1.0. Los rollouts usaron el presupuesto de razonamiento xhigh, contexto de 262.144 tokens, temperatura 1.0, top-p 0.95 y top-k 20. Las tareas provienen de cinco datasets de Harbor Hub (`swe-gen-js`, `swe-gen-rust`, `swe-gen-go`, `swe-gen-java`, `swe-gen-cpp`, con 4.991 tareas elegibles); en esta V1 solo contribuyeron 3 grupos del dataset Go, con 48 trayectorias, de las cuales 20 pasaron su verificador y 28 lo fallaron. La semilla del experimento es 7007 y el pipeline permitió hasta tres versiones de comportamiento por trayectoria con un lag máximo de entrenamiento de dos versiones.

## Capacidades

- Generación de texto conversacional (pipeline text-generation), heredada del modelo base Qwen3.8-Flash-Next.
- Comportamiento como agente de ingeniería de software: el RL se entrenó con tareas reales de SWE resueltas mediante frameworks de agentes (Mini-SWE-Agent v2, OpenCode, Claude Code, Codex).
- Etiquetas de razonamiento con presupuesto xhigh, usado durante los rollouts de entrenamiento.
- Tareas de código en múltiples lenguajes: los datasets de entrenamiento cubren JavaScript, Rust, Go, Java y C++ (en esta V1 solo contribuyó Go).
- Soporte de entradas de imagen y texto (tag image-text-to-text del modelo base), aunque los pesos de visión estaban congelados durante el entrenamiento.
- Contexto largo de 262.144 tokens, adecuado para navegar repositorios y conversaciones de agente multi-paso.
- Gestión de tool calling implícita a través de los frameworks de agente usados en el entrenamiento (no se documenta un protocolo específico).

## Casos de uso

- Investigación en RL para agentes de código: el checkpoint incluye provenance completa, checksums SHA256 e hiperparámetros documentados, lo que lo hace ideal para replicar o comparar experimentos de AgentRL.
- Agentes de resolución de issues en repositorios Go: el entrenamiento de esta V1 proviene exclusivamente de tareas `swe-gen-go`, por lo que es el caso con mayor señal de ajuste.
- Integración con frameworks de agente existentes: se puede usar como política en OpenCode, Claude Code o Codex para automatizar edición de código y ejecución de pruebas.
- Navegación y edición de bases de código grandes: la ventana de 262.144 tokens permite mantener en contexto árboles de archivos y diffs extensos.
- Estudio del pipeline Orenda y Harbor Hub: sirve como ejemplo real de export de inferencia desde un run de RL colocalizado con SGLang y Megatron.
- Base para continuar entrenamiento: al ser V1 (una sola actualización AdamW), puede usarse como punto de partida para runs posteriores con más trayectorias.
- Evaluación comparativa de políticas: permite medir el efecto de una actualización de RL temprana frente al modelo base en los mismos verificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que la evaluación independiente con benchmarks aún no se había realizado en este checkpoint, y que los contadores de verificador (20 trayectorias aprobadas frente a 28 fallidas en la actualización final) describen datos de entrenamiento, no rendimiento evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~180.000 millones de parámetros en BF16, se requieren del orden de 360 GB solo de pesos, más overhead de KV-cache y activaciones; en la práctica, un nodo multi-GPU de alta memoria (por ejemplo, 8 GPU H200 de 141 GB, o equivalentes) es el mínimo realista.
- GPU recomendadas: NVIDIA H200 (usadas en el entrenamiento con 48 unidades); H100 y A100 de 80 GB también serían viables en configuraciones multi-GPU con tensor parallelism.
- No cabe en GPU de consumo: ninguna GPU doméstica (RTX 4090, RTX 5090, etc.) puede alojar el modelo en BF16, y no se publican variantes cuantizadas.
- Despliegue: el runtime de inferencia debe soportar la arquitectura `qwen4_exp`. En el run original se usaron 12 motores SGLang; vLLM, TGI, llama.cpp u Ollama no se mencionan y su compatibilidad no está garantizada. Cargar tokenizer y chat template desde el mismo export.
- Latencia y throughput: no disponible; solo se sabe que el sistema sirvió solicitudes de rollout reales durante el entrenamiento.
- Descarga: el repositorio pesa 360 GB; se recomienda `hf download` a un directorio local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Nota |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V1-BF16 | ~180.000 M | 262.144 tokens | qwen-community-1.0 | Finetune RL de 1 actualización para agentes SWE |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | 262.144 tokens (usado en rollouts) | qwen-community-1.0 | Modelo ascendente sin ajuste de AgentRL |
| Otros modelos de agentes SWE de escala comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desplazamiento de entrenamiento mínimo: solo se aplicó 1 actualización AdamW con 48 trayectorias de un único dataset (Go), por lo que el comportamiento difiere muy poco del modelo base; no esperes mejoras generales de agente.
- Sin evaluación de benchmarks: no hay datos independientes de rendimiento; el único indicador disponible es que 20 de 48 trayectorias de entrenamiento pasaron su verificador.
- Sesgos: no disponible; al derivar del modelo base con RL sobre tareas de código, hereda los sesgos de Qwen3.8-Flash-Next y podría sobreajustarse a los estilos de los frameworks de agente usados (Mini-SWE-Agent v2, OpenCode, Claude Code, Codex).
- Riesgo de alucinación: no cuantificado; como en cualquier LLM, el código generado debe revisarse y ejecutarse en entornos aislados.
- Idioma: la model card declara solo inglés; el rendimiento en castellano no está documentado.
- Compatibilidad de runtime: requiere soporte de la arquitectura experimental `qwen4_exp`; runtimes estándar pueden no cargarlo sin soporte específico.
- Licencia: qwen-community-1.0 (tipo other); conviene revisar el archivo LICENSE para las condiciones de uso comercial, ya que las licencias comunitarias de Qwen suelen incluir umbrales de usuarios mensuales y condiciones de marca.
- Recursos: 360 GB de descarga y un nodo multi-GPU de datacenter para inferencia; inviable en hardware de consumo.
- Estadísticas de verificador: describen datos de entrenamiento, no calidad evaluada; no deben interpretarse como benchmarks.

## Enlaces

- Model card: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V1-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint ascendente fijado: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/812d96e10a0dd82b69d749e68693698cf6c36daa
- Licencia (incluida en el repositorio): LICENSE dentro del export
- Provenance de entrenamiento: training_provenance.json dentro del export
- Checksums: SHA256SUMS dentro del export
