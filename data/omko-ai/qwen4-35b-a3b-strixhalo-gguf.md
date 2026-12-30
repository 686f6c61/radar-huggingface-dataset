# omko-ai/Qwen4-35B-A3B-StrixHalo-GGUF

## Resumen

Qwen4-35B-A3B-StrixHalo-GGUF es una cuantización en 4 bits del modelo Qwen4-35B-A3B, un mixture-of-experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, publicado por el usuario `omko-ai` y derivado del modelo base `Qwen/Qwen4-35B-A3B` (Apache-2.0). La variante está empaquetada como un único fichero GGUF de 32,0 GB (20,5 GB de pesos más una tabla de embeddings por capa de 11,5 GB) pensado específicamente para ejecutarse en GPUs integradas AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) con 128 GB de memoria unificada y ROCm.

El aspecto más relevante es que el autor ha retranidado el bloque de multi-token-prediction (MTP, `blk.40`) del modelo para que actúe como draft head en decodificación especulativa, de modo que el modelo "borrador" prediga por sí mismo sus propios tokens siguientes y acelere la decodificación. Con una sola petición el autor reporta unos 105 tok/s de decodificación y unos 2.100 tok/s de lectura de prompt, con contexto probado de hasta 65.536 tokens. Frente al original en BF16, la divergencia KL media es de 0,0656 en un conjunto mixto de prompts y de 0,0465 en textos largos (8K–64K tokens).

La relevancia práctica es doble: por un lado es una pieza de infraestructura para desarrolladores que quieren llevar un MoE de 35B a hardware AMD de consumo/profesional con memoria unificada; por otro, los requisitos técnicos son estrictos (kernel Linux, firmware, podman, un runtime concreto con parches), por lo que el modelo solo es útil dentro de ese stack concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en transformer, con bloque de multi-token-prediction (MTP) usado como draft head |
| Parámetros totales | Aproximadamente 35B (base); 56.376.690.560 elementos de peso en los metadatos del Hub |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 65.536 tokens probados en esta build |
| Tipos de cuantización | Cuantización 4-bit; expertos enrutados principalmente en IQ4_XS |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OOML (`license: other`, `license_name: ooml`); el modelo base es Apache-2.0 |
| Formato de pesos | GGUF, en un único fichero `Qwen4-35B-A3B-StrixHalo-OM-IQ4_XS-32.0GB.gguf` de 32,0 GB |
| Runtime requerido | Gufo 0.40.0 (816c2f8a) con parches del autor, lanzado mediante `omko` 0.7.1 en la imagen de contenedor de Gufo |
| Hardware destino | AMD Ryzen AI Max+ 395 (Strix Halo, Radeon 8060S, gfx1151), 128 GB de memoria unificada |
| Pipeline | text-generation |
| Parámetros de inferencia | Decodificación especulativa con `--speculative mtp`, draft head `blk.40` retrainado |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B de parámetros con aproximadamente 3B activos por token, lo que permite servir una capacidad de modelo grande a un coste de cómputo por token equivalente al de un modelo de 3B. Esta build concreta es una cuantización a 4 bits en la que los expertos enrutados se almacenan mayoritariamente en IQ4_XS; el fichero resultante ocupa 32,0 GB, de los cuales 20,5 GB corresponden a pesos y 11,5 GB a la tabla de embeddings por capa que acompaña a todas las builds del modelo.

La innovación principal de esta receta es el retrainado del bloque MTP (`blk.40`), que el modelo original ya incluye como mecanismo de predicción multi-token y que aquí se reentrena para usarse como draft head en decodificación especulativa bajo la bandera `--speculative mtp`. La receta de cuantización se denomina "Omko Fit v1" y está documentada en el changelog del repositorio. Los datos de entrenamiento originales del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. Como referencia de fidelidad de la cuantización, el autor reporta una divergencia KL media de 0,0656 en un conjunto retenido de prompts mixtos y de 0,0465 en textos largos de 8K a 64K tokens frente al modelo original en BF16; las puntuaciones de tareas concretas frente al original no estaban medidas en el momento de la publicación.

