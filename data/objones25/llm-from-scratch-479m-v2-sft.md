# objones25/llm-from-scratch-479m-v2-sft

## Resumen

`llm-from-scratch-479m-v2-sft` es un modelo de lenguaje conversacional de 479 millones de parametros desarrollado por el usuario objones25 como proyecto educativo, entrenado desde cero en una sola GPU. Se trata de la version ajustada con instrucciones (SFT) de la base v2, obtenida tras un unico pase empaquetado sobre el dataset SmolTalk. Su proposito es demostrar el ciclo completo de entrenamiento de un LLM (tokenizacion, preentrenamiento y ajuste supervisado) con recursos muy limitados, no competir con modelos de produccion.

La arquitectura es un transformer decoder-only de 20 capas, anchura 1440, atencion con 20 cabezas de consulta y 4 cabezas clave/valor (GQA), MLP SwiGLU de 3840 unidades, RMSNorm y RoPE con base 10.000. El contexto maximo es de 2.048 tokens y el vocabulario es un BPE a nivel de byte de 32.768 tokens. Los pesos se distribuyen en `safetensors` en float32 (repo de 1,9 GB) bajo licencia Apache 2.0.

Su relevancia actual es como referencia reproducible y barata para quien quiera estudiar el entrenamiento de un modelo de lenguaje pequeno con codigo propio (`packedlm`) y comparar el efecto del SFT frente a etapas adicionales de DPO. El propio autor advierte que es un proyecto educativo y que sus respuestas son a menudo incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, RMSNorm y RoPE |
| Parametros totales | 478.553.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), tokenizer.json (BPE a nivel de byte, 32.768 tokens) |
| Anchura | 1.440 |
| Capas | 20 |
| Cabezas de atencion | 20 de consulta, 4 clave/valor |
| MLP | SwiGLU, 3.840 de anchura |
| Normalizacion | RMSNorm antes de cada subcapa |
| Codificacion posicional | RoPE, base 10.000 |
| Embeddings | Proyeccion de salida compartida con la entrada |
| Token de parada | `[PAD]` (id 1) |

## Arquitectura y entrenamiento

El modelo sigue el diseno estandar de un transformer decoder-only: 20 bloques con atencion de consulta agrupada (20 cabezas Q y 4 KV, lo que reduce el coste de la cache de clave/valor), MLP SwiGLU de 3.840 unidades, RMSNorm previa a cada subcapa y RoPE con base 10.000. Los embeddings de entrada se reutilizan como proyeccion de salida (tied embeddings), practica habitual en modelos pequenos para reducir parametros. Tiene 478.553.760 parametros totales y una ventana de contexto de 2.048 tokens.

El preentrenamiento se realizo sobre el dataset `HuggingFaceFW/fineweb-edu`, segun indica la model card. Sobre esa base se aplico un ajuste supervisado (SFT) con un unico pase empaquetado sobre `HuggingFaceTB/smoltalk`: 1.972 pasos de 256 filas de 2.048 tokens, lo que supone 1,03 mil millones de posiciones empaquetadas sin padding, con perdida calculada unicamente sobre los turnos del asistente y su token de fin. Se uso AdamW con calentamiento lineal de 50 pasos hasta 3e-5 y decaimiento coseno hasta 3e-6. No hubo etapa de DPO. El entrenamiento se documento en un run de Weights & Biases (`objones25/llm-from-scratch-v2/cb2b1986`) y se ejecuto en una sola GPU. Comparte tokenizador y arquitectura con la version v1.

## Capacidades

- Generacion de texto autoregresiva en ingles con formato de chat delimitado por `<|user|>` y `<|assistant|>` (el prompt debe terminar en salto de linea tras `<|assistant|>`).
- Ajuste a instrucciones basicas: responde a preguntas factuales sencillas, definiciones y tareas cortas, segun los ejemplos de la model card.
- Razonamiento limitado: el vocabulario de salida y la perdida SFT no garantizan consistencia en tareas de varios pasos.
- Sin soporte documentado de tool calling ni function calling.
- Sin modo de pensamiento (thinking mode), vision ni audio.
- Multilingue: no; solo ingles.
- Capacidad de parada aprendida: el modelo termina generando el token `[PAD]` (id 1).

## Casos de uso

