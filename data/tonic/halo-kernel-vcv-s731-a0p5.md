# Tonic/halo-kernel-vcv-s731-a0p5

## Resumen

`halo-kernel-vcv-s731-a0p5` es un adaptador LoRA (PEFT) publicado por el usuario Tonic sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Ha sido entrenado mediante GRPO (Group Relative Policy Optimization) sobre tareas de generacion de kernels de GPU generadas de forma procedural, dentro de la competicion White Circle Halo (pista `ft-hf`, fecha limite 10 de diciembre de 2026). El adaptador ocupa aproximadamente 0,2 GB en el repositorio y se distribuye bajo licencia Apache-2.0.

El objetivo del adaptador es especializar un modelo de 4.000 millones de parametros en la escritura de kernels de GPU para familias de workloads reales (softmax, layernorm, gelu, matmul, attention y reduce) expresadas en el esquema `task.yml` de gpu-mode. La innovacion metodologica principal es el uso de un control variate a nivel de secuencia (VCV) con alpha 0,5 que resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out durante el entrenamiento con GRPO.

La relevancia actual del adaptador es acotada: se trata de una submission de competicion con 0 descargas y 0 likes en el momento de la consulta, sin resultados de evaluacion publicados en la model card (las celdas de la tabla de evaluacion remiten a "see run logs"). No obstante, documenta una receta reproducible de RL para generacion de kernels que puede resultar interesante para investigadores que trabajen en kernel synthesis o en post-entrenamiento con verificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3 (modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El adaptador en si es un LoRA de rango no especificado en la informacion disponible, almacenado en formato safetensors y cargado mediante la libreria `peft`. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador de bajo rango sobre un modelo de 4B.

El entrenamiento se realizo con GRPO sobre tareas de escritura de kernels generadas proceduralmente por `competition/kernelgen2.py` con semilla fija 731. Cada tarea es una instancia aleatorizada de una familia de workloads real (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode. Familias completas de workloads se mantienen fuera del conjunto de entrenamiento, de modo que la metrica pass@1 sobre holdout mide generalizacion a problemas de kernel no vistos y no memorizacion. La variante de entrenamiento usa seed 731 y VCV alpha 0,5: el control variate a nivel de secuencia resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out. Los hiperparametros reportados son 120 pasos, 4 generaciones por prompt y batch de 4. No se uso ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no aplica flow-down de licencias de reciprocidad. El commit del repo es `fc124e5a6915e301f41b5b46ea5bd234780e62cb` y el job id de HF Jobs es `6b12e3a1dccc34da944e2232`.

## Capacidades

- Generacion de codigo especializado en kernels de GPU para familias de workloads: softmax, layernorm, gelu, matmul, attention y reduce.
- Produccion de tareas en el esquema `task.yml` de gpu-mode.
- Razonamiento de programacion orientado a la sintesis de kernels con verificacion automatica (pass@1 sobre casos de holdout).
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, instrucciones, codigo general), aunque el adaptador esta especializado en kernel writing.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues: solo ingles (`en`) segun los metadatos.
- Capacidad especial: modo de evaluacion con verificador (full + proxy verdicts) y trazas por episodio en `completions/`.

## Casos de uso

- Sintesis de kernels de softmax para entrenamiento de transformers: el adaptador genera implementaciones de softmax en el esquema `task.yml` a partir de una especificacion de workload, utiles como punto de partida para kernels personalizados en pipelines de entrenamiento.
- Generacion de kernels de layernorm para inferencia de LLMs: se puede invocar el adaptador para producir variantes de layernorm optimizadas por familia de workload y validarlas con el verificador de la competicion.
- Exploracion de kernels de matmul y attention: el adaptador cubre familias de matmul y attention, por lo que sirve para generar candidatos iniciales que luego se refinan manualmente o con autotuning.
- Investigacion en RL para generacion de codigo: el adaptador y su receta (GRPO con VCV alpha 0,5, 120 pasos, 4 generaciones por prompt) son reproducibles y sirven como linea base para estudiar el efecto del control variate en tareas de kernel synthesis.
- Evaluacion de generalizacion a familias no vistas: al mantener familias completas fuera del entrenamiento, el adaptador permite medir pass@1 sobre holdout como proxy de generalizacion a problemas nuevos.
- Benchmarking de proveedores compatibles con OpenAI: el comando de evaluacion `python -m competition.eval_kernel_api --provider openrouter --model <qwen3-4b route> --adapter Tonic/halo-kernel-vcv-s731-a0p5 --holdout 8 --seed 731` permite evaluar el adaptador sin necesidad de un job con GPU, usando un proveedor externo.
- Generacion de kernels de reduce para operaciones de agregacion: el adaptador cubre la familia reduce, aplicable a sumas, medias y reducciones en pipelines de preprocesado en GPU.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con pass@1 sobre 8 casos de holdout (familias no entrenadas), servida con SGLang, pero las celdas de resultados remiten a "see run logs" en lugar de publicar cifras. Por tanto, no hay numeros de benchmark disponibles en la informacion proporcionada.

| Modelo | pass@1 (holdout) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | see run logs |
| halo-kernel-vcv-s731-a0p5 (seed 731, alpha 0.5) | see run logs |

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen3-4B-Instruct-2507, cuyo requisito de VRAM depende de la cuantizacion y no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (depende del modelo base y de la cuantizacion).
- Opciones de despliegue: la model card menciona SGLang para servir el modelo durante la evaluacion. El adaptador es PEFT y se carga con la libreria `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador ni de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra el modelo base Qwen/Qwen3-4B-Instruct-2507, pero sin cifras publicadas (las celdas remiten a "see run logs").

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-vcv-s731-a0p5 | Adaptador LoRA sobre Qwen3-4B | No disponible | No disponible (see run logs) | Apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 millones | No disponible en la informacion | No disponible (see run logs) | Terminos de Qwen | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un adaptador de generacion de codigo, el riesgo de kernels sintacticamente validos pero semanticamente incorrectos existe, aunque la model card no lo cuantifica.
- Limitaciones de contexto o idioma: solo ingles (`en`) segun los metadatos; la longitud de contexto no se detalla.
- Restricciones de licencia para uso comercial: el adaptador es Apache-2.0, pero se aplican los terminos del modelo base Qwen/Qwen3-4B-Instruct-2507, que deben revisarse antes de uso comercial.
- Caveat importante: el adaptador fue producido para la White Circle Halo Competition y las cifras de evaluacion no estan publicadas en la model card (remiten a "see run logs"). Con 0 descargas y 0 likes, no hay evidencia publica de uso en produccion.
- El adaptador esta especializado en un conjunto acotado de familias de workloads (softmax, layernorm, gelu, matmul, attention, reduce); su comportamiento fuera de esas familias no esta documentado.
- No se menciona soporte de tool calling, agentes ni cuantizacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-vcv-s731-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de referencia mencionado en la model card: `MagellaX/halo-private` (rama `ft-hf-kernel-rl`), no disponible como enlace publico en la informacion proporcionada.
- Demo mencionada en la model card: `Tonic/halo-demo-v1`, no disponible como enlace publico en la informacion proporcionada.
