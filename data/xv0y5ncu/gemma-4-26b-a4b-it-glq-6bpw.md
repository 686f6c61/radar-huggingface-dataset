# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-6bpw

## Resumen

GLQ-6bpw es una cuantizacion del modelo multimodal `google/gemma-4-26B-A4B-it` realizada por el usuario `xv0y5ncu`. Se trata de una variante de pesos comprimidos a 6,0 bits por peso mediante GLQ (E8-lattice codebook, transformada de Hadamard aleatorizada y LDLQ), que se descomprimen al vuelo en kernels CUDA fusionados. El modelo base es un Gemma 4 de Google con arquitectura Mixture-of-Experts (el identificador indica 26B totales y 4B activos), disenado para entrada imagen-texto y salida de texto, con modo thinking.

La relevancia de esta ficha es practica: es una cuantizacion de 6 bpw que, segun el autor, mantiene la fidelidad del bf16 en tareas de razonamiento (AIME, MMLU-Pro) dentro del ruido estadistico de las muestras evaluadas, y su mayor ventaja no es el ahorro de pesos sino la posibilidad de combinarla con una cache KV E8 (aproximadamente 4x mas pequena), lo que permite contextos mas largos o mayor concurrencia en la misma VRAM.

El repo ocupa 21,1 GB y declara 10.545.504.206 parametros en safetensors, un dato que no coincide con el nombre "26B" del modelo base; conviene tratar esa cifra como la realmente almacenada en este checkpoint y no como el total del modelo original. La licencia declarada es Apache 2.0, aunque el modelo base remite a la licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, MoE segun nomenclatura A4B) con decodificador de texto cuantizado |
| Parametros totales | 10.545.504.206 (safetensors del checkpoint); el nombre del base indica 26B |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de serving usan `max_model_len=4096` y las evaluaciones emplean presupuestos de 16k, 32k y 64k tokens |
| Tipos de cuantizacion | GLQ 6,0 bits/peso uniforme (E8 shell codebook + RHT + LDLQ); torres de vision y audio en formato nativo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors; libreria transformers; compatible con vLLM mediante plugin `glq` |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el decodificador de texto de `google/gemma-4-26B-A4B-it`, un modelo multimodal de Google con torres de vision y audio que se conservan en su formato original. La cuantizacion usa un codebook de cascara E8, una transformada de Hadamard aleatorizada (RHT) y LDLQ, con 6,0 bits por peso uniformes sobre 7.885 capas cuantizadas. La calibracion se realizo con 128 muestras de 2.048 tokens de WikiText-2, y el SQNR medio de pesos reportado es de 27,06 dB.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO; esos datos pertenecen a la model card de Google, no a esta cuantizacion. La innovacion tecnica destacable es el par GLQ + cache KV E8: segun el autor, la cache KV se reduce aproximadamente 4x, lo que habilita contextos mas largos o mas peticiones concurrentes en la misma VRAM. Los pesos permanecen comprimidos en memoria y se descomprimen al vuelo mediante kernels CUDA fusionados.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, que es el modo de uso previsto por el autor.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); las torres de vision y audio no estan cuantizadas.
- Razonamiento matematico de competicion: evaluado en AIME-2024 y AIME 2025+2026 con presupuestos de hasta 64k tokens.
- Conocimiento general y profesional: evaluado en MMLU-Pro.
- Serving como endpoint compatible con OpenAI mediante `vllm serve`, lo que permite integrarlo en agentes de codigo como pi-code y opencode.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la integracion como endpoint OpenAI-compatible lo hace plausible.
- Capacidades multilingues: no disponibles.
- Etiquetas think para activar el modo de razonamiento (`enable_thinking=True` en la plantilla de chat).

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene en GLQ-6bpw un rendimiento de 28/30 en AIME-2024 y 54/60 en AIME 2025+2026, por lo que sirve para resolver problemas de competicion con cadenas de razonamiento largas y sin truncamientos adicionales respecto al bf16.
- Agentes de codigo en local: sirviendo con `vllm serve` en el puerto 8000 se obtiene un endpoint compatible con OpenAI que se puede conectar a pi-code u opencode mediante configuracion JSON, sin depender de APIs externas.
- Evaluacion de fidelidad de cuantizaciones: util como referencia para comparar tecnicas de cuantizacion a 6 bpw frente a bf16 en tareas de razonamiento con subconjuntos pareados y semilla fija.
- Despliegue con contexto largo: la combinacion con cache KV E8 reduce el coste de memoria por token, lo que permite mantener conversaciones o documentos largos en una GPU con VRAM limitada.
- Procesamiento de documentos con imagen: al conservar las torres de vision en formato nativo, puede recibir capturas, escaneos o graficos junto a preguntas de texto.
- Servicio de chat multi-turno: la plantilla de chat de gemma-4 y el endpoint OpenAI-compatible permiten montar un asistente conversacional con `temperature=1.0`, `top_p=0.95` y `top_k=64`, los parametros usados en las evaluaciones.
- Investigacion sobre cuantizacion extrema: el autor senala que GLQ rinde mejor en el rango de 2 a 4 bpw, por lo que este checkpoint a 6 bpw sirve como punto de control para estudiar el limite superior de la tecnica.

