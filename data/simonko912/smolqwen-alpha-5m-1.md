# simonko912/smolqwen-alpha-5m-1

## Resumen

SmolQwen-5M-1 (alpha) es un modelo de lenguaje conversacional de 5,21 millones de parametros de nucleo (7,57 millones contando la tabla de embeddings compartida y las tablas RoPE) desarrollado por Simonko912, un autor individual. Se entrena desde cero sobre un corpus curado multidominio y esta disenado para ejecutarse en CPU y en dispositivos con recursos muy limitados.

La version v3, publicada el 16 de diciembre, amplia el contexto a 8192 tokens (frente a 4096 en la version anterior), introduce prompting completo en formato ChatML con turnos de razonamiento (etiquetas think dentro del turno del asistente) y aplica una correccion de repeticiones tipo antidoom. El modelo usa una arquitectura hibrida de atencion lineal con compuertas (GDN-lite) y softmax/GQA con compuertas, con enmascaramiento causal consciente de documento, RoPE parcial, RMSNorm, SwiGLU y embeddings atados con sesgo de logits aprendido.

Su relevancia radica en servir como referencia reproducible de un chatbot funcional a escala de 5 millones de parametros, con pipeline completo de entrenamiento (pretrain, anneal, SFT y preferencia) y evaluaciones publicadas, lo que permite estudiar el comportamiento de modelos minimos en tareas de chat, razonamiento y QA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion lineal con compuertas (GDN-lite) + softmax/GQA con compuertas, enmascaramiento causal consciente de documento, RoPE parcial, RMSNorm, SwiGLU |
| Parametros totales | 5,21 M de nucleo; 7,57 M totales (incluye embeddings atados y tablas RoPE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible de forma oficial; el autor indica conversion a GGUF para llama.cpp / LM Studio |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `ckpt_mid_sft.pt`, `ckpt_mid.pt`) y safetensors (`model.safetensors`, mismos pesos EMA) |

## Arquitectura y entrenamiento

El modelo combina capas de atencion lineal con compuertas (GDN-lite) y capas de atencion softmax con GQA y compuertas, con enmascaramiento causal consciente de documento, RoPE parcial, normalizacion RMSNorm, activacion SwiGLU y embeddings atados con sesgo de logits aprendido. Incluye una cabeza MTP (multi-token prediction) con des-embedding compartido. El tokenizador es SentencePiece BPE con vocabulario de 8192 tokens.

El entrenamiento se divide en cuatro etapas: pretrain de mezcla amplia a seq_len 8192 sobre un corpus de ~1,01 B de tokens unicos (web, Cosmopedia, TinyStories, how-tos, trazas aritmeticas, QA de ciencia; ~20% de chat con turnos ChatML dentro del pretrain), anneal de hechos/QA de 2 epocas sobre una mezcla de 1,19 B de tokens a LR bajo, SFT completamente en ChatML con 81.000 vistas supervisadas (solo perdida en el lado de la respuesta, incluyendo 2.500 registros reales de razonamiento de `HuggingFaceTB/smoltalk2` `OpenThoughts3_1.2M_think`), y un fine-tune de preferencia tipo FTPO antidoom con 365 filas inyectadas de bucle, tether logit-MSE al modelo de referencia y 500 pasos. Optimizacion con Muon + AdamW, EMA y autocast en bf16.

## Capacidades

- Generacion de texto conversacional en formato ChatML con turnos de usuario y asistente.
- Modo de razonamiento con etiquetas think dentro del turno del asistente; el modelo emite el bloque cuando muestra trabajo intermedio.
- QA de hechos, ciencia y matematicas basicas a escala muy reducida.
- Instrucciones cortas y prosa breve.
- Ingles exclusivamente; no se documenta soporte multilingue.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio.
- Capacidad de chat limitada por el tamano: profundidad conversacional pequena y tendencia a bucles en decodificacion greedy.

## Casos de uso

