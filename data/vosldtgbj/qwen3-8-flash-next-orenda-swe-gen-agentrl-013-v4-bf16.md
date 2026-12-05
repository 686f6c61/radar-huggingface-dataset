# vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V4-BF16

## Resumen

Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V4-BF16 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-Flash-Next, publicado por el usuario vosldtgbj bajo el marco experimental Orenda. Se trata de la política V4 del experimento `exp_013_qwen38_swe_gen`, un ciclo de aprendizaje por refuerzo (RL) orientado a agentes de ingeniería de software. El modelo conserva la arquitectura del checkpoint original (`qwen4_exp`) y se distribuye en safetensors con pesos en BF16, con un total de 179.999.981.459 parámetros (aproximadamente 180.000 millones).

El objetivo del ajuste es mejorar el comportamiento de agentes autónomos que resuelven tareas de programación en entornos aislados, usando recompensas binarias de verificadores por tarea. El entrenamiento se realizó sobre 48 GPU NVIDIA H200 con Miles, SGLang y Megatron, aplicando 4 actualizaciones AdamW y un total de 160 trayectorias de rollout en las primeras 4 iteraciones. Los datos de entrenamiento provienen de cinco conjuntos de tareas de Harbor Hub (JavaScript, Rust, Go, Java y C++), con 4.991 tareas elegibles en la selección congelada.

Es relevante ahora porque ilustra un caso de RL a escala sobre un modelo de ~180.000 millones de parámetros para agentes de software, con detalles poco habituales sobre procedencia del entrenamiento y configuración de rollouts. No obstante, el propio autor indica que la evaluación independiente de benchmarks aún no se ha realizado, por lo que su rendimiento fuera del entorno de entrenamiento no está verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (según runtime requerido; no se detalla la composición interna) |
| Parámetros totales | 179.999.981.459 (~180.000 millones) |
| Parámetros activos | no disponible (la model card menciona enrutador MoE, pero no indica parámetros activos) |
| Longitud de contexto | 262.144 tokens (usado en rollouts de entrenamiento) |
| Tipos de cuantización | no disponible (export en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, fijado al commit `812d96e10a0dd82b69d749e68693698cf6c36daa`. La model card indica que el tronco de texto y el enrutador MoE fueron entrenables, mientras que la tabla de búsqueda n-gram PLE, los indexadores QSA, los pesos de visión y el componente de predicción multi-token permanecieron congelados. Esto sugiere una arquitectura híbrida con mezcla de expertos, atención con indexadores QSA y componentes multimodales, aunque no se detalla su composición exacta.

El entrenamiento consistió en 4 actualizaciones AdamW sobre 48 GPU NVIDIA H200, con Miles y SGLang generando rollouts y Miles y Megatron actualizando el modelo. La función objetivo sigue un estilo "MiMo-V2.6 Equation 1", con recompensas centradas dentro de la tarea, ratios de importancia por token y Rollout Routing Replay. Hiperparámetros: learning rate 1e-6 sin warmup, betas (0.9, 0.98), epsilon 1e-8, weight decay 0.1 y gradient clipping 1.0. Los rollouts usaron presupuesto de pensamiento xhigh, contexto de 262.144 tokens, temperatura 1.0, top-p 0.95 y top-k 20. Los agentes empleados fueron Mini-SWE-Agent v2, OpenCode, Claude Code y Codex, asignados de forma independiente a cada slot de rollout. La última actualización usó 16 trayectorias de 1 grupo de tareas; las 4 primeras actualizaciones sumaron 160 trayectorias.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Resolución de tareas de ingeniería de software en entornos aislados, con recompensas de verificadores binarios.
- Ejecución de agentes de programación mediante Mini-SWE-Agent v2, OpenCode, Claude Code y Codex.
- Razonamiento extendido con presupuesto de pensamiento xhigh (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text en los tags).
- Soporte de contexto largo de hasta 262.144 tokens.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Reparación automática de bugs en repositorios: el modelo puede recibir una tarea de un verificador (por ejemplo, un test que falla) y generar un parche en un entorno aislado, aprovechando su entrenamiento con recompensas binarias de verificación.
- Migración de código entre lenguajes: dado que se entrenó con tareas en JavaScript, Rust, Go, Java y C++, puede emplearse para traducir implementaciones entre esos lenguajes dentro de pipelines controlados.
- Agente de CI/CD para parcheo de dependencias: integrado como paso de un pipeline, puede proponer cambios acotados y validarlos contra la suite de tests antes de fusionar.
- Generación de tests unitarios: el modelo puede producir pruebas adicionales a partir de especificaciones y código existente, con validación automática por verificador.
- Asistencia en revisión de código con contexto largo: sus 262.144 tokens permiten analizar repositorios o diffs extensos en una sola pasada.
- Automatización de tareas de mantenimiento en entornos sandbox: útil para experimentos de investigación en RL de agentes, donde se necesita un modelo que opere con herramientas y entornos aislados.
- Investigación en aprendizaje por refuerzo: sirve como política de referencia para estudiar dinámicas de entrenamiento con recompensas de verificador y Rollout Routing Replay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación independiente de benchmarks aún no se había realizado en este checkpoint, y que los recuentos de verificadores descritos corresponden a los datos de entrenamiento, no a una evaluación de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~180.000 millones de parámetros en BF16, se requieren aproximadamente 360 GB solo para pesos, más memoria para KV cache y activaciones; el repositorio ocupa 360 GB.
- GPU recomendadas: el entrenamiento se realizó en 48 NVIDIA H200; para inferencia en BF16 se necesitan múltiples GPU de alta gama (H200, H100, A100 80 GB) o configuraciones con paralelismo de tensor.
- Cabe en GPU de consumo: no en BF16; no se documentan cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: SGLang (usado en el entrenamiento original), y cualquier runtime que soporte la arquitectura `qwen4_exp`; se debe cargar el tokenizer y la plantilla de chat del mismo export. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V4-BF16 | ~180.000 M | 262.144 | qwen-community-1.0 | Hugging Face (0 descargas) | Finetune RL para agentes SWE; sin benchmarks publicados |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Modelo upstream; sirve de referencia directa |
| Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V3-BF16 | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Checkpoint padre inmediato de esta política |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes de benchmarks; el rendimiento real fuera del entorno de entrenamiento es desconocido.
- El modelo solo declara soporte de inglés, lo que limita su uso en otros idiomas.
- Riesgo de alucinación y de parches incorrectos: en la última actualización, solo 1 de 16 trayectorias pasó el verificador, lo que sugiere una tasa de éxito baja en ese lote.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial, ya que se trata de una licencia comunitaria con posibles restricciones.
- Requiere un runtime que soporte la arquitectura `qwen4_exp`; la compatibilidad con herramientas estándar no está garantizada.
- El checkpoint procede de un experimento de investigación con muy pocas actualizaciones (4 pasos AdamW), por lo que su robustez en producción no está validada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V4-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint padre: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V3-BF16
- Licencia: incluida en el repositorio (LICENSE)
- Procedencia del entrenamiento: training_provenance.json (en el repositorio)
- Sumas de verificación: SHA256SUMS (en el repositorio)
