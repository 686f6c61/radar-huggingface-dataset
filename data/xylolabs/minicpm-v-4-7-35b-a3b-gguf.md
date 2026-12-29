# Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal MiniCPM-V 4.7 (variante 35B-A3B), desarrollado por OpenBMB y publicada por Xylolabs para su uso con llama.cpp. El modelo es el primer Mixture-of-Experts (MoE) de la familia MiniCPM-V: cuenta con 34.659.889.792 parámetros totales (aproximadamente 35B), de los cuales unos 3B se activan por token, y está orientado a tareas de comprensión de imagen y texto (pipeline image-text-to-text), con capacidad para imágenes individuales, múltiples imágenes y vídeo.

La relevancia de esta publicación radica en que facilita la ejecución del modelo en hardware modesto y en dispositivos de borde: la model card cita decodificación de más de 13 tokens/s con 3 GB de memoria en un iPhone 17 Pro Max, gracias a técnicas como Lookahead Expert Scheduling (LES), cuantización por capas de gran granularidad y muestreo especulativo DSpark. La distribución de ficheros GGUF cubre desde configuraciones IQ3_XXS de 13,21 GB hasta Q8_0 de 36,84 GB, permitiendo elegir según la memoria disponible (16 GB, 24 GB, 32 GB o 48+ GB) y contextos de hasta 256K.

El repo ocupa 136,1 GB e incluye tanto los pesos de lenguaje cuantizados como el codificador de visión (mmproj, Q8_0). La licencia es Apache-2.0, igual que el modelo base, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE (Mixture-of-Experts); codificacion visual tipo ViT con compresion temprana intra-ViT (LLaVA-UHD v4) y compresion mixta 4x/16x |
| Parametros totales | 34.659.889.792 (~35B) |
| Parametros activos | ~3B por token (variante 35B-A3B) |
| Longitud de contexto | Hasta 256K (segun memoria; 32K en 16 GB, 128K en 24-32 GB, 256K en 48+ GB) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, para llama.cpp); incluye mmproj Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura multimodal Transformer con capas MoE: 35B parametros totales y aproximadamente 3B activos por token. El componente de vision emplea la tecnica de compresion temprana intra-ViT introducida en LLaVA-UHD v4, que comprime los tokens visuales dentro del propio codificador de vision para reducir el computo en capas posteriores, y admite compresion mixta de tokens visuales 4x/16x. La cuantizacion publicada en este repo emplea cuantizacion por capas de gran granularidad e imatrix para preservar la calidad en versiones de menos de 4,5 bits por peso (Q3_K_M e IQ3_XXS).

La model card indica que el modelo base se combina con mecanicas de eficiencia como Lookahead Expert Scheduling (LES), pensada para ejecucion MoE fluida en dispositivo, y la integracion de muestreo especulativo DSpark. No se proporcionan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otras de alineacion. Tampoco se detalla el regimen de entrenamiento multimodal (resoluciones, mezcla de datos de imagen, texto y video).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (image-text-to-text).
- Comprension de imagen individual, multiples imagenes y video.
- Modo de razonamiento ("thinking") activable o desactivable; la model card indica que el modelo original responde sin razonamiento salvo que se le pida, y muestra como desactivarlo en llama-server con `--reasoning off`.
- Comprension de texto en imagenes y OCR: la model card reporta pruebas sobre paginas de texto en ingles renderizadas (1,05 % de caracteres mal leidos con el codificador Q8_0).
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue via API.
- Capacidades multilingues: no detalladas en la informacion disponible; se cita manejo de texto en coreano como caso de prueba, con la advertencia de que el texto coreano pequeno es dificil para el modelo.
- Capacidades de agente y tool calling: no confirmadas en la informacion disponible.

## Casos de uso

- Atencion al cliente con soporte de imagenes: el modelo puede recibir capturas de pantalla, fotos de producto o facturas y responder preguntas multi-turno en una ventana de hasta 128K-256K tokens, adecuada para historiales largos de conversacion.
- OCR y digitalizacion de documentos: la capacidad de leer paginas de texto renderizadas permite extraer informacion de formularios, recibos o documentos escaneados, con la advertencia de revisar caracteres en idiomas de alfabeto no latino.
- Descripcion y analisis de video: al soportar video, se puede usar para resumir contenido audiovisual, detectar eventos o generar subtitulos descriptivos en pipelines de moderacion o accesibilidad.
- Asistente visual en dispositivos de borde: la combinacion de MoE con 3B activos y las cuantizaciones IQ3_XXS/IQ4_XS permite ejecutar el modelo en equipos con 16-24 GB de memoria, y la model card cita ejecucion en iPhone 17 Pro Max con 13+ tokens/s y 3 GB de memoria.
- Analisis de documentos tecnicos multi-imagen: la compresion mixta 4x/16x de tokens visuales reduce el coste de procesar varias imagenes de alta resolucion, util para manuales, diagramas o capturas de interfaz.
- Automatizacion de control de calidad visual: en pipelines de inspeccion, el modelo puede describir y comparar imagenes enviadas mediante llama-server o una API compatible con endpoints.
- Base para agentes multimodales: combinando el modo conversacional, la compatibilidad con endpoints y la ejecucion en llama.cpp, se puede integrar en flujos donde un agente consulta imagenes en pasos intermedios; no obstante, el soporte de tool calling no esta confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card de la publicacion GGUF si aporta metricas de fidelidad de la cuantizacion frente al modelo BF16 (divergencia KL media y acuerdo top-1 en WikiText-2, chat en formato propio, coreano y codigo, ejecutado en NVIDIA H200):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q8_0 | 36,84 GB | 0,0033 | 98,17 % |
| Xylolabs Q5_K_M | 26,46 GB | 0,0075 | 96,88 % |
| Xylolabs Q4_K_M | 22,12 GB | 0,0141 | 95,67 % |
| Xylolabs IQ4_XS | 19,54 GB | 0,0208 | 94,93 % |
| Xylolabs Q3_K_M | 16,84 GB | 0,0424 | 92,77 % |
| Xylolabs IQ3_XXS | 13,21 GB | 0,1022 | 88,72 % |

