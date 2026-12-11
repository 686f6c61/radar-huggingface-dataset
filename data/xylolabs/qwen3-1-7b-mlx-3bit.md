# Xylolabs/Qwen3-1.7B-MLX-3bit

## Resumen

Qwen3-1.7B-MLX-3bit es una cuantizacion a 3 bits del modelo Qwen3-1.7B de Alibaba Qwen, realizada por Xylolabs mediante una tecnica propia de Full-Hessian Block-OBS combinada con GPTQ intra-bloque, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un transformer causal denso de 1.700 millones de parametros (1.400 millones sin embeddings), 28 capas y una ventana de contexto de 32.768 tokens, publicado bajo licencia Apache 2.0.

La relevancia de esta variante radica en su reduccion de tamano: el repositorio ocupa 0,8 GB y el fichero de pesos ronda los 0,749 GB, lo que permite ejecutar un modelo de la familia Qwen3 en equipos con memoria unificada limitada (MacBook Air, Mac mini) sin salir del ecosistema MLX. El precio a pagar es una perdida notable de fidelidad respecto al modelo BF16: el KL medio en WikiText-2 sube a 0,38 y la coincidencia top-1 baja al 74,5 %, muy lejos del 97 % que mantiene la variante de 8 bits del mismo autor.

Se trata, por tanto, de una opcion orientada a escenarios con restricciones severas de memoria y no a produccion de alta calidad. La model card documenta explicitamente esta orientacion ("below 4.5 bits per weight: for memory-limited use") y proporciona metricas comparativas frente a las cuantizaciones de 4, 6 y 8 bits del mismo autor, lo que facilita la eleccion segun el presupuesto de memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 28 capas, GQA con 16 cabezas Q y 8 KV |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit affine con group_size variable (64 en atencion, 128 en MLP), embeddings y lm_head atados a 4-bit, RMSNorm en BF16 |
| Idiomas soportados | no disponible en la model card de la cuantizacion; el modelo base Qwen3 declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer causal denso con 28 capas, atencion con query-key normalization y GQA (16 cabezas de query, 8 de key/value), 1.400 millones de parametros no-embedding y un vocabulario multilingue. El modelo base fue entrenado por Qwen en dos fases (pretraining y post-training) e incorpora un modo de razonamiento explicito con etiquetas think que puede activarse o desactivarse dentro del mismo modelo. La model card original no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica de esta ficha no esta en el modelo base sino en el proceso de cuantizacion: Xylolabs aplica una reconstruccion OBS (Optimal Brain Surgeon) de dos pasadas con Hessiano completo, combinada con GPTQ dentro de cada bloque, para minimizar el error de reconstruccion capa a capa. El resultado es un mapa de precision mixto: proyecciones de atencion a 3 bits con grupo de 64, proyecciones MLP a 3 bits con grupo de 128, embeddings y lm_head atados a 4 bits con grupo de 128, y todos los pesos de normalizacion (RMSNorm, q_norm, k_norm) mantenidos en BF16. Esta asignacion busca proteger las capas mas sensibles a la cuantizacion agresiva.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento explicito mediante etiquetas think, con conmutacion entre modo pensamiento y modo directo.
- Razonamiento matematico y generacion de codigo, capacidades destacadas por Qwen en la familia Qwen3.
- Soporte de tool calling y function calling, orientado a integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, segun la documentacion del modelo base.
- Instrucciones multilingues y traduccion en mas de 100 idiomas (heredado del base; la cuantizacion a 3 bits puede degradar idiomas de bajos recursos).
- Alineacion con preferencias humanas para escritura creativa y role-play, segun Qwen.
- Ejecucion local en Apple Silicon mediante la libreria MLX y `mlx_lm`.

## Casos de uso

