# oneiron-dev/Qwen3-8B-DFlash2-GGUF

## Resumen

Qwen3-8B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev como conversion GGUF del checkpoint arbora-anon/arbora-qwen3-8b-dflash2-drafter. No es un modelo generativo autonomo: se carga junto a Qwen/Qwen3-8B en llama.cpp para acelerar la decodificacion de un solo usuario mediante borrado paralelo por bloques (block_size=16) con el tipo de especulacion draft-dflash2.

El borrador pesa 1.169.573.120 parametros en total (comparte embeddings y lm_head con el modelo objetivo) y se distribuye en dos cuantizaciones, Q4_K_M (692 MB) y Q8_0 (1,25 GB), bajo licencia Apache 2.0. Su relevancia actual radica en que los borradores publicos de GGUF para Qwen3-8B seguian siendo checkpoints DFlash v1 mas antiguos: en pruebas del autor en una RTX 4090 con llama.cpp, DFlash2 alcanza 271,47 tok/s frente a 129,51 tok/s del objetivo sin borrador (2,099x) y frente a 175,73 tok/s de DFlash v1 (1,545x), con un pico de 6554 MiB de VRAM.

Esta pensado para inferencia local en una sola GPU (8 GB a 24 GB de VRAM) en cargas de un unico usuario de programacion, matematicas, razonamiento y chat, donde la latencia por token es el cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash2 (borrado paralelo por bloques, block_size=16) sobre base Qwen3-8B; detalles internos de capas no disponibles |
| Parametros totales | 1.169.573.120 (comparte embeddings y lm_head con el modelo objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; probado con -c 4096 junto al objetivo Qwen3-8B |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 para Qwen/Qwen3-8B: genera propuestas de varios tokens en paralelo por bloques de 16 y el modelo objetivo las verifica en una sola pasada. Comparte los embeddings y la lm_head del objetivo, lo que reduce su huella a 1,17 mil millones de parametros y permite cargarlo con -md y --spec-type draft-dflash2 en llama.cpp (version b12377 o superior), sin parches ni cambios en el cliente. El checkpoint original es arbora-anon/arbora-qwen3-8b-dflash2-drafter, y esta publicacion es su conversion a GGUF.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones internas de atencion mas alla del mecanismo de borrado paralelo por bloques inherente a DFlash2. El autor indica que la verificacion multi-fila puede alterar argmaxes casi empatados en matmuls cuantizados; en la evaluacion realizada, todas las divergencias se confirmaron con margen de logit superior a 0,50 respecto al objetivo en decodificacion secuencial.

## Capacidades

- Generacion de texto asistida como borrador especulativo: acelera la decodificacion del objetivo Qwen3-8B, no genera respuestas finales por si mismo.
- Borrado paralelo por bloques (block_size=16) con verificacion en una pasada del objetivo.
- Compatible con decodificacion greedy y con muestreo no greedy (requiere --spec-draft-sampling probabilistic).
- Integracion directa en llama.cpp mediante --spec-type draft-dflash2, con soporte de KV cache cuantizada (q8_0) y flash attention.
- Orientado a cargas de un solo usuario; el autor documenta ajustes para 2-4 slots concurrentes (-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento propios: esas capacidades pertenecen al modelo objetivo Qwen3-8B.
- Soporte linguistico limitado al ingles segun los metadatos.

## Casos de uso

- Aceleracion de inferencia local de Qwen3-8B en una sola GPU: cargar el borrador con -md junto a Qwen3-8B-Q4_K_M.gguf en llama.cpp para pasar de 129,51 a 271,47 tok/s en RTX 4090, reduciendo la latencia percibida en chat interactivo de un usuario.
- Asistentes de programacion en local: en la categoria coding el autor mide 2,342x de velocidad frente a decodificacion plana, adecuado para autocompletado y generacion de codigo en estaciones de trabajo con 8-24 GB de VRAM.
- Razonamiento matematico interactivo: la categoria math alcanza 3,100x con longitud de aceptacion media de 6,30 tokens, util en herramientas de resolucion paso a paso donde el usuario espera respuestas largas.
- Extraccion de informacion estructurada: 2,596x en la categoria extraction, aplicable a pipelines locales de parsing de documentos con prompts moderados.
- Servidores de desarrollo y pruebas (dev servers): el ejemplo del autor levanta llama-server en el puerto 18080 con -np 1 y KV cache q8_0, valido para entornos de evaluacion y prototipado de aplicaciones sobre Qwen3-8B.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye metodologia reproducible (run NE-069-qwen3-8b-mtbench80-v2, 80 prompts, orden A/B/B/A) util para investigadores que comparan drafters DFlash v1 frente a DFlash2.
- Despliegue en GPU de consumo: con Q4_K_M el pico medido es de 6554 MiB junto al objetivo Q4_K_M y KV cache q8_0 a contexto 4096, por lo que cabe en tarjetas de 8 GB o superiores.

## Benchmarks y rendimiento

Evaluacion del autor en RTX 4090 con llama.cpp upstream, run NE-069-qwen3-8b-mtbench80-v2, 80 prompts (question.jsonl) en 8 categorias equilibradas, decodificacion greedy, un usuario, -c 4096, KV cache q8_0. El rival DFlash v1 es Anbeeld/Qwen3-8B-DFlash-b16-GGUF (Q4_K_M, n_max=15).

| Arm | tok/s ponderado | vs Plain (IC bootstrap) | vs ngram-mod | vs DFlash v1 | Longitud de aceptacion | Divergencias con margen grande |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 129,51 | baseline | — | — | — | — |
| ngram-mod | 131,49 | 1,015x | baseline | — | — | — |
| Anbeeld DFlash v1 | 175,73 | 1,357x | — | baseline | 2,52 | — |
| Arbora DFlash2 Q4_K_M | 271,47 | 2,099x [1,991; 2,218] | 2,065x | 1,545x | 4,15 | 0 |
| Arbora DFlash2 Q8_0 | 254,51 | 1,968x [1,869; 2,076] | 1,936x | 1,448x | 4,20 | 0 |

Desglose por categoria para Arbora DFlash2 Q4_K_M (diez prompts por categoria):

| Categoria | vs Plain | Longitud de aceptacion |
|---|---:|---:|
| coding | 2,342x | 4,54 |
| extraction | 2,596x | 4,95 |
| humanities | 1,796x | 3,57 |
| math | 3,100x | 6,30 |
| reasoning | 2,177x | 4,32 |
| roleplay | 1,688x | 3,31 |
| stem | 1,867x | 3,81 |
| writing | 1,865x | 3,69 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible; las metricas anteriores miden exclusivamente velocidad de decodificacion y aceptacion del borrador.

## Requisitos de hardware

- VRAM estimada: 6554 MiB de pico medido con objetivo Qwen3-8B-Q4_K_M, borrador ganador y KV cache q8_0 a -c 4096.
- Tamano de los ficheros del borrador: 692.674.528 bytes (Q4_K_M) y 1.249.239.008 bytes (Q8_0); el repositorio completo ocupa 2,0 GB.
- GPU recomendadas: RTX 4090 (medicion oficial); el autor indica que el rango objetivo es una sola GPU de 8 GB a 24 GB de VRAM.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con la configuracion Q4_K_M del objetivo y KV cache q8_0.
- Opciones de despliegue: llama.cpp b12377 o superior (llama-server con -md, --spec-type draft-dflash2, --spec-draft-n-max 15, -ngl 99, -ngld 99, -fa on, --cache-type-k q8_0, --cache-type-v q8_0, --jinja). No se mencionan vLLM, Ollama ni TGI.
- Throughput: 271,47 tok/s ponderado con Q4_K_M y 254,51 tok/s con Q8_0 en RTX 4090, un usuario, greedy, contexto 4096. No se publican cifras de latencia por token.
- Concurrencia: para 2-4 slots el autor recomienda -kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4; con batching intenso la decodificacion plana es mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 4090, tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-DFlash2-GGUF (este) | 1,17 B (borrador) | No disponible; probado a 4096 | 271,47 (Q4_K_M), 254,51 (Q8_0) | Apache 2.0 | Hugging Face, GGUF |
| Anbeeld/Qwen3-8B-DFlash-b16-GGUF (DFlash v1) | No disponible | No disponible | 175,73 | No disponible | Hugging Face, GGUF |
| ngram-mod (drafting n-gramas de llama.cpp) | No aplica | No disponible | 131,49 | Integrado en llama.cpp | Incluido en llama.cpp |
| Qwen3-8B sin borrador (baseline) | 8 B (objetivo) | No disponible en esta ficha | 129,51 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Prompts largos: la KV del borrador con atencion completa crece con la longitud del prompt y la aceptacion cae en entradas largas; el autor recomienda desactivar -md en prompts de varios miles de tokens.
- Concurrencia alta: con batching intenso la decodificacion plana supera a la especulativa; solo se documentan ajustes para 2-4 slots.
- Empates casi exactos en greedy: la verificacion multi-fila puede cambiar argmaxes en matmuls cuantizados; en la evaluacion todas las divergencias quedaron por debajo de 0,50 de margen de logit, pero el riesgo existe en produccion.
- Dependencia de version: requiere llama.cpp b12377 o superior con soporte de --spec-type draft-dflash2; versiones anteriores no funcionan.
- No es un modelo autonomo: no debe usarse como generador independiente; su unica funcion es acelerar Qwen3-8B.
- Idioma: metadatos limitados a ingles.
- Muestreo no greedy: exige anadir --spec-draft-sampling probabilistic; sin ese flag el comportamiento puede degradarse.
- Sesgos y alucinacion: no se documentan sesgos propios, pero al heredar embeddings y lm_head del objetivo y proponer tokens, cualquier sesgo o alucinacion del objetivo puede amplificarse si la verificacion falla en empates.
- Licencia: Apache 2.0 permite uso comercial; el checkpoint base arbora-anon/arbora-qwen3-8b-dflash2-drafter tambien figura como apache-2.0.
- Datos de sesiones de agente: el autor indica que los datos de investigacion detras del lanzamiento pueden licenciarse por contacto (contact@oneiron.dev), lo que no afecta a los pesos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Checkpoint original del drafter: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Borrador DFlash v1 comparado: https://huggingface.co/Anbeeld/Qwen3-8B-DFlash-b16-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto para licencias de datos de sesiones: contact@oneiron.dev
