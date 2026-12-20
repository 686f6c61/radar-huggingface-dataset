# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash-GGUF es la version cuantizada en formato GGUF de Hy4-flash, un modelo multimodal de tipo imagen-texto-a-texto desarrollado originalmente por Tencent y convertido a GGUF por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base cuenta con 218.938.353.741 parametros totales (aproximadamente 220B) y una arquitectura MoE con 12B parametros activos, lo que permite un equilibrio entre capacidad y coste de inferencia.

La relevancia de esta publicacion radica en que ofrece cuantizaciones de un modelo MoE multimodal de gran tamano para entornos donde no se dispone de infraestructura de servidor dedicada, incluyendo una tabla detallada de divergencia KL y acuerdo top-1 frente al modelo BF16 en WikiText-2, chat y texto reservado. El repositorio ocupa 1277.8 GB e incluye archivos sidecar para el proyector multimodal (mmproj) y una matriz de importancia (imatrix) para cuantizacion.

El modelo soporta ingles y chino, esta etiquetado como conversacional y compatible con endpoints, y se distribuye bajo la licencia Tencent Hy License Version 1.0. La model card advierte de que solo se incluyen los pesos del decodificador de texto y que el soporte en llama.cpp requiere un pull request especifico hasta su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal imagen-texto-a-texto |
| Parametros totales | 218.938.353.741 (~220B) |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, NVFP4, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, IQ2_M, IQ2_XXS + IQ2_S (combinados con E4M3, Q5_0, IQ4_NL y MXFP4 segun variante) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj BF16/Q8_0 e imatrix |

## Arquitectura y entrenamiento

El modelo base Hy4-flash emplea una arquitectura MoE con 220B parametros totales y 12B activos, disenada para tareas multimodales de imagen-texto-a-texto. La model card de la cuantizacion indica que solo se convierten los pesos del decodificador de texto, y que el proyector multimodal se distribuye por separado como sidecar (`mmproj-Hy4-flash-BF16.gguf` de 1.0 GB y `mmproj-Hy4-flash-Q8_0.gguf` de 0.8 GB). El repositorio incluye tambien `Hy4-flash.imatrix.gguf` (0.8 GB), una matriz de importancia usada para guiar la cuantizacion.

