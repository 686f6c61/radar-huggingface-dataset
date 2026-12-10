# qualcomm-ai-hub-community/Ornith-1.5-9B-Hi-Fi-fraQtl

## Resumen

Ornith-1.5-9B-Hi-Fi-fraQtl es una cuantización GGUF del modelo base ornith-ai/Ornith-1.5-9B (8.953.803.264 parámetros), publicada por el contribuidor fraQtl a través de la organización qualcomm-ai-hub-community. El repositorio ofrece dos variantes: un fichero Q4_K_M para llama.cpp, Ollama y LM Studio, y un fichero Q4_0 optimizado para el backend Hexagon NPU de llama.cpp en plataformas Snapdragon. La propuesta central es preservar al máximo el comportamiento del modelo original en bf16 tras la cuantización, con especial énfasis en tool calling y razonamiento.

El modelo base es un transformer de 9B parámetros orientado a generación de texto y tool calling, con licencia MIT. Esta versión cuantizada mantiene esa licencia y añade metadatos específicos para despliegue en dispositivo (on-device, edge, NPU). El tamaño de los ficheros ronda los 5,5 GB, lo que permite ejecución en hardware de consumo y en teléfonos de gama alta con NPU Snapdragon.

La relevancia de esta ficha radica en que el autor publica métricas de fidelidad frente al modelo original (KL divergencia, BFCL v4 live, MMLU-Pro, GSM8K, IFEval, EvalPlus) y comparativas directas con otras cuantizaciones populares (ornith-ai Q4_K_M y bartowski Q4_0), algo poco habitual en repos de cuantización. El resultado declarado es una mejora en la tasa de acierto de tool calling y en MMLU-Pro sin pérdida significativa en el resto de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ornith-1.5-9B; detalles internos del base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (llama.cpp, Ollama, LM Studio) y Q4_0 (Snapdragon Hexagon NPU) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Ornith-1.5-9B más allá de su naturaleza transformer y su tag de pipeline text-generation. Lo que sí detalla es el proceso de cuantización: se emplea redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar de round-to-nearest, con una importance matrix para guiar la asignación de precisión por tensor. El fichero Q4_K_M utiliza el mismo mapa de tipos por tensor que la cuantización oficial de ornith-ai (0 discrepancias de tipo sobre 250 tensores fijados), pero elimina el bloque MTP (next-n) que no se usa para predicción del siguiente token en llama.cpp.

El fichero NPU Q4_0 está empaquetado para el backend Hexagon de llama.cpp y se ha validado en un Snapdragon 8 Elite Gen 6 (SM8975). El autor declara que ambas variantes se han evaluado con decodificación greedy y thinking desactivado, con verificación sha256 de cada fichero en la misma ejecución. No se aportan datos sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de conocimiento general, con resultados medidos en MMLU-Pro (5.714 aciertos sobre 12.032 para Q4_K_M).
- Razonamiento matemático básico, medido en GSM8K (1.221 sobre 1.319 para Q4_K_M).
- Tool calling y function calling, evaluado con BFCL v4 live (1.639 sobre 2.251 prompts para Q4_K_M), incluyendo llamadas simples, múltiples, paralelas y paralelas-múltiples.
- Detección de irrelevancia: capacidad de decidir cuándo no invocar una herramienta (609 aciertos sobre el total de prompts de irrelevancia para Q4_K_M).
- Generación de código, con resultados en EvalPlus (392 sobre 563 para Q4_K_M).
- Seguimiento de instrucciones, medido en IFEval strict (373 sobre 541 para Q4_K_M).
- Ejecución on-device en NPU Snapdragon mediante el backend Hexagon de llama.cpp, con 14,33 tok/s de decodificación y 993 tok/s de prefill declarados.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de voz y texto en dispositivo móvil: el fichero NPU Q4_0 permite ejecutar el modelo en un Snapdragon 8 Elite Gen 6 con 14,33 tok/s de decodificación y 993 tok/s de prefill, adecuado para asistentes que deben responder sin conexión y sin enviar datos a la nube.
- Automatización de tool calling en agentes: el modelo mantiene 1.639 puntos en BFCL v4 live con Q4_K_M, incluyendo llamadas paralelas y detección de irrelevancia, lo que lo hace apto para orquestadores que deciden qué herramienta invocar en cada paso.
- Integración en pipelines de CI/CD para generación de código: con 392 aciertos en EvalPlus sobre 563 y formato GGUF compatible con llama.cpp, puede desplegarse en runners con GPU modesta para revisión y generación de parches.
- Atención al cliente multi-turno en edge: el tamaño de 5,5 GB y la licencia MIT permiten incrustar el modelo en aplicaciones de escritorio o servidores ligeros para conversaciones con contexto moderado, sin depender de APIs externas.
- Procesamiento de documentos con razonamiento: los 5.714 aciertos en MMLU-Pro sobre 12.032 indican capacidad suficiente para tareas de comprensión y respuesta sobre conocimiento general en entornos con recursos limitados.
- Evaluación y benchmarking de cuantizaciones: el repositorio publica métricas de KL, BFCL v4 y benchmarks de precisión con intervalos de confianza, lo que lo convierte en referencia para comparar técnicas de cuantización en modelos de 9B.
- Despliegue en portátiles con GPU de consumo: el fichero Q4_K_M de 5,6 GB cabe en GPUs con 8 GB de VRAM y se ejecuta con llama.cpp, Ollama o LM Studio sin configuración adicional.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, con thinking desactivado y decodificación greedy.

