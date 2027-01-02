# shoumenchougou/RWKV7-G1o-2.9B-GGUF

## Resumen

RWKV7-G1o-2.9B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 "Goose" de 2.948 millones de parámetros, publicado por el usuario shoumenchougou a partir del checkpoint original de BlinkDL/rwkv7-g1. RWKV-7 es una arquitectura recurrente sin atención, lo que implica que el estado recurrente tiene un tamaño constante independiente de la longitud de la secuencia, frente al coste creciente del KV cache en transformers convencionales.

El modelo está pensado para inferencia local mediante llama.cpp y Ollama (con soporte de RWKV-7 a partir de la versión 0.33.2), con cinco archivos que cubren desde Q4_K_M (1,75 GiB) hasta FP16 (5,53 GiB). El checkpoint de origen tiene una ventana de contexto de 65.536 tokens y soporta doce idiomas, incluidos castellano, inglés, chino, francés, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.

Se distribuye bajo licencia Apache 2.0 y se trata de un modelo base, no de un asistente alineado por instrucciones: la model card advierte explícitamente de que el seguimiento de instrucciones puede ser inconsistente aunque se use la plantilla conversacional incluida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), recurrente causal sin atención (estado recurrente de tamaño constante) |
| Parámetros totales | 2.948.229.120 (2,9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (según el nombre del archivo de origen y `num_ctx` del Modelfile) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16; Q4_K_M, Q5_K_M y Q6_K usan embeddings Q6_K y cuantización activation-aware; Q8_0 usa embeddings Q8_0 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 archivos: Q4_K_M 1,75 GiB, Q5_K_M 2,06 GiB, Q6_K 2,39 GiB, Q8_0 3,03 GiB, FP16 5,53 GiB) |

## Arquitectura y entrenamiento

RWKV-7, denominado "Goose", es un modelo de lenguaje causal recurrente que sustituye la atención por un mecanismo de estado recurrente de tamaño fijo. Esto implica dos propiedades técnicas clave: el tamaño del estado no crece con la longitud de la secuencia (a diferencia del KV cache) y el coste de inferencia por token generado es constante. Aun así, el consumo total de memoria depende también de los pesos seleccionados, el runtime, la configuración de contexto, el tamaño de batch y el backend de hardware.

El checkpoint de origen (rwkv7-g1o-2.9b-20261231-ctx65536.pth, de 5.896.273.469 bytes) corresponde a la revisión G1o y está disponible en BlinkDL/rwkv7-g1. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; el modelo se presenta explícitamente como base y no alineado. La cuantización Q4_K_M, Q5_K_M y Q6_K utiliza cuantización activation-aware con embeddings en Q6_K, mientras que Q8_0 emplea embeddings Q8_0; el archivo FP16 se exporta directamente del checkpoint original.

## Capacidades

- Generación de texto autoregresiva en modo causal sobre ventanas de hasta 65.536 tokens.
- Interfaz conversacional mediante la plantilla "Go Bot" incluida en el Modelfile y la plantilla Jinja embebida en el tokenizador (`tokenizer.chat_template`).
- Soporte de doce idiomas: inglés, chino, francés, castellano, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Inferencia local con estado recurrente constante, adecuada para secuencias largas sin crecimiento del estado.
- Compatibilidad con llama.cpp y Ollama (versión 0.33.2 o posterior con soporte de RWKV-7).
- Etiquetas think: la model card menciona dos modos de razonamiento (thinking modes) que deben verificarse en los artefactos G1o.
- No es un modelo de visión, audio ni multimodal; no se documenta soporte nativo de tool calling o function calling.

## Casos de uso

- Generación de texto local en equipos de consumo: el archivo Q4_K_M de 1,75 GiB permite ejecutar el modelo en portátiles con 8-16 GB de RAM mediante Ollama, sin depender de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y el estado recurrente de tamaño constante facilitan tareas de resumen o extracción sobre textos extensos sin el crecimiento de memoria típico del KV cache.
- Prototipado de asistentes conversacionales multilingües: la plantilla "Go Bot" y el soporte de doce idiomas permiten montar un chat de pruebas en castellano, inglés, chino u otros idiomas con `ollama run rwkv7-g1o:2.9b`.
- Evaluación de arquitecturas recurrentes en investigación: útil para comparar latencia, memoria y calidad frente a transformers de tamaño similar en tareas de lenguaje, dado que el estado no crece con la secuencia.
- Inferencia en entornos con memoria limitada o edge: el coste constante por token y los archivos de 1,75-2,39 GiB lo hacen apto para dispositivos con GPU integrada o CPU, usando llama.cpp.
- Generación de texto en pipelines offline o con requisitos de privacidad: al ejecutarse localmente con pesos Apache 2.0, se puede integrar en flujos que no pueden enviar datos a terceros.
- Base para fine-tuning posterior: al ser un modelo base con licencia permisiva, sirve como punto de partida para ajustes específicos de dominio antes de cuantizar de nuevo a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamaño del archivo más el estado recurrente y el contexto de trabajo; orientativamente 2-3 GB para Q4_K_M, 2,5-3,5 GB para Q5_K_M, 3-4 GB para Q6_K, 3,5-4,5 GB para Q8_0 y 6-7 GB para FP16.
- GPU recomendadas: no se especifican en la model card; por tamaño, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter como A100 o H100 con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM para Q4_K_M; también en CPU con llama.cpp.
- Opciones de despliegue: Ollama (0.33.2 o posterior, con `Modelfile.ollama` incluido) y llama.cpp; no se documentan vLLM ni TGI para RWKV-7 en esta ficha.
- Latencia y throughput: no disponibles; la arquitectura garantiza coste constante por token generado, pero no se publican cifras concretas.
- Tamaño del repositorio en el Hub: 15,8 GB (incluye los cinco archivos GGUF y el Modelfile).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1o-2.9B-GGUF | 2,9B | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | GGUF en Hugging Face, Ollama, llama.cpp |
| BlinkDL/rwkv7-g1 (checkpoint original) | 2,9B (G1o) | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | Pesos .pth en Hugging Face |
| Modelos transformer de ~3B (p. ej. familia Llama/Qwen de tamaño similar) | ~3B | variable | Transformer con atención | variable según modelo | GGUF, safetensors, Ollama |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado: la model card advierte de que puede no seguir instrucciones de forma consistente aunque se use la plantilla conversacional.
- No se documentan evaluaciones de sesgos; al ser un modelo base entrenado con datos web multilingües, es esperable la presencia de sesgos no cuantificados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- La ventana de 65.536 tokens está indicada en el nombre del archivo de origen y en el Modelfile, pero no se documenta el rendimiento efectivo en longitudes cercanas al límite.
- El soporte de los dos modos de razonamiento (etiquetas think) debe verificarse en los artefactos G1o antes de usarlo en producción, según indica la propia model card.
- El autor de la cuantización (shoumenchougou) no es el autor original del modelo (BlinkDL); conviene validar los archivos con los SHA-256 publicados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un modelo base sin alineación de seguridad, el despliegue en producción requiere controles adicionales.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1o-2.9B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/bfad4172c32f2e819e5d03afd160c9ca8ad725f5/rwkv7-g1o-2.9b-20261231-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Web oficial RWKV: https://www.rwkv.com/
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