- Prototipado de pipelines de chat en CPU: el modelo cabe en unos pocos MB y puede ejecutarse en entornos sin GPU para validar plantillas ChatML y parsers de etiquetas think antes de escalar a modelos mayores.
- Investigacion educativa sobre entrenamiento desde cero: el repositorio incluye `model.py`, `bench.py`, `eval_repeat.py`, `antidoom_smol.py` y `eval_std.py`, lo que permite reproducir el pipeline completo en un portatil.
- Experimentos de alineacion a escala minima: la etapa FTPO antidoom con 365 filas sirve como caso de estudio de correccion de bucles de repeticion en modelos de 5 M.
- Evaluacion de tecnicas de atencion hibrida: comparar GDN-lite + softmax/GQA con enmascaramiento consciente de documento frente a transformers clasicos en tareas de contexto largo (hasta 8192 tokens).
- Generacion de texto corto en dispositivos embebidos: respuestas breves de QA o completado de plantillas en entornos con memoria muy restringida.
- Banco de pruebas para cuantizacion y conversion a GGUF: validar flujos llama.cpp / LM Studio con un modelo diminuto y licencia permisiva antes de aplicar los mismos pasos a modelos de mayor tamano.

## Benchmarks y rendimiento

Evaluacion propia del autor (`bench.py`, 291 items, decodificacion greedy + puntuacion por reglas):

| Etapa | Prompts sin formato | Prompts ChatML |
|---|---|---|
| Pretrain (3 epocas) | 34,7 % | - |
| + anneal de hechos | 51,5 % | - |
| + SFT ChatML | 44,3 % | 37,8 % |
| + FTPO antidoom (checkpoint publicado) | 43,0 % | 38,8 % |

Desglose por categoria del checkpoint publicado en ChatML: instrucciones 47 %, ciencia 40 %, matematicas 22 %, sentido comun 47 %.

Sonda de repeticion antidoom (`eval_repeat.py`, 25 prompts, greedy): tasa de bucle 80 % -> 64 % en greedy y 38 % -> 20 % a temperatura 0,7.

Suite estandar (`eval_std.py`, scoring por log-probabilidad teacher-forced, splits completos, `ckpt_mid_sft.pt`):

| Tarea | n | acc | acc_norm | Notas |
|---|---|---|---|---|
| piqa | 1838 | 56,4 | 55,8 | |
| boolq | 3270 | 37,9 | 37,9 | |
| hellaswag | 10042 | 26,1 | 26,3 | |
| arc_easy | 570 | 35,1 | 27,0 | validation split |
| arc_challenge | 299 | 20,7 | 22,7 | validation split |
| openbookqa | 500 | 11,8 | 30,8 | |
| mmlu | 1531 | 25,1 | 23,1 | subconjunto del loader de datasets |
| lambada_openai | 5153 | 71,5 | 71,5 | ppl 92,6 |
| wikitext | - | - | - | word-PPL 1298, token-PPL 70,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en bf16/fp32 para los pesos (7,57 M de parametros); el repo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe ampliamente en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y en dispositivos moviles o embebidos.
- Opciones de despliegue: PyTorch con `model.py` y `sentencepiece` (flujo oficial); conversion a GGUF para llama.cpp y LM Studio; `chat_template.jinja` coincide con el formato de entrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencias de la misma categoria (modelos conversacionales de escala muy reducida, < 10 M de parametros), se pueden considerar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolQwen-5M-1 (alpha) | 5,21 M nucleo / 7,57 M totales | 8192 | Apache 2.0 | Hugging Face (simonko912) |
| SmolQwen-5M (v2) | ~5 M | 4096 | Apache 2.0 | Hugging Face (simonko912) |
| SmolQwen-alpha-5m | ~5 M | 8192 | Apache 2.0 | Hugging Face (simonko912) |

Las cifras de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada, salvo la referencia del autor de que v2 obtuvo 45,7 % en bare y 22,3 % en ChatML en su banco propio.

## Limitaciones y advertencias

- Escala muy reducida: profundidad conversacional limitada y conocimiento factual escaso; MMLU de 25,1 % y hellaswag de 26,1 %.
- Decodificacion greedy propensa a bucles cortos; el autor recomienda temperatura >= 0,7 o penalizacion de repeticion.
- Los prompts sin formato ChatML estan fuera de distribucion para el modelo SFT; es necesario usar la plantilla ChatML.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo elevado de alucinacion en QA factual y matematicas (22 % en la categoria de matematicas del banco propio).
- Etiquetas think: el modelo puede emitir bloques de razonamiento; los runtimes deben parsearlas correctamente para no mostrarlas como texto plano.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo es una version alpha sin garantias de calidad para produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/simonko912/smolqwen-alpha-5m-1
- Modelo predecesor: https://huggingface.co/simonko912/smolqwen-alpha-5m
- Dataset de razonamiento referenciado: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