## Capacidades

- Generación de texto libre y en modo conversacional (`conversational` en los metadatos).
- Inferencia de texto con ventana de contexto validada de hasta 65.536 tokens.
- Razonamiento de múltiples pasos y seguimiento de conversaciones multi-turno con historial largo.
- Decodificación especulativa con draft head MTP retrainado, que acelera la generación a costa de un bloque adicional de parámetros.
- Exposición mediante una API compatible con OpenAI (`/v1/completions`, `/v1/models`) desde el servidor `omko serve`.
- Ejecución autocontenida en contenedor con ROCm embebido en la imagen, sin necesidad de instalar ROCm en el host.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información proporcionada.

## Casos de uso

- Asistente conversacional local con historial largo: el modelo mantiene hasta 64K tokens de contexto con una tasa de lectura de prompt de unos 2.100 tok/s, lo que permite asistencia de chat sobre documentos extensos sin reintroducir el contexto en cada turno.
- Generación de texto en local sobre estación de trabajo Strix Halo: con 105 tok/s de decodificación a una sola petición, es viable para escritura asistida, resúmenes y reescritura en entornos donde no hay GPU dedicada.
- Sustitución de texto de ejemplo con `curl` contra la API OpenAI-compatible en `127.0.0.1:8080`, útil para prototipar clientes y pipelines existentes que ya hablan el protocolo de OpenAI sin reescribir código.
- Evaluación comparativa de cuantizaciones: la métrica de divergencia KL frente al BF16 (0,0656 mixto, 0,0465 en contexto largo) sirve como referencia reproducible para equipos que comparan recetas IQ4_XS.
- Inferencia sobre documentos largos (8K–64K tokens) en los que el autor reporta la menor degradación de la cuantización, adecuada para análisis y extracción sobre corpus extensos.
- Integración en canalizaciones locales mediante `omko chat` para revisión de código, redacción técnica o análisis de logs, siempre que el entorno cumpla los requisitos de kernel, firmware y podman descritos más abajo.
- I+D en decodificación especulativa: el bloque MTP retrainado permite estudiar el efecto de diferentes tamaños de draft head sobre throughput real en hardware gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K).

Los únicos datos de rendimiento comunicados por el autor son de inferencia y fidelidad de cuantización:

| Métrica | Valor | Condiciones |
|---|---|---|
| Decodificación (una stream) | ~105 tok/s | Ryzen AI Max+ 395, contexto vacío hasta 64K, con MTP activo |
| Lectura de prompt | ~2.100 tok/s | Misma plataforma |
| Divergencia KL media vs BF16 | 0,0656 | Conjunto retenido de prompts mixtos |
| Divergencia KL media vs BF16 | 0,0465 | Textos largos (8K–64K tokens) |
| Contexto validado | 65.536 tokens | Pruebas del autor |
| Uso máximo de memoria de GPU | ~31 GiB | Con un prompt de 60K tokens |
| Tiempo de carga | ~10 s con fichero en page cache | Lectura en frío de 32 GB más lenta |

## Requisitos de hardware

