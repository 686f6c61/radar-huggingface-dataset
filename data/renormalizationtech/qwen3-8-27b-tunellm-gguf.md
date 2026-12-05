# RenormalizationTech/Qwen3.8-27B-tuneLLM-GGUF

## Resumen

Qwen3.8-27B tuneLLM GGUF es una cuantizacion de solo texto del modelo Qwen/Qwen3.8-27B, publicada por RenormalizationTech dentro de su proyecto tuneLLM. El paquete redistribuye un unico binario GGUF en cuantizacion Q4_K_M (16.742.036.832 bytes) obtenido a partir de los pesos originales de Qwen, excluyendo los componentes de vision y MTP (multi-token prediction) del modelo base. No incorpora adaptadores de tarea, adaptadores fusionados ni activation steering: es una conversion pura de pesos con extraccion text-only y cuantizacion.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5` en el repo) y cuenta con 26.895.998.464 parametros reales segun safetensors. La ficha del autor no detalla la longitud de contexto nativa del modelo original ni la composicion del dataset de entrenamiento; unicamente se documenta el procedimiento de cuantizacion y una evaluacion descriptiva de alcance reducido sobre MMLU y GSM8K.

La relevancia de esta publicacion es fundamentalmente metodologica: el autor documenta de forma exhaustiva la procedencia (revision upstream fijada, hashes de llama.cpp, entorno Python, hardware empleado) y hace publicos tanto los resultados como los fallos de validacion (por ejemplo, un diagnostico de equivalencia de logits que excedio la tolerancia). Es un artefacto util para quien necesite ejecutar el modelo en llama.cpp con trazabilidad estricta, no un modelo nuevo con capacidades adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); componentes de vision y MTP excluidos en este paquete |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico binario publicado); referencia interna BF16 GGUF no incluida; NF4 via bitsandbytes usada solo en evaluacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-text-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El paquete deriva de Qwen/Qwen3.8-27B, un transformer decoder-only de la familia Qwen3.5 con 26,9 mil millones de parametros. El autor no documenta en esta ficha el numero de tokens de entrenamiento, la composicion del corpus ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento; esa informacion corresponderia a la model card del modelo original de Qwen, no incluida en la informacion proporcionada. La unica transformacion aplicada aqui es la extraccion de la ruta text-only (exclusion de vision y MTP) y la cuantizacion a Q4_K_M sin importance matrix.

El proceso de evaluacion documentado es inusualmente detallado: se fija la revision upstream `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, se verifica paridad exacta de tokens entre el tokenizer de Hugging Face y el servidor de llama.cpp, se desactiva la reutilizacion de cache de prompt y se emplea generacion greedy con `enable_thinking=False` y limite de 512 tokens. El entorno registrado incluye PyTorch 2.12.0+cu130, Transformers 5.23.0, bitsandbytes 0.49.2, PEFT 0.21.0 y Accelerate 1.12.0, sobre una RTX A6000 de 48 GB (dos GPU para la referencia BF16 local). El autor advierte explicitamente que el diagnostico de equivalencia de logits con cache completa en NF4 excedio la tolerancia (diferencia absoluta maxima observada de 0,125) y que ese fallo se mantiene sin resolver.

## Capacidades

