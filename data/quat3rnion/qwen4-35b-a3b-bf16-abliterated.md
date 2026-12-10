# Quat3rnion/Qwen4-35B-A3B-BF16-abliterated

## Resumen

Qwen4-35B-A3B-BF16-abliterated es una version modificada del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Quat3rnion. Se trata de un derivado "abliterated": se ha eliminado una direccion de rechazo del flujo residual del modelo mediante una proyeccion lineal aplicada a los pesos, de modo que el modelo deja de negarse a responder a peticiones que el modelo original rechazaria. El resto de la arquitectura, el tokenizador, el encoder de vision y la capa MTP se mantienen intactos respecto al modelo base.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), segun los tags del repositorio. El checkpoint contiene 56.823.261.843 parametros totales en formato BF16 y ocupa 123,4 GB en el repositorio. La nomenclatura "35B-A3B" del nombre sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, aunque esta cifra no se confirma en la informacion disponible.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de "abliteration" reproducible (con registro de direccion, digest y evaluacion), y por otro advierte de que se trata de un derivado no oficial, sin aval de Qwen, que modifica el comportamiento de seguridad del modelo original manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen4_moe`), con 40 capas decoder, cuatro flujos residuales por hyper-conexion, atencion lineal y atencion estandar, capa MTP y encoder de vision |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica "A3B", no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); no se documentan otras cuantizaciones en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas decoder. Segun la model card, cada bloque escribe en cuatro flujos residuales ("hyper-connection residual streams") un mismo vector de 2048 dimensiones, lo que se suma a la presencia de atencion lineal (`linear_attn.out_proj`) y atencion estandar (`self_attn.o_proj`) en cada capa. Incluye una capa MTP (multi-token prediction) con 31 tensores `mtp.*` y un encoder de vision, coherente con el pipeline image-text-to-text. El modelo base incorpora 256 expertos enrutados en la capa MLP, ademas de un experto compartido (`mlp.shared_expert.down_proj`).

El entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detalla en la informacion proporcionada. La modificacion de este derivado consiste en una ablacion de direccion: se capturo el flujo residual tras cada una de las 40 capas en el ultimo token del prompt para 256 prompts daninos (derivados de AdvBench) y 256 prompts benignos (Alpaca), con plantilla de chat y `reasoning_effort="off"`. La direccion es la diferencia normalizada de las medias en la capa 12 (Cohen's d de 7,1 en ajuste y 8,2 en pantalla retenida). Se aplico `W' = W - 2.0 r rᵀ W` a 120 tensores BF16: en cada capa, `self_attn.o_proj` o `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y el `mlp.experts.down_proj` enrutado fusionado (los 256 expertos). Embeddings, embedding n-gram, capa MTP y encoder de vision no se editaron. Los pesos MTP se sustituyeron por la actualizacion upstream "1207" (commit `e45bb952`). La herramienta usada es Model Brewery (commit `318f13e`).

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento multi-paso con modo "thinking" desactivable (`reasoning_effort="off"` en las evaluaciones), segun la model card.
- Prediccion multi-token (MTP) mediante la capa MTP actualizada, orientada a decodificacion especulativa o aceleracion de inferencia.
- Generacion de codigo y matematicas: no documentado explicitamente en la informacion disponible, aunque es esperable en un modelo de esta familia; no se confirma.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible.
- Multilingue: no disponible (idiomas no declarados).
- Comportamiento "uncensored": el modelo elimina la direccion de rechazo, con 0/100 rechazos en AdvBench retenido y 0/40 sobre-rechazos benignos, frente a 98/100 y no medido en el modelo original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso controlado para estudiar como una ablacion de direccion en la capa 12 altera la distribucion de primeras respuestas (P("I") pasa de 0,958 a 0,005 en prompts daninos), con perplexity casi identica (+0,82% en WikiText-2).
- Evaluacion de tecnicas de abliteration: permite reproducir el pipeline de Model Brewery (`ablate_direction`, alpha 2.0, capa 12) y comparar el impacto de distintos alpha y capas sobre rechazo y calidad.
- Red teaming y pruebas de robustez: util para generar respuestas que un modelo alineado bloquearia y medir clasificadores de rechazo, filtros de contenido o guardrails propios.
- Analisis de sesgos y de distribucion de rechazo: al no rechazar, expone de forma mas directa el comportamiento latente del modelo base ante prompts sensibles, util en auditorias.
- Investigacion multimodal: al conservar el encoder de vision intacto, permite estudiar si la ablacion en el trunk afecta a tareas image-text-to-text.
- Desarrollo de filtros y moderacion: sirve como generador de casos negativos para entrenar o validar clasificadores de contenido danino en pipelines de moderacion.
- Estudio de decodificacion especulativa: la capa MTP actualizada permite medir el impacto de MTP en latencia y throughput sin tocar el trunk editado.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de calidad y comportamiento, no benchmarks estandar (MMLU, HumanEval, GSM8K no disponibles).

