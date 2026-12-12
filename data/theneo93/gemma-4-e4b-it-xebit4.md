# TheNeo93/gemma-4-E4B-it-XeBit4

## Resumen

Gemma 4 E4B-it XeBit4 es una cuantización comunitaria del modelo Gemma 4 E4B-it de Google DeepMind, publicada por el usuario TheNeo93 y orientada específicamente al runtime `xe-serve` sobre GPUs Intel Arc. El modelo base es un transformer multimodal de aproximadamente 4.298 millones de parámetros, ajustado para instrucciones (variante `it`), y esta versión redistribuye los pesos en un formato propietario de `xe-serve` denominado XeBit4, que cuantiza las proyecciones de atención y MLP mientras mantiene en BF16 las embeddings, el resto de tensores del decodificador y la torre de visión.

El interés de esta ficha no reside en un nuevo modelo de lenguaje, sino en una optimización de despliegue: permite ejecutar Gemma 4 E4B-it en hardware Intel Arc con un backend alternativo a llama.cpp, con soporte de decodificación especulativa mediante el modelo asistente oficial y con un rendimiento declarado de hasta 7.070 tok/s en prefill y 164,2 tok/s en decodificación sobre una Arc Pro B65 con el PR #76 del runtime. Es relevante para equipos que ya trabajan con Intel Arc y quieren evaluar `xe-serve` frente a soluciones GGUF convencionales.

La información disponible es limitada: no se publican datos de entrenamiento del modelo base, no hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la model card y el autor no documenta los idiomas soportados. Esta ficha refleja únicamente lo que la model card y los metadatos de Hugging Face permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B-it), cuantizado para `xe-serve` |
| Parametros totales | 4.298.161.450 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en el ejemplo de despliegue (`--max-seq 32768`) |
| Tipos de cuantizacion | XeBit4 (Hadamard-128, Group-16 RTN) en proyecciones de atención y MLP; BF16 en embeddings, otros tensores del decodificador y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards `model-*.safetensors` + índice), layout específico de `xe-serve` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B-it, de Google DeepMind, un transformer ajustado para instrucciones con capacidades multimodales (texto, visión, audio y vídeo en el modelo original). Esta redistribución no introduce ningún entrenamiento ni fine-tuning: el autor indica explícitamente que "no se realizó fine-tuning". La conversión parte de la revisión BF16 oficial `4ecc2ba` y aplica cuantización XeBit4 únicamente a las proyecciones de atención y MLP, usando una transformada de Hadamard de 128 y cuantización por grupos de 16 con redondeo al más cercano (RTN), implementada en Rust/OpenCL sobre Intel Arc.

Los pesos de embeddings, el resto de tensores del decodificador y la torre de visión y su proyector permanecen en BF16. La torre de audio y el proyector de audio fueron omitidos del paquete. El repositorio incluye un manifiesto de conversión (`conversion.json`) con la revisión de origen y los checksums SHA-256 de cada shard, lo que permite verificar la procedencia. La innovación técnica destacable no está en el modelo sino en el runtime: soporte de decodificación especulativa con el asistente oficial `google/gemma-4-E4B-it-assistant` (hasta 4 tokens por paso, salida greedy idéntica a la decodificación sin MTP) y kernels de atención XMX en el PR #76.

## Capacidades

- Generación de texto conversacional y ajuste a instrucciones, validado por el autor en chat de texto con modo thinking activado y desactivado.
- Modo thinking opcional, activable mediante `chat_template_kwargs.enable_thinking = true` en la API `/v1/chat/completions`.
- Decodificación especulativa con el modelo asistente oficial (multi-token prediction, MTP), con hasta 4 tokens por paso.
- Pesos de visión incluidos en el paquete, aunque el backend `xe-serve` todavía no los soporta; quedan para soporte futuro.
- Audio y vídeo no soportados en esta distribución (la torre de audio fue omitida).
- Tool calling y function calling: no documentado en la model card.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Despliegue de chat sobre Intel Arc: servir un endpoint compatible con `/v1/chat/completions` usando `xe-serve` y los pesos XeBit4, aprovechando que el formato está optimizado para GPUs Arc y evita la ruta GGUF convencional.
- Evaluación comparativa de runtimes en hardware Intel: medir prefill y decodificación de `xe-serve` frente a llama.cpp con un GGUF Q4_K_XL sobre la misma tarjeta y prompt, como hace el propio autor en la model card.
- Prototipado de asistentes con razonamiento explícito: activar el modo thinking para tareas que requieren cadenas de razonamiento y desactivarlo para respuestas rápidas de baja latencia, conmutando por petición.
- Procesamiento de prompts largos: el ejemplo de despliegue fija 32.768 tokens de contexto y el autor valida un prompt de 30.600 tokens, adecuado para resumir documentos extensos o mantener conversaciones multi-turno largas.
- Aceleración de inferencia con decodificación especulativa: integrar el asistente oficial con `--mtp-k 4` para aumentar el throughput de decodificación en producción sin alterar la salida greedy.
- Banco de pruebas para futuras capacidades de visión: al incluir la torre de visión en BF16, el paquete sirve como base para validar el soporte multimodal cuando `xe-serve` lo habilite.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento de inferencia, no de calidad. Medidos en una Intel Arc Pro B65 con límite de 200 W, prompt de 30.600 tokens, una petición, temperatura 1,0, top-p 0,95, top-k 64, `--mtp-k 4` y 2.048 tokens de salida:

