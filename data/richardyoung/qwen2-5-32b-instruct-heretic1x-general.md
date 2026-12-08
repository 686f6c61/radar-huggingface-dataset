# richardyoung/Qwen2.5-32B-Instruct-heretic1x-general

## Resumen

Qwen2.5-32B-Instruct-heretic1x-general es un fine-tuning del modelo Qwen2.5-32B-Instruct de Alibaba, publicado por el usuario richardyoung bajo el marco metodologico "heretic" (version 1.x). El objetivo declarado es eliminar el comportamiento de rechazo (abliteration/decensoring) del modelo base manteniendo sus capacidades generales de conversacion y generacion de texto, orientado a investigacion sobre alineamiento y seguridad de modelos.

El modelo conserva la arquitectura transformer decoder-only densa de Qwen2.5, con 32.763.876.352 parametros totales (segun safetensors) y una ventana de contexto nativa de 32.768 tokens en el modelo base, ampliable a 131.072 mediante configuracion RoPE. Los pesos se distribuyen en formato safetensors y el repositorio ocupa 65,6 GB, lo que corresponde a precision bf16/fp16.

Es relevante ahora porque la tecnica de abliteration (proyeccion ortogonal de la direccion de rechazo en los estados ocultos) se ha popularizado como metodo de bajo coste para modificar el comportamiento de seguridad de modelos abiertos, y este checkpoint aplica la metodologia heretic 1.x sobre un modelo denso de 32B, un tamano que permite despliegue en una sola GPU de 80 GB. El acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (modelo base Qwen2.5); ampliable a 131.072 con RoPE scaling |
| Tipos de cuantizacion | no disponible en la model card; compatible con GPTQ, AWQ, GGUF y bitsandbytes por ser safetensors estandar de transformers |
| Idiomas soportados | ingles (declarado); el modelo base Qwen2.5 soporta 29 idiomas, pero esta ficha declara solo en |
| Licencia | apache-2.0 (etiqueta del repo); el acceso gated anade condiciones adicionales de uso |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: transformer decoder-only denso con atencion de causal estandar, normalizacion RMSNorm, activacion SwiGLU, embeddings ligados y RoPE para codificacion posicional. El modelo base fue preentrenado por Alibaba con 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO) segun la documentacion publica de Qwen2.5.

Sobre esa base, este checkpoint aplica la metodologia heretic 1.x, que consiste en identificar la direccion de rechazo en el espacio de activaciones (habitualmente mediante pares de prompts daninos/inocuos) y proyectarla fuera de los pesos de atencion y MLP, combinando abliteration clasica con ajustes de sesgo y, segun la familia heretic, una fase ligera de recuperacion para preservar capacidades. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros del proceso; esa informacion figura como no disponible. No se declaran innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento, codigo y matematicas heredados del base Qwen2.5-32B-Instruct, aunque el autor no publica evaluaciones propias.
- Reduccion deliberada del comportamiento de rechazo: el modelo esta disenado para no declinar peticiones que el base rechazaria.
- Soporte de tool calling / function calling: heredado del base Qwen2.5-Instruct, que incluye plantilla de herramientas; no confirmado explicitamente en esta model card.
- Soporte de agentes y razonamiento multi-paso: probable por herencia del base, no verificado en la ficha.
- Capacidades multilingues: la ficha declara solo ingles, aunque el base soporta mas idiomas.
- Sin vision, sin audio y sin modo thinking explicito (Qwen2.5-Instruct no es un modelo de razonamiento con etiquetas think).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: analisis de como la abliteration afecta a la tasa de rechazo y a la calidad general, comparando respuestas con el base Qwen2.5-32B-Instruct en un banco de prompts controlado.
- Red teaming y evaluacion de robustez: uso como modelo "sin guardarrailes" para medir la eficacia de clasificadores de contenido y filtros de salida en pipelines de moderacion.
- Generacion creativa sin restricciones editoriales: escritura de ficcion con tematicas adultas o violentas donde el base rechazaria la peticion, con contexto de 32K para novelas por capitulos.
- Analisis de contenido sensible en entornos de investigacion: resumen y clasificacion de corpus con lenguaje ofensivo o material extremo, donde el rechazo del modelo base interrumpiria el pipeline.
- Experimentos de destilacion y comparacion de comportamiento: generar pares de respuestas base vs. abliterated para estudiar diferencias de estilo, longitud y utilidad.
- Prototipado de asistentes conversacionales en ingles con contexto largo (32K tokens) sobre una unica GPU de 80 GB, cuando las politicas de contenido las define la aplicacion y no el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de tasa de rechazo, y el autor no aporta comparaciones cuantitativas con el base.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 65,5 GB de pesos mas overhead de activaciones y KV cache; en la practica requiere 70-80 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 33-35 GB.
- VRAM estimada en cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 17-20 GB, con KV cache adicional segun contexto.
- GPU recomendadas: A100 80 GB o H100 80 GB para precision completa; 2x RTX 4090 24 GB o 1x RTX 4090 con cuantizacion 4 bits y contexto reducido.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizacion 4 bits y contexto moderado; no cabe en fp16 en ninguna consumer actual.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye tag text-generation-inference), llama.cpp/Ollama previa conversion a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-heretic1x-general | 32,8B densos | 32K (131K con RoPE) | Reducido (abliterated) | apache-2.0, acceso gated | Hugging Face, requiere aceptar condiciones |
| Qwen/Qwen2.5-32B-Instruct | 32,8B densos | 32K (131K con RoPE) | Alineado estandar | apache-2.0 | Hugging Face, acceso abierto |
| Qwen/Qwen2.5-72B-Instruct | 72,7B densos | 32K (131K con RoPE) | Alineado estandar | qwen (no apache-2.0) | Hugging Face, acceso abierto |
| meta-llama/Llama-3.3-70B-Instruct | 70,6B densos | 128K | Alineado estandar | Llama 3.3 Community License | Hugging Face, gated |

No se dispone de datos de rendimiento comparado para este checkpoint concreto; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La abliteration reduce el rechazo pero no elimina la capacidad del modelo de generar contenido danino; puede producir respuestas inseguras, ilegales o eticamente problematicas sin aviso.
- Riesgo elevado de alucinacion, agravado porque la fase de recuperacion de heretic puede degradar ligeramente capacidades respecto al base; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos del corpus de Qwen2.5 heredados sin mitigacion adicional; el autor no documenta evaluaciones de sesgo.
- Idioma declarado solo ingles; el rendimiento en castellano u otros idiomas no esta verificado y puede ser inferior al base.
- Licencia apache-2.0 en la etiqueta, pero el acceso es gated: es necesario aceptar condiciones en Hugging Face, y el uso comercial debe revisarse contra los terminos del repo y del modelo base.
- No apto para produccion orientada a usuarios finales sin una capa externa de moderacion y filtrado de salida.
- Uso previsto segun el autor: investigacion. No se declaran garantias de calidad ni soporte.
- El tag arxiv:2612.06691 apunta a un preprint que debe consultarse para entender la metodologia heretic 1.x antes de reutilizar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-heretic1x-general
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Preprint referenciado (heretic): https://arxiv.org/abs/2612.06691
- Documentacion de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
