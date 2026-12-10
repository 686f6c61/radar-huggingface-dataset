# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje multimodal (image-text-to-text) con arquitectura Mixture-of-Experts (MoE) desarrollado por inclusionAI. Esta ficha describe la version cuantizada en formato GGUF publicada por Xylolabs, pensada para su ejecucion con llama.cpp sobre CUDA, Metal o CPU. El modelo base cuenta con aproximadamente 127.500 millones de parametros totales, lo que lo situa en la categoria de modelos densos grandes, aunque su naturaleza MoE implica que solo una fraccion de esos parametros se activa por token.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de esa escala en hardware que no dispone de 250 GB de VRAM: mediante cuantizaciones agresivas (desde Q8_0 de 135,6 GB hasta Q2_K de 45,9 GB) y tecnicas de offload de pesos de expertos a RAM del sistema, el modelo puede correr en configuraciones como una unica H100 de 80 GB, un Mac Studio con memoria unificada o incluso combinaciones de GPU consumer de 24 GB con memoria del sistema. La ventana de contexto alcanza los 256K tokens en configuraciones con memoria suficiente.

El modelo esta licenciado bajo MIT, lo que facilita su uso comercial, y soporta los idiomas ingles y chino. Su pipeline multimodal (image-text-to-text) y la inclusion de un proyector de vision en F16 (mmproj) lo habilitan para tareas que combinan imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, multimodal (image-text-to-text) |
| Parametros totales | 127.486.405.600 (aprox. 127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware; 32K en configuraciones con offload de 24-48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj en F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE), segun indican las etiquetas del repositorio. La publicacion GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base inclusionAI/Ling-3.2-air, que no se ha incluido en la informacion proporcionada. Tampoco se especifica el numero de expertos, el mecanismo de routing ni el ratio de activacion por token.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion realizado por Xylolabs, que emplea tecnicas como Full-Hessian Block-OBS e Intra-Block GPTQ, ademas de una imatrix con asignacion Pareto de 2,52 millones de tokens. Segun la model card, estas tecnicas mejoran la fidelidad de las cuantizaciones respecto a los pesos originales en BF16, con divergencias KL medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out. La cuantizacion Q8_0 alcanza un top-1 de concordancia del 95,93% en WikiText-2, mientras que Q4_K_M mantiene un 92,78%. El modelo requiere llama.cpp build b11156 o superior.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text) mediante el proyector de vision mmproj en F16.
- Razonamiento y generacion de codigo: no se detalla en la informacion disponible el rendimiento especifico en estas tareas.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Contexto largo de hasta 256K tokens en configuraciones con memoria suficiente.
- No se menciona modo de razonamiento explicito (thinking mode), soporte de audio ni otras modalidades adicionales.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imagenes junto con texto y mantener conversaciones multi-turno, aprovechando el proyector de vision y la ventana de contexto de hasta 256K tokens para conservar historial extenso.
- Analisis de documentos con imagenes: en escenarios donde se combinan capturas, diagramas o figuras con texto explicativo, el pipeline image-text-to-text permite extraer y razonar sobre el contenido visual junto al textual.
- Despliegue en hardware con memoria unificada: en un Mac Studio M5 Ultra con 256 GB o 512 GB de memoria unificada se puede ejecutar la cuantizacion Q8_0 (135,6 GB) con contexto de 256K, lo que resulta adecuado para equipos de desarrollo sin acceso a clusters de GPU.
- Inferencia en una unica GPU de 80 GB: con una H100 se puede ejecutar Q3_K_M (61,5 GB) y mantener 256K de contexto, util para servicios de inferencia con requisitos de contexto largo y presupuesto de VRAM acotado.
- Offload a RAM del sistema en GPUs consumer: en una RTX 4090 o RTX 3090 de 24 GB se puede usar el modo offload con `--n-cpu-moe 43`, manteniendo los pesos de expertos en RAM del sistema y 32K de contexto, lo que permite prototipado local de un modelo de 127,5 mil millones de parametros.
- Procesamiento por lotes en servidores con B200 o B300: con 192 GB o 288 GB de memoria HBM se ejecuta Q8_0 con contexto de 256K, adecuado para tareas de generacion y analisis multimodal de alta fidelidad donde la precision de la cuantizacion es prioritaria.
- Investigacion y evaluacion de cuantizaciones: el repositorio incluye metricas de divergencia KL y top-1 por cuantizacion, lo que lo convierte en un punto de referencia para estudiar el impacto de distintas tecnicas de cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a los pesos originales en BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 97,59 GB | 0,020138 | 94,85% | 0,025993 | 95,02% | 0,014973 | 94,45% |
| Q4_K_M | 77,56 GB | 0,039148 | 92,78% | 0,029733 | 94,29% | 0,023111 | 93,28% |
| Q4_K_S | 75,67 GB | 0,049425 | 91,79% | 0,040147 | 93,10% | 0,031694 | 91,94% |
| IQ4_XS | 71,07 GB | 0,057970 | 91,07% | 0,045265 | 92,37% | 0,036878 | 91,00% |
| Q3_K_M | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 45,87 GB | 0,257141 | 81,54% | 0,134314 | 86,28% | 0,135815 | 83,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 45,87 GB (Q2_K) hasta 135,63 GB (Q8_0), segun la cuantizacion. El proyector de vision anade 874,64 MB.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): modo offload con Q2_K y `--n-cpu-moe 43`, contexto 32K.
  - RTX 5090 (32 GB): modo offload, contexto 32K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): modo offload, contexto 32K.
  - Una H100 (80 GB): Q3_K_M (61,5 GB), contexto 256K.
  - RTX PRO 6000 Blackwell GDDR7 (96 GB): Q4_K_M (77,6 GB), contexto 256K.
  - DGX Spark (128 GB unificada) o Mac Studio M5 Max (128 GB unificada): Q5_K_M (97,5 GB), contexto 256K.
  - GPU de 141 GB: Q6_K (111,4 GB), contexto 256K.
  - B200 (192 GB): Q8_0 (135,6 GB), contexto 256K.
  - Mac Studio M5 Ultra (256 GB o 512 GB unificada): Q8_0, contexto 256K.
  - B300 HBM3e (288 GB): Q8_0, contexto 256K.
