# sal3mgo/Qwen4-35B-A3B-ViThink-Uncensored

## Resumen

Qwen4-35B-A3B-ViThink-Uncensored es una capa de adaptación en vietnamita construida sobre Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales y 3B activos con arquitectura híbrida de atención lineal y atención dispersa, ventana de contexto de 1M tokens y licencia Apache-2.0. El autor (sal3mgo) parte de la versión uncensored de AtomicChat (mediante abliteration) y añade un prompt de sistema, un bucle de orquestación search-first y un benchmark propio (ViThinkBench) para forzar que el razonamiento visible se emita en vietnamita y que las respuestas se apoyen en fuentes vietnamitas actuales.

El problema que aborda es concreto: los modelos generalistas piensan en inglés aunque se les pregunte en vietnamita, responden con conocimiento desactualizado sobre normativa local y rechazan peticiones legítimas. ViThink desactiva el razonamiento oculto (etiquetas think en inglés) y obliga a exponer los pasos en vietnamita, enruta las consultas a búsqueda web sobre fuentes vietnamitas con citas numeradas y fechas, y elimina los rechazos mediante la base uncensored.

La relevancia actual es metodológica: la versión v0 no entrena pesos nuevos, sino que demuestra que prompt más harness más benchmark pueden mejorar sustancialmente la utilidad percibida de un modelo open source en un idioma de recursos medios. Incluye además un LoRA experimental (ViCoT-3k, 14,2M parámetros) que reduce a la mitad la longitud de respuesta pero baja la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), según Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo y model card) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (según tags y model card) |
| Tipos de cuantizacion | GGUF: Q4_K_M (AD-Q4_K_M, 2 shards, ~36 GB), IQ2, IQ3; safetensors en la base |
| Idiomas soportados | Vietnamita (vi) y inglés (en) |
| Licencia | Apache-2.0 (modelo); MIT (código y prompt ViThink) |
| Formato de pesos | GGUF (text-only, sin vision tower), safetensors, adaptador LoRA (lora_v1/, lora_v1_gguf/) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parámetros totales y 3B activos por token, con atención híbrida que combina atención lineal y atención dispersa para sostener un contexto de 1M tokens. La versión de AtomicChat aplica abliteration (eliminación de direcciones de rechazo) sobre los pesos originales para obtener la variante uncensored. El autor no modifica la arquitectura ni reentrena los pesos en la v0: la contribución es un prompt de sistema, un bucle de orquestación que enruta consultas a búsqueda web (Brave, Tavily o Serper) sobre fuentes vietnamitas y una evaluación abierta.

El único entrenamiento real es el LoRA v1 experimental, entrenado sobre el conjunto ViCoT-3k con 14,2M parámetros. Según las mediciones del autor, ese LoRA reduce la longitud media de respuesta de 211 a 101 tokens (aproximadamente el doble de velocidad) pero baja la precisión de 87/100 a 82/100 en ViThinkBench-Holdout; con escala 0,5 obtiene 83/100. El autor lo marca explícitamente como experimental y no recomendado. No se dispone de datos sobre el número de tokens de preentrenamiento de la base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en vietnamita e inglés, con razonamiento visible en vietnamita (modo visible, sin etiquetas think ocultas).
- Razonamiento multi-paso con exposición de los pasos intermedios en el idioma de la consulta.
- Búsqueda web search-first: enruta la consulta, genera queries en vietnamita, recupera fuentes vietnamitas y cita con marcadores `[n]` y fechas.
- Soporte de tool calling y function calling a través del servidor llama.cpp con plantilla Jinja (`--jinja`).
- Modo agente con bucle de orquestación (harness `vithink_loop.py`) que coordina búsqueda y generación.
- Capacidades multilingües limitadas a vi y en; no se documentan otros idiomas.
- Contexto largo de 1M tokens para documentos extensos y conversaciones multi-turno.
- La versión GGUF es text-only: el vision tower no está incluido y el autor indica que no ha evaluado visión.

## Casos de uso

