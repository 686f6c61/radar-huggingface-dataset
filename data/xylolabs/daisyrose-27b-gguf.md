# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la version cuantizada en formato GGUF de DaisyRose-27B, un modelo multimodal de tipo image-text-to-text de 27.320.697.856 parametros (unos 27,3 B) desarrollado por RadixArk y convertido a GGUF por Xylolabs. El modelo base es un fine-tune de Qwen3.8-27B, por lo que hereda la arquitectura transformer de la familia Qwen3.8 y anade capacidad de entrada de imagen mediante un proyector de vision (mmproj) distribuido como archivo separado.

El paquete resuelve el problema de ejecutar un modelo de 27 B con vision en hardware de consumo y en servidores sin GPU de gama alta, ofreciendo cuantizaciones desde Q2_K (9,92 GB) hasta Q8_0 (29,05 GB) para llama.cpp en CUDA, Metal y CPU. Es relevante porque incluye cuantizaciones calibradas con imatrix y, en las ultimas actualizaciones, con OBS/GPTQ en Q2_K y Q6_K, acompanadas de metricas de divergencia KL y top-1 frente a BF16 que permiten elegir el archivo segun el presupuesto de memoria.

El modelo esta pensado para despliegue conversacional con soporte de imagenes, con modo de razonamiento activado por defecto y la posibilidad de desactivarlo mediante parametros de plantilla de chat. La licencia es Apache 2.0 y los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen3.8-27B con proyector de vision |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware del autor; 32K en GPUs de 24 GB, 128K en 48 GB, 256K en 80 GB o mas |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj separados para la torre de vision |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.8-27B, un transformer denso de 27,3 B parametros. La variante GGUF anade un proyector multimodal (mmproj) que permite pasar imagenes junto con texto al modelo, con dos precisiones disponibles: F16 (0,928 GB) y Q8_0 (0,629 GB). El pipeline declarado en el Hub es image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card de esta conversion si documenta el proceso de cuantizacion: se genero una matriz de importancia (imatrix) con el archivo `DaisyRose-27B.imatrix.gguf` (0,023 GB) y se aplicaron tecnicas OBS/GPTQ en las actualizaciones de Q2_K y Q6_K. El modelo piensa por defecto (etiquetas think) y permite desactivar ese comportamiento con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Comprension de imagenes: descripcion, respuesta a preguntas sobre la imagen y dialogos guiados por contenido visual mediante el proyector mmproj.
- Modo de razonamiento (etiquetas think) activado por defecto, con opcion de respuesta directa.
- Soporte de plantilla de chat con `--jinja`, lo que habilita el formato de mensajes y el uso de herramientas segun la plantilla de Qwen3.8.
- Ejecucion en llama.cpp con aceleracion CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades de codigo, matematicas y tool calling: no confirmadas de forma explicita en la informacion proporcionada, aunque son habituales en la familia Qwen3.8; deben verificarse contra la model card del modelo base.

## Casos de uso

- Asistente multimodal en local: ejecutar el modelo con `llama-server` y el proyector mmproj para responder preguntas sobre capturas, fotos o diagramas sin enviar datos a la nube, usando Q4_K_M en una RTX 4090 o RTX 3090 con 32K de contexto.
- Atencion al cliente con imagenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de errores o productos, gracias a la ventana de contexto configurable (hasta 256K en GPUs de 80 GB o mas).
- Analisis documental y de diagramas: procesar imagenes de esquemas tecnicos o graficos y generar resumenes o explicaciones, desplegando Q8_0 en un H100 o en un Mac Studio con memoria unificada.
- Prototipado en estaciones de trabajo Apple: usar Q8_0 con Metal en un Mac Studio M5 Max o M5 Ultra para tareas de vision y texto con contexto largo sin GPU dedicada.
- Despliegue en servidores con memoria limitada: emplear Q2_K (9,92 GB) o IQ3_M (12,97 GB) para entornos con poca VRAM, aceptando la perdida de fidelidad documentada (top-1 del 85,57 % y 91,00 % en WikiText-2 respectivamente).
- Integracion en pipelines de inferencia compatibles con OpenAI: el tag `endpoints_compatible` y el servidor de llama.cpp permiten exponer el modelo como API local para aplicaciones que ya consumen endpoints de chat.
- Evaluacion comparativa de cuantizaciones: usar las metricas de KL y top-1 publicadas para decidir el equilibrio entre tamano y calidad en funcion del hardware disponible.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a BF16 (divergencia KL y precision top-1) en WikiText-2, chat retenido y un conjunto held-out. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64 % | 0,001366 | 99,22 % | 0,001049 | 98,92 % |
| Q6_K | 22,43 GB | 0,002062 | 97,82 % | 0,003335 | 98,27 % | 0,003036 | 98,04 % |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89 % | 0,008671 | 97,86 % | 0,007632 | 96,83 % |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28 % | 0,017040 | 97,04 % | 0,020638 | 95,44 % |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11 % | 0,022368 | 95,91 % | 0,030512 | 94,15 % |
| IQ3_M | 12,97 GB | 0,038040 | 91,00 % | 0,049326 | 93,80 % | 0,064674 | 91,31 % |
| Q2_K | 9,92 GB | 0,108982 | 85,57 % | 0,140202 | 88,38 % | 0,195700 | 84,64 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9,92 GB (Q2_K) y 29,05 GB (Q8_0) solo para los pesos; hay que sumar el proyector de vision (0,629 GB en Q8_0 o 0,928 GB en F16) y la memoria de la cache KV, que crece con el contexto.
- GPUs recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K; RTX 6000 Ada o dos GPUs de 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB) con Q8_0 y 256K; RTX PRO 6000 Blackwell (96 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 5090 y GPUs de 24 GB o mas con cuantizaciones Q4_K_M o inferiores.
- Equipos con memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con Q8_0 y 256K de contexto.
- GPUs de datacenter: H100 (80 GB), B200 (192 GB), B300 (288 GB) y GPUs de 141 GB con Q8_0 y 256K.
- Opciones de despliegue: llama.cpp (release b12531 o posterior), con `llama-server` y `llama-mtmd-cli`; soporte CUDA, Metal y CPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de tareas para comparar directamente con alternativas. La comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---:|---|---|---|---|
| DaisyRose-27B-GGUF | 27,3 B | Hasta 256K (segun hardware) | Si (image-text-to-text) | Apache 2.0 | GGUF |
| Qwen3.8-27B (base) | 27,3 B | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~27 B en GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- La informacion sobre sesgos, datos de entrenamiento y alineacion del modelo base no esta disponible; no se puede evaluar el riesgo de sesgo sin consultar la model card de RadixArk/DaisyRose-27B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo conversacional, es esperable en tareas factuales.
- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado.
- Cuantizaciones agresivas: Q2_K pierde aproximadamente 13 puntos de top-1 en WikiText-2 frente a Q8_0 (85,57 % frente a 98,64 %); IQ3_M pierde unos 7,6 puntos. No se recomiendan para tareas sensibles a la precision.
- La cuantizacion Q2_K aparece con dos tamanos distintos en la model card (11,218 GB en la tabla de archivos y 9,92 GB en la tabla de precision); conviene verificar el archivo antes de desplegar.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente el proyector multimodal o la plantilla de chat.
- El modo de razonamiento esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de la licencia (atribucion y aviso de cambios); no se detallan restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL por tamano: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/resolve/main/accuracy-kl-by-size-dark.png
- Grafica de top-1 por tamano: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/resolve/main/accuracy-top1-by-size-dark.png
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