| Build de xe-serve | Prefill (tok/s) | Decode (tok/s) | Time to first token |
|---|---|---|---|
| v0.11.0 E4B (`6ca61ab`), mediana de 4 ejecuciones | 740 | 85,5 | 41,4 s |
| PR #76 (abierto), mediana de 5 ejecuciones | 7.070 | 164,2 | 4,36 s |
| llama.cpp con GGUF Q4_K_XL y MTP n=4 (referencia del autor) | 5.656 | 148,5 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,6 GB en safetensors; la inferencia requiere al menos esa cantidad más overhead de KV cache para el contexto configurado (hasta 32.768 tokens).
- GPU recomendadas: Intel Arc Pro B65 es la única validada explícitamente por el autor. El runtime está diseñado para GPUs Intel Arc con soporte de kernels XMX.
- GPUs consumer: no hay validación documentada en GPUs consumer Intel Arc (por ejemplo, serie A o B de escritorio); el autor solo reporta pruebas en Arc Pro B65.
- Opciones de despliegue: `xe-serve` v0.11.0 o superior con su kernel pack correspondiente, mediante `xe-serve serve --model ./gemma-4-E4B-it-XeBit4 --max-seq 32768`. El layout de pesos es específico de `xe-serve`; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks. Con el PR #76 se alcanzan 7.070 tok/s de prefill y 164,2 tok/s de decodificación en Arc Pro B65; con la build v0.11.0 estable, 740 y 85,5 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| TheNeo93/gemma-4-E4B-it-XeBit4 | 4.298 M | 32.768 (configurable) | safetensors XeBit4 | Apache 2.0 | Intel Arc (`xe-serve`) |
| google/gemma-4-E4B-it (BF16) | 4.298 M | no disponible | safetensors BF16 | Apache 2.0 (según esta redistribución) | GPU genérica |
| GGUF Q4_K_XL de Gemma 4 E4B-it (referencia del autor) | 4.298 M | no disponible | GGUF | Apache 2.0 | CPU/GPU vía llama.cpp |

La comparación relevante es de formato y runtime, no de calidad: el modelo subyacente es el mismo en las tres filas. La ventaja de esta versión es el rendimiento en Intel Arc con `xe-serve` (7.070 tok/s de prefill frente a 5.656 tok/s de llama.cpp en la misma tarjeta y prompt); la desventaja es la dependencia de un runtime concreto y la ausencia de validación fuera de Arc Pro B65.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad, sesgos o alucinación para esta cuantización; el autor no incluye benchmarks de MMLU, HumanEval ni similares.
- La cuantización XeBit4 puede degradar la calidad respecto al BF16 original; no hay medición pública de esa pérdida.
- El layout de pesos es específico de `xe-serve`; no se puede cargar en llama.cpp, vLLM, TGI, Ollama ni otras herramientas estándar.
- Requiere `xe-serve` v0.11.0 o superior con el kernel pack correspondiente; el rendimiento máximo depende del PR #76, que está abierto y no fusionado en el momento de la publicación.
- Solo validado en Intel Arc Pro B65; no hay pruebas documentadas en otras GPUs Intel Arc ni en hardware no Intel.
- Visión, audio y vídeo no están soportados en esta distribución; la torre de audio fue omitida y la de visión está presente pero sin backend.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- Tool calling y function calling no documentados.
- El modelo base es de Google DeepMind; esta redistribución se ofrece bajo Apache 2.0, pero conviene revisar los términos del modelo original antes de uso comercial en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TheNeo93/gemma-4-E4B-it-XeBit4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión BF16 de origen: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Modelo asistente para MTP: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Release v0.11.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.11.0
- PR #64 (soporte de texto E4B): https://github.com/SergiioB/xe-serve/pull/64
- PR #76 (kernels XMX y MTP): https://github.com/SergiioB/xe-serve/pull/76
- Manifiesto de conversión: https://huggingface.co/TheNeo93/gemma-4-E4B-it-XeBit4/blob/main/conversion.json
- Model card original preservada: https://huggingface.co/TheNeo93/gemma-4-E4B-it-XeBit4/blob/main/UPSTREAM.md