- VRAM/memoria unificada: el fichero pesa 32,0 GB; en las pruebas del autor usó hasta 31 GiB de memoria de GPU con un prompt de 60K tokens y recomienda al menos 48 GiB, que es lo que comprueba `omko doctor`.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, Radeon 8060S, gfx1151) con 128 GB de memoria unificada. No está pensado para GPUs NVIDIA ni para GPUs de consumo con poca VRAM.
- Requisitos de plataforma: Linux con kernel 6.18.4 o superior (probado en 7.0) y `linux-firmware` 20260110 o superior (probado 20260319); ROCm va dentro de la imagen de Gufo y no hace falta en el host.
- Contenedor: Podman 5 (probado rootless 5.7.0), usuario en los grupos `video` y `render`, y acceso a `/dev/kfd` y `/dev/dri`.
- Disco y RAM: unos 36 GB libres en disco (32 GB del fichero + 3,8 GB de la imagen de Gufo) y al menos 64 GiB de RAM libre al arrancar el servidor; Gufo dimensiona la caché de prompt a partir de la RAM libre y con menos puede fallar con "reported N cached tokens". El autor probó con `amdgpu.gttsize=118011 ttm.pages_limit=30210816 ttm.page_pool_size=30210816 iommu=pt`, una ventana de unos 115 GiB.
- Opciones de despliegue: exclusivamente Gufo 0.40.0 con los parches del autor, lanzado por `omko` 0.7.1 dentro de la imagen de Gufo. El Gufo sin parches no carga este fichero porque no tiene soporte de IQ4_XS para este modelo. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Endpoint: servidor OpenAI-compatible en `127.0.0.1:8080`, configurable con `--host` y `--port`; nombre de modelo servido por defecto `Qwen4-35B-A3B`.
- Latencia y throughput: los indicados en la sección de benchmarks (~105 tok/s de decodificación, ~2.100 tok/s de lectura de prompt a una stream).

## Comparativa con modelos similares

Dado que no hay datos de benchmarks de tareas completas ni se han identificado builds comparables en la información proporcionada, la comparativa se limita a los modelos mencionados en la model card:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Notas de despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StrixHalo-GGUF (esta build) | ~35B MoE, ~3B activos | 65.536 tokens probados | ~105 tok/s decode; KL 0,0656 (mixto) / 0,0465 (largo) vs BF16 | OOML | Solo Gufo 0.40.0 con parches; GGUF 32,0 GB |
| Qwen/Qwen4-35B-A3B (original BF16) | ~35B MoE, ~3B activos | No disponible en la información proporcionada | No disponible | Apache-2.0 | No disponible; es el modelo base de referencia para las métricas KL |
| Otras builds GGUF de Qwen4-35B-A3B | ~35B MoE | No disponible en la información proporcionada | No disponible | No disponible | No disponible en la información proporcionada |

No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- La licencia es OOML (modelo base Apache-2.0); las condiciones de uso comercial y redistribución deben revisarse en el archivo LICENSE antes de llevar la build a producción. La model card no detalla las cláusulas.
- Solo inglés: el modelo está etiquetado con `language: en` y no se documenta soporte multilingüe.
- Contexto: los 65.536 tokens están probados en esta build; por encima podría haber degradación no documentada.
- La cuantización 4-bit IQ4_XS introduce degradación respecto al BF16 (KL 0,0656 en prompts mixtos), y no había puntuaciones de tareas medidas frente al original al publicar, por lo que la bajada real en benchmarks de tarea no está cuantificada.
- No funciona con Gufo sin parches ni con runtimes estándar (llama.cpp, Ollama, vLLM, TGI): está atado a Gufo 0.40.0 + `omko` 0.7.1, lo que limita la portabilidad y la reproducibilidad fuera de ese stack.
- Requiere kernel 6.18.4+ y `linux-firmware` 20260110+, además de Podman 5 rootless y la configuración `ttm`/`amdgpu.gttsize` descrita; en entornos gestionados por otras personas esto puede ser un bloqueo.
- Con menos de 64 GiB de RAM libre al arrancar, la caché de prompt se reduce y las peticiones con más de 40K tokens de historial pueden fallar con "reported N cached tokens".
- La lectura en frío de 32 GB desde disco puede tardar notablemente más que los ~10 s en caché; conviene planificar el arranque en caliente.
- Riesgo de alucinación no evaluado en la información disponible; al no haber benchmarks de tareas, no hay base para medir fiabilidad factual.
- El repositorio es reciente (creado el 28 de diciembre de 2026) y sin tracción (2 descargas, 0 likes), sin avales de terceros ni pruebas externas independientes.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse que el modelo cumpla esos requisitos sin validación previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-StrixHalo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Gufo (MIT): https://github.com/gufo-org/gufo
- Espacio del autor con changelog y receta "Omko Fit v1": https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Hardware AMD Strix Halo / Ryzen AI Max+: https://www.amd.com/en/products/processors/ai-pc/ryzen-ai-max.html
