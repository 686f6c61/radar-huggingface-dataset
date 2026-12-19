# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi es un empaquetado cuantizado del modelo Mistral 5 Flash Preview (mixture-of-experts de 422,1B parametros totales y 24,1B activos) publicado por Xylolabs, orientado a su ejecucion en Macs Apple Silicon de 256 GB. Conserva intactos los expertos enrutados en MXFP4 nativo del checkpoint original, ademas del drafter MTP (multi-token prediction) y la torre de vision Pixtral de 30 capas, lo que permite servir el modelo con la herramienta `sushi` (v1.11 o superior) en macOS 26.2 o posterior.

El modelo base, desarrollado por Mistral AI en pretraining conjunto con NVIDIA dentro de la Nemotron Coalition, esta disenado para cargas agenticas y de programacion de nivel frontera, con una ventana de contexto de 1M de tokens, entrada multimodal (texto e imagen) y tres niveles de esfuerzo de razonamiento (low, high y max). La variante Sushi es relevante porque hace viable en hardware de escritorio con memoria unificada un modelo que, en su formato original, requiere configuraciones de 8xH100, 4xH200 o 2xB200.

El pack ocupa 193,01 GB en total (192,95 GB en pesos safetensors, 179,70 GiB), una reduccion sustancial frente a los cientos de GB que ocuparia el checkpoint BF16 completo, con una degradacion medida muy baja respecto al original: KL de 0,004433 en WikiText-2 y 0,002126 en chat, con un 97,45% y 98,28% de coincidencia top-1 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia NemoChonk / Mistral 5), con torre de vision Pixtral de 30 capas y drafter MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (formato Sushi); variantes adicionales publicadas: GGUF, NVFP4, MLX 4-bit, MLX 3-bit, MLX 2-bit, Strata y Sushi-STQ-2.0bpw |
| Idiomas soportados | no disponible (la model card del pack no lista idiomas; las evaluaciones mencionan texto en ingles y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (pack Sushi de 192,95 GB / 179,70 GiB; 193,01 GB el pack completo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts de 422,1B parametros totales y 24,1B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. El tokenizador es `n4-v6`, con un vocabulario de aproximadamente 262k tokens. La entrada es multimodal (texto e imagen) y la salida es solo texto, con una torre de vision Pixtral de 30 capas. El modelo incorpora un drafter MTP (multi-token prediction) para decodificacion especulativa, que el pack Sushi conserva junto con los expertos enrutados en MXFP4 nativo.

La cuantizacion de Xylolabs no recorta los expertos enrutados: mantiene el formato MXFP4 original y poda o reempaqueta el resto de pesos para encajar en 256 GB de memoria unificada. Las mediciones de fidelidad se realizaron en NVIDIA H200 comparando contra el checkpoint upstream MXFP4 + BF16 en WikiText-2, en el chat de Mistral v15 y en texto held-out en ingles y coreano, con ventanas de 512 tokens y 12 prompts greedy. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables por peticion: low, high (por defecto) y max.
- Programacion y tareas agenticas, con fortaleza declarada en uso de herramientas multi-paso y tareas de horizonte largo.
- Entrada multimodal: texto e imagen como entrada, texto como salida (torre de vision Pixtral de 30 capas).
- Ventana de contexto de 1M de tokens, apta para documentos extensos y sesiones agenticas prolongadas.
- Decodificacion especulativa mediante drafter MTP incluido en el pack.
- Soporte de tool calling y function calling orientado a flujos agenticos.
- Capacidades multilingues: no disponibles de forma detallada en la informacion proporcionada (las evaluaciones citan ingles y coreano).
- Etiquetas think para modos de razonamiento extenso, controladas mediante el parametro de esfuerzo de razonamiento.

## Casos de uso

- Copiloto de programacion en produccion: el modelo puede integrarse en IDE y pipelines de CI/CD para generar parches, revisar codigo y resolver tareas multi-paso, aprovechando su fortaleza declarada en cargas de codigo y su soporte de tool calling.
- Flujos agenticos de horizonte largo: con 1M de tokens de contexto y esfuerzo de razonamiento max, puede mantener sesiones agenticas extensas con multiples llamadas a herramientas sin perder el hilo de la tarea.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y entrada de imagen permite procesar informes, contratos o documentacion tecnica con figuras y tablas en una sola pasada.
- Asistentes de atencion al cliente multi-turno: el modelo gestiona conversaciones largas con contexto persistente y puede invocar herramientas internas (consultas a CRM, estado de pedidos) mediante function calling.
- Automatizacion de tareas de investigacion: descomposicion de preguntas complejas en pasos, busqueda y sintesis de resultados con el nivel de esfuerzo max para maximizar la precision.
- Despliegue local en estaciones de trabajo Apple Silicon: gracias al pack Sushi de 193 GB, un Mac de 256 GB puede servir el modelo con `sushi serve`, habilitando prototipado y evaluacion sin infraestructura de datacenter.
- Generacion aumentada por recuperacion (RAG) sobre corpus muy grandes: la ventana de 1M tokens reduce la necesidad de troceado agresivo en dominios con documentos largos.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion Sushi frente al checkpoint upstream MXFP4 + BF16, medida en NVIDIA H200 (ventanas de 512 tokens, 12 prompts greedy):

| Metrica | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Sushi (192,95 GB) | 0,004433 | 97,45% | 0,002126 | 98,28% | 0,005091 | 97,74% | 12/12 |

La model card del modelo base menciona comparativas en Artificial Analysis Intelligence Index v5.0.2 frente a DeepSeek V4.1 Flash 1214, pero los valores numericos no estan completos en la informacion proporcionada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo base ni para el pack Sushi.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 193,01 GB de pack completo (192,95 GB de pesos safetensors, 179,70 GiB); requiere un Mac Apple Silicon de 256 GB de memoria unificada para el formato Sushi.
- GPU recomendadas para el modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300 segun la model card de Mistral.
- Consumer GPU: el pack Sushi no cabe en GPUs de consumo (24 GB o 48 GB); las variantes GGUF, MLX 2-bit/3-bit/4-bit y Sushi-STQ-2.0bpw estan pensadas para reducir el requisito, aunque no se dispone de cifras exactas de memoria para cada una en la informacion proporcionada.
- Opciones de despliegue: `sushi` v1.11+ en Apple Silicon con macOS 26.2 o posterior; para el modelo base, los formatos habituales de servidores de inferencia (no se detallan en la informacion disponible); variantes GGUF y MLX para llama.cpp y MLX respectivamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi (Xylolabs) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pack de 193 GB para Apple Silicon |
| Mistral 5 Flash Preview (original) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, requiere 8xH100 o equivalente |
| DeepSeek V4.1 Flash 1214 | 552B (activos no disponibles) | no disponible | no disponible | citado en la model card del modelo base |

No se dispone de datos de rendimiento comparativos completos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card recomienda descomponer tareas y definir explicitamente las herramientas en flujos agenticos.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de atribucion (archivo NOTICE) y puede restringir usos comerciales; es necesario revisar LICENSE.md antes de desplegar en produccion.
- El pack Sushi esta atado a Apple Silicon con macOS 26.2 o posterior y a la herramienta `sushi` v1.11+; no es un formato portable a GPUs NVIDIA sin conversion.
- Los idiomas soportados no estan documentados en la informacion disponible; las evaluaciones solo cubren ingles y coreano.
- La cuantizacion introduce una degradacion medible aunque pequena (KL de hasta 0,005091 en texto held-out); en tareas sensibles a la precision conviene validar contra el checkpoint original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia del pack.

## Enlaces

- Pack Sushi en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Variante Sushi-STQ-2.0bpw: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Repositorio de la herramienta sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
