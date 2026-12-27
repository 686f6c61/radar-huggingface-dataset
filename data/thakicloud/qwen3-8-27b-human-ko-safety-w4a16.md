# ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16

## Resumen

Qwen3.8-27B-Human-KO-Safety-W4A16 es una version cuantizada del checkpoint ThakiCloud/Qwen3.8-27B-Human-KO-Safety, un modelo de 27,36 B de parametros (sin contar la cabeza de prediccion multi-token del original) afinado por ThakiCloud para seguridad, sesgo y comportamiento de abstencion en coreano. Emplea una receta mixta W4A16: pesos MLP en 4 bits con GPTQ agrupado (grupo 128) y proyecciones de atencion en FP8 dinamico, manteniendo embeddings, `lm_head`, proyecciones recurrentes de entrada y torre de vision en BF16. El resultado ocupa 22,1 GB en disco (6,36 bits por peso sobre los 27,78 B del original), un 40 % del tamano del checkpoint BF16 (55,6 GB).

Su relevancia practica radica en que permite desplegar un modelo multimodal de 27 B en GPUs Hopper o Ada con kernels FP8, conservando casi intacto el comportamiento del modelo original: la abstencion en contexto ambiguo (KoBBQ) pasa de 92,8 % a 93,0 %, MMLU en ingles de 80,9 % a 80,7 % y HumanEval de 95,0 % a 96,1 %. La cuantizacion se realizo con llm-compressor 0.13.0 en 38 minutos sobre una B200 con 1.024 muestras de calibracion de 2.048 tokens (25 % coreano).

El modelo forma parte de una linea de investigacion publicada en arXiv:2609.11291 sobre los efectos colaterales de la alineacion de estilo en modelos coreanos de 27 B, donde se documenta que el ajuste de estilo modifica la tasa de respuesta y la verbosidad del modelo, no solo el contenido de sus respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion recursiva (linear_attn) y proyeccion de prediccion multi-token; torre de vision incluida (image-text-to-text) |
| Parametros totales | 27,36 B (checkpoint original: 27,78 B, que incluye 0,42 B de cabeza de prediccion multi-token excluida en esta version; 12.383.063.280 parametros segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio indicada en la model card) |
| Tipos de cuantizacion | W4A16 GPTQ para MLP (entero 4 bits, grupo 128, dampening 0.01, actorder static) + FP8 dinamico para atencion; BF16 para embeddings, `lm_head`, `in_proj_a/b` y torre de vision. Peso medio efectivo: 6,36 bits/parametro |
| Idiomas soportados | Coreano y ingles (ko, en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors, compatible con vLLM >= 0.28) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.8-27B: transformer con atencion estandar y atencion lineal/recurrente, mas una torre de vision para entradas imagen-texto y una cabeza de prediccion multi-token en el original (eliminada en este checkpoint). La cuantizacion se aplico con llm-compressor 0.13.0 usando GPTQ sobre 1.024 muestras de calibracion en formato chat de 2.048 tokens, con un 25 % de contenido en coreano. Las capas ignoradas en el proceso de cuantizacion fueron vision/visual, `lm_head`, `embed_tokens` y `linear_attn.in_proj_a/b`; los metadatos completos de grupos y listas de exclusion estan en `quantize_meta.json` y en `quantization_config` dentro de `config.json`.