- Docencia y aprendizaje del ciclo de entrenamiento de LLMs: el repositorio `llm-from-scratch-v2` y los pesos permiten reproducir tokenizacion, preentrenamiento y SFT con codigo propio y presupuesto de una GPU.
- Investigacion sobre SFT frente a DPO: la comparativa publicada entre v2-sft y v1 (SFT + DPO) ofrece un punto de partida para estudiar el efecto de mas pasos de ajuste en modelos pequenos.
- Prototipado de pipelines de evaluacion: los benchmarks se ejecutan con `python -m packedlm.evaluate` sobre ARC-Easy, HellaSwag, PIQA y perdida en SmolTalk, sirviendo como banco de pruebas reproducible.
- Experimentos de empaquetado de secuencias: el entrenamiento uso 1,03B posiciones empaquetadas sin padding; el codigo y los pesos permiten repetir y modificar esa configuracion.
- Generacion de texto corto en ingles en entornos sin GPU dedicada: con 479M parametros y contexto de 2.048 tokens, cabe en GPUs de consumo para inferencia de demostracion.
- Base para comparativas de eficiencia de atencion: el uso de GQA (20 Q, 4 KV) con RoPE base 10.000 permite medir el impacto de la cache KV en modelos de este tamano.
- Evaluacion de riesgos de alucinacion en modelos pequenos: la model card incluye ejemplos de respuestas incorrectas (por ejemplo, la fecha de fin de la Segunda Guerra Mundial) utiles como casos de prueba negativos.

## Benchmarks y rendimiento

Los resultados publicados son de exactitud con intervalo bootstrap al 95 %, seleccionando la respuesta con mayor log-verosimilitud media por token:

| Modelo | ARC-Easy | HellaSwag | PIQA | Perdida SmolTalk |
|---|---|---|---|---|
| llm-from-scratch-479m-v2-sft (este modelo) | 47,8 % (45,7 % a 49,8 %) | 36,3 % (35,4 % a 37,3 %) | 66,6 % (64,4 % a 68,7 %) | 1,1522 |
| v1 (SFT y luego DPO) | 44,2 % (42,2 % a 46,2 %) | 35,8 % (34,9 % a 36,8 %) | 64,5 % (62,4 % a 66,7 %) | 1,1132 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,9 GB solo de pesos, mas cache KV y activaciones; en la practica alrededor de 2,5-3 GB con contexto de 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float32; A100, H100 o L4 sobran ampliamente. En GPUs de consumo, RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, con holgura en modelos con 6 GB o mas.
- Opciones de despliegue: el modelo no carga con `AutoModel` de Hugging Face Transformers; requiere el codigo propio del repositorio `llm-from-scratch-v2` (commit 9c7d67d26a9f) con las funciones `load_weights`, `format_prompt` y `generate_greedy`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El entrenamiento completo se realizo en una sola GPU, lo que da una idea del bajo requisito computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia |
|---|---|---|---|---|
| llm-from-scratch-479m-v2-sft | 478,6M | 2.048 | ARC-Easy 47,8 %, HellaSwag 36,3 %, PIQA 66,6 % | Apache 2.0 |
| llm-from-scratch-479m-v1 | 478,6M | 2.048 | ARC-Easy 44,2 %, HellaSwag 35,8 %, PIQA 64,5 % | Apache 2.0 (según repo del mismo autor) |

No hay datos de otros modelos comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un proyecto educativo y de que sus respuestas son a menudo incorrectas.
- Riesgo alto de alucinacion: en los ejemplos de la model card responde "The smallest prime number is $2^3 \cdot 3^2$" o situa el fin de la Segunda Guerra Mundial el 7 de diciembre de 1945 y habla de la Primera Guerra Mundial.
- Problemas de repeticion: de 200 prompts de comparacion, 113 terminan por si solos en 256 tokens y 60 se cortan por repetirse.
- Contexto muy corto (2.048 tokens): no apto para conversaciones largas ni documentos extensos.
- Solo ingles; sin capacidades multilingues.
- Sin tool calling, function calling ni modo de pensamiento.
- No compatible con `AutoModel` de Transformers ni con los cargadores estandar; requiere el codigo del proyecto para cargar pesos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio README y la ausencia de benchmarks estandar desaconsejan uso en produccion.
- Sesgos: entrenado sobre `fineweb-edu` y `smoltalk`, sin filtrado documentado de sesgos; no disponible informacion adicional.
- No se documentan cuantizaciones disponibles ni soporte en servidores de inferencia habituales.

## Enlaces

- [Hugging Face: objones25/llm-from-scratch-479m-v2-sft](https://huggingface.co/objones25/llm-from-scratch-479m-v2-sft)
- [Modelo base: objones25/llm-from-scratch-479m-v2-base](https://huggingface.co/objones25/llm-from-scratch-479m-v2-base)
- [Modelo v1: objones25/llm-from-scratch-479m-v1](https://huggingface.co/objones25/llm-from-scratch-479m-v1)
- [Repositorio de codigo y diseno: github.com/objones25/llm-from-scratch-v2](https://github.com/objones25/llm-from-scratch-v2)
- [Dashboard del proyecto](https://objones25.github.io/llm-from-scratch-v2/)
- [Dataset de preentrenamiento: HuggingFaceFW/fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [Dataset de SFT: HuggingFaceTB/smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smoltalk)
- [Run de entrenamiento en Weights & Biases: objones25/llm-from-scratch-v2/cb2b1986](https://wandb.ai/objones25/llm-from-scratch-v2/runs/cb2b1986)
