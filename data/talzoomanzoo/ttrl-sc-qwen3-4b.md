# talzoomanzoo/ttrl-sc-qwen3-4b

## Resumen

`ttrl-sc-qwen3-4b` es un adaptador LoRA publicado por el usuario `talzoomanzoo` sobre el modelo base `Qwen/Qwen3-4B`, entrenado con el framework TTRL (Test-Time Reinforcement Learning) en una ejecución identificada como `aime2026-lora16-seed42-20261231-161146-sc` hasta el checkpoint `global_step_2`. Se distribuye como repositorio PEFT (0,1 GB) con pesos en safetensors y la configuración LoRA, no como un modelo completo: requiere cargar el base `Qwen3-4B` y aplicar el adaptador con `PeftModel`.

El interés del release es experimental: documenta un ajuste ligero (rango 16, alpha 32) sobre las proyecciones de atención y MLP del Qwen3-4B orientado presumiblemente a tareas de razonamiento matemático (la ejecución se llama `aime2026`). Al tener 0 descargas y 0 likes, y estar creado el 1 de enero de 2027, es un artefacto recién publicado y sin validación comunitaria. La model card no aporta métricas, idiomas ni licencia, por lo que la evaluación debe hacerse directamente sobre el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen3-4B) |
| Parametros totales | No disponible (adaptador LoRA r=16; base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen3-4B) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador son safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |
| Libreria | peft |
| LoRA rank / alpha | 16 / 32 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen3-4B |
| Checkpoint | global_step_2 |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las siete proyecciones lineales principales (atención Q/K/V/O y MLP gate/up/down) del transformer decoder-only `Qwen3-4B`. Al ser PEFT, no modifica los pesos base: en inferencia se fusionan o se aplican en caliente con `PeftModel.from_pretrained`, y se reutiliza el tokenizador del base.

El entrenamiento se realizó con TTRL (Test-Time Reinforcement Learning) según la etiqueta `ttrl` y el nombre de la ejecución (`aime2026-lora16-seed42-...`), con semilla 42 y checkpoint final en `global_step_2`. La model card no detalla número de tokens, composición del dataset, ni si hubo SFT previo, RLHF o DPO. No se documentan innovaciones técnicas adicionales más allá del propio pipeline TTRL.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Capacidad de razonamiento heredada del base Qwen3-4B, presumiblemente reforzada en tareas de tipo matemático/competición (AIME) por el nombre de la ejecución; no verificado con métricas.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card (depende del base).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente (depende del base).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la model card.
- Carga mediante `transformers` + `peft` con `AutoModelForCausalLM.from_pretrained` y `PeftModel.from_pretrained`.

## Casos de uso

- Experimentación en razonamiento matemático: aplicar el adaptador sobre Qwen3-4B para explorar si el ajuste TTRL mejora la resolución de problemas tipo AIME frente al base, midiendo pass@1 en un conjunto de validación propio.
- Investigación reproducible en TTRL: usar la configuración LoRA (r=16, alpha=32, semilla 42) como referencia para reproducir o comparar ejecuciones de test-time RL sobre modelos de 4B.
- Evaluación de adaptadores PEFT en pipelines de fine-tuning: servir como caso de estudio de cómo fusionar adaptadores y medir el impacto en latencia y VRAM frente al base sin adaptador.
- Prototipado de asistentes de razonamiento en local: desplegar el par base+adaptador en una GPU consumer para pruebas de concepto de resolución de problemas paso a paso.
- Generación aumentada con recuperación (RAG) en dominios técnicos: combinar el adaptador con un índice documental para respuestas razonadas, siempre validando contra el base para descartar regresiones.
- Benchmarking interno de modelos pequeños: incluirlo como candidato en una batería de pruebas junto a otros adaptadores LoRA de 4B para decidir cuál integrar en producción.
- Educación e investigación en RL de test-time: usar el checkpoint `global_step_2` para analizar la dinámica de entrenamiento temprana y su efecto sobre el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia): depende del base Qwen3-4B. En fp16/bf16, ~8-9 GB para pesos más overhead de activaciones; en cuantización 4 bits (GPTQ/AWQ/GGUF Q4), ~3-4 GB. El adaptador LoRA añade solo decenas de MB.
- GPU recomendadas: A100 40GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 (16-24 GB) para fp16 o cuantizado.
- GPU consumer: sí, cabe en RTX 4090/4080/3090 en fp16, y en GPUs de 8-12 GB si se cuantiza el base a 4 bits.
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador); vLLM y TGI con soporte de LoRA; llama.cpp/Ollama solo si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `talzoomanzoo/ttrl-sc-qwen3-4b` (adaptador LoRA) | Base 4B (LoRA r=16) | No disponible (heredado del base) | No disponible | HF, 0 descargas |
| `Qwen/Qwen3-4B` (base) | 4B | No disponible en esta ficha | No disponible en esta ficha | HF público |
| Otros adaptadores LoRA sobre Qwen3-4B | 4B + LoRA | Heredado del base | Variable | HF |

El adaptador solo es comparable con otros LoRA sobre el mismo base; no hay benchmarks publicados que permitan afirmar mejoras frente al base ni frente a alternativas.

## Limitaciones y advertencias

- Artefacto sin validación: 0 descargas y 0 likes en el momento de la ficha; sin métricas ni evaluación publicada.
- Checkpoint muy temprano (`global_step_2`): es plausible que el adaptador no haya convergido; el impacto real sobre el comportamiento del base es incierto.
- Licencia no especificada: no se puede asumir uso comercial; hay que verificar la licencia del base Qwen3-4B y consultar al autor.
- Idiomas no declarados: no se garantiza cobertura multilingüe más allá de la del base.
- Riesgo de alucinación: inherente a modelos generativos de 4B; el ajuste LoRA puede amplificarlo o mitigarlo sin garantía.
- Requiere cargar el base `Qwen/Qwen3-4B` y su tokenizador; no es un modelo autónomo.
- La model card no documenta datos de entrenamiento, sesgos ni restricciones de uso; cualquier despliegue en producción exige evaluación propia.
- No hay información sobre si el adaptador afecta a las etiquetas think del base (modo de razonamiento).

## Enlaces

- Hugging Face: https://huggingface.co/talzoomanzoo/ttrl-sc-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Librería PEFT: https://huggingface.co/docs/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