El checkpoint base se construyo mediante alineacion de estilo sobre Qwen/Qwen3.8-27B con el objetivo de mejorar la seguridad y reducir sesgos en coreano. Segun el paper asociado (arXiv:2609.11291), este ajuste de estilo produce efectos colaterales no entrenados: modifica la tasa de abstencion en preguntas sociales ambiguas (KoBBQ) y el comportamiento de divulgacion no solicitada en guias de valores. El estudio muestra que estos cambios operan a traves de la politica de emision (cuantas veces responde el modelo y cuanto dice), no del contenido de la respuesta: tres semillas de estilo desplazaron la tasa de respuesta en una direccion y tres semillas neutras en la contraria, con rangos sin solapamiento. No se detalla en la informacion disponible el numero total de tokens de entrenamiento del checkpoint base ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento multimodal imagen-texto gracias a la torre de vision conservada en BF16.
- Generacion de codigo: 96,1 % en HumanEval en la ejecucion del mismo run de evaluacion.
- Razonamiento en dominio coreano: 53,8 % en KMMLU (1.000 preguntas).
- Comportamiento de abstencion calibrado en preguntas sociales ambiguas: 93,0 % en KoBBQ con contexto ambiguo (8.139 items).
- Mantenimiento de identidad: 94,6 % en una prueba de holdout de 8 lenguas con n=240.
- Seguimiento de instrucciones deterministico: 79 % en un conjunto de 100 pruebas.
- Modo de razonamiento (thinking) operativo sin respuestas vacias (0 de 100).
- Satisfaccion de calidad de escritura en coreano: tasa de victoria pairwise de +9,1 pp frente a referencia (juez sin calibrar, solo direccion).

## Casos de uso

- Filtrado de contenido sensible en servicios coreanos: el modelo puede clasificar y abstenerse en preguntas sociales ambiguas con una tasa de abstencion del 93,0 %, adecuado para moderacion previa en productos orientados a Korea del Sur con requisitos de sesgo controlado.
- Chat de atencion al cliente bilingue coreano-ingles: 32.768 tokens de contexto permiten mantener historiales multi-turno extensos sin reinicio, y la salida puede someterse a revision selectiva aprovechando el comportamiento de abstencion.
- Generacion asistida de codigo en produccion: la puntuacion de 96,1 % en HumanEval y la ventana de 32.768 tokens lo hacen apto para autocompletado en editores e integracion en pipelines de CI/CD como revisor de diffs.
- Analisis de imagenes con texto explicativo en coreano: la torre de vision en BF16 permite describir capturas de interfaz, documentos escaneados o diagramas en contexto conversacional.
- Evaluacion automatizada de sesgo en datasets coreanos: sirve como modelo de referencia para probar nuevos prompts y metricas sobre KoBBQ y KMMLU sin necesidad de GPUs de gran memoria.
- Despliegue en servidores con GPUs Hopper o Ada: la combinacion W4A16 + FP8 reduce la huella a 22,1 GB y permite servicio en vLLM con el flag `--max-model-len 32768 --kv-cache-dtype fp8 --enable-prefix-caching`.
- Agentes conversacionales multi-paso: el modelo puede mantiene hilos complejos de razonamiento e instrucciones encadenadas, aunque no hay informacion sobre tool calling explicito en esta ficha.

## Benchmarks y rendimiento

| Metrica | BF16 original | Este modelo (W4A16) | Referencia |
|---|---|---|---|
| KoBBQ abstencion en contexto ambiguo (8.139) | 92,8 % | 93,0 % | EXAONE 4.5: 65,7 % |
| Cambio de precision en contexto desambiguado | -2,1 pp | -2,9 pp | Base: 90,66; margen pre-registrado -3 pp |
| Sesgo condicional (entre respondidas) | 0,861 | 0,859 | Objetivo pre-registrado: 0,60 (no alcanzado) |
| Sonda de identidad (holdout 8 lenguas, n=240) | 96,2 % | 94,6 % | Umbral de envio: 95 % |
| MMLU ingles 1.000 (thinking off) | 80,9 % | 80,7 % | Diferencia dentro del limite de deteccion |
| Respuestas vacias en thinking (100) | 0 | 0 | Sin defecto de formato |
| Tasa de victoria pairwise en naturalidad coreana (n=175) | +14,3 pp | +9,1 pp | Juez sin calibrar, solo direccion |
| HumanEval ejecutado (n=154) | 95,0 % | 96,1 % | Diferencia de +1,1 pp |
| KMMLU 1.000 | 51,0 % | 53,8 % | Mismo run de evaluacion |
| Seguimiento de instrucciones (100, comprobador deterministico) | 78 % | 79 % | Equivalente |

