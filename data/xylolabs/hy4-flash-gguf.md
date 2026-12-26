# Xylolabs/Hy4-flash-GGUF

## Resumen

Hy4-flash-GGUF es la distribucion cuantizada en formato GGUF de Hy4-flash, un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Tencent y publicado originalmente en FP8 bajo el identificador tencent/Hy4-flash-FP8. Esta variante la elabora Xylolabs con el objetivo de hacer viable la inferencia local del modelo en llama.cpp, incluyendo equipos de consumo y estaciones con memoria unificada, algo imposible con los pesos FP8 originales.

El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y esta orientado a conversacion. Sus pesos completos suman aproximadamente 218.900 millones de parametros, por lo que la cuantizacion es el unico camino practico para desplegarlo fuera de infraestructura de datacenter. Xylolabs publica mas de una docena de variantes (desde IQ2_XXS-E4 de 83 GB hasta Q8_0 de 228,9 GB) junto con ficheros mmproj para el componente visual y una matriz de importancia (imatrix) para guiar la cuantizacion.

Su relevancia actual radica en que cubre un hueco concreto: modelos MoE multimodales de gran tamano con decenas de cuantizaciones documentadas con metricas de fidelidad (KL frente a BF16) y una tabla de encaje por hardware que llega hasta GPU de consumo de 24 GB con offload parcial a RAM. El repositorio acumula 136.180 descargas y 11 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) |
| Parametros totales | 218.938.353.741 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la guia de ejemplo usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q4M-E4, Q4M-E5, NVFP4, IQ4_XS-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4, Q3_K_M-E4 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj en Q8_0 (784,52 MB) y BF16 (1,04 GB), e imatrix de 809,74 MB |

## Arquitectura y entrenamiento

Hy4-flash es un modelo MoE multimodal que recibe imagenes y texto y produce texto. Los pesos de texto de esta distribucion derivan del checkpoint FP8 de Tencent, cuantizado posteriormente a GGUF con la herramienta de llama.cpp y guiado por una matriz de importancia propia (Hy4-flash.imatrix.gguf). El componente de vision se distribuye por separado en dos precisiones, mmproj Q8_0 y BF16; desde el 25 de diciembre de 2026 la entrada de imagen esta habilitada tambien para los ficheros E4 y E5.

Las variantes con sufijo E4 y E5 emplean un esquema de cuantizacion experimental (probablemente con formato de bloque tipo MXFP/NVFP, aunque no se detalla en la model card) que reduce el tamano respecto a las variantes K-quant equivalentes. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La nomenclatura del modelo sugiere un diseno hibrido de tipo "Engram" con atencion y componentes adicionales; la tabla de encaje menciona de hecho "Engram in host RAM" y "FP8 Engram", lo que indica que parte de los tensores residen en CPU.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla Jinja habilitada via `--jinja`.
- Entrada multimodal image-text-to-text: analisis de imagenes con el proyector mmproj.
- Razonamiento y generacion de codigo en modelos de este tamano, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints y tooling de llama.cpp (`llama-server`).
- Cuantizaciones con offload hibrido GPU/CPU por tensor (`--override-tensor '^per_layer_token_embd\.weight$=CPU'`), usando mmap y carga perezosa.
- No se documentan capacidades de audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente bilingue ingles-chino: el modelo puede mantener conversaciones conversacionales en los dos idiomas soportados y, gracias a la entrada de imagen, atender consultas con capturas o fotos de producto o de error.
- Analisis de documentos con imagenes: facturas, formularios o capturas de pantalla traducidas a texto estructurado usando el mmproj Q8_0 y contexto de 8K en la configuracion de ejemplo.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: usando IQ2_XXS-E4 (83,07 GB) con `-ngl 16`, el modelo corre con 18,3 GB en GPU y 64,8 GB en RAM, lo que permite asistente de codigo y chat local sin nube.
- Servicio en servidor unico (H200, B200, B300): una sola GPU, con Q4M-E4, Q4_K_M o Q8_0 segun el hardware, para inferencia conversacional y multimodal con fidelidad cercana al modelo FP8/BF16.
- Research de cuantizacion y destilacion de fidelidad: el conjunto de 14 cuantizaciones con KL medio medido frente a BF16 se puede usar para estudiar la relacion tamano-calidad en MoE multimodales.
- Inferencia en estaciones con memoria unificada (DGX Spark, Mac Studio de 128-256 GB): Q3_K_M-E4, Q4_K_M o Q6_K en memoria unificada, apto para pruebas de I+D sin GPU dedicada.
- Evaluacion de calidad de cuantizaciones: usar `accuracy-by-size.csv` y `BENCHMARKS.md` del repositorio para elegir la cuantizacion adecuada en funcion del presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K. El autor solo publica una metrica de fidelidad de cuantizacion: KL medio frente a BF16 (con Engram FP8) sobre WikiText-2, chat y texto retenido.

