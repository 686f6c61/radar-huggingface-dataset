# sakrasilicon/sakra-t4-livechat-model-GGUF

## Resumen

`sakra-t4-livechat-model-GGUF` es el paquete de cuantizaciones GGUF del modelo `sakrasilicon/sakra-t4-livechat-model`, un modelo de 4.022 millones de parámetros (4,02 B) especializado en atención al cliente multi-turno, RAG con anclaje estricto al contexto y function calling nativo en JSON. Lo desarrolla Sakra Silicon y se construye sobre la arquitectura Qwen3-4B-Instruct-2507 de Alibaba, con licencia Apache 2.0.

El modelo está orientado a dos idiomas, indonesio e inglés, y su principal valor diferencial es la cuantización con calibración `imatrix` estratificada por dominio (12.288 tokens repartidos en 24 fragmentos de 512 tokens), que protege los pesos críticos del idioma indonesio y de la sintaxis JSON durante la compresión a 4 y 5 bits. El repositorio excluye deliberadamente cuantizaciones por debajo de 4 bits para garantizar la validez de esquemas JSON en `tool_call` y evitar derivas en el anclaje a procedimientos (SOP) a la escala de 4 B parámetros.

Es relevante ahora porque ofrece un modelo pequeño, ejecutable en CPU con 3-5 GB de RAM, con plantilla de chat y soporte nativo de herramientas incrustados en cada binario GGUF, lo que simplifica el despliegue en `llama-server --jinja`, Ollama y LM Studio sin configuraciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (excluidas Q2_K y Q3_K_*) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con calibracion imatrix en Q4_K_M, Q5_K_M y Q6_K) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4,02 B parámetros. Sobre él, Sakra Silicon aplica un ajuste orientado a inteligencia de cliente: conversaciones multi-turno de live chat, RAG con anclaje estricto al contexto y function calling dinámico en JSON con etiquetas `<tools>`, `<tool_call>` y `<tool_response>`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable está en el proceso de cuantización: calibración `imatrix` con `llama.cpp b13304` sobre 12.288 tokens estratificados por dominio, cubriendo soporte al cliente en indonesio, anclaje RAG a SOP, 78 esquemas de function calling JSON dinámico, identidad de Sakra Silicon y razonamiento estructurado. Cada archivo GGUF incrusta la cabecera `tokenizer.chat_template` verificada, lo que habilita el parseo nativo de `tools=[...]` estilo OpenAI en `llama-server --jinja`, Ollama y LM Studio.

## Capacidades

- Generación de texto conversacional multi-turno orientada a atención al cliente.
- RAG con anclaje estricto al contexto (SOP grounding).
- Function calling y tool calling nativo en JSON dinámico, con soporte de 78 esquemas.
- Razonamiento estructurado.
- Capacidades multilingües limitadas a indonesio e inglés.
- Identidad por defecto de Sakra Silicon incrustada en la plantilla de chat.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno de live chat con identidad de marca incrustada y anclaje a procedimientos internos, adecuado por su ajuste específico al dominio y su soporte de dos idiomas.
- RAG sobre base de conocimiento de soporte: el anclaje estricto al contexto reduce derivas respecto a los SOP recuperados, lo que permite construir pipelines de respuesta fundamentada en documentación corporativa.
- Orquestación de agentes con function calling: los 78 esquemas JSON calibrados y el soporte nativo de `tools=[...]` permiten integrar el modelo en flujos de consulta a APIs internas (estado de pedidos, tickets, devoluciones) desde `llama-server --jinja`.
- Despliegue en CPU para servidores de producción: la variante Q5_K_M (2,89 GB) rinde 10,53 tok/s de generación y 41,9 tok/s de procesamiento de prompt en `x86_64` con AVX2 y 8 hilos, suficiente para chat de soporte con baja concurrencia.
- Asistente en dispositivos edge o VPS compactos: Q4_K_M (2,50 GB) cabe en 4-8 GB de RAM y alcanza 14,00 tok/s en CPU, apto para portátiles o contenedores pequeños.
- Clasificación y enrutado de tickets: el modelo puede emitir llamadas JSON estructuradas para categorizar incidencias y derivarlas al departamento correspondiente, aprovechando la validez de esquema garantizada por la cuantización.
- Evaluación de fidelidad a SOP en auditoría: las comprobaciones funcionales de 4/4 en todas las variantes permiten usar el modelo como referencia para validar respuestas de otros sistemas frente a procedimientos documentados.

