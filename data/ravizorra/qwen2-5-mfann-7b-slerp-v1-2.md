# Ravizorra/qwen2.5-MFANN-7b-SLERP-V1.2

## Resumen

`qwen2.5-MFANN-7b-SLERP-V1.2` es un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) obtenido mediante la fusion (merge) de dos modelos derivados de la familia Qwen2.5: `huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated` y `netcat420/qwen2.5-MFANN-7b-v1.1`. Lo publica el usuario Ravizorra en Hugging Face bajo licencia Apache 2.0, con fecha de creacion 18 de diciembre de 2026.

La fusion se ha realizado con mergekit en modo SLERP (spherical linear interpolation), combinando ambos modelos capa por capa en el rango [0, 28] con pesos variables segun el tipo de tensor: el bloque de atencion (`self_attn`) recibe pesos interpolados de 0 a 1, el bloque MLP recibe los pesos inversos (1 a 0) y el resto de tensores usa un valor fijo de 0,5. El resultado es un checkpoint en formato safetensors y `float16` de aproximadamente 15,2 GB.

El interes practico del modelo reside en que combina dos linajes complementarios: la base coder instructiva de Qwen2.5 (orientada a generacion de codigo y seguimiento de instrucciones) con la variante MFANN, que introduce modificaciones en el comportamiento de atencion y en el estilo de respuesta. Al ser un merge no oficial, no dispone de model card detallada, evaluacion de benchmarks ni garantias de calidad por parte del autor original de Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fusion SLERP de dos checkpoints Qwen2.5 de 7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del linaje Qwen2.5; el autor no la documenta) |
| Tipos de cuantizacion | no disponible en el repo (pesos en float16; cuantizable a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | no disponibles (el autor no los declara; Qwen2.5 base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una fusion de pesos (weight merge) de dos checkpoints de 7B derivados de Qwen2.5. El primer componente, `huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated`, es una variante abliterated del Qwen2.5-Coder-7B-Instruct, es decir, con la direccion de rechazo eliminada del espacio de activaciones para reducir las negativas del modelo. El segundo, `netcat420/qwen2.5-MFANN-7b-v1.1`, es una modificacion comunitaria del Qwen2.5-7B que introduce cambios en el mecanismo de atencion (MFANN, segun la nomenclatura del autor) orientados a mejorar el modelado de contexto largo o el flujo de informacion entre tokens.

La fusion SLERP se aplica sobre las capas 0 a 28 de ambos modelos, con una interpolacion esferica cuya mezcla varia segun el tensor: en `self_attn` el peso `t` recorre [0, 0.5, 0.3, 0.7, 1] y en `mlp` recorre el valor complementario [1, 0.5, 0.7, 0.3, 0]. Esto significa que las capas tempranas y tardias favorecen a uno u otro modelo de forma asimetrica, mientras que las capas intermedias mezclan ambos al 50%. No se ha realizado entrenamiento adicional, RLHF, DPO ni ajuste fino tras la fusion; el conocimiento y las capacidades provienen integramente de los checkpoints de origen.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en formato chat (heredado de Qwen2.5-Coder-7B-Instruct).
- Generacion y revision de codigo en multiples lenguajes de programacion, con enfasis en el linaje Coder.
- Razonamiento de varios pasos y resolucion de problemas tecnicos.
- Soporte de tool calling y function calling (capacidad heredada de Qwen2.5-Instruct, no verificada en este merge concreto).
- Capacidades multilingues (heredadas del Qwen2.5 base; el autor no declara lista de idiomas).
- Comportamiento abliterated: menor tasa de rechazo ante peticiones que el modelo original rechazaria, a costa de posibles degradaciones de calidad y seguridad.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Generacion de codigo asistida en entornos de desarrollo: el linaje Qwen2.5-Coder permite autocompletar funciones, generar tests y traducir codigo entre lenguajes; el merge anade el estilo de respuesta del segundo modelo, util como asistente de programacion en IDE.
- Revision y refactorizacion de codigo en pipelines de CI: el modelo puede analizar diffs, sugerir mejoras y detectar patrones problematicos, integrándose mediante API local (vLLM, llama.cpp) en flujos automatizados.
- Atencion al cliente tecnica: conversaciones multi-turno sobre documentacion, errores y configuracion, aprovechando la ventana de contexto heredada de Qwen2.5 (no documentada en esta ficha).
- Generacion de documentacion tecnica: redaccion de README, comentarios de codigo y guias de integracion a partir de fragmentos de codigo o especificaciones.
- Asistente de analisis de datos: generacion de consultas SQL, scripts de procesamiento y explicaciones de resultados, con capacidad de razonamiento multi-paso.
- Prototipado de agentes con tool calling: uso como LLM base en agentes que invocan funciones externas (APIs, calculadoras, buscadores) en entornos de investigacion donde el comportamiento abliterated sea aceptable.
- Experimentacion academica sobre merges de modelos: el checkpoint sirve como caso de estudio reproducible de fusion SLERP con pesos por tipo de tensor, gracias a la configuracion YAML publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto en la model card, y al tratarse de un merge comunitario sin validacion no existen cifras oficiales que se puedan citar sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia en `float16`: aproximadamente 15,2 GB solo para los pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 18-20 GB de VRAM para contexto moderado.
- En cuantizacion de 8 bits (int8/FP8): alrededor de 8 GB de VRAM; en 4 bits (GGUF Q4_K_M, AWQ o GPTQ): aproximadamente 4-5 GB.
- GPU recomendadas para `float16`: NVIDIA A100 (40/80 GB), H100, L40S, RTX 6000 Ada o RTX 4090 (24 GB, con margen ajustado).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en `float16` con contexto moderado, y en GPUs de 8-12 GB (RTX 3070, RTX 4060 Ti, RTX 3080) usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para `float16`/FP8 en servidor; llama.cpp, Ollama y LM Studio para cuantizaciones GGUF en local; transformers con `device_map="auto"` para prototipado.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-MFANN-7b-SLERP-V1.2 | 7,6B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| Qwen2.5-Coder-7B-Instruct (Alibaba) | 7,6B | 32.768 tokens (segun documentacion oficial de Qwen2.5) | benchmarks oficiales publicados por Alibaba | Apache 2.0 | Hugging Face, ampliamente usado |
| huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated | 7,6B | heredado de Qwen2.5 | sin benchmarks oficiales propios | Apache 2.0 | Hugging Face |
| netcat420/qwen2.5-MFANN-7b-v1.1 | 7,6B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo fusionado no aporta cifras de rendimiento verificables frente al Qwen2.5-Coder-7B-Instruct oficial, que es la referencia robusta de la misma categoria con evaluaciones publicadas. El valor diferencial del merge es la combinacion de comportamiento abliterated con la modificacion MFANN, no una mejora demostrada de metricas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el merge preserve las capacidades del Qwen2.5-Coder original; las fusiones SLERP pueden degradar el rendimiento en tareas especificas.
- Comportamiento abliterated: el componente `huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated` reduce los rechazos, lo que implica mayor riesgo de generar contenido inapropiado o de cumplir peticiones daninas; no es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de 7B, agravado por la falta de evaluacion del merge.
- Longitud de contexto no documentada: aunque el linaje Qwen2.5 soporta ventanas largas, el autor no confirma que la fusion las preserve; conviene validar empiricamente antes de usarlo en produccion con contextos extensos.
- Idiomas no declarados: no hay lista oficial de idiomas soportados en esta ficha; el multilingueismo se asume por herencia del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los componentes de origen (ambos Apache 2.0) no impongan restricciones adicionales; el comportamiento abliterated puede entrar en conflicto con politicas de uso responsable.
- Repositorio con 0 descargas y 1 like: no hay senales de adopcion ni de validacion por parte de la comunidad; el checkpoint debe tratarse como experimental.
- Sin model card tecnica detallada: no se documentan datos de entrenamiento, tokenizador, configuracion de chat template ni parametros de generacion recomendados.

## Enlaces

- Hugging Face: https://huggingface.co/Ravizorra/qwen2.5-MFANN-7b-SLERP-V1.2
- Modelo de origen 1: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
- Modelo de origen 2: https://huggingface.co/netcat420/qwen2.5-MFANN-7b-v1.1
- Herramienta de fusion: https://github.com/cg123/mergekit
- Repositorio oficial de Qwen2.5 (referencia del linaje base): https://github.com/QwenLM/Qwen2.5