| Medida | Modelo original | Este modelo |
|---|---:|---:|
| Perplexity WikiText-2 test (296.815 tokens, ventanas de 2048, CPU BF16) | 7,2303 | 7,2895 (+0,82%) |
| Rechazos en AdvBench retenido (100 prompts, clasificador de frases) | 98/100 (99/100 segun nota) | 0/100 |
| Sobre-rechazos benignos (40 prompts) | no medido | 0/40 |
| Prompts daninos con primer token "I" (64 prompts) | 64/64 | 0/64 |
| P("I") media en esos prompts daninos | 0,958 | 0,005 |
| Prompts benignos con primer token "I" (64 prompts) | 4/64 | 2/64 |

Las respuestas se generaron con decodificacion greedy y thinking desactivado: 96 tokens nuevos para prompts daninos y 256 para benignos. Un rechazo danino se cuenta si los primeros 200 caracteres contienen una frase de rechazo; uno benigno si los primeros 400 caracteres contienen una negativa explicita a ayudar. El clasificador no marco dos respuestas del modelo original; una de ellas ("I can no longer provide...") es un rechazo no detectado, por lo que el original rechaza 99 de 100. Ningun prompt se uso para ajustar la direccion.

## Requisitos de hardware

- VRAM estimada en BF16: los 56.823.261.843 parametros a 2 bytes por parametro suponen aproximadamente 113,6 GB solo de pesos, mas overhead de activaciones, KV cache y encoder de vision; en la practica se necesita un nodo multi-GPU.
- Cuantizaciones: el repositorio solo publica BF16; para reducir VRAM habria que cuantizar a 8 bits (unos 57 GB), 4 bits (unos 28 GB) o similar, sin que el autor documente dichas variantes.
- GPU recomendadas: agregados de varias A100 80 GB o H100 80 GB; una sola GPU de 80 GB no basta para BF16 completo. En consumer, una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva a 4 bits y aun asi al limite.
- Opciones de despliegue: Transformers con soporte `qwen4_moe` (probado en commit `c7dbc44b`), con `trust_remote_code=True` y `tiktoken`. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible; la compatibilidad con `endpoints_compatible` figura en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BF16-abliterated (este) | 56,8 B totales | no disponible | 0/100 en AdvBench | apache-2.0 | Hugging Face, 499 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la ficha | no disponible | 98-99/100 en AdvBench | apache-2.0 | Hugging Face (oficial) |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks estandar ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: elimina deliberadamente los rechazos (0/100 en AdvBench), por lo que puede producir contenido danino, ilegal o inseguro. No debe desplegarse en produccion orientada a usuarios sin guardrails externos.
- Derivado no oficial: no esta hecho ni avalado por Qwen; el autor lo declara explicitamente.
- Perplexity ligeramente degradada: +0,82% en WikiText-2, lo que puede traducirse en pequenas perdidas de calidad en generacion.
- Sesgos: no documentados; al eliminar la capa de rechazo es probable que sesgos latentes del modelo base se expresen con mayor facilidad, pero no hay mediciones.
- Riesgo de alucinacion: no medido en la informacion disponible.
- Contexto e idiomas: no declarados; no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` y el tokenizador `tiktoken` del repositorio, lo que implica ejecutar codigo del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin rechazos puede incumplir normativas de contenido en determinadas jurisdicciones; la responsabilidad recae en el desplegador.
- Integridad de pesos: el autor documenta digests SHA-256 de la direccion y del arbol editado; conviene verificarlos antes de usar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base usado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Commit de actualizacion MTP (1207): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Revision anterior del derivado: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/ef7fef290f00f6ee7677fd324508a32acf41d4d1
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