| Benchmark | fraQtl Q4_K_M | ornith-ai Q4_K_M | fraQtl NPU Q4_0 | bartowski Q4_0 |
|---|---|---|---|---|
| BFCL v4 live (2.251) | 1.639 | 1.564 | 1.628 | 1.531 |
| MMLU-Pro (12.032) | 5.714 | 5.594 | 5.611 | 5.446 |
| GSM8K (1.319) | 1.221 | 1.205 | 1.218 | 1.192 |
| IFEval strict (541) | 373 | 353 | 369 | 368 |
| EvalPlus (563) | 392 | 387 | 370 | 366 |

| Metrica adicional | Valor |
|---|---|
| KL de tarea, Q4_K_M vs ornith-ai Q4_K_M | 0,08175 vs 0,09580 (−14,7 %) |
| KL general, Q4_K_M vs ornith-ai Q4_K_M | 0,02223 vs 0,02187 (+1,7 %, no significativo) |
| KL de tarea, NPU Q4_0 vs bartowski Q4_0 | 0,13540 vs 0,20197 (−33,0 %) |
| KL general, NPU Q4_0 vs bartowski Q4_0 | 0,03895 vs 0,05146 (−24,3 %) |
| Respuestas correctas del original rotas, Q4_K_M | 101 (vs 162 de ornith-ai) |
| Respuestas correctas del original rotas, NPU Q4_0 | 125 (vs 209 de bartowski) |
| Decodificacion en Snapdragon 8 Elite Gen 6, NPU Q4_0 | 14,33 tok/s |
| Prefill en Snapdragon 8 Elite Gen 6, NPU Q4_0 | 993 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB para Q4_K_M y 5,5 GB para NPU Q4_0, más overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070, A10, L4). Para mayor throughput, A100 o H100 con llama.cpp o vLLM si se convierte el modelo.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores. En GPUs de 8 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y backend Hexagon de llama.cpp para Snapdragon. vLLM y TGI no se mencionan en la información disponible para formato GGUF.
- Latencia y throughput: en Snapdragon 8 Elite Gen 6 con backend Hexagon, 14,33 tok/s de decodificación y 993 tok/s de prefill. No se proporcionan datos de throughput en GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 live | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|---|
| fraQtl Q4_K_M (este repo) | 8,95B | no disponible | 1.639 | 5.714 | MIT | GGUF |
| ornith-ai Q4_K_M | 8,95B | no disponible | 1.564 | 5.594 | MIT | GGUF |
| fraQtl NPU Q4_0 (este repo) | 8,95B | no disponible | 1.628 | 5.611 | MIT | GGUF |
| bartowski Q4_0 | 8,95B | no disponible | 1.531 | 5.446 | MIT | GGUF |
| Ornith-1.5-9B original (bf16) | 8,95B | no disponible | 1.637 | no disponible | MIT | safetensors |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye otros modelos de 9B comparables. El modelo original en bf16 sirve como referencia de fidelidad: la cuantización fraQtl Q4_K_M iguala su puntuación en BFCL v4 live (1.639 vs 1.637), mientras que la cuantización oficial de ornith-ai pierde 73 puntos.

## Limitaciones y advertencias

- El repositorio no documenta la composición del dataset de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos heredados más allá de los benchmarks publicados.
- Riesgo de alucinación inherente a modelos de 9B: los resultados en MMLU-Pro (5.714 sobre 12.032, en torno al 47,5 %) indican que aproximadamente la mitad de las preguntas de conocimiento avanzado se responden incorrectamente.
- La longitud de contexto no está especificada en la información disponible; debe consultarse la model card del modelo base antes de usarlo en tareas con contexto largo.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe más allá del inglés implícito en los benchmarks.
- La licencia MIT permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden estar sujetos a condiciones adicionales no reflejadas en este repositorio.
- El fichero NPU Q4_0 está validado únicamente en Snapdragon 8 Elite Gen 6 (SM8975) con el backend Hexagon de llama.cpp; su funcionamiento en otras plataformas no está garantizado.
- El fichero Q4_K_M elimina el bloque MTP del modelo original; aunque el autor indica que no se usa para predicción del siguiente token, herramientas que dependan de ese bloque podrían no funcionar.
- Los benchmarks se han ejecutado con thinking desactivado; el rendimiento con modo de razonamiento activado no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Ornith-1.5-9B-Hi-Fi-fraQtl
- Repositorio canónico del contribuidor: https://huggingface.co/fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantización oficial del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Referencia GPTQ (Frantar et al., 2022): no disponible en la información proporcionada
- Documentación de llama.cpp: no disponible en la información proporcionada
- Documentación del backend Hexagon de llama.cpp: no disponible en la información proporcionada
