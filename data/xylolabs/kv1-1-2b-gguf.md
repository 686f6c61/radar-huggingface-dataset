# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es el conjunto de cuantizaciones en formato GGUF del modelo KV1-1.2B, publicado por Xylolabs a partir del checkpoint base klein-ml/KV1-1.2B, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. Se trata de un modelo de generacion de texto de 1.170.340.608 parametros (aproximadamente 1,17 mil millones) orientado a conversacion, disenado para ejecutarse en llama.cpp con cuantizaciones calibradas mediante imatrix.

El interes de esta publicacion reside en la optimizacion de la relacion tamano-precision: el autor reporta una divergencia KL media de 0,0286 en Q4_K_M (0,731 GB) frente a 0,0417 del GGUF de referencia de klein-ml, medido sobre WikiText-2 (80 chunks), chat (40 chunks) y texto reservado (40 chunks) con ventana de 512 tokens. El modelo base emplea una arquitectura LFM2 (familia de LiquidAI) con una cache KV personalizada de 2 bits en el checkpoint original, si bien llama.cpp estandar ejecuta cache FP16/Q8.

La relevancia actual es practica: permite desplegar un modelo conversacional de ~1,2B en hardware muy modesto (CPU, GPUs de consumo, dispositivos embebidos) con una eleccion granular de hasta 18 niveles de cuantizacion, desde IQ1_S (0,304 GB) hasta Q8_0 (1,246 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI; transformer segun la nomenclatura lfm2 del repo) |
| Parametros totales | 1.170.340.608 (~1,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea -c 4096 |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2 de LiquidAI, segun los tags del repositorio (lfm2) y la referencia explicita a LiquidAI/LFM2.5-1.2B-Instruct como origen de la cadena de derivacion: LiquidAI/LFM2.5-1.2B-Instruct -> klein-ml/KV1-1.2B -> cuantizaciones de Xylolabs. La model card no detalla el numero de capas, dimensiones de atencion, composicion del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable documentada es doble. Por un lado, el checkpoint base incorpora una cache KV personalizada de 2 bits, que llama.cpp estandar no reproduce (usa FP16/Q8). Por otro lado, las cuantizaciones de Xylolabs se calibran con imatrix, lo que segun la tabla publicada reduce la divergencia KL frente al BF16 de referencia de forma sustancial en los niveles 4 y 5 bits: Q4_K_M alcanza 0,0286 de KL media y 90,11% de top-1 en WikiText-2, y Q5_K_M baja a 0,0085 de KL con 94,75% de top-1.

## Capacidades

- Generacion de texto conversacional (tag conversational y pipeline text-generation).
- Razonamiento y respuesta a instrucciones heredados del modelo base LFM2.5-1.2B-Instruct.
- Ejecucion local en llama.cpp con soporte de offload completo a GPU (-ngl 99).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil o equipo de escritorio: con Q4_K_M (0,731 GB) el modelo cabe holgadamente en VRAM de cualquier GPU de consumo y puede ejecutarse con llama-cli o llama-server, ofreciendo respuestas conversacionales sin dependencia de la nube.
- Despliegue en dispositivos embebidos o Raspberry Pi: las variantes IQ2/IQ3 (0,36-0,60 GB) permiten inferencia en CPU con memoria limitada, utiles para asistentes de voz o interfaces de texto en kioscos.
- Prototipado rapido de aplicaciones de chat: el tamano reducido y la carga en segundos permiten iterar sobre prompts y plantillas de conversacion en entornos de desarrollo sin GPU dedicada.
- Filtrado y clasificacion de texto en pipelines: su naturaleza conversacional y su bajo coste permiten usarlo como clasificador o generador de etiquetas en lotes grandes, aunque la precision en tareas de razonamiento complejo sera limitada por el tamano.
- Educacion e investigacion sobre cuantizacion: la publicacion incluye tablas de KL y top-1 por nivel de cuantizacion (BENCHMARKS.md, accuracy-by-size.csv), lo que la convierte en un caso de estudio reproducible para analizar el compromiso precision-tamano en modelos de ~1B.
- Generacion de texto en entornos con restricciones de privacidad: al ejecutarse 100% en local via llama.cpp, es adecuado para procesar documentos sensibles sin salida a servicios externos.
- Integracion en agentes de codigo como modelo auxiliar: la model card propone un prompt de arranque para que un agente de codigo ejecute el modelo en llama.cpp, lo que sugiere su uso como modelo de prueba o referencia en flujos de desarrollo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente al BF16 de referencia (klein-ml/KV1-1.2B-GGUF), medidas sobre WikiText-2 (80 chunks), chat (40 chunks) y texto reservado (40 chunks) con -c 512:

| Cuantizacion | Tamano | KL media | Wiki top-1 | Nota |
|---|---:|---:|---:|---|
| IQ1_S | 0,304 GB | 2,8281 | 29,98% | extreme |
| IQ1_M | 0,327 GB | 2,0532 | 39,26% | extreme |
| IQ2_XXS | 0,365 GB | 1,1817 | 51,64% | extreme |
| IQ2_XS | 0,396 GB | 0,7908 | 59,44% | extreme |
| IQ2_S | 0,404 GB | 0,6458 | 63,12% | extreme |
| IQ2_M | 0,434 GB | 0,4748 | 67,25% | tiny |
| Q2_K | 0,483 GB | 0,4761 | 65,57% | tiny |
| IQ3_XXS | 0,491 GB | 0,2392 | 74,92% | tiny |
| IQ3_S | 0,558 GB | 0,1476 | 78,83% | small |
| IQ3_M | 0,567 GB | 0,1257 | 80,16% | small |
| Q3_K_M | 0,600 GB | 0,1100 | 81,50% | small |
| IQ4_XS | 0,663 GB | 0,0437 | 88,18% | compact 4-bit |
| IQ4_NL | 0,696 GB | 0,0432 | 87,95% | compact 4-bit |
| Q4_K_S | 0,700 GB | 0,0319 | 89,81% | compact 4-bit |
| Q4_K_M | 0,731 GB | 0,0286 | 90,11% | default |
| Q5_K_M | 0,843 GB | 0,0085 | 94,75% | balanced |
| Q6_K | 0,963 GB | 0,0034 | 96,47% | high accuracy |
| Q8_0 | 1,246 GB | 0,0008 | 98,35% | near-lossless |

Comparativa directa citada en la model card: en Q4_K_M (0,731 GB), Xylolabs obtiene 0,0286 de KL media frente a 0,0417 de klein-ml.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre ~0,3 GB (IQ1_S) y ~1,25 GB (Q8_0); anadir la cache KV en FP16/Q8, que para contextos de 4096 tokens y un modelo de ~1,2B suele suponer unos cientos de MB adicionales.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM puede ejecutar Q4_K_M con offload completo; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes y estaran limitados por latencia mas que por memoria.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas integradas con memoria compartida; tambien en CPU pura via llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo de la model card sugiere usar -ngl 99 -c 4096 para offload completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-GGUF | ~1,17B | no disponible (ejemplo con -c 4096) | GGUF (18 cuantizaciones) | lfm1.0 | Cuantizaciones imatrix con KL publicada por nivel |
| klein-ml/KV1-1.2B | ~1,17B | no disponible | safetensors / GGUF | no disponible | Modelo base; GGUF de referencia con KL 0,0417 en Q4_K_M |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | safetensors / GGUF | no disponible | Modelo origen de la cadena de derivacion |

No se dispone de datos de rendimiento en tareas comparables para establecer una comparativa de calidad frente a alternativas de la misma categoria (por ejemplo, otros modelos de ~1B); la comparativa se limita a la fidelidad de cuantizacion y a la cadena de derivacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo instruct de ~1,2B, es esperable que herede los sesgos del dataset de entrenamiento original, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; en modelos de ~1B el riesgo de fabricacion de hechos es alto en tareas de conocimiento y razonamiento, aunque no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la model card; los idiomas soportados no estan disponibles. El ejemplo oficial usa -c 4096, por lo que no debe asumirse una ventana mayor sin verificar el modelo base.
- Restricciones de licencia: la licencia es lfm1.0 (license: other), con ficheros LICENSE y NOTICE en el repositorio; es necesario revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Cache KV: llama.cpp estandar no reproduce la cache KV personalizada de 2 bits del checkpoint original; se usa FP16/Q8, lo que incrementa el consumo de memoria respecto al diseno original.
- Cuantizaciones extremas: los niveles IQ1 e IQ2 presentan divergencias KL muy altas (hasta 2,8281 en IQ1_S con 29,98% de top-1) y no son recomendables para uso en produccion; Q4_K_M o superiores son el rango razonable.
- Repositorio grande: el repo ocupa 10,8 GB porque incluye todas las cuantizaciones; descargar solo el fichero deseado.
- Fecha de creacion y actualizacion en el Hub (diciembre de 2026) y copyright 2026 de Jiyong Youn (hletrd) y Xylolabs Inc. segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo origen: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kv1-1.2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/NOTICE
