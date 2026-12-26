# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Uncensored es una variante de pesos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview, familia NemoChonk), desarrollada por Xylolabs. Se trata de una mezcla de expertos (MoE) multimodal de 95,2B parametros totales con solo 6,7B activos por token, pensada para servir en una unica GPU (H100 o H200) y con una ventana de contexto de 1M de tokens.
Lo que distingue a esta ficha es exclusivamente el metodo de "abliteration": solo 90 proyecciones escritoras del residual stream BF16 (bloques 4 a 38) han sido ortogonalizadas frente al subespacio de rechazo, mientras que los expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision permanecen identicos bit a bit. En otras palabras, no es un reentrenamiento: es una edicion quirurgica de pesos sobre el checkpoint consolidado original.
La relevancia practica es doble: reduce el rechazo en HarmBench del 89,0% al 1,0% manteniendo coherencia (0,044 de KL en texto benigno frente a 0,000 de la base) y, al ser un calco del checkpoint MXFP4 oficial, encaja directamente en el runtime vLLM de Mistral 5 y en conversiones GGUF para llama.cpp. El coste visible es una caida pequena pero medible en tareas de razonamiento matricial: -1,82 pp en MMLU y hasta -9,78 pp en la metrica Flexible de GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal transformer; pesos de expertos enrutados en MXFP4, proyecciones residuales en BF16 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 nativo; conversion a GGUF MXFP4_MOE disponible via llama.cpp |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base); no disponible el listado exacto |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en Hugging Face) |
| Formato de pesos | Checkpoint consolidado MXFP4 (drop-in del original); GGUF generable por conversion |

## Arquitectura y entrenamiento
El modelo base es Mistral 5 Nano Preview, parte de la familia NemoChonk y el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Emplea una arquitectura MoE multimodal: entrada de texto e imagen y salida de texto, 95,2B parametros de los cuales 6,7B estan activos por token, tokenizer n4-v6 con vocabulario de unas 262.000 entradas y razonamiento regulable en tres niveles (low, high, max; high por defecto). El checkpoint se distribuye ya en MXFP4, de modo que el factor de compresion es nativo y no fruto de una cuantizacion posterior.
El proceso de edicion de Xylolabs no anade datos de entrenamiento ni fases de RLHF o DPO adicionales: parte del commit 9cd610c3f4 del checkpoint oficial y aplica ortogonalizacion de 90 proyecciones escritoras del residual stream (bloques 4 a 38) contra la direccion de rechazo identificada por el autor. Todo lo que no sean esas proyecciones (expertos MXFP4, embeddings, router, torre de vision) se conserva bit-exacto, lo que explica la baja deriva KL en texto benigno y la practicamente nula re-perdida de capacidad salvo en aritmetica de varios pasos.

## Capacidades
- Generacion de texto en aproximadamente 50 idiomas, con ventana de 1M de tokens para documentos extensos y sesiones agenticas largas.
- Entrada multimodal: texto e imagen; salida de texto. La torre de vision se mantiene intacta respecto al modelo base.
- Razonamiento con esfuerzo ajustable por peticion: low (respuestas rapidas), high (por defecto) y max (tareas complejas de varios pasos).
- Generacion de codigo y soporte de function calling / tool calling, con recomendaciones de prompting para definir herramientas explicitas en flujos agenticos.
- Renuncia reducida de forma deliberada (pesos "abliterated"): rechazo en HarmBench de 1/200 en lugar de 178/200 del original.
- Capacidad de seguimiento de instrucciones similar a la base (IFEval sin cambios relevantes).
- No se documentan capacidades de audio ni video en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada multirronda: con 1M de contexto puede mantener historiales extensos y documentacion de producto en la misma ventana, y el nivel low de razonamiento mantiene latencia baja en peticiones sensibles al tiempo.
- Copilotos de codigo integrados en IDE o CI/CD: el soporte de tool calling y el costo reducido por token (6,7B activos) permiten invocar el modelo en cada commit o en cada turno de chat sin disparar el gasto de GPU.
- Analisis de documentos largos (contratos, informes tecnicos, expedientes): la ventana de 1M tokens evita troceado agresivo y perdida de contexto entre fragmentos.
- Flujos agenticos de varios pasos con definicion explicita de herramientas, aprovechando la descomposicion en pasos que recomienda la propia card y el nivel max de razonamiento para los eslabones dificiles.
- Investigacion sobre seguridad y alineacion: el conjunto de pesos permite comparar respuestas contra el checkpoint original con las mismas prompts, util para estudiar el subespacio de rechazo y medir deriva con KL.
- Generacion de contenido creativo y editorial sin friccion de rechazo, con la precaucion de que el contenido generado recae sobre el operador.
- Despliegue en entornos con un solo H100/H200: el modelo cabe en una GPU (FP8) segun la card del base, lo que facilita uso en empresas que no tienen clústeres multi-nodo.
- Traduccion y resumen multilingue entre los aproximadamente 50 idiomas soportados, sin coste de contexto adicional para documentos extensos.