- Cabe en GPU consumer: solo mediante offload de pesos de expertos a RAM del sistema (por ejemplo, RTX 4090 o RTX 5090 con Q2_K y `--n-cpu-moe 43`).
- Opciones de despliegue: llama.cpp (build b11156 o superior) con `llama-server`; soporte CUDA, Metal y CPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas estandar del modelo base ni de alternativas comparables en la informacion proporcionada. A continuacion se comparan unicamente los datos objetivos disponibles de esta publicacion frente a lo que se conoce de la propia familia:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| Ling-3.2-air (GGUF, Xylolabs) | 127,5 mil millones | 256K (segun hardware) | MIT | GGUF | Hugging Face |
| Ling-3.2-air (base, inclusionAI) | 127,5 mil millones | no disponible en esta ficha | MIT | safetensors (presumiblemente) | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MoE multimodal de ~127 mil millones) con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Sesgos: no se documentan en la informacion disponible; al ser un modelo entrenado mayoritariamente con datos en ingles y chino, es previsible un sesgo cultural y linguistico hacia esas comunidades.
- Alucinacion: no se proporcionan tasas de alucinacion ni evaluaciones especificas; como en cualquier modelo generativo, existe riesgo, especialmente en tareas de hechos verificables.
- Cuantizacion: las cuantizaciones agresivas (Q3_K_M y Q2_K) muestran degradacion notable (top-1 del 87,21% y 81,54% en WikiText-2, respectivamente); para produccion se recomienda Q4_K_M o superior.
- Contexto: los 256K tokens solo son alcanzables con memoria suficiente; en configuraciones con offload de 24-48 GB el contexto practico se reduce a 32K.
- Licencia: MIT permite uso comercial, pero se debe conservar el aviso `NOTICE` que identifica el modelo fuente, segun indica la model card.
- Dependencia de version: requiere llama.cpp build b11156 o superior; versiones anteriores pueden no cargar correctamente el modelo o el proyector de vision.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; conviene validarlo antes de disenar pipelines que dependan de ello.
- El repositorio tiene 0 likes y 6.597 descargas en el momento de la consulta, lo que indica una adopcion aun limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Codigo llama.cpp (version referenciada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/blob/main/BENCHMARKS.md
- Grafica de divergencia KL media: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de concordancia top-1: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/resolve/main/accuracy-top1-dark.png