- Prototipado rapido en portatiles Apple: cargar el modelo con `mlx_lm.generate` en un MacBook con 8-16 GB de memoria unificada para probar prompts y flujos conversacionales sin depender de la nube, gracias a los 0,749 GB de pesos.
- Asistentes de escritura offline: generar borradores, resumenes y reescrituras en aplicaciones de escritorio para macOS donde la privacidad impide enviar texto a un servicio externo; el contexto de 32.768 tokens permite procesar documentos de varias paginas.
- Clasificacion y extraccion de informacion en local: procesar lotes de correos o tickets y extraer campos estructurados mediante prompts, aceptando la perdida de precision del 3-bit a cambio de no requerir GPU dedicada.
- Chatbot de demo y ensenanza: desplegar un asistente conversacional en talleres o cursos sobre MLX y cuantizacion, mostrando en vivo el intercambio entre tamano, velocidad y calidad frente a las variantes de 4, 6 y 8 bits.
- Generacion de codigo asistida en entornos con recursos limitados: usar el modelo para autocompletar funciones o explicar fragmentos en un IDE, apoyandose en el soporte de tool calling del base para integraciones ligeras.
- Traduccion y procesamiento multilingue de baja criticidad: tareas de traduccion informal o normalizacion de texto donde un error ocasional es tolerable y prima la ejecucion local sin coste por token.
- Experimentacion con cuantizacion: servir como referencia practica para investigadores que comparan tecnicas de cuantizacion (OBS, GPTQ) midiendo KL y top-1 frente al BF16 en sus propios conjuntos de datos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad respecto al modelo BF16 de referencia en PyTorch, medidas sobre WikiText-2 (80x512), chat en texto plano (39x512) y prosa reservada (40x512). El "answer check" es una prueba codiciosa con `mlx-lm` donde el BF16 obtiene 6/7.

| Cuantizacion | Tamano (GB) | KL WikiText-2 | top-1 | KL chat | top-1 | KL reservado | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52 % | 0,350496 | 76,42 % | 0,388331 | 72,34 % | 6/7 |
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87 % | 0,085936 | 87,73 % | 0,095957 | 85,58 % | 6/7 |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69 % | 0,005041 | 96,99 % | 0,006148 | 96,39 % | 6/7 |
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16 % | 0,002889 | 97,57 % | 0,003697 | 97,17 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; las cifras anteriores miden fidelidad de distribucion, no calidad de tarea.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 0,75 GB solo para pesos en 3-bit; con overhead de runtime MLX y cache KV para 32.768 tokens conviene reservar 2-4 GB adicionales.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); la libreria MLX no esta pensada para GPU NVIDIA.
- Cabe en GPU consumer Apple: si, en cualquier Mac con 8 GB o mas de memoria unificada; en Macs de 16 GB se puede combinar con otras aplicaciones.
- Despliegue: `mlx_lm.generate` o `mlx_lm.server` para una API local estilo OpenAI; tambien es posible cargarlo desde Python con la libreria MLX. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip y del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-3bit | 1,7 B | 32.768 | MLX safetensors 3-bit | Apache 2.0 | 0,749 GB; top-1 74,5 %; orientado a memoria limitada |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7 B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | 0,990 GB; top-1 85,9 %; mejor equilibrio calidad/tamano |
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7 B | 32.768 | MLX safetensors 8-bit | Apache 2.0 | 1,828 GB; top-1 97,2 %; practicamente indistinguible del BF16 |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere ~3,4 GB en BF16 |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma significativa: KL medio de 0,38 y top-1 del 74,5 % en WikiText-2, frente al 97 % de la variante de 8 bits. No es recomendable para tareas que exijan respuestas exactas o razonamiento fino.
- Mayor riesgo de alucinacion y de repeticiones sin fin en comparacion con el modelo base; la model card original recomienda `presence_penalty` de 1,5 para mitigar bucles.
- El rendimiento multilingue puede degradarse de forma desigual; los idiomas de bajos recursos son los mas expuestos al error de cuantizacion.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de las metricas declaradas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar por su cuenta el cumplimiento de las condiciones del modelo base Qwen3 y de las dependencias de MLX.
- No se documentan sesgos especificos de esta cuantizacion; los sesgos del modelo base (derivados de sus datos de entrenamiento) se mantienen y pueden amplificarse por el error de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