- Generacion de texto conversacional en modo no-thinking (la ruta evaluada y documentada).
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU en subconjunto reducido).
- Razonamiento matematico basico y resolucion de problemas aritmeticos (evaluado con GSM8K en subconjunto reducido).
- Comprension de documentos largos y extraccion de evidencia textual (evaluado con QASPER, 35 preguntas de desarrollo y subconjunto primario de 27 preguntas por brazo).
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible` en los tags del repo).
- Soporte de plantilla de chat de Qwen con control explicito de modo thinking mediante `enable_thinking`.
- Capacidades de vision: no disponibles en este paquete (excluidas deliberadamente).
- Capacidades de audio: no disponibles.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.

## Casos de uso

- Despliegue local en llama.cpp con trazabilidad estricta: el paquete incluye revision fijada, hashes de binario y comandos de reproduccion, lo que permite montar un servidor de completado verificable en entornos donde la procedencia del artefacto es un requisito. Adecuado por su enfasis en procedencia y verificacion.
- Evaluacion comparativa de cuantizaciones: el autor publica resultados Q4_K_M frente a NF4 y BF16 GGUF sobre los mismos subconjuntos, lo que sirve como referencia para estudiar el impacto de la cuantizacion en tareas de conocimiento y matematicas, con la cautela de que las muestras son pequenas.
- Procesamiento de documentos cientificos: el uso de QASPER como conjunto de evaluacion sugiere un encaje natural en pipelines de extraccion de evidencia textual de articulos, con prompts renderizados por el tokenizer de Hugging Face para garantizar paridad de tokens.
- Asistente de texto en hardware de gama alta para consumo: con 16,7 GB de pesos en Q4_K_M, cabe en GPU consumer de 24 GB (por ejemplo, RTX 4090) usando `-ngl 99`, lo que permite servir un modelo de 27B en una sola tarjeta.
- Reproduccion de experimentos academicos: la documentacion de entorno, revisiones y comandos de evaluacion facilita replicar las mediciones en laboratorio, incluyendo la verificacion de paridad de tokens entre tokenizer y servidor.
- Base para estudios de alineamiento o adaptacion: al ser un paquete sin adaptadores ni steering, sirve como punto de partida limpio para investigaciones que necesiten aplicar sus propias tecnicas sobre los pesos cuantizados.
- Despliegue en endpoints compatibles con la API de OpenAI: el tag `endpoints_compatible` permite integrarlo en infraestructura existente que consuma dicho contrato, con las limitaciones de contexto y modo thinking documentadas.

## Benchmarks y rendimiento

Los unicos datos publicados son subconjuntos descriptivos fijos, con batch uno, generacion greedy no-thinking y limite de 512 tokens. No constituyen un benchmark independiente final.

| Runtime | MMLU general | GSM8K numeric fallback | GSM8K strict |
|---|---:|---:|---:|
| HF/bitsandbytes NF4 (nativo) | 30/32 | 26/32 | 26/32 |
| llama.cpp Q4_K_M | 29/32 | 27/32 | 26/32 |
| llama.cpp BF16 GGUF (referencia local) | 29/32 | 26/32 | 25/32 |

Ademas, el screen incluye 35 preguntas de desarrollo de QASPER; el subconjunto primario de texto completo tiene 27 preguntas por brazo. El autor advierte que estos datos solapan con fixtures de desarrollo y retencion, que NF4 y llama.cpp difieren tanto en representacion como en backend, y que no se ejecuto una referencia BF16 en Transformers, por lo que el efecto propio de la cuantizacion NF4 no se aislo. No se publican resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,7 GB solo para pesos en Q4_K_M, mas overhead de contexto KV; con `-c 8192` y `-fa on` conviene reservar del orden de 20-22 GB en total.
- GPU recomendadas: RTX A6000 48 GB (hardware usado en la evaluacion), A100 40/80 GB, H100; tambien valido en RTX 4090 24 GB para el binario Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) con `-ngl 99`; en 16 GB no cabe el binario completo en VRAM y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con revision fijada en `provenance.json`; el autor proporciona comandos exactos. No se documentan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no se publican cifras aisladas de TTFT ni tokens por segundo; el autor indica que los tiempos registrados incluyen carga del modelo y las tareas, con jobs concurrentes y una referencia BF16 sharded, por lo que no son comparables como benchmark de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B tuneLLM GGUF (este) | 26,9 mil millones | no disponible | GGUF Q4_K_M | Apache 2.0 | Solo texto, sin adaptadores, evaluacion descriptiva reducida |
| Qwen/Qwen3.8-27B (base) | 26,9 mil millones | no disponible | safetensors (BF16) | Apache 2.0 | Incluye vision y MTP; referencia upstream |
| Referencia BF16 GGUF local | 26,9 mil millones | no disponible | GGUF BF16 | Apache 2.0 | No publicada; usada solo como control interno |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada, por lo que no se incluyen alternativas adicionales.

## Limitaciones y advertencias

- La evaluacion publicada usa subconjuntos muy pequenos (32 preguntas en MMLU y GSM8K, 35 en QASPER) que solapan con fixtures de desarrollo; no es un benchmark independiente ni permite conclusiones de rendimiento general.
- El diagnostico de equivalencia de logits con cache completa en NF4 excedio la tolerancia (diferencia absoluta maxima de 0,125) y el fallo permanece sin resolver; la paridad de tokens y las comprobaciones de recarga funcional no demuestran equivalencia numerica.
- El autor advierte que el modelo puede producir afirmaciones cientificas no respaldadas; el screen no establece fiabilidad cientifica.
- El paquete excluye vision y MTP, por lo que no puede usarse para tareas multimodales ni para decodificacion especulativa basada en MTP.
- Los resultados solo aplican a la ruta de tokens renderizada explicitamente con el tokenizer de Hugging Face y thinking desactivado; el comportamiento por defecto de la plantilla de chat de llama.cpp puede diferir y no fue evaluado.
- No se documentan sesgos conocidos, cobertura idiomatica ni limitaciones de contexto en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; la trazabilidad depende de usar la revision fijada de llama.cpp y los hashes publicados.
- El binario se distribuye como un unico archivo GGUF; no hay variantes de cuantizacion adicionales (Q5, Q8, IQ) en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3.8-27B-tuneLLM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tuneLLM: https://github.com/RenormalizationTech/tuneLLM
- Revision upstream fijada: `37561816e66b5b9153b1b64c10968c18c1e6f4a0`
- Commit verificado del artefacto: `8cce64fc0767c8efea134468b23079ef2d693a8c`
- Archivos de procedencia y evaluacion citados en la model card: `provenance.json`, `evaluation.json`, `verification.json` (alojados en el repositorio de Hugging Face)
