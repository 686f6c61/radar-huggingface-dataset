# veermshah/Nanbeige4.3-33B-EAGLE3

## Resumen

Nanbeige4.3-33B-EAGLE3 es una cabeza de borrador (draft head) EAGLE-3 entrenada por el usuario veermshah sobre el modelo base Nanbeige/Nanbeige4.3-33B, un modelo de lenguaje de 33.000 millones de parametros. No es un modelo generativo autonomo: es una red auxiliar pequena que acelera la decodificacion especulativa en vLLM, prediciendo varios tokens futuros que el modelo objetivo verifica en una sola pasada.

La cabeza ocupa una unica capa de decodificador estilo Llama (hidden size 7168, 56 cabezas de atencion, 8 cabezas KV, MLP de 22016) y consume los estados ocultos del modelo objetivo en las capas 2, 26 y 49, fusionados mediante una capa FC. Predice sobre un vocabulario de borrador de 32.000 tokens que se mapea al vocabulario real de 166.912 tokens del modelo base mediante una tabla de desplazamiento `d2t`. El repositorio pesa 4,5 GB en BF16 y se publica bajo licencia Apache 2.0.

Su relevancia es practica: en una prueba en una DGX Spark con decodificacion greedy, el modelo con la cabeza alcanzo entre 1,54x y 2,21x mas velocidad que la decodificacion simple, con salida identica a nivel de token en modo batch-invariant. Es la primera version (v0) de una cabeza para este modelo base concreto y esta pensada para su uso con vLLM 0.34.0 y la libreria speculators 0.9.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (`Eagle3DraftModel`, formato speculators; vLLM la carga como `Eagle3LlamaForCausalLM`): una capa de decodificador Llama con hidden size 7168, 56 cabezas, 8 cabezas KV y MLP 22016 |
| Parametros totales | 2.237.102.336 (~2,24B) segun metadatos del Hub; ~1,04B entrenables mas una copia congelada de 1,2B del embedding de entrada del modelo objetivo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el modelo base; la atencion del borrador usa ventana deslizante de 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 4.474.231.400 bytes, BF16) |

## Arquitectura y entrenamiento

La cabeza implementa EAGLE-3 (paper arXiv 2503.01840): una unica capa de decodificador Llama que toma los estados ocultos del modelo objetivo en las capas `[2, 26, 49]` (numeracion de vLLM, flujo residual tras *i* capas de decodificador), los fusiona con una capa FC y predice sobre un vocabulario de borrador de 32.000 tokens. Ese vocabulario cubre el 97,93% de las ocurrencias de tokens entrenables en los datos de entrenamiento y se mapea al vocabulario del objetivo (166.912 tokens) mediante la tabla `d2t` almacenada en `model.safetensors`. La variante de normalizacion corresponde al brazo A del paper EAGLE-3: `norm_before_fc: false`, `norm_output: false` y `fc_norm` desactivado. El borrador usa atencion con ventana deslizante de 2.048 tokens. Solo admite encadenamiento de borradores (chain drafting); vLLM 0.34.0 no implementa tree drafting para EAGLE.

El entrenamiento se realizo con vLLM speculators 0.9.0 usando training-time test con 7 pasos de borrador desenrollados. Los datasets citados en la tarjeta incluyen allenai/WildChat-4.8M, lmarena-ai/arena-human-preference-140k, OpenAssistant/oasst2, nvidia/OpenCodeInstruct, nvidia/Nemotron-SFT-OpenCode-v1, nvidia/Nemotron-SFT-Agentic-v2, nvidia/OpenCodeReasoning, AI-MO/NuminaMath-CoT y nvidia/Nemotron-SFT-Math-v4. No se detalla el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El modelo base referenciado es la revision `df919e1e2cf077a22204c78b6c826bf3db18bc08` de Nanbeige/Nanbeige4.3-33B.

## Capacidades

