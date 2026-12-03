# Qwe12m/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini Uncensored GGUF es una compilación no censurada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario Qwe12m (los materiales de referencia de la model card apuntan a AtomicChat como autor del trabajo original de cuantización y del adaptador LoRA). El modelo base es un transformer de tipo Mixture of Experts (MoE) con núcleo en bucle ("looped core"), 26.400 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos por token, capaz de aceptar entradas de texto e imagen.

El repositorio distribuye dos artefactos: un adaptador LoRA en formato GGUF (0,04 GB) que puede aplicarse sobre cualquier cuantización del repositorio base, y ficheros GGUF ya fusionados con la edición incorporada, además del proyector de visión mmproj en F16/BF16. La edición elimina los filtros de rechazo del modelo original, lo que lo hace relevante para quienes necesitan un modelo multimodal de ~26B con contexto largo ejecutable en local mediante llama.cpp.

La licencia declarada es Apache-2.0 y el repositorio ocupa 222,2 GB en total. El modelo requiere llama.cpp b12600 o superior, con soporte para la arquitectura de bucle de Inkling 2 introducida en la PR #32694.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con nucleo en bucle (looped core) |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | ~3,4B |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo; probado hasta 185.000 tokens en configuracion dividida |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M (fusionadas); LoRA GGUF de BF16 a 1-bit; mmproj F16/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF; proyector de vision mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26,4B parámetros totales y 3,4B activos, organizado en torno a un "looped core" que repite bloques del transformer para aumentar la profundidad efectiva sin incrementar proporcionalmente el coste de cómputo. Incorpora una torre de visión que procesa imágenes y las proyecta al espacio de embeddings de texto mediante el módulo mmproj. La implementación en llama.cpp requiere la arquitectura de bucle de Inkling 2 (PR #32694), lo que confirma que el grafo de cómputo no es un transformer estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La edición "uncensored" se distribuye como adaptador LoRA que se fusiona con los pesos base, de modo que el ajuste fino se aplicó sobre el modelo original sin reentrenar desde cero. El proyector de visión es el original, sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Ejecución local offline mediante llama.cpp y servidor compatible con endpoints.
- Aplicación de edición no censurada mediante LoRA o GGUF fusionado.
- Decodificación especulativa opcional con el drafter DSpark Q8_0 (481 MiB).
- Contexto largo: la configuración de ejemplo usa 32.768 tokens y se han probado ventanas de 185.000 tokens.
- No se ha confirmado soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local sin conexión: el modelo puede mantener diálogos multi-turno con contexto de hasta 32K tokens en un solo equipo, adecuado para entornos con requisitos de privacidad.
- Análisis de documentos e imágenes: al aceptar entradas image-text-to-text, permite extraer información de capturas, diagramas o fotografías junto con instrucciones textuales.
- Procesamiento de contexto largo: con la configuración de 185.000 tokens y el reparto de expertos a CPU, se pueden resumir o consultar corpus extensos en hardware de gama media-alta.
- Investigación sobre alineación y censura: la variante uncensored sirve para estudiar el comportamiento del modelo base frente a contenido restringido y comparar respuestas antes y después del LoRA.
- Generación creativa sin filtros: útil para escritura de ficción, guiones o contenido que los filtros del modelo original rechazarían.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_S e IQ2_M permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM.
- Integración en pipelines de agentes locales: el servidor llama.cpp expone una API compatible con endpoints, lo que facilita conectarlo a orquestadores propios.

## Benchmarks y rendimiento

Los datos publicados miden la fidelidad de las cuantizaciones respecto al BF16 original sobre un corpus neutro de 87 fragmentos de 4.096 tokens, no el rendimiento en tareas estándar.

| Fichero | Tamano en disco (GB) | KLD vs BF16 | Top-1 |
|---|---:|---:|---:|
| AD-Q4_K | 16,53 | 0,0115 | 95,6% |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8% |
| AD-IQ2_M | 8,67 | 0,132 | 85,7% |
| LoRA | 0,04 | no aplica | no aplica |
| mmproj F16/BF16 | 0,64 | no aplica | no aplica |

Referencia del repositorio base: AD-Q4_K 0,0080 / 96,3%; AD-IQ3_S 0,0205 / 94,2%; AD-IQ2_M 0,130 / 85,7%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: AD-Q4_K ocupa 16,53 GB en disco; AD-IQ3_S 13,34 GB; AD-IQ2_M 8,67 GB; el proyector mmproj añade 0,64 GB.
- En una NVIDIA A10 con llama.cpp b12600 y AD-IQ4_XS, el pico de VRAM fue de 16,70 GiB con todos los expertos en GPU y de 13,62 GiB moviendo parte de los expertos a CPU (ventana 32.000, microbatch 336).
- Con ventana de 185.000 tokens, el pico pasó de 21,58 GiB a 15,40 GiB con el reparto de expertos a CPU.
- GPU recomendadas: A10, A100, H100 para despliegue completo; RTX 3060 y RTX 4090 para cuantizaciones bajas con reparto de expertos.
- Cabe en GPU de consumo: sí, con AD-IQ3_S o AD-IQ2_M en tarjetas de 12-16 GB, y con AD-IQ4_XS en 16 GB usando `-ot` para enviar expertos a CPU.
- Opciones de despliegue: llama.cpp (b12600 o superior), llama-server, y el drafter DSpark Q8_0 con la PR #32218.
- Rendimiento medido en A10: decodificación de 44,1 tok/s con todos los expertos en GPU y 39,3 tok/s con reparto (ventana 32K); 43,6 y 35,3 tok/s respectivamente con ventana de 185K. Con 180.000 tokens de entrada, el prompt se procesó a 104,4 tok/s y la generación fue de 19,2 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored | 26,4B | 3,4B | 32K configurado, 185K probado | Apache-2.0 | GGUF, LoRA |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3,4B | no disponible | Apache-2.0 | safetensors |
| AtomicChat/Inkling-2-Mini-GGUF | 26,4B | 3,4B | no disponible | Apache-2.0 | GGUF |
| AtomicChat/Qwen3.8-27B-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

La comparación con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La edición uncensored elimina los filtros de rechazo: puede generar contenido sensible, ofensivo o inseguro sin advertencia.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- El adaptador LoRA solo es compatible con pesos de Inkling 2 Mini; no es portable a otras arquitecturas.
- Requiere llama.cpp b12600 o superior; versiones anteriores no cargan la arquitectura de bucle.
- El drafter DSpark exige una compilación específica (PR #32218, commit e4b1cb5).
- El repositorio ocupa 222,2 GB; conviene descargar solo los ficheros necesarios.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante uncensored puede incumplir políticas de plataformas o normativa sectorial; conviene revisar el LICENSE del repositorio.
- El modelo no declara soporte confirmado de tool calling ni modo thinking.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qwe12m/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF de referencia: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- PR de llama.cpp con arquitectura de bucle: https://github.com/ggml-org/llama.cpp/pull/32694
- PR anterior de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32695
- PR del drafter DSpark: https://github.com/ggml-org/llama.cpp/pull/32218
- Commit de referencia del drafter: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Discusión con mediciones de VRAM: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
- Drafter DSpark Q8_0: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/resolve/main/dspark-Inkling-2-Mini-Q8_0.gguf
