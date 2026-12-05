# yjsp1/Qwen4-35B-A3B-Uncensored-Abliterated-W4A16-INT4-g32

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-W4A16-INT4-g32 es una cuantizacion de solo pesos en INT4 (esquema W4A16, group_size=32, simetrico) del modelo dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated, que a su vez deriva del Qwen/Qwen4-35B-A3B del equipo Qwen. El autor de la cuantizacion es yjsp1 y el artefacto se publica en formato compressed-tensors (pack-quantized), pensado para servir con vLLM en GPU y con vllm-torchtpu en Cloud TPU. Es relevante porque reduce el peso de los expertos enrutados del MoE a 4 bits sin recalibrar, preservando las direcciones de eliminacion de rechazos (abliteration) del modelo fuente.

El modelo base es un MoE con 56.823.261.843 parametros totales segun los safetensors del repositorio, aunque la nomenclatura comercial lo denomine 35B-A3B (35B de parametros y aproximadamente 3B activos por token). Incorpora componentes poco habituales: Gated DeltaNet, Qwen Sparse Attention con indexador QSA, un tower de vision, una cabeza MTP y tablas n-gram PLE/Engram de 20,5B parametros que se mantienen en BF16.

La ficha describe una variante sin censura (uncensored/abliterated) y cuantizada, orientada a despliegues con requisitos de VRAM ajustados. La licencia declarada es Apache-2.0. No hay informacion publicada sobre idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet, Qwen Sparse Attention (QSA con indexador), tower de vision y cabeza MTP; 40 capas |
| Parametros totales | 56.823.261.843 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | no disponible con precision (la denominacion A3B sugiere ~3B activos por token) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo de la model card (max-model-len 32768); contexto nativo no disponible |
| Tipos de cuantizacion | INT4 W4A16 weight-only, simetrico, group_size=32, pack-quantized (compressed-tensors); componentes clave preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso (MoE) de 40 capas con expertos enrutados en cada capa. La cuantizacion afecta exclusivamente a los pesos de los expertos enrutados (model.language_model.layers.*.mlp.experts.*) en las 40 capas. Se preservan en BF16 el lm_head, embed_tokens, las tablas PLE/Engram n-gram de 20,5B parametros, Gated DeltaNet, Qwen Sparse Attention (incluido el indexador QSA), los routers, los expertos compartidos, el tower de vision (model.visual) y la cabeza MTP. Esta mezcla implica que una parte sustancial del peso total permanece en precision completa, lo que condiciona los requisitos de memoria.

El metodo de cuantizacion es Round-to-Nearest (RTN) sin datos de calibracion, realizado con llmcompressor.model_free_ptq. El autor indica que este enfoque data-free preserva las direcciones de eliminacion de rechazos del modelo abliterated sin deriva por calibracion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es la combinacion de atencion dispersa (QSA), capas Gated DeltaNet y tablas n-gram Engram con offload a CPU, ademas de la cuantizacion selectiva que deja intactos los modulos sensibles a la precision.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision gracias al tower visual preservado en BF16 (model.visual).
- Generacion de codigo y matematicas: capacidad esperable del modelo base, sin datos de benchmark disponibles.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y agentes: la cabeza MTP y el contexto de 32.768 tokens permiten flujos multi-turno, aunque no hay validacion publicada.
- Capacidades multilingues: no disponible.
- Modo sin censura: el proceso de abliteration elimina las direcciones de rechazo, de modo que el modelo responde a peticiones que el modelo original rechazaria.
- Despliegue en Cloud TPU v6e mediante vllm-torchtpu y en GPU mediante vLLM.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration y de la cuantizacion INT4 sobre las respuestas del modelo base, comparando comportamiento entre la version BF16 y la cuantizada.
- Servicio de inferencia en GPU con VRAM limitada: la cuantizacion W4A16 de los expertos reduce el peso de los parametros enrutados, lo que permite servir el MoE con vLLM en un numero menor de GPUs que la version BF16.
- Despliegue en Cloud TPU v6e: el formato compressed-tensors y los comandos de la model card estan preparados para vllm-torchtpu con tensor-parallel-size 1 y offload de Engram a CPU.
- Procesamiento de documentos con imagenes: el tower de vision en BF16 permite tareas multimodales (descripcion, extraccion de informacion de capturas o PDF renderizados) en pipelines de vLLM.
- Generacion de contenido creativo sin restricciones: util para escritura de ficcion, guiones o material que requiera respuestas no filtradas, con la advertencia de supervision humana.
- Experimentacion con contextos largos: los 32.768 tokens configurados permiten resumir o analizar conversaciones y documentos extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de RTN INT4 g32 frente a otras tecnicas (GPTQ, AWQ) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 67,4 GB, pero una parte relevante (tablas Engram de 20,5B parametros, tower de vision, routers, expertos compartidos, lm_head y embeddings) permanece en BF16. Con offload de Engram a CPU (--engram-config '{"cpu_offload":true}') el peso en GPU se reduce de forma significativa; sin offload, el modelo completo no cabe en GPUs de consumo.
- GPU recomendadas: A100 80 GB o H100 80 GB para el modelo completo con margen de KV cache; configuraciones multi-GPU mediante tensor parallelism en vLLM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin offload agresivo de Engram y contextos muy reducidos; el offload a CPU es practicamente obligatorio.
- Cloud TPU: soportado en TPU v6e con vllm-torchtpu, tensor-parallel-size 1 y max-model-len 32768.
- Opciones de despliegue: vLLM (GPU y TPU) es el unico runtime documentado; el formato compressed-tensors pack-quantized no es directamente compatible con llama.cpp u Ollama sin conversion.
- Latencia y throughput: no disponibles. La combinacion de offload de Engram a CPU y cuantizacion INT4 de expertos introduce latencia adicional no cuantificada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yjsp1/Qwen4-35B-A3B-Uncensored-Abliterated-W4A16-INT4-g32 | 56,8B totales (MoE) | 32.768 tokens (config. ejemplo) | INT4 W4A16 g32 | Apache-2.0 | Hugging Face, vLLM/TPU |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 56,8B totales (MoE) | no disponible | BF16 | Apache-2.0 (segun cadena de derivacion) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 56,8B totales (MoE) | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo; no se dispone de datos de benchmarks ni de modelos alternativos de la misma categoria con los que contrastar rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): puede generar contenido que el modelo original rechazaria, incluyendo material ofensivo, peligroso o inexacto. Requiere filtros y supervision en cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por la cuantizacion INT4 de los expertos; no hay evaluaciones publicadas que lo cuantifiquen.
- Cuantizacion RTN sin calibracion: la perdida de calidad frente al BF16 no esta medida en la informacion disponible.
- Compatibilidad limitada: el formato compressed-tensors pack-quantized solo esta documentado para vLLM y vllm-torchtpu; no hay soporte confirmado en llama.cpp, Ollama o TGI.
- Requiere --trust-remote-code y el flag --engram-config especifico; el offload de Engram a CPU es necesario para caber en GPUs de menor capacidad.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue mas alla del comportamiento del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated ni sobre reclamaciones derivadas de su uso.
- Contexto de 32.768 tokens en los ejemplos: no se confirma si es el maximo nativo o una configuracion conservadora.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yjsp1/Qwen4-35B-A3B-Uncensored-Abliterated-W4A16-INT4-g32
- Modelo base abliterated: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