- Aceleracion de decodificacion especulativa para el modelo base Nanbeige4.3-33B en vLLM 0.34.0 mediante `--speculative-config` con metodo `eagle3`.
- Prediccion de hasta 7 tokens de borrador por paso (valor recomendado k=3 como valor unico; k=4 por lotes de tamano 1, k=3 en lotes de 4 y k=4 en lotes de 16).
- Soporte de `num_speculative_tokens_per_batch_size` para ajustar k por tamano de lote.
- Salida identica a nivel de token al modelo base en modo batch-invariant (`VLLM_BATCH_INVARIANT=1`) con decodificacion greedy.
- Integracion con endpoints `/v1/chat/completions` y `/v1/completions` de vLLM (con `add_special_tokens: false` en prompts pre-renderizados para evitar doble BOS).
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, agentes, vision ni audio. Hereda las capacidades de generacion del modelo base cuando se sirve junto a el.

## Casos de uso

- Servicio de inferencia en produccion con vLLM: desplegar Nanbeige4.3-33B con `--speculative-config '{"method": "eagle3", "model": "veermshah/Nanbeige4.3-33B-EAGLE3", "num_speculative_tokens": 3}'` para reducir la latencia por token en un factor de 1,54x a 2,21x respecto a la decodificacion simple, segun la prueba en DGX Spark.
- Atencion al cliente automatizada: el modelo base con la cabeza acelera conversaciones multi-turno en `/v1/chat/completions`, manteniendo la salida identica al modelo base en modo greedy y batch-invariant, lo que permite servir respuestas deterministas con menor coste por token.
- Generacion de codigo en pipelines de CI/CD: el modelo base se entrena con datasets de codigo (OpenCodeInstruct, Nemotron-SFT-OpenCode, OpenCodeReasoning) y la cabeza reduce el tiempo de generacion en tareas de autocompletado o generacion de tests, donde los borradores aceptados suelen ser varios tokens por paso.
- Razonamiento matematico por lotes: con datasets como NuminaMath-CoT y Nemotron-SFT-Math-v4 en el entrenamiento, la cabeza acelera la generacion de cadenas de razonamiento largas; en la prueba de GSM8K con 128 tokens de salida se obtuvo una longitud media de aceptacion de 2,28 tokens por paso del objetivo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye manifest de hashes y logs, lo que permite reproducir la comparacion entre decodificacion simple y con cabeza EAGLE-3 en distintos niveles de concurrencia.
- Despliegue en hardware de un solo nodo (DGX Spark): la cabeza ocupa 4,5 GB en BF16 y se suma a los ~66 GB del modelo base en BF16, lo que permite servir el modelo completo en un nodo con memoria suficiente y obtener ganancias de velocidad sin cambiar el modelo base.

## Benchmarks y rendimiento

Prueba de sanidad del 2026-12-22 en una DGX Spark, objetivo en BF16, vLLM 0.34.0, k=3, modo thinking activado, decodificacion greedy (temperatura 0), 4 prompts de test de GSM8K, 128 tokens de salida por prompt, 1 repeticion. El autor advierte que la muestra es demasiado pequena para considerarla un benchmark.

| Concurrencia | Baseline (tok/s) | Con cabeza (tok/s) | Aceleracion |
|---|---:|---:|---:|
| 1 | 3,73 | 7,43 | 1,99x |
| 4 | 14,27 | 23,48 | 1,65x |