La model card menciona una tabla de "Engram" que debe mantenerse en RAM del sistema mediante los flags `--override-tensor '^per_layer_token_embd\.weight$=CPU'` y `--load-mode mmap --lazy-mode on`, leyendo solo las filas que necesita cada prompt. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con proyector mmproj separado.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en y zh.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede recibir imagenes y texto y generar respuestas en ingles o chino, ejecutandose con llama.cpp en CUDA, Metal o CPU gracias a las cuantizaciones GGUF.
- Despliegue en estaciones de trabajo sin GPU de servidor: las variantes IQ2/IQ3 (83-114 GB) permiten ejecutar un MoE de 220B en equipos con RAM del sistema abundante, manteniendo la tabla Engram en CPU.
- Analisis de documentos con imagenes en chino e ingles: al soportar ambos idiomas y entrada imagen-texto, es adecuado para extraccion y resumen de contenido visual en entornos bilingues.
- Prototipado de pipelines multimodales con llama.cpp: la disponibilidad de sidecars mmproj BF16 y Q8_0 facilita integrar el proyector en flujos existentes de llama-cli o llama-server.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 frente a BF16 permite elegir el nivel de cuantizacion segun la tolerancia a perdida de calidad en produccion.
- Investigacion sobre cuantizacion de MoE multimodales: el repositorio publica imatrix y metricas de divergencia, util para estudiar el impacto de IQ2/IQ3 en modelos de gran escala.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL media y acuerdo top-1 frente al modelo BF16 en WikiText-2, chat y texto reservado (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 / E4M3 | 228.9 GB | 0.1450 | 88.3% | 0.2483 | 87.5% | 0.1051 | 90.3% |
| Q6_K / E4M3 | 193.3 GB | 0.1458 | 87.9% | 0.2486 | 87.2% | 0.0998 | 90.4% |
| Q5_K_M / E4M3 | 176.7 GB | 0.1664 | 87.5% | 0.2705 | 86.6% | 0.1127 | 89.5% |
| Q4_K_M / E4M3 | 161.2 GB | 0.2123 | 85.1% | 0.3205 | 85.3% | 0.1444 | 88.5% |
| Q4_K_S / E4M3 | 155.5 GB | 0.2202 | 84.9% | 0.3498 | 85.1% | 0.1489 | 88.2% |
| NVFP4 / E4M3 | 154.9 GB | 0.2511 | 83.8% | 0.4033 | 83.3% | 0.1724 | 87.3% |
| Q4_K_M / Q5_0 | 141.4 GB | 0.2235 | 85.0% | 0.3586 | 85.1% | 0.1416 | 88.9% |
| Q4_K_M / IQ4_NL | 133.5 GB | 0.2333 | 85.0% | 0.3514 | 84.4% | 0.1556 | 88.3% |
| IQ4_XS / IQ4_NL | 122.6 GB | 0.2362 | 84.4% | 0.3671 | 84.3% | 0.1706 | 87.7% |
| Q3_K_M / IQ4_NL | 114.2 GB | 0.3393 | 81.0% | 0.5192 | 81.2% | 0.2446 | 84.8% |
| IQ3_M / IQ4_NL | 108.1 GB | 0.4028 | 79.4% | 0.5664 | 79.8% | 0.3105 | 82.8% |
| IQ3_XXS / IQ4_NL | 100.5 GB | 0.4698 | 77.3% | 0.6502 | 78.6% | 0.3389 | 81.4% |
| IQ2_M / IQ4_NL | 91.9 GB | 0.6412 | 73.3% | 0.8604 | 74.9% | 0.4699 | 78.2% |
| IQ2_XXS + IQ2_S / MXFP4 | 83.1 GB | 0.8349 | 69.3% | 1.1280 | 72.1% | 0.6276 | 75.1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 83.1 GB (IQ2_XXS + IQ2_S / MXFP4) y 228.9 GB (Q8_0 / E4M3) segun la cuantizacion elegida, mas el proyector multimodal (0.8-1.0 GB).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El modelo se ejecuta con llama.cpp en CUDA, Metal o CPU.
- Encaje en GPU de consumo: las cuantizaciones mas pequenas (83-114 GB) exceden la VRAM de GPU de consumo individuales; requieren configuraciones multi-GPU o descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (requiere el pull request #32517 hasta su integracion), llama-cli y llama-server; compatible con endpoints.
- Flags recomendados en la model card: `--override-tensor '^per_layer_token_embd\.weight$=CPU' --load-mode mmap --lazy-mode on -ngl 99 --jinja -c 8192`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los resultados de busqueda web obtenidos tratan sobre prestamos flash en DeFi y no guardan relacion con el modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-GGUF | 220B totales / 12B activos | no disponible | tencent-hy-license | Hugging Face (Xylolabs) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card indica explicitamente que solo se incluyen los pesos del decodificador de texto; el proyector multimodal se distribuye como sidecar separado.
- El soporte en llama.cpp depende de un pull request no integrado (#32517) en el momento de la publicacion; puede requerir compilacion manual.
- La tabla "Engram" debe permanecer en RAM del sistema con flags especificos; sin ellos el modelo puede no cargar correctamente o consumir VRAM excesiva.
- Idiomas soportados limitados a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Tencent Hy License Version 1.0: es necesario revisar el archivo LICENSE para conocer restricciones de uso comercial, redistribucion y atribucion.
- Las cuantizaciones de baja precision (IQ2, IQ3) muestran divergencia KL elevada (hasta 1.1280 en chat para IQ2_XXS + IQ2_S / MXFP4) y acuerdo top-1 inferior al 75%, con riesgo de degradacion notable de calidad.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni contexto maximo soportado.
- El repositorio ocupa 1277.8 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy4-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte Hy4-flash: https://github.com/ggml-org/llama.cpp/pull/32517
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
