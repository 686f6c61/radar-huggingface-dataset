# s13i/Qwen3-4B-Instruct-2507-abliterated

## Resumen

Qwen3-4B-Instruct-2507-abliterated es una variante "abliterated" del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario s13i en Hugging Face. El modelo se ha generado con la herramienta Heretic (heretic-llm v2.1.0, técnica Arbitrary-Rank Ablation) para eliminar parcialmente la direccion de rechazo del modelo base: las negativas directas pasan de 99/100 a 10/100 con una divergencia KL de 0,0296, lo que indica que se preserva gran parte del comportamiento original. El checkpoint seleccionado corresponde al Trial #93 y al indice 4 de la frontera de Pareto del proceso de optimizacion.

El modelo conserva la arquitectura, los pesos y la licencia del Qwen3-4B-Instruct-2507 original: 4.022.468.096 parametros (~4 B) en safetensors bfloat16, con un repositorio de 8,1 GB. El repositorio está orientado a text-generation en transformers y es compatible con Text Generation Inference y endpoints (endpoints_compatible). Los idiomas declarados en la model card son japones (ja) e ingles (en). Su principal valor para desarrolladores es que ofrece el mismo rendimiento del modelo base pero con una tasa de refusals mucho menor, lo que permite mayor control sobre filtros de moderacion propios en lugar de depender de los filtros fijados en el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (base: Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Formato de pesos | safetensors (bfloat16, ~7,6 GB) |

## Arquitectura y entrenamiento

El modelo es una finetune directa del checkpoint Qwen/Qwen3-4B-Instruct-2507. La tecnica de adaptacion no es un finetune clasico con datos, sino "Arbitrary-Rank Ablation" (ARA) aplicada con Heretic v2.1.0. En este procedimiento se optimiza una direccion de ablacion (de rango arbitrario) que se resta/modifica en las representaciones internas de las capas del transformer para atenuar el comportamiento de rechazo. La optimizacion se ejecutó con 100 trials de Optuna sobre una NVIDIA L4 (24 GB), y se registró la frontera de Pareto entre la reduccion de refusals y la divergencia KL respecto al modelo base.

El checkpoint exportado (Trial #93, indice 4 de la frontera de Pareto) fue elegido como compromiso: reduce los refusals a 10/100 con KL 0,0296. Otros puntos de la frontera muestran el trade-off: el Trial #11 reduce a 0/100 con KL 14,35 (muy destructivo), mientras que el Trial #97 mantiene 99/100 con KL 0,0044 (casi identico al base). No se ha realizado RLHF/DPO adicional en esta adaptacion; el procedimiento es puramente de intervencion en representaciones. En el repositorio se incluyen los checkpoints `heretic_checkpoints/` con el journal de Optuna (`Qwen--Qwen3-4B-Instruct-2507.jsonl`) y `pareto_summary.json` para reproducir o exportar otros trials.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento general y respuesta a instrucciones heredada del Qwen3-4B-Instruct-2507 base.
- Capacidad de responder a peticiones que el modelo base rechazaria (tasa de refusals reducida de 99/100 a 10/100 segun la evaluacion del autor).
- Soporte multi-turno via `apply_chat_template` de transformers (plantilla de chat del modelo Qwen3).
- Compatibilidad con pipelines de Text Generation Inference y endpoints (tag `endpoints_compatible`).
- Capacidad de ejecucion en GPU consumer de 24 GB o superiores (según el tamanio y precision indicados).
- No se documentan capacidades de tool calling, function calling, modo "thinking", vision, audio ni agentes multi-step en la informacion proporcionada.

## Casos de uso

- Generacion de texto y chat en japones e ingles en aplicaciones donde el filtrado de contenido se gestiona en la capa de aplicacion y no en el modelo.
- Evaluacion de robustez de filtros de moderacion: comparar el comportamiento del modelo base (refusals altos) con esta variante para calibrar sistemas de seguridad externos.
- Investigacion academica sobre tecnicas de abliteration y alineacion: el repositorio incluye el journal Optuna para reproducir la frontera de Pareto.
- Prototipado de asistentes conversacionales en entornos controlados (laboratorios, Jupyter) donde se necesita un modelo de ~4 B que quepa en una L4 o RTX 4090.
- Generacion de contenido creativo o de ficcion con menor tasa de rechazos involuntarios, siempre que la aplicacion aplique sus propias politicas de uso.
- Demostraciones comparativas en blogs o tutoriales sobre cuantizacion y despliegue de modelos abliterated en Hugging Face Hub o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas del proceso de abliteration:

| Parametro | Valor |
|---|---|
| Refusals (evaluacion del autor) | 10 / 100 |
| KL divergence respecto al base | 0,0296 |
| Trial seleccionado | #93 (Pareto Index 4) |
| Base refusals | 99 / 100 |

No se dispone de comparativas cuantitativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB (4 B parametros x 2 bytes + overhead de activaciones y contexto).
- GPU recomendadas: NVIDIA L4 (24 GB, usada por el autor durante la optimizacion), A100, H100, RTX 4090 (24 GB). Tambien cabe en GPUs consumer de 12 GB si se cuantiza.
- Cabe en GPU consumer: si, en GPUs de 12 GB o superiores en bfloat16 con contexto moderado; en GPUs de 8 GB seria necesario cuantizar (no se ofrecen GGUF oficiales en el repositorio).
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), Text Generation Inference (tag `text_generation_inference`), endpoints compatibles. No se documentan soporte oficial para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals / notas | Licencia |
|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible en la informacion | 99/100 refusals segun el autor | Apache 2.0 |
| s13i/Qwen3-4B-Instruct-2507-abliterated | 4.022.468.096 | no disponible | 10/100 refusals, KL 0,0296 | Apache 2.0 |
| Otros puntos de Pareto (Trial #11, #97) | 4 B | no disponible | 0/100 con KL 14,35 o 99/100 con KL 0,0044 | Apache 2.0 |

No se han documentado comparativas frente a otros modelos abliterated de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El procedimiento de abliteration reduce la direccion de rechazo, lo que implica que el modelo puede generar contenido que el base rechazaria; la responsabilidad de moderacion recae en la capa de aplicacion.
- La KL divergence de 0,0296 indica cambios pequenos pero no nulos en la distribucion de salida: existe riesgo de degradacion de calidad o coherencia en dominios especificos que no se han evaluado sistematicamente.
- Sesgos conocidos del modelo base (Qwen3-4B-Instruct-2507) no se documentan en el repositorio; se heredan del modelo original.
- Riesgo de alucinacion: no se han publicado evaluaciones de hallucination en la informacion disponible.
- Idiomas declarados: solo ja y en; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada del base; se permite uso comercial, pero el autor pide uso responsable por el comportamiento modificado.
- La optimizacion se realizo sobre una unica evaluacion de 100 prompts; los valores de refusals y KL son indicativos y dependen del conjunto de evaluacion del autor.
- Número de descargas y likes en el Hub: 0 en la fecha de la ficha; el modelo es reciente y no ha sido evaluado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/s13i/Qwen3-4B-Instruct-2507-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