- Atención al ciudadano sobre normativa vietnamita: el bucle search-first consulta fuentes oficiales (por ejemplo vanban.chinhphu.vn) y cita con fecha, lo que permite responder preguntas sobre leyes recientes sin depender de conocimiento congelado en los pesos.
- Asistente de investigación jurídica o administrativa: con 1M tokens de contexto puede cargar expedientes, contratos o normativa extensa y razonar sobre ellos en vietnamita con pasos visibles para auditoría.
- Generación de código con tool calling: integrado en un servidor llama.cpp con plantilla Jinja, puede invocar funciones y encadenar llamadas en pipelines de desarrollo, aunque el foco del modelo es el idioma vietnamita.
- Análisis de documentos largos en vietnamita: informes, transcripciones o expedientes de hasta 1M tokens, con resumen y extracción de citas.
- Evaluación y benchmarking de modelos en vietnamita: el repositorio incluye ViThinkBench y el harness de evaluación, útil para investigadores que quieran medir calidad de razonamiento en vi con un protocolo reproducible.
- Educación y tutoría en vietnamita: el modo visible expone el razonamiento paso a paso, lo que facilita revisar el proceso y no solo la respuesta final.
- Prototipado de agentes de búsqueda con citas: el harness sirve como plantilla para construir asistentes que requieran trazabilidad de fuentes y fechas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ViThinkBench v0 (30 preguntas, modo visible) | 28/30 = 93,3% | Fallos en matemáticas de primaria y número de unidades administrativas |
| ViThinkBench-Holdout (100 preguntas) | 87/100 = 87,0% | Margen de error muestral aproximado de ±6 puntos porcentuales |
| Longitud media de respuesta | 211 tokens/pregunta | Modo v0 sin LoRA |
| LoRA v1 (escala 1,0) | 82/100 en Holdout, 101 tokens/respuesta | Experimental, no recomendado |
| LoRA v1 (escala 0,5) | 83/100 en Holdout | Experimental |
| Search-first (Ley de IA 2026) | Respuesta correcta 01/03/2026 | Cita vanban.chinhphu.vn y VOV2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones propias del autor sobre conjuntos pequeños, no comparables con leaderboards públicos.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa aproximadamente 36 GB en dos shards, por lo que requiere una GPU con al menos 40 GB de VRAM para cargar todas las capas (`-ngl 99`).
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU. En consumer GPU solo caben cuantizaciones IQ2 o IQ3, con velocidad reducida.
- El autor indica explícitamente que sin GPU de 40 GB o más hay que usar cuantizaciones más bajas (IQ2/IQ3), que funcionan pero son lentas.
- Despliegue: llama.cpp (`llama-server` con `--jinja`), GGUF compatible con llama.cpp con soporte para Qwen4. También hay pesos safetensors en la base para otros motores, aunque la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. El LoRA v1 experimental reporta aproximadamente el doble de velocidad por reducir a la mitad los tokens generados, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen4-35B-A3B-ViThink-Uncensored | 35B totales / 3B activos | 1M | Apache-2.0 (modelo), MIT (código) | Vietnamita-first, uncensored, search-first |
| Qwen4-35B-A3B (base oficial) | 35B / 3B activos | 1M | Apache-2.0 | Modelo generalista multilingüe |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | 1M | Apache-2.0 | Base uncensored sin capa vietnamita |
| Modelos vietnamitas open source de 7-13B | 7-13B | variable | variable | Especializados en vi, menor contexto |

La comparativa con modelos vietnamitas específicos no está disponible con datos verificables en la información proporcionada. La diferencia principal frente a la base oficial es la capa ViThink (prompt, bucle de búsqueda, benchmark) y la eliminación de rechazos; frente a la base de AtomicChat, la orientación a vietnamita y el razonamiento visible en ese idioma.

## Limitaciones y advertencias

- La v0 no entrena pesos: el "modelo ViThink" es en realidad prompt más harness. No hay mejora arquitectónica ni de pesos respecto a la base.
- La variante uncensored procede de abliteration y no ofrece garantías de seguridad; el autor desaconseja su uso en contextos infantiles, médicos, legales o de servicios públicos.
- El razonamiento oculto por defecto de la base está en inglés; el modo visible lo desactiva y fuerza la salida en vietnamita, pero sin el prompt de sistema ViThink el modelo puede identificarse erróneamente como Claude o Anthropic.
- Los benchmarks son pequeños (30 y 100 preguntas) con margen de error muestral de aproximadamente ±6 puntos porcentuales; no constituyen un leaderboard.
- La búsqueda depende de API de terceros (Brave, Tavily, Serper) y las fuentes pueden estar desactualizadas, ser de baja calidad o contener prompt injection; el autor recomienda abrir siempre el enlace original.
- El GGUF es text-only: el vision tower no está incluido y no se ha evaluado visión.
- El LoRA v1 es experimental y reduce la precisión; no se recomienda para producción.
- No existe afiliación oficial con Qwen/Alibaba, AtomicChat, Anthropic ni Brave.
- El modelo solo cubre vietnamita e inglés; no hay soporte documentado para otros idiomas.
- Riesgo de alucinación no cuantificado fuera de los conjuntos propios; el modo search-first mitiga parcialmente el problema pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sal3mgo/Qwen4-35B-A3B-ViThink-Uncensored
- Demo: https://huggingface.co/spaces/sal3mgo/vithink-demo
- Benchmark y archivos de evaluación: https://huggingface.co/datasets/sal3mgo/vithink-bench
- Dataset ViCoT-3k: https://huggingface.co/datasets/sal3mgo/vicot-3k
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
