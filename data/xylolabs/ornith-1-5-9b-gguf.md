# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen
Ornith-1.5-9B-GGUF es la colección de cuantizaciones GGUF, calibradas con imatrix, del modelo ornith-ai/Ornith-1.5-9B (revisión `489cb979`), publicada por Xylolabs para su uso con llama.cpp y el resto del ecosistema GGUF (Ollama, LM Studio, servidores compatibles con OpenAI). El modelo base tiene 8.953.803.264 parámetros (aproximadamente 9B) y es un modelo de generación de texto de tipo conversacional; no se trata de un modelo nuevo, sino de una conversión lista para ejecutar en local.

El repo ofrece 18 variantes que abarcan desde IQ1_S (2,74 GB) hasta Q8_0 (9,79 GB), cubriendo así desde dispositivos con muy poca memoria hasta equipos de 16 GB de VRAM o Macs con Apple Silicon. La model card documenta métricas objetivas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2 y en prosa reservada), lo que permite elegir cuantización con un compromiso explícito entre tamaño y degradación.

Es relevante ahora porque permite ejecutar un modelo de ~9B con licencia MIT en hardware de consumo y con 32K de contexto en GPUs de 16 GB o más, algo útil para desarrollo local de asistentes conversacionales y prototipos de agentes sin depender de APIs externas. Los metadatos no especifican idiomas soportados ni datos de arquitectura o entrenamiento del modelo base.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer conversacional, según pipeline `text-generation`) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K (según la sección de hardware de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ1_M, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todas con calibración imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

Tamaño de cada cuantización (según la model card):

| Cuantizacion | Tamano |
|---|---:|
| IQ1_S | 2,74 GB |
| IQ2_XXS | 2,81 GB |
| IQ1_M | 2,88 GB |
| IQ2_XS | 3,29 GB |
| IQ2_S | 3,38 GB |
| IQ2_M | 3,61 GB |
| IQ3_XXS | 3,83 GB |
| Q2_K | 3,91 GB |
| IQ3_S | 4,29 GB |
| IQ3_M | 4,41 GB |
| Q3_K_M | 4,74 GB |
| IQ4_XS | 5,33 GB |
| IQ4_NL | 5,42 GB |
| Q4_K_S | 5,49 GB |
| Q4_K_M | 5,78 GB |
| Q5_K_M | 6,64 GB |
| Q6_K | 7,56 GB |
| Q8_0 | 9,79 GB |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B: la model card de la cuantización no indica número de capas, tipo de atención, arquitectura MoE ni si usa alguna técnica de atención eficiente. Todo lo que se puede afirmar es que el pipeline es `text-generation` con etiqueta `conversational`, que el checkpoint pesa 8.953.803.264 parámetros y que el contexto máximo indicado es de hasta 32K tokens.

Respecto al proceso de cuantización, Xylolabs indica que las variantes están calibradas con imatrix (importance matrix) para reducir la pérdida de calidad a precisiones bajas, lo que se traduce en que las cuantizaciones IQ (IQ1_a_IQ4) tengan métricas de fidelidad mejores que las cuantizaciones K clásicas de tamaño equivalente (por ejemplo, IQ2_M, 3,61 GB, con 75,41 % de acuerdo top-1 frente a Q2_K, 3,91 GB, con 76,89 %). No se documentan datos de entrenamiento del modelo base (número de tokens, composición del corpus, RLHF/DPO o destilación).

## Capacidades
- Generación de texto en modo conversacional, con plantilla de chat gestionada por llama.cpp.
- Ejecución local con llama.cpp, y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Contexto de hasta 32K tokens, adecuado para conversaciones y documentos medianos.
- Ecosistema GGUF: funciona en llama-cli, llama-server y, presumiblemente, en Ollama, LM Studio y TGI vía conversión, aunque la model card solo menciona llama.cpp.
- No hay evidencias de capacidades de visión, audio, tool calling o modo razonamiento en la información proporcionada: no disponibles.

## Casos de uso
- Asistente conversacional local: ejecutar `llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M` en un portátil con 8 GB de VRAM para mantener chats multi-turno con contexto de hasta 32K tokens, suficiente para conversaciones largas sin salir a la nube.
- Prototipado de agentes en local: usar la variante Q4_K_M (5,78 GB) como LLM de un agente que requiere tool calling, siempre que el modelo base lo soporte; la cuantización mantiene un 92 % de acuerdo top-1 con el modelo BF16.
- Despliegue en servidor con llama-server y API compatible con OpenAI: el tamaño del repo (85,9 GB) incluye todas las cuantizaciones, pero en producción se puede servir únicamente IQ4_XS o Q4_K_M para minimizar el consumo de memoria.
- Evaluación comparativa de cuantizaciones: el admin puede usar las tablas de divergencia KL y acuerdo top-1 para elegir el punto de equilibrio entre tamaño y calidad en su dominio (por ejemplo, IQ3_XXS con 79,28 % de top-1 a 3,83 GB frente a Q4_K_S con 91,50 % a 5,49 GB).
- Investigación de degradación por cuantización: investigadores pueden reproducir la medición de KL en WikiText-2 con el conjunto de cuantizaciones para analizar el efecto de imatrix en modelos de ~9B.
- Inferencia en Macs con Apple Silicon: gracias al respaldo Metal de llama.cpp, usar Q8_0 (9,79 GB) en un Mac de 16 GB de memoria unificada para mantener la calidad máxima (97,90 % de top-1 en WikiText-2).
- Generación de texto en dispositivos con muy poca memoria: IQ1_S (2,74 GB) permite ejecutar un modelo de 9B en GPUs de 4 GB, con una caída notable de calidad (47,68 % de top-1), útil para pruebas rápidas o entornos embebidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la fidelidad de la cuantización frente al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 2,74 GB | 1,618774 | 47,68 % | 1,907364 | 43,84 % |
| IQ2_XXS | 2,81 GB | 0,813835 | 61,18 % | 0,878383 | 61,16 % |
| IQ1_M | 2,88 GB | 1,091433 | 55,24 % | 1,264081 | 54,17 % |
| IQ2_XS | 3,29 GB | 0,482274 | 70,24 % | 0,498887 | 70,73 % |
| IQ2_S | 3,38 GB | 0,381608 | 72,86 % | 0,371429 | 74,44 % |
| IQ2_M | 3,61 GB | 0,330171 | 75,41 % | 0,331447 | 76,45 % |
| IQ3_XXS | 3,83 GB | 0,238964 | 79,28 % | 0,239151 | 79,37 % |
| Q2_K | 3,91 GB | 0,312257 | 76,89 % | 0,303031 | 77,53 % |
| IQ3_S | 4,29 GB | 0,147099 | 84,02 % | 0,140883 | 84,47 % |
| IQ3_M | 4,41 GB | 0,156161 | 83,94 % | 0,128934 | 84,92 % |
| Q3_K_M | 4,74 GB | 0,138756 | 84,95 % | 0,128388 | 85,04 % |
| IQ4_XS | 5,33 GB | 0,056063 | 91,04 % | 0,046336 | 90,92 % |
| IQ4_NL | 5,42 GB | 0,056834 | 90,68 % | 0,045374 | 91,23 % |
| Q4_K_S | 5,49 GB | 0,046676 | 91,50 % | 0,038525 | 91,46 % |
| Q4_K_M | 5,78 GB | 0,042200 | 92,09 % | 0,033990 | 92,08 % |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40 % | 0,010532 | 95,75 % |
| Q6_K | 7,56 GB | 0,012215 | 96,14 % | 0,005495 | 96,75 % |
| Q8_0 | 9,79 GB | 0,005353 | 97,90 % | 0,002106 | 98,13 % |

## Requisitos de hardware
- VRAM mínima estimada: unos 3 GB con IQ1_S/IQ2_XXS (calidad muy degradada); unos 6 GB con Q4_K_M; unos 10 GB con Q8_0, sin contar el overhead de contexto KV.
- La model card indica explícitamente que cabe en GPUs de 16 GB o más (y en Macs con Apple Silicon) con contexto de hasta 32K usando Q8_0 (9,8 GB).
- GPUs recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q8_0; RTX 4090, A100 o H100 pueden cargar Q8_0 con holgura y contexto 32K. En GPU de 8 GB, usar IQ4_XS (5,33 GB) o Q4_K_S (5,49 GB).
- Cabe en GPU de consumo: sí, desde una GPU con 4 GB usando IQ1_S (con pérdida de calidad significativa) hasta 16 GB con Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por formato GGUF es compatible con Ollama y LM Studio. La model card enlaza solo la guía de llama.cpp y el repositorio ggml-org/llama.cpp.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares
No se dispone de datos comparativos de benchmarks del modelo base con otros modelos de ~9B, y no se dispone de métricas de rendimiento de las alternativas. La comparativa se limita a propiedades objetivas del repositorio.

| Aspecto | Ornith-1.5-9B-GGUF | Ornith-1.5-9B (base) | Alternativas GGUF de ~9B |
|---|---|---|---|
| Parametros | ~8,95B (idénticos al base) | ~8,95B | no disponibles en la información |
| Contexto | hasta 32K | no disponible | no disponibles en la información |
| Cuantizaciones | 18 variantes calibr. imatrix (2,74–9,79 GB) | BF16/FP | variable según proyecto |
| Licencia | MIT | MIT (heredada) | no disponibles en la información |
| Formato | GGUF | safetensors | GGUF |
| Reputación | 32.176 descargas, 1 like | n/d | n/d |

## Limitaciones y advertencias
- No hay información publicada sobre sesgos, composición de los datos de entrenamiento ni evaluaciones de seguridad del modelo base: no se puede descartar un comportamiento sesgado o inapropiado.
- Riesgo de alucinación inherente a los modelos generativos; las métricas publicadas miden fidelidad numérica de la cuantización, no veracidad de las respuestas.
- Idiomas soportados no documentados: la tarjeta no especifica qué lenguas entiende o genera. No asumir un rendimiento equilibrado en castellano.
- Las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS tienen acuerdos top-1 por debajo del 62 %, lo que implica una pérdida de calidad visible; no se recomiendan para producción.
- No se declaran capacidades de tool calling, razonamiento o multimodalidad en la información proporcionada: no asumir que funcione como agente sin validación previa.
- Licencia MIT: permite uso comercial, pero conviene mantener los avisos de copyright correspondientes; el modelo base también es MIT.
- El repo pesa 85,9 GB porque incluye todas las cuantizaciones: al descargar, seleccionar únicamente el archivo de la variante deseada.
- No hay datos de latencia, throughput ni consumo de memoria con contexto 32K más allá de la indicación de "16 GB+"; probar antes de dimensionar producción.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
