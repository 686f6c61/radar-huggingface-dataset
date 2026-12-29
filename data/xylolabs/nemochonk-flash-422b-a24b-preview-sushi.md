# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi es una cuantizacion del modelo multimodal Mistral 5 Flash Preview (familia NemoChonk), un transformer de mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos, desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. El modelo base acepta entrada de texto e imagen y genera texto, con una ventana de contexto de 1 millon de tokens y modos de esfuerzo de razonamiento configurables (low, high y max).

La variante Sushi, publicada por Xylolabs, empaqueta los pesos en el formato propietario `sushi` optimizado para Apple Silicon, con un tamano de 192,95 GB. Segun la model card, esta cuantizacion logra una KL media de 0,0039 frente al modelo upstream MXFP4/BF16 en WikiText-2, chat de Mistral y texto en ingles y coreano, y un Top-1 medio del 97,8 %, lo que representa una KL un 26,3 % inferior respecto a otro pack publico de tamano casi identico (192,97 GB). Es relevante porque permite ejecutar un modelo de escala frontier con contexto de 1M tokens en un Mac de 256 GB de memoria unificada, fuera de infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, multimodal texto e imagen |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (upstream), Sushi (192,95 GB), GGUF, NVFP4, MLX 2/3/4-bit, Strata, Sushi-STQ-2.0bpw |
| Idiomas soportados | No disponibles de forma oficial; la evaluacion menciona ingles y coreano |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribucion en NOTICE) |
| Formato de pesos | Sushi (nativo del motor `sushi` v1.11+); tambien GGUF, NVFP4 y MLX en repos separados |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Tamano del repositorio | 193,0 GB |
| Hardware minimo requerido (upstream) | 8xH100, 4xH200, 2xB200 o 2xB300; 256 GB de memoria unificada en Apple Silicon para la variante Sushi |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 422,1B de parametros totales y 24,1B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano comparable. El tokenizer es n4-v6, con un vocabulario de aproximadamente 262.000 tokens. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion Sushi es una tecnica de compresion personalizada que empaqueta los pesos en 192,95 GB, un formato pensado para el motor `sushi` v1.11+ sobre macOS 26.2 o posterior y memoria unificada de Apple Silicon. La evaluation publicada mide la divergencia KL frente al modelo upstream MXFP4/BF16: 0,0044 en WikiText-2, 0,0021 en chat de Mistral y 0,0051 en texto reservado (ingles y coreano), con un Top-1 medio del 97,8 %. Ackerman no aporta detalles sobre el algoritmo interno de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, seleccionable por peticion (low, high, max).
- Entrada multimodal: procesamiento de texto e imagen con salida de texto.
- Codigo y cargas de trabajo agenticas: uso de herramientas en varios pasos y tareas de horizonte largo.
- Contexto de 1M tokens para documentos extensos y sesiones agenticas largas.
- Multilingue: no se detallan idiomas oficiales; las evaluaciones reportadas cubren ingles y coreano.
- Soporte de tool calling y function calling, orientado a agentes y descomposicion de tare as en pasos explicitos.
- Integracion en flujos de agentes de programacion mediante instrucciones de arranque documentadas (descarga con `hf` y arranque con `sushi serve`).

## Casos de uso

- Asistente de programacion en local: un equipo puede descargar los pesos y servirlos con `sushi serve` en un Mac de 256 GB, usando el soporte de tool calling y los 1M tokens de contexto para indexar y razonar sobre repositorios completos sin enviar codigo a la nube.
- Agentes de varios pasos: el modo de razonamiento max y la ventana de 1M permiten mantener el estado de tareas largas (copilotos de operaciones, automatizacion de ticketing) con descomposicion explicita de pasos y llamadas a herramientas.
- Analisis de documentos extensos: informes anuales, contratos o expedientes de varios cientos de miles de tokens pueden pasar en una sola peticion, con opcion low para respuestas rapidas y max para sintesis detallada.
- Atencion al cliente automatizada: conversaciones multi-turno con historial prolongado y entrada de imagen (capturas, facturas) en el mismo pipeline, aprovechando la naturaleza MoE para mantener coste por token bajo.
- Procesamiento de imagenes con salida textual: extraccion de campos de formularios escaneados o descripcion de capturas en flujos de auditoria, con la salida estructurada guiada por few-shot segun las recomendaciones de la model card.
- Pipelines de CI/CD para generacion y revision de codigo: integracion mediante tool calling en tareas de parcheo, revision de cambios y generacion de tests, con esfuerzo low para llamadas sensibles a latencia.
- Prototipado de investigacion en cuantizacion: la variante Sushi, con metricas KL y Top-1 publicadas frente al modelo upstream, sirve como referencia reproducible para evaluar tecnicas de compresion en hardware de consumo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo upstream MXFP4/BF16, pero la tabla de benchmarks del modelo base aparece truncada en la informacion disponible.