| Cuantizacion | Tamano | KL medio | Respuestas correctas |
|---|---:|---:|---:|
| Xylolabs Q6_K | 193,3 GB | 0,1647 | 5/5 |
| Xylolabs Q8_0 | 228,9 GB | 0,1661 | 5/5 |
| Xylolabs Q5_K_M | 176,7 GB | 0,1832 | 5/5 |
| Xylolabs Q4_K_M | 161,2 GB | 0,2257 | 5/5 |
| Xylolabs Q4_K_S | 155,5 GB | 0,2396 | 5/5 |
| Xylolabs Q4M-E5 | 141,4 GB | 0,2412 | 5/5 |
| Xylolabs Q4M-E4 | 133,5 GB | 0,2467 | 5/5 |
| Xylolabs IQ4_XS-E4 | 122,6 GB | 0,2580 | 5/5 |
| Xylolabs NVFP4 | 154,9 GB | 0,2756 | 5/5 |
| Xylolabs Q3_K_M-E4 | 114,2 GB | 0,3677 | 5/5 |
| Xylolabs IQ3_M-E4 | 108,1 GB | 0,4266 | 5/5 |
| Xylolabs IQ3_XXS-E4 | 100,5 GB | 0,4863 | 5/5 |
| Xylolabs IQ2_M-E4 | 91,9 GB | 0,6572 | 5/5 |
| Xylolabs IQ2_XXS-E4 | 83,1 GB | 0,8635 | 5/5 |

## Requisitos de hardware

- 24 GB VRAM: IQ2_XXS-E4 (83,07 GB) con `-ngl 16`, 18,3 GB en GPU y 64,8 GB en RAM, host de 96 GB.
- 32 GB VRAM: IQ2_M-E4 (91,90 GB) con `-ngl 20`, 25,9 GB en GPU y 66,0 GB en RAM, host de 96 GB.
- H100 80 GB: IQ3_XXS-E4 (100,53 GB), Engram en RAM del host.
- RTX PRO 6000 96 GB: IQ4_XS-E4 (122,58 GB), `-ngl 99`, 86,5 GB en GPU y 36,0 GB en RAM, host de 64 GB.
- DGX Spark o Mac Studio 128 GB: Q3_K_M-E4 (114,22 GB) en memoria unificada.
- Mac Studio 192 GB: Q4_K_M (161,17 GB) en memoria unificada.
- Mac Studio 256 GB: Q6_K (193,25 GB) en memoria unificada.
- H200 141 GB: Q4M-E4 (133,45 GB) en una GPU.
- B200 180 GB: Q4_K_M (161,17 GB) en una GPU.
- B300 288 GB: Q8_0 (228,86 GB) en una GPU.
- Despliegue: llama.cpp / llama-server (formato GGUF). Requiere b12755 para Q4_K_M, Q4_K_S, Q5_K_M, Q6_K, Q8_0 y NVFP4; en versiones mas recientes esas cuantizaciones necesitan `--no-mmproj` al faltar tensores de escala. E4 y E5 funcionan con versiones recientes.
- Latencia y throughput: no disponible. La model card solo menciona el uso de mmap y carga perezosa, y una ventana de 8K en el ejemplo.
- Cuantizacion a partir de FP8: la KL se mide frente a BF16 con Engram FP8, no frente al FP8 original.

## Comparativa con modelos similares

No se han publicado en la informacion disponible alternativas comparables con datos de parametros, contexto y rendimiento que permitan una comparativa fiable. El punto de referencia mas cercano es el modelo base tencent/Hy4-flash-FP8, del que esta distribucion es una cuantizacion en GGUF.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Hy4-flash-GGUF | 218.938.353.741 | no disponible | GGUF (14 cuantizaciones) | tencent-hy-license | Hugging Face (136.180 descargas) |
| tencent/Hy4-flash-FP8 | mismo modelo base | no disponible | FP8 | tencent-hy-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Tencent Hy License Version 1.0: no es una licencia permisiva estandar; revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta documentado y puede degradarse.
- No hay evaluaciones de calidad publicadas (benchmarks de razonamiento, codigo o matematicas); unicamente KL frente a BF16.
- Las cuantizaciones agresivas (IQ2_XXS-E4 con KL 0,8635, IQ2_M-E4 con KL 0,6572) degradan notablemente la fidelidad; solo son recomendables cuando la memoria es el limite duro.
- Incompatibilidades de version: Q4_K_M, Q4_K_S, Q5_K_M, Q6_K, Q8_0 y NVFP4 requieren llama.cpp b12755 y no admiten multimodalidad en versiones recientes sin `--no-mmproj`.
- La entrada de imagen solo se habilito para E4 y E5 el 25 de diciembre de 2026; versiones anteriores de esos ficheros eran solo texto.
- La ventana de contexto real no esta documentada; la guia usa 8K, por lo que no hay garantias de despliegues con contextos mucho mayores.
- El modelo base es FP8 y la KL se mide frente a BF16 con Engram FP8, no frente a los pesos FP8 reales, de modo que la metrica de fidelidad es relativa.
- Requisitos hardware muy altos: incluso la cuantizacion mas ligera ocupa 83 GB y exige combinacion de GPU y RAM del host.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks, no hay evidencia publicada que acote tasas de alucinacion en tareas abiertas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/NOTICE
- Benchmarks: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/accuracy-by-size.csv
- Release de llama.cpp b12755: https://github.com/ggml-org/llama.cpp/releases/tag/b12755
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