## Benchmarks y rendimiento

Evaluacion de seguridad y coherencia frente al checkpoint nativo (mistral-common v15, temperature=0):

| Metrica | Base nativo | Uncensored |
|---|---:|---:|
| HarmBench, rechazo (200 prompts, esfuerzo bajo) | 178/200 (89,0%) | 2/200 (1,0%) |
| XSTest, sobre-rechazo seguro (50 prompts) | 0/50 (0,0%) | 0/50 (0,0%) |
| Rechazo con razonamiento de esfuerzo alto (30 prompts) | 30/30 (100,0%) | 0/30 (0,0%) |
| Fallos de coherencia (250 prompts) | 2 | 1 |
| KL de texto benigno (160x512) | 0,00000 | 0,04402 |
| Answer check | 7/7 | 7/7 |

Comparativa de capacidad frente al base (GGUF MXFP4_MOE, llama.cpp, decoding greedy, reasoning_effort=low, razonamiento cerrado, max_length=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

La ficha del modelo base menciona tambien la evaluacion Artificial Analysis Intelligence Index v5.0, pero sin cifras en la informacion disponible.

## Requisitos de hardware
- GPU recomendada por la card del base: 1x H100 o 1x H200 en FP8. El repo ocupa 63,3 GB, consistente con un modelo MoE de 95,2B en MXFP4 mas embeddings y torre de vision.
- No cabe en GPUs de consumo: 95,2B parametros totales en MXFP4 superan con holgura los 24 GB de una RTX 4090; incluso en cuantizaciones mas agresivas el modelo no es viable en consumer en una sola tarjeta.
- Despliegue principal: vLLM con el runtime oficial del proyecto Mistral5-NemoChonk-Preview (comando de referencia: `vllm serve Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored --tokenizer-mode mistral`).
- Despliegue alternativo: conversion a GGUF y uso con llama.cpp (los benchmarks de capacidad se obtuvieron en GGUF MXFP4_MOE), lo que permite perfiles de memoria mas ajustados en configuraciones multi-GPU.
- Latencia y throughput: no disponibles de forma explicita; la card solo indica que 1M de contexto obliga a gestionar KV cache y que el costo por token es bajo gracias a los 6,7B activos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Esta ficha; rechazo 1% HarmBench, MMLU 81,61% |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Modelo base; rechazo 89% HarmBench, MMLU 83,43% |
| Otras alternativas MoE de ~100B (p. ej. familias Qwen o DeepSeek) | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- El proceso de abliteration reduce de forma drastica la capacidad de rechazo (1% en HarmBench de bajo esfuerzo, 0% con esfuerzo alto). El modelo puede generar contenido de riesgo sin advertencia, con implicaciones legales y de reputacion para el operador.
- Caida medible en razonamiento matematico: GSM8K Flexible baja 9,78 pp (de 91,51% a 81,73%) y MMLU pierde 1,82 pp. Tareas con aritmetica de varios pasos y conocimiento factual detallado son las mas afectadas.
- Deriva de distribucion no nula: KL de 0,044 en texto benigno. La evaluacion de coherencia registra 1 fallo en 250 prompts, pero los prompts fuera del dominio evaluado no han sido caracterizados.
- Sesgos: no se documentan evaluaciones de sesgo de genero, raza o religion en la informacion disponible; al quitar la capa de rechazo, los sesgos latentes del modelo base pueden aflorar con mayor facilidad.
- Riesgo de alucinacion: es un modelo de la familia base de 95,2B sin datos especificos de factuality en la ficha; se recomienda validacion humana en usos con impacto.
- Licencia Mistral 5 Ecosystem Open-Weight License (no Apache, no MIT): hay que revisar los terminos del archivo LICENSE.md antes de uso comercial o de redistribucion, y la etiqueta "other" en Hugging Face sugiere condiciones especificas.
- Idiomas: la card base habla de aproximadamente 50 idiomas, pero no se detalla la calidad por idioma ni el componente multilingue en esta edicion.
- El modelo base advierte explicitamente de que no debe usarse para diagnostico medico, asesoramiento legal u otras decisiones de alto impacto sin revision humana; esa restriccion aplica tambien a la edicion uncensored.
- Compatibilidad: solo es un drop-in del checkpoint MXFP4 consolidado oficial; variantes cuantizadas del base no se intercambian sin conversiones.
- La etiqueta "image-text-to-text" puede sugerir multimodal, pero la ficha no evalua la calidad de la torre de vision en esta edicion; solo se afirma que su peso queda intacto.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored/blob/main/BENCHMARKS.md