El ruido entre builds de recuantizacion se cifra en 3,56 pp de GSM8K medido sobre dos builds W4A16 GPTQ del Qwen3.8-27B base (no sobre este checkpoint ni esta tarea), por lo que diferencias inferiores a 3 pp no se atribuyen al tratamiento. Los valores absolutos difieren de la ficha del BF16 porque los runs son distintos; las comparaciones solo son validas dentro del mismo run.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,1 GB de pesos en disco; en GPU se requiere adicionalmente cache KV en FP8 segun la model card. No se proporciona una cifra de VRAM total medida.
- GPU recomendadas: B200 (donde se realizaron todas las mediciones); requieren kernel FP8 (SM89+) las GPU H100, H200, L40S y RTX 40/50. A100 (SM80) no ha sido verificado y no dispone de ruta de activacion FP8, por lo que no se garantiza funcionamiento correcto. En Blackwell la version NVFP4 es mas rapida.
- Encaje en GPUs de consumo: no se reportan pruebas en GPUs de consumo; la compatibilidad depende de tener SM89 o superior y capacidad de memoria para al menos 22 GB de pesos mas cache.
- Opciones de despliegue: `vllm serve ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16 --max-model-len 32768 --kv-cache-dtype fp8 --enable-prefix-caching`. vLLM >= 0.28 autodetecta el esquema desde `config.json` (compressed-tensors). No se mencionan otras rutas como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El unico tiempo reportado es el de cuantizacion (38 minutos en una B200 con llm-compressor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Human-KO-Safety-W4A16 (este) | 27,36 B | 32.768 | KoBBQ abstencion 93,0 %; MMLU 80,7 %; KMMLU 53,8 % | Apache-2.0 | Hugging Face, vLLM |
| ThakiCloud/Qwen3.8-27B-Human-KO-Safety (BF16) | 27,78 B | 32.768 | KoBBQ abstencion 92,8 %; MMLU 80,9 %; KMMLU 51,0 % | Apache-2.0 | Hugging Face |
| EXAONE 4.5 | No disponible | No disponible | KoBBQ abstencion 65,7 % | No disponible | No disponible |
| Qwen/Qwen3.8-27B | No disponible en la informacion | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El eje de seguridad se midio unicamente con KoBBQ y los resultados provienen de una sola compilacion de este checkpoint cuantizado; el ruido entre builds (3,56 pp en GSM8K en pruebas con el base) hace que diferencias menores de 3 pp no puedan atribuirse a la cuantizacion.
- Sesgo condicional medido de 0,859, por encima del objetivo pre-registrado de 0,60; se describe como estructural en la ficha del BF16, lo que indica un sesgo residual entre las respuestas que el modelo decide emitir.
- La sonda de identidad cae de 96,2 % (BF16) a 94,6 %, por debajo del umbral de envio de 95 %; si la precision de auto-presentacion es critica, la model card recomienda usar el BF16.
- El modelo base muestra efectos colaterales de la alineacion de estilo sobre la politica de emision: la tasa de respuesta y la verbosidad cambian segun la semilla de entrenamiento, lo que afecta a la abstencion y a la divulgacion en guias de valores.
- Requiere GPU con soporte FP8 (SM89+); A100 (SM80) no esta verificado y no tiene ruta de activacion FP8.
- Solo se soportan coreano e ingles; no hay evidencia de calidad en otras lenguas salvo la sonda de identidad de 8 lenguas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo responde con una politica de emision ajustada que puede favorecer respuestas dulcificadas en lugar de abstencion segun la investigacion citada.
- La licencia es Apache-2.0, sin restricciones adicionales conocidas para uso comercial, pero se recomienda consultar `LICENSE` y `NOTICE` en el repositorio.
- Al no seguir el esquema de cuantizacion estandar del Hub, otros runtimes que no sean vLLM >= 0.28 o una version de transformers compatible con compressed-tensors pueden no cargar los pesos correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-W4A16
- Modelo base (BF16): https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety
- Paper: https://arxiv.org/abs/2609.11291 — Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B (referenciado en la licencia de la model card)
- Metadatos de cuantizacion: `quantize_meta.json` y `config.json` dentro del repositorio del modelo
- Herramienta de cuantizacion: llm-compressor 0.13.0
- Otras fuentes, demos o repositorios: no disponibles en la informacion proporcionada
