# Tonic/halo-wf-materialized-v2

## Resumen

halo-wf-materialized-v2 es un checkpoint de Qwen3-4B-Instruct-2507 modificado en el espacio de pesos mediante una tecnica experimental de "materializacion" de bloques de pesos generados por un modelo escritor. Lo desarrolla el usuario Tonic en el contexto de la competicion Halo (segun las etiquetas de la model card: `halo-competition`, `ft-hf`, `weight-space`, `euskalquant`). El modelo base es Qwen/Qwen3-4B-Instruct-2507, con arquitectura Qwen3 de 36 capas y 2560 dimensiones ocultas, y un total de 4.022.468.096 parametros segun los metadatos del Hub.

El objetivo declarado del autor es recuperar la ganancia de rendimiento de los kernels CUDA generados por el brazo W sin perder precision en MMLU respecto al brazo W aislado. Para ello se materializan los bloques de pesos generados por el escritor F (`Tonic/halo-ws-f-sft-v2`) sobre el modelo base y se sirve con kernels generados por el escritor W (`Tonic/halo-kernel-w-sft-fast`). La relevancia es sobre todo metodologica: el proyecto explora la generacion de pesos y kernels por modelos pequenos, no la mejora de capacidades del modelo base.

La ficha se apoya exclusivamente en los datos publicados en la model card y en los metadatos del Hub; no se dispone de informacion adicional sobre el entrenamiento, los datos o la evaluacion fuera de lo que el autor reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (36 capas x 2560 ocultas) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo publica pesos en safetensors (8,045 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repo | 8,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso de 36 capas con dimension oculta de 2560. El autor no detalla la composicion interna (atencion, MLP, etc.) mas alla de esa forma. El checkpoint resultante tiene exactamente la misma forma y tamano de fichero de pesos que el modelo original (8,045 GB).

El proceso de construccion es el elemento diferencial. Se entrenaron dos adaptadores LoRA sobre el modelo base con Halo SFT sobre trayectorias generadas: un adaptador W (kernel-writer) que emite kernels CUDA para primitivas GPU y se entrena con pares (prompt, kernel de referencia + benchmark), y un adaptador F (weight-bit-writer) que, dado un prompt con coordenadas de bloque y estadisticas, emite los bits brutos de un bloque de pesos. Los bloques generados por F se parsean y se materializan en un checkpoint completo, que se sirve con los kernels generados por W. El autor indica que el modo de prompt con estadisticas mantiene una tasa de parseo cercana al 100 %. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Capacidad de generar kernels CUDA para primitivas GPU (brazo W), con pass@1 de 1,000 en el benchmark held-out de 24 casos y 6 semillas, y una aceleracion media de 3,21x.
- Capacidad de generar bits de bloques de pesos (brazo F), que es la que produce este checkpoint.
- No se documentan en la model card capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingues: no disponibles.
- No se documenta soporte de contexto largo ni de tareas especificas mas alla de las del modelo base.

## Casos de uso

- Investigacion sobre generacion de pesos: el modelo sirve como artefacto de estudio para validar que bloques de pesos generados por un escritor pequeno pueden materializarse en un checkpoint funcional con perplexity ratio 1,0038 respecto al ancestro.
- Experimentos de destilacion de kernels: el brazo W asociado permite generar kernels CUDA para primitivas como softmax_rows, attention_head, gelu_activation, layernorm, matmul_tiled y sum_reduce_2d, con pass@1 de 1,00 en todas las familias en el benchmark del autor.
- Prototipado de variantes de modelo a bajo coste: segun el autor, materializar un modelo de 1B completo llevo unas 12 horas en pods con 8x RTX 4090 (coste estimado de 60-90 USD), lo que permite explorar variantes sin entrenar desde cero.
- Evaluacion comparativa de tecnicas de weight-space: el checkpoint se puede usar como referencia en estudios head-to-head frente al modelo base, con los JSON de evaluacion publicados en `Tonic/halo-demo-v1`.
- Reproduccion de la pipeline EuskalQuant: mediante el Space `Tonic/euskalquant` se puede materializar una variante propia con el mismo escritor, util para investigacion reproducible.
- Servido como modelo de chat de 4B en entornos con GPU consumer: al compartir forma y tamano con Qwen3-4B-Instruct-2507, es desplegable con las mismas herramientas que el modelo base (transformers, TGI, vLLM), aunque no hay datos de rendimiento publicados para este checkpoint concreto.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (comparacion head-to-head frente al ancestro correcto con el mismo harness):

| Metrica | Producido | Ancestro | Delta |
|---|---|---|---|
| Perplexity | 1,1122 | 1,1080 | ratio 1,0038 |
| MMLU val QA (n=300) | 0,460 | 0,420 | +0,040 |
| Kernel speed (brazo W) | 3,21x media, pass@1 1,000 | 0,99x, pass@1 0,375 | +2,2x velocidad, +0,625 pass@1 |

Rendimiento de kernels por familia (brazo W, benchmark held-out, compilado y cronometrado en GPU):

| Familia de kernel | W adapter pass@1 / speedup | Modelo base pass@1 / speedup |
|---|---|---|
| softmax_rows | 1,00 / 5,73x | 0,00 / 6,10x (falla correccion) |
| attention_head | 1,00 / 1,31x | 1,00 / 0,99x |
| gelu_activation | 1,00 / 1,00x | 0,00 / 0,43x (falla correccion) |
| layernorm | 1,00 / 1,00x | 1,00 / 1,00x |
| matmul_tiled | 1,00 / 1,00x | 1,00 / 1,00x |
| sum_reduce_2d | 1,00 / 0,99x | 1,00 / 1,00x |
| overall (24 casos, 6 semillas) | 1,000 / 3,21x media | 0,375 / 0,99x media |

Fuente: `ab-eval-w-fast.json` en `Tonic/halo-kernel-mt-data`. No hay otros benchmarks (HumanEval, GSM8K, etc.) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano de pesos (8,045 GB en safetensors, 4,02B parametros), la inferencia en fp16 requiere aproximadamente 8 GB de VRAM mas overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits el requisito baja proporcionalmente, pero el autor no publica cifras.
- GPU recomendadas: no especificadas. El autor menciona pods con 8x RTX 4090 para el proceso de materializacion, no para inferencia.
- Cabe en GPU consumer: si, por tamano de pesos (4B parametros), en GPUs con 16 GB o mas en fp16; no hay confirmacion del autor.
- Opciones de despliegue: transformers (ejemplo en la model card con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-wf-materialized-v2 | 4,02B | No disponible | MMLU val QA 0,460 (n=300); ppl 1,1122 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (ancestro) | 4,02B | No disponible | MMLU val QA 0,420 (n=300); ppl 1,1080 | Apache 2.0 | Hugging Face |
| Tonic/halo-full-luciole1b | 1B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; al derivar de Qwen3-4B-Instruct-2507, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la model card; el unico dato de calidad es MMLU val QA con n=300, insuficiente para caracterizar el comportamiento en produccion.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- Caveat importante: el proceso de materializacion de pesos es experimental y el checkpoint se publica como artefacto de competicion; el autor no garantiza que el comportamiento conversacional sea identico al del modelo base mas alla de las metricas reportadas.
- El delta de MMLU (+0,040 con n=300) tiene un margen de error que el autor no reporta; debe interpretarse con cautela.
- Los kernels generados por W se evaluaron en un benchmark propio del autor (24 casos, 6 semillas), no en un conjunto externo estandar.
- No hay informacion sobre cuantizaciones publicadas ni sobre compatibilidad con formatos GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-wf-materialized-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Escritor F: https://huggingface.co/Tonic/halo-ws-f-sft-v2
- Kernels W: https://huggingface.co/Tonic/halo-kernel-w-sft-fast
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Dataset de kernels: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Space explicativo: https://huggingface.co/spaces/Tonic/halo-weightspace
- Coleccion EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Codigo: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion completa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