## Benchmarks y rendimiento

Resultados publicados por el autor, en modo thinking, subconjuntos pareados con semilla fija y pass@1 de una sola muestra. No son puntuaciones de leaderboard.

| Benchmark | bf16 base | GLQ 6bpw |
|---|---|---|
| MMLU-Pro (n=60, presupuesto 16k) | 91,7% (55/60) | 88,3% (53/60) |
| AIME-2024 (n=30, presupuesto 32k) | 93,3% (28/30) | 93,3% (28/30) |
| AIME 2025+2026 (n=60, presupuesto 64k) | 93,3% (56/60) | 90,0% (54/60) |
| Truncamientos a 64k en AIME 2025+2026 | 7/60 | 7/60 |

El autor indica que las diferencias estan dentro del ruido para n pequeno (IC del 95% aproximado de +-8% en MMLU-Pro y +-15% en AIME). Tambien advierte que la tarea `mmlu_pro` por defecto de lm-eval, sin plantilla de chat y con thinking desactivado, puntua en torno al 31% en ambas precisiones por un artefacto de extraccion de respuestas, por lo que recomienda evaluar siempre en modo thinking.

## Requisitos de hardware

- VRAM estimada: el repo pesa 21,1 GB en safetensors; a 6 bpw los pesos del decodificador ocupan menos que en bf16, pero hay que sumar las torres de vision y audio en formato nativo y la cache KV.
- La cache KV E8 reduce el consumo aproximadamente 4x frente a la cache estandar, lo que permite contextos mas largos o mas concurrencia en la misma VRAM.
- GPU recomendadas: no disponibles de forma explicita. Por el tamano del checkpoint, se necesita al menos una GPU con 24 GB para pesos y cache en configuraciones modestas; una A100 o H100 de 80 GB ofrece margen para contextos largos y varias peticiones concurrentes.
- GPU de consumo: no confirmado. El checkpoint de 21,1 GB no cabe en GPUs de 16 GB sin tecnicas adicionales; en una RTX 4090 de 24 GB podria intentarse con contexto corto, pero no hay datos publicados.
- Despliegue: vLLM es el runtime recomendado; tambien hay integracion con Transformers mediante `glq.hf_integration`. No se mencionan llama.cpp, Ollama ni TGI.
- Versionado critico: `transformers>=5.13.1,<5.15`; la version 5.15.0 rompe gemma-4 al mover la configuracion a por capa y hacer fallar `config.head_dim`. Verificado con 5.14.1 y vLLM 0.27.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLQ-6bpw (esta ficha) | 10.545.504.206 en safetensors | No disponible; evaluado hasta 64k | MMLU-Pro 88,3%; AIME-2024 93,3% | Apache 2.0 | Hugging Face, 50 descargas |
| google/gemma-4-26B-A4B-it (bf16) | 26B totales / 4B activos segun nombre | No disponible | MMLU-Pro 91,7%; AIME-2024 93,3% | Licencia Gemma 4 de Google | Hugging Face |
| Variante GLQ 4-bit mencionada por el autor | No disponible | No disponible | Trunco 14/60 en AIME 2025+2026 y quedo unos 5 puntos por debajo | Apache 2.0 | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las evaluaciones son de n pequeno (30 a 60 preguntas) y el propio autor las califica de comprobaciones de fidelidad, no de leaderboard; las diferencias frente a bf16 no son concluyentes.
- El dato de parametros del checkpoint (10.545.504.206) no coincide con el "26B" del nombre del modelo base; hay que verificar el total real antes de planificar capacidad.
- La cuantizacion solo afecta al decodificador de texto; vision y audio permanecen en formato nativo y consumen VRAM adicional.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es un riesgo inherente a los modelos generativos.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: aunque el repo declara Apache 2.0, el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- En produccion, fijar `transformers` por debajo de 5.15 y usar la guarda `__main__` en scripts con vLLM, porque el metodo de arranque `spawn` reimporta el archivo y puede provocar un bucle de procesos.
- El autor advierte que la ventaja de GLQ es mayor a 2-4 bpw; a 6 bpw el ahorro de pesos es modesto y el beneficio principal es la cache KV E8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-6bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Configuracion de opencode: https://opencode.ai/config.json
