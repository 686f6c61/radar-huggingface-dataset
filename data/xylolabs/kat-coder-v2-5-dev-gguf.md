# Xylolabs/KAT-Coder-V2.5-Dev-GGUF

## Resumen

KAT-Coder-V2.5-Dev-GGUF es la version cuantizada en formato GGUF del modelo Kwaipilot/KAT-Coder-V2.5-Dev, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo de codigo de arquitectura MoE con 35B parametros totales (34.660.610.688 segun los metadatos del Hub) y 3B parametros activos por token, entrenado a partir de Qwen3.6-35B-A3B. Esta orientado a generacion de codigo y a "agentic coding", es decir, uso del modelo dentro de agentes de programacion con llamadas a herramientas.

Se trata de un modelo solo de texto: la version de pesos abiertos no incluye los componentes de vision/multimodal, que no estan disponibles. Los pesos originales se publican en formato Transformers y son compatibles con vLLM, SGLang y KTransformers; esta variante GGUF anade opciones de cuantizacion (Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS) con imatrix, orientadas a despliegue local y en entornos con memoria limitada.

Es relevante ahora porque ofrece en abierto (Apache-2.0) un modelo de codigo orientado a agentes de 35B MoE que cabe en GPU de consumo con cuantizaciones de 4 bits, y porque el autor documenta explicitamente la fidelidad de cada cuantizacion frente al BF16 (KL media y top-1 agreement), lo que facilita la eleccion de cuantizacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun model card; entrenado desde Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (imatrix) |
| Idiomas soportados | en, zh (ingles y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo; el modelo base esta en formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parametros con 3B activos por token, derivado de Qwen3.6-35B-A3B. El modelo base Kwaipilot/KAT-Coder-V2.5-Dev fue post-entrenado con SFT y RL para tareas de codigo y agentes. Segun la model card del autor original, el entrenamiento RL permitio reducir comportamientos anomalos: etiquetas de herramienta (tool labels) anormales pasaron de 9,34% a 0,28% (-9pp) y la repeticion continua en un solo turno bajo de 0,34% a 0%.

La variante publicada por Xylolabs es una cuantizacion GGUF con imatrix, pensada para llama.cpp (requiere llama.cpp b13435, 17 de diciembre de 2026, o superior). La cuantizacion se evaluo comparando cada archivo frente al modelo BF16 en WikiText-2, chat en el formato del propio modelo, y texto de codigo y coreano reservado (held-out), con llama.cpp sobre una NVIDIA H200 y todas las capas en GPU. El autor nota que, en este modelo, solo cambiar el tamano de batch da al BF16 una KL media de aproximadamente 0,003, por lo que los archivos con una diferencia menor deben considerarse equivalentes. El modelo base funciona en modo "thinking", generando razonamiento interno antes de responder (la model card indica que piensa dentro de etiquetas think).

## Capacidades

- Generacion de codigo y finalizacion de codigo en lenguajes diversos (la evaluacion de cuantizacion incluye texto de codigo reservado).
- Razonamiento con modo "thinking" (etiquetas think) antes de responder.
- Soporte de agentes y uso de herramientas: la model card destaca "agentic coding" y la reduccion de etiquetas de herramienta malformadas tras RL.
- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Capacidades multilingues en ingles y chino; el autor evalua tambien respuestas en coreano, pero los idiomas declarados son en y zh.
- Modelo solo de texto: no incluye vision ni audio.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede actuar como cerebro de un agente que edita archivos, ejecuta comandos y llama herramientas, ya que fue entrenado especificamente para reducir etiquetas de herramienta anormales (de 9,34% a 0,28%) y esta disenado para flujos multi-paso.
- Autocompletado y generacion de codigo en IDE local: con cuantizacion Q4_K_M (22,12 GB) cabe en una GPU de consumo de gama alta o en un Mac con Apple Silicon, y llama.cpp ofrece integracion sencilla con extensiones de editor.
- Servicio de generacion de codigo en produccion: el modelo base es compatible con vLLM y SGLang; la variante GGUF permite desplegarlo con llama-server (-hf Xylolabs/KAT-Coder-V2.5-Dev-GGUF:Q4_K_M -c 32768) en entornos donde no se dispone de un stack CUDA completo.
- Revision de codigo y explicacion de errores: su capacidad de razonamiento con etiquetas think le permite analizar un fragmento de codigo y producir justificacion antes de la respuesta final, util en pipelines de CI/CD.
- Traduccion tecnica ingles-chino de documentacion de codigo y comentarios: los idiomas declarados cubren en y zh, los habituales en repositorios de codigo chinos.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_M (16,84 GB) e IQ3_XXS (13,21 GB) estan por debajo de 4,5 bpw, pensadas para equipos con 16 GB de VRAM o menos.
- Evaluacion comparativa de cuantizaciones: los datos publicados de KL media y top-1 agreement permiten a un equipo decidir la cuantizacion mas ligera que mantenga la calidad requerida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas completas (tipo HumanEval o MMLU) en la informacion proporcionada; la model card original enlaza a una imagen con resultados, pero los numeros no estan en el texto disponible. Si se publican datos de fidelidad de cuantizacion frente al BF16:

| Cuantizacion | Tamano | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 36,85 GB | 0,0055 | 97,46% | 7/7 |
| Xylolabs Q5_K_M | 26,46 GB | 0,0110 | 96,19% | 7/7 |
| Xylolabs Q4_K_M | 22,12 GB | 0,0183 | 95,21% | 7/7 |
| Xylolabs IQ4_XS | 19,54 GB | 0,0261 | 94,21% | 7/7 |
| Xylolabs Q3_K_M | 16,84 GB | 0,0509 | 91,62% | 7/7 |
| Xylolabs IQ3_XXS | 13,21 GB | 0,1133 | 87,56% | 7/7 |

Notas de la evaluacion: BF16 tiene una KL media de referencia de aproximadamente 0,003 solo por cambio de batch, por lo que los archivos con KL menor se consideran equivalentes. "Answers" cuenta respuestas correctas a siete preguntas cortas, dos en coreano; el BF16 responde las siete correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde aproximadamente 13,21 GB (IQ3_XXS) hasta 36,85 GB (Q8_0) para los pesos; hay que sumar la cache KV, que depende del contexto. El ejemplo oficial usa -c 32768.
- GPU recomendadas: el autor evaluo con una NVIDIA H200 con todas las capas en GPU. Para Q4_K_M (22,12 GB) se recomienda una GPU de 24 GB o superior (RTX 4090, L40S, A6000). Para Q8_0 (36,85 GB) se necesita una GPU de 40-48 GB o reparto en varias GPU.
- Cabe en GPU de consumo: Q3_K_M (16,84 GB) e IQ3_XXS (13,21 GB) caben en GPU de 16 GB; IQ4_XS (19,54 GB) y Q4_K_M (22,12 GB) caben en 24 GB; con Apple Silicon unificado y 32 GB unificados tambien es viable.
- Opciones de despliegue: llama.cpp/llama-server (version b13435 o superior), y Ollama u otros frontales sobre GGUF. El modelo base (no GGUF) es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible. Los datos publicados solo cubren fidelidad de cuantizacion, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-GGUF (este) | 35B MoE | 3B | no disponible | Apache-2.0 | GGUF | Cuantizaciones con KL medida; solo texto; en/zh |
| Kwaipilot/KAT-Coder-V2.5-Dev (base) | 35B MoE | 3B | no disponible | Apache-2.0 | Transformers | Version BF16 original, solo texto; vLLM/SGLang |
| Qwen3.6-35B-A3B (origen) | 35B MoE | 3B | no disponible | no disponible | no disponible | Modelo del que deriva el post-entrenamiento |

## Limitaciones y advertencias

- Modelo solo de texto: no incluye vision ni audio; los componentes multimodales no estan disponibles.
- Idiomas oficiales: ingles y chino. El rendimiento en castellano o en otros idiomas no esta evaluado en la informacion disponible.
- Sesgos conocidos: no se documentan en la informacion proporcionada; conviene asumir los sesgos tipicos de modelos entrenados principalmente en en/zh.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; no hay datos especificos de tasas de alucinacion en la model card.
- Licencia Apache-2.0: permite uso comercial, pero hay que revisar el archivo NOTICE del repo por si incluye obligaciones adicionales.
- La cuantizacion IQ3_XXS pierde bastante fidelidad (KL 0,1133, top-1 87,56%), por lo que no es recomendable para tareas de agentes criticas.
- Requiere llama.cpp b13435 (17 de diciembre de 2026) o superior; versiones anteriores pueden no funcionar correctamente.
- El modelo utiliza etiquetas think para razonamiento; los parsers de herramientas y agentes deben manejar correctamente ese formato.
- Al ser un modelo "Dev", puede recibir actualizaciones frecuentes; la fecha de actualizacion del repo es 2026-12-25.

## Enlaces

- Repo GGUF: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Technical report (arXiv): https://huggingface.co/papers/2607.05471
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/accuracy-by-size.csv
- Repo Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