| Metrica | Sushi (192,95 GB) | Referencia |
|---|---:|---|
| WikiText-2 KL | 0,0044 | Modelo upstream MXFP4/BF16 |
| Chat KL | 0,0021 | Modelo upstream MXFP4/BF16 |
| Held-out KL (ingles y coreano) | 0,0051 | Modelo upstream MXFP4/BF16 |
| KL media | 0,0039 | Otro pack publico de 192,97 GB (26,3 % peor) |
| Top-1 medio | 97,8 % | Coincidencia de siguiente token con el upstream |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, Artificial Analysis Intelligence Index v5.0.2) en la informacion disponible: la seccion existe en la model card pero su contenido esta truncado.

## Requisitos de hardware

- VRAM o memoria unificada: 192,95 GB de pesos en formato Sushi; el autor recomienda un Mac con 256 GB de memoria unificada para ejecutarlo con margen.
- Hardware oficial del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 en configuraciones de centro de datos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB; requiere al menos dos aceleradores de 96-141 GB o memoria unificada de Apple Silicon de 256 GB.
- Opciones de despliegue: motor `sushi` v1.11+ en macOS 26.2 o posterior para el formato Sushi; repos separados en GGUF, NVFP4 y MLX (2, 3 y 4 bits) para otros motores; Strata y Sushi-STQ-2.0bpw como variantes adicionales.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi (esta ficha) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Repo HF (193 GB), motor `sushi` | KL media 0,0039 frente al upstream |
| NemoChonk-Flash-422B-A24B-Preview (upstream) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Repo HF de mistralai, MXFP4/BF16 | Referencia de calidad; requiere 8xH100 o equivalentes |
| NemoChonk-Flash-422B-A24B-Preview-GGUF (Xylolabs) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Repo HF, formato GGUF | Misma familia, orientado a llama.cpp y motores GGUF |
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit (Xylolabs) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Repo HF, formato MLX | Menor huella que Sushi; orientado a Apple Silicon |
| NemoChonk-Flash-422B-A24B-Preview-NVFP4 (Xylolabs) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Repo HF, formato NVFP4 | Orientado a GPU NVIDIA con soporte de FP4 |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara que el modelo no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo de razonamiento max si se usa sin verificacion externa.
- Los idiomas oficialmente soportados no estan disponibles; las evaluaciones solo cubren ingles y coreano, por lo que el rendimiento en castellano no esta verificado.
- La licencia Mistral 5 Ecosystem Open-Weight License exige atribucion segun NOTICE y puede imponer restricciones adicionales de uso comercial; hay que revisar LICENSE.md y NOTICE antes de desplegar en produccion.
- El repositorio pesa 193 GB y la descarga completa mas el arranque en Apple Silicon exige hardware de 256 GB de memoria unificada; no es viable en equipos de gama alta convencionales.
- La cuantizacion introduce una desviacion respecto al upstream (KL media 0,0039, Top-1 medio 97,8 %); en tareas muy sensibles a precision conviene validar frente al modelo base.
- El repo tiene 77 descargas y 0 likes, y la ultima actualizacion es del 28 de diciembre de 2026; es un artefacto reciente con poca validacion externa.
- El codigo de ejemplo y las instrucciones de la model card estan pensados para el motor `sushi` v1.11+ sobre macOS 26.2 o posterior; el formato no es portable a vLLM, TGI ni llama.cpp sin convertir a los repos GGUF o NVFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Variante Sushi-STQ-2.0bpw: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-sushi/
- Repositorio `sushi`: https://github.com/beamivalice/sushi
- Repositorio Xylolabs (Tensix BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/resolve/main/accuracy-by-size.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/LICENSE.md
- Detalle de benchmarks de cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/BENCHMARKS.md
- Atribucion de licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/NOTICE