La model card senala que un cambio de tamano de batch por si solo produce en BF16 una KL media de aproximadamente 0,002, por lo que diferencias menores que ese valor son equivalentes al ruido. Ademas, sobre 16 imagenes de prueba el codificador de vision Q8_0 y el BF16 describieron correctamente 16 de 16; en 16 paginas de texto en ingles renderizadas, misread 1,05 % frente a 1,14 % de caracteres respectivamente. La model card tambien afirma que, en modo Instruct, 35B-A3B obtiene una puntuacion global superior en menos tiempo de inferencia que Qwen3.6 35B-A3B, sin cifras concretas en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada segun cuantizacion (de la model card): 16 GB con IQ3_XXS (13,2 GB) y contexto 32K; 24 GB con IQ4_XS (19,5 GB) y 128K; 32 GB con Q5_K_M (26,5 GB) y 128K; 48 GB o mas con Q8_0 (36,8 GB) y 256K. Estos calculos incluyen KV cache, proyector de imagen y 1 GB de buffers.
- GPU recomendadas: no se especifica una lista de GPU concretas en la informacion disponible; las mediciones de fidelidad se hicieron en NVIDIA H200 con todas las capas en GPU.
- GPU de consumo: las cuantizaciones IQ3_XXS (13,2 GB) e IQ4_XS (19,5 GB) encajan en GPUs de consumo de 16 GB y 24 GB respectivamente; Q4_K_M (22,12 GB) es la opcion habitual para 24 GB con margen reducido.
- Dispositivos de borde: la model card cita ejecucion fluida en iPhone 17 Pro Max con 3 GB de memoria y 13+ tokens/s de decodificacion.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli), recomendando la build b13263 o posterior porque versiones anteriores colocan mal los bordes entre tiles de imagen y desplazan las coordenadas de salida. Comando de ejemplo de la model card: `llama-server -hf Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF:Q4_K_M -c 32768 --reasoning off`. El proyector `mmproj` en Q8_0 se descarga automaticamente. Tambien se menciona el soporte de endpoints.
- Latencia y throughput: no se publican cifras de latencia ni throughput por GPU; solo el dato indicado de 13+ tokens/s en iPhone 17 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B (este GGUF, Xylolabs) | ~35B | ~3B | 32K-256K segun memoria | Apache-2.0 | GGUF en HF | MoE multimodal, imagen/video, ejecucion en dispositivo |
| MiniCPM-V-4.7-35B-A3B (OpenBMB, base) | ~35B | ~3B | no disponible | Apache-2.0 | HF (BF16 y variantes) | Modelo original del que se cuantiza esta publicacion |
| MiniCPM-V-4.7-35B-A3B-DSpark | ~35B | ~3B | no disponible | no disponible | HF (enlace en model card) | Variante con muestreo especulativo DSpark |
| Qwen3.6 35B-A3B | ~35B | ~3B | no disponible | no disponible | no disponible en la info | Referencia de comparacion de la model card: en modo Instruct, MiniCPM-V 4.7 35B-A3B obtiene mayor puntuacion global en menos tiempo de inferencia |

La informacion disponible no incluye cifras de benchmarks estandar que permitan una comparacion cuantitativa adicional con otros modelos.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de modelos generativos multimodales; no se aportan evaluaciones especificas de fiabilidad factual en la informacion disponible.
- El texto pequeno en coreano es dificil para el modelo tanto con el codificador Q8_0 como con BF16 (advertencia explicita de la model card).
- El modelo original responde sin razonamiento salvo que se le pida; llama-server activa el razonamiento por defecto, por lo que hay que desactivarlo con `--reasoning off` para reproducir el comportamiento por defecto del modelo.
- Requiere llama.cpp build b13263 o posterior: versiones anteriores colocan mal los bordes entre tiles de imagen y desplazan las coordenadas que devuelve el modelo, lo que afecta a tareas de localizacion.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M e IQ3_XXS) degradan de forma notable la fidelidad: IQ3_XXS presenta una KL media de 0,1022 y un 88,72 % de acuerdo top-1 frente a BF16; deben usarse solo en configuraciones con memoria limitada.
- La informacion sobre idiomas soportados no esta disponible; no se puede asumir cobertura equivalente en todos los idiomas.
- No se confirman capacidades de tool calling ni de agentes multi-paso en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio (referido en la model card) por si incluye avisos adicionales.
- Derechos de uso, condiciones de servicio del endpoint y politicas de datos no se detallan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-v-4.7-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Repositorio MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- llama.cpp-omni (tecnica LES): https://github.com/OpenBMB/llama.cpp-omni
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Ficheros auxiliares del repo: BENCHMARKS.md, accuracy-by-size.csv, accuracy-mean-kl-dark.png, accuracy-top1-dark.png (en la raiz del repositorio GGUF)
- Licencia: LICENSE y NOTICE en la raiz del repositorio GGUF
