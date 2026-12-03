# unamed12/reasoning-sft_cbhint_c1.2k__plus__mc_bs16_lr6e-7_hf

## Resumen

reasoning-sft_cbhint_c1.2k__plus__mc_bs16_lr6e-7_hf es un ajuste fino (fine-tuning) completo del modelo Qwen/Qwen3-8B, desarrollado por el usuario unamed12 y publicado en Hugging Face. El modelo se ha entrenado mediante el framework Llama Factory sobre un dataset denominado dmmc_dapo_r2ks42_code_blueprint_hint_qwen3_thinking_correct_max4096_eval_correct_1176, orientado a mejorar el razonamiento y la generacion de codigo con pistas de "blueprint" y modo thinking. El resultado es un checkpoint de 8.000 millones de parametros con licencia "other" y sin documentacion adicional sobre capacidades o evaluacion.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con una ventana de contexto de 32.768 tokens (configuracion por defecto de la familia Qwen3-8B). Su relevancia actual es limitada: se trata de un experimento de investigacion con 50 descargas, sin benchmarks publicados ni model card completa, por lo que debe considerarse un artefacto de entrenamiento mas que un modelo listo para produccion.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en las caracteristicas conocidas del modelo base Qwen3-8B. Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.000 millones (8B); 308.224 tensores en safetensors |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) al derivar de Qwen3-8B |
| Idiomas soportados | no disponible (el modelo base Qwen3-8B soporta mas de 100 idiomas) |
| Licencia | other (sin especificar terminos) |
| Formato de pesos | safetensors |
| Framework | transformers 4.57.0, PyTorch 2.8.0+cu128 |
| Tamano del repo | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Metodo de entrenamiento | Full fine-tuning con Llama Factory |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning, no LoRA) de Qwen3-8B, un transformer denso de 8.000 millones de parametros con atención estándar y soporte nativo de modo thinking mediante etiquetas think. El entrenamiento se realizo con Llama Factory sobre un dataset de aproximadamente 1.200 ejemplos (indicado por "c1.2k" en el nombre), combinado con datos de "mc" (probablemente multiple choice o math/code). El dataset incluye pistas de blueprint para generacion de codigo y ejemplos de razonamiento con modo thinking, con respuestas filtradas por correccion (eval_correct).

Los hiperparametros documentados son: learning rate 6e-7, batch size total 16 (batch 1 por dispositivo, 2 GPUs, 8 pasos de acumulacion de gradiente), optimizador AdamW fused con betas (0.9, 0.999), scheduler coseno con warmup del 10%, 1 epoch, semilla 42. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. La innovacion principal es el uso de pistas de blueprint durante el SFT para mejorar la planificacion en tareas de codigo, aunque no se aportan metricas que lo confirmen.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (heredado de Qwen3-8B).
- Generacion de codigo con soporte de planificacion mediante pistas de blueprint (objetivo declarado del entrenamiento).
- Razonamiento matematico y logico (capacidad del modelo base, no verificada tras el ajuste).
- Soporte de tool calling y function calling (heredado de Qwen3-8B, no verificado en este checkpoint).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, sin evaluacion publicada).
- Capacidades multilingues (heredadas del modelo base; idiomas exactos no disponibles).
- Conversacion multi-turno (tag "conversational").
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de codigo asistida con planificacion: el modelo puede recibir una descripcion de tarea y generar un blueprint antes del codigo, gracias al entrenamiento con pistas de blueprint. Adecuado para prototipado en entornos de investigacion.
- Razonamiento paso a paso en problemas de logica o matematicas: el modo thinking permite cadenas de razonamiento extensas, util para experimentos academicos sobre SFT con datos filtrados por correccion.
- Fine-tuning adicional como punto de partida: al ser un checkpoint completo de Qwen3-8B, puede servir como base para nuevos experimentos de SFT o DPO en dominios de codigo.
- Evaluacion comparativa de estrategias de SFT: util para investigadores que quieran medir el efecto de pistas de blueprint y filtrado por correccion frente al modelo base.
- Generacion de tests unitarios a partir de especificaciones: el modelo puede producir codigo y pruebas en un mismo turno, aunque requiere validacion manual por la falta de benchmarks.
- Chat tecnico multi-turno en prototipos: con 32.768 tokens de contexto puede mantener conversaciones largas sobre codigo, aunque no se recomienda en produccion sin evaluacion previa.

## Benchmarks y rendimiento

El autor declara un model-index sin resultados:

| Benchmark | Resultado |
|---|---|
| (ninguno declarado) | sin datos |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16 GB para los pesos, mas overhead de activaciones y KV cache (20-24 GB en la practica).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 9-10 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 y en RTX 3060/4060 Ti (12-16 GB) con cuantizacion 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI (tag endpoints_compatible), llama.cpp, Ollama (previa conversion a GGUF), transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| reasoning-sft_cbhint (este modelo) | 8B | 32.768 | other | Checkpoint de investigacion, sin benchmarks |
| Qwen/Qwen3-8B | 8B | 32.768 | Apache 2.0 | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-Coder-7B | 7B | 32.768 | Apache 2.0 | Especializado en codigo, benchmarks publicados |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community | Modelo generalista con contexto largo |

La comparativa se limita a datos publicos de los modelos alternativos; no existen metricas de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al modelo base; podria incluso degradarlo por sobreajuste a 1.200 ejemplos.
- Dataset pequeno (aproximadamente 1.200 ejemplos) y 1 epoch: riesgo alto de sobreajuste y de perdida de capacidades generales.
- Licencia "other" sin terminos especificados: no queda claro si se permite uso comercial; consultar con el autor antes de cualquier uso en produccion.
- Model card incompleta: sin informacion sobre datos de entrenamiento, evaluacion o usos previstos.
- Riesgo de alucinacion: inherente a los modelos de 8B; sin evaluacion no puede cuantificarse.
- Idiomas soportados no documentados; el ajuste puede haber reducido el multilingüismo del modelo base.
- Sin garantias de soporte de tool calling tras el ajuste, aunque el modelo base lo soporte.
- No recomendado para produccion sin evaluacion independiente y sin aclaracion de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-sft_cbhint_c1.2k__plus__mc_bs16_lr6e-7_hf
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