- Longitud media de aceptacion: 2,28 tokens por paso del objetivo (incluyendo el token propio del objetivo).
- Aceptacion por posicion: 0,66; 0,39; 0,23.
- Igualdad a nivel de token en modo batch-invariant (`VLLM_BATCH_INVARIANT=1`, lote 4): 4 de 4 salidas identicas al baseline, 0 discrepancias.
- Comprobacion de texto en la ruta servida en modo por defecto (no batch-invariant): 3 de 4 salidas identicas con concurrencia 1 y 2 de 4 con concurrencia 4. El autor atribuye las diferencias a errores de coma flotante entre la pasada de verificacion y la decodificacion simple, que pueden invertir tokens casi empatados; el baseline tambien muestra el mismo efecto entre lote 1 y lote 4 en 3 de 4 prompts.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cabeza requiere 4,5 GB en BF16 (`model.safetensors` de 4.474.231.400 bytes), ademas de la memoria del modelo base Nanbeige4.3-33B, que en BF16 ocupa aproximadamente 66 GB de pesos.
- GPU recomendadas: la prueba se realizo en una DGX Spark; no se especifican otras GPU en la informacion disponible. Para el modelo base en BF16 se necesita un nodo con al menos ~70 GB de memoria utilizable (por ejemplo, A100 80GB, H100 80GB o configuraciones multi-GPU).
- Cabe en GPU de consumo: no con el modelo base en BF16; la cabeza por si sola si cabe, pero no puede usarse sin el modelo objetivo.
- Opciones de despliegue: vLLM 0.34.0 con `--speculative-config` y metodo `eagle3`; la libreria de entrenamiento y formato es speculators 0.9.0. No se mencionan soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: en la prueba de sanidad, 3,73 tok/s de baseline frente a 7,43 tok/s con la cabeza a concurrencia 1, y 14,27 frente a 23,48 tok/s a concurrencia 4. La aceleracion global reportada por el autor es de 1,54x a 2,21x.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-33B-EAGLE3 (este) | Cabeza de borrador EAGLE-3 | 2,24B totales (~1,04B entrenables) | Ventana de borrador de 2.048 tokens; contexto del base no disponible | 1,54x-2,21x de aceleracion en DGX Spark | Apache 2.0 | Hugging Face (veermshah) |
| Nanbeige/Nanbeige4.3-33B | Modelo objetivo | 33B (segun nombre) | No disponible | Baseline de la comparativa | No disponible en la informacion | Hugging Face (Nanbeige) |
| Otras cabezas EAGLE-3 para modelos de 30B+ | Cabeza de borrador EAGLE-3 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otras cabezas EAGLE-3 comparables en la informacion proporcionada; la comparativa se limita al modelo objetivo y a la categoria generica.

## Limitaciones y advertencias

- Estado v0: es la primera version de la cabeza para este modelo base y la validacion se limita a una prueba de sanidad con 4 prompts; no hay benchmark completo publicado.
- No es un modelo autonomo: requiere servir Nanbeige4.3-33B con vLLM 0.34.0 y la configuracion especulativa; no funciona con otras versiones de vLLM ni con otros motores segun la informacion disponible.
- Dependencia de configuracion: `num_speculative_tokens` es obligatorio en la invocacion (el `speculative_tokens: 7` de `config.json` no se usa); si falta, vLLM 0.34.0 lanza error. El valor valido esta entre 1 y 7.
- Riesgo de desalineacion de capas o vocabulario: si la longitud de aceptacion ronda 1,0, las capas de captura (2, 26, 49) o el mapeo de vocabulario son incorrectos; conviene comprobar en el log la linea `Using Eagle3 auxiliary layers from config: (2, 26, 49)`.
- Diferencias de salida en modo por defecto: fuera del modo batch-invariant, las diferencias de coma flotante entre la pasada de verificacion y la decodificacion simple pueden invertir tokens casi empatados; el baseline tambien muestra este efecto entre lotes.
- Doble BOS con `/v1/completions`: en prompts pre-renderizados hay que enviar `"add_special_tokens": false` porque el BOS de Nanbeige es `<|im_start|>` y la plantilla de chat ya lo incluye.
- Solo chain drafting: vLLM 0.34.0 no soporta tree drafting para EAGLE, lo que limita la aceleracion maxima alcanzable.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Nanbeige4.3-33B tiene su propia licencia, no disponible en la informacion proporcionada; conviene verificarla antes de uso en produccion.
- Sesgos y alucinacion: no se documentan sesgos especificos de la cabeza; al heredar el comportamiento del modelo base, los riesgos de alucinacion del base se mantienen.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/veermshah/Nanbeige4.3-33B-EAGLE3
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Libreria speculators de vLLM: https://github.com/vllm-project/speculators
- Codigo, logs y write-up del autor: https://github.com/veermshah/speed-heads