## Benchmarks y rendimiento

Métricas medidas sobre los binarios GGUF empaquetados. Perplejidad en `llama-perplexity` sobre 10 fragmentos de 512 tokens no vistos (referencia BF16 sin pérdida: 4,9893 ± 0,2562). Velocidad en `llama-bench` sobre `x86_64` con AVX2, 8 hilos de CPU, sin GPU (`pp128` procesamiento de prompt, `tg64` generación).

| Cuantizacion | Tamano | Reduccion | BPW | Perplejidad (Δ vs BF16) | CPU tg64 / pp128 | RAM estimada | Verificacion live |
|---|---|---|---|---|---|---|---|
| Q8_0 | 4,28 GB | -46,8% | 8,51 | 4,9861 (-0,06%) | 6,75 / 31,9 tok/s | ~4,9 GB | 4/4 PASS |
| Q6_K | 3,31 GB | -58,9% | 6,58 | 4,9667 (-0,45%) | 9,20 / 39,3 tok/s | ~3,9 GB | 4/4 PASS |
| Q5_K_M | 2,89 GB | -64,1% | 5,75 | 4,9967 (+0,15%) | 10,53 / 41,9 tok/s | ~3,4 GB | 4/4 PASS |
| Q4_K_M | 2,50 GB | -69,0% | 4,97 | 5,0762 (+1,74%) | 14,00 / 39,6 tok/s | ~3,0 GB | 4/4 PASS |

La variante recomendada para producción y herramientas es Q5_K_M, con una deriva de perplejidad de solo +0,15% respecto a BF16. Q4_K_M es la opción más rápida y ligera, con +1,74% de deriva.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~4,9 GB (Q8_0), ~3,9 GB (Q6_K), ~3,4 GB (Q5_K_M), ~3,0 GB (Q4_K_M).
- GPU recomendadas: no disponible; el modelo está optimizado para CPU con AVX2.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4-6 GB de VRAM o más (por ejemplo, RTX 3060 6 GB o superiores), aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: `llama.cpp` (`llama-server --jinja`), Ollama, LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput en CPU (x86_64, AVX2, 8 hilos): generación de 6,75 a 14,00 tok/s y procesamiento de prompt de 31,9 a 41,9 tok/s según la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sakra-t4-livechat-model-GGUF | 4,02 B | No disponible | id, en | Apache 2.0 | GGUF |
| Qwen3-4B-Instruct-2507 | 4 B | No disponible | Multilingüe | Apache 2.0 | Safetensors, GGUF |
| sakrasilicon/sakra-t4-livechat-model | 4,02 B | No disponible | id, en | Apache 2.0 | No disponible |

El modelo es una cuantización GGUF del ajuste de Sakra Silicon sobre Qwen3-4B-Instruct-2507. Frente al modelo base de Alibaba, añade especialización en soporte al cliente en indonesio, anclaje RAG y esquemas de function calling calibrados. No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: presente como en cualquier modelo de 4 B parámetros; el anclaje estricto al contexto mitiga la deriva en RAG, pero no la elimina.
- Limitaciones de idioma: solo indonesio e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Limitación de contexto: la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft.
- Caveat de producción: las cuantizaciones por debajo de 4 bits están excluidas deliberadamente porque comprometen la validez de esquema JSON en `tool_call`; no se recomienda generar variantes Q2_K o Q3_K_*.
- El modelo no ha sido evaluado en GPU en la información disponible; los datos de rendimiento corresponden exclusivamente a CPU x86_64 con AVX2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sakrasilicon/sakra-t4-livechat-model-GGUF
- Modelo base (ajuste Sakra Silicon): https://huggingface.co/sakrasilicon/sakra-t4-livechat-model
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
