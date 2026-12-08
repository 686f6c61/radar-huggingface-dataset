# rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality

## Resumen

DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality es una cuantizacion optimizada del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), publicada por el usuario rororova. El objetivo es claro: hacer que un modelo MoE de 35B parametros (3B activos por token) con capacidades multimodales funcione en una unica maquina NVIDIA DGX Spark con GB10, manteniendo la calidad del original y superando en velocidad a las alternativas habituales como llama.cpp. La build emplea una estrategia de precision mixta: expertos enrutados en NVFP4 de 4 bits y capas densas en 8 bits, junto con decodificacion especulativa MTP y n-gram drafting.

El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una version sin censura del Qwen4-35B-A3B original, con 26 capas de expertos modificadas para eliminar rechazos. Esta build re-cuantiza esas capas con el mismo esquema NVFP4 de RadixArk, preservando el efecto de la ablacion. El resultado se sirve mediante el motor Infernix con API compatible con OpenAI, lo que facilita su integracion en pipelines existentes.

La relevancia actual radica en que demuestra que es posible ejecutar un MoE multimodal de 35B en hardware de escritorio profesional (DGX Spark) con velocidades de 112 tok/s en generacion de codigo y 96 tok/s en prosa, superando ampliamente los ~50 tok/s de llama.cpp Q8_0. El repositorio ocupa 43,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atencion lineal, basada en Qwen4 |
| Parametros totales | 35B |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible (la model card menciona respuestas tras documentos de 8K tokens, pero no se especifica el maximo) |
| Tipos de cuantizacion | NVFP4 4-bit para expertos enrutados, 8-bit para capas densas (grupos de 32), KV cache 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del motor Infernix (no safetensors ni GGUF estandar) |
| Tamano del repositorio | 43,6 GB |
| Hardware objetivo | NVIDIA DGX Spark / GB10 (ASUS Ascent GX10, Dell Pro Max GB10) |
| Driver requerido | CUDA 13.0+ sobre DGX OS / Ubuntu 24.04 |
| Memoria libre requerida en ejecucion | ~70 GB |
| Espacio en disco requerido | ~49 GB libres |
| API | Compatible con OpenAI en http://127.0.0.1:8000/v1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token. Cada token activa 8 de 256 expertos enrutados, lo que reduce drasticamente el coste computacional por token frente a un modelo denso del mismo tamano. La arquitectura incluye capas de atencion lineal ademas de atencion estandar, un experto compartido (shared expert) y una cabeza de salida (output head). El modelo base incorpora capacidades multimodales (image-text-to-text) y soporte de tool calling.

Sobre el entrenamiento original no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion y optimizacion de esta build: los expertos enrutados se cuantizan a NVFP4 de 4 bits manteniendo los pesos de RadixArk sin cambios, mientras que las capas densas (atencion, atencion lineal, experto compartido, cabeza de salida) se cuantizan a 8 bits en grupos de 32. Las 26 capas de expertos modificadas por OpenUncensored se re-cuantizan con el mismo esquema, preservando el error de cuantizacion original (0.086). La velocidad se logra mediante decodificacion especulativa MTP (la propia cabeza draft de Qwen4 propone varios tokens que el modelo principal verifica en una pasada), n-gram drafting, KV cache de 8 bits y kernels optimizados para GB10. El resultado es un modelo con perplejidad de 4.716 sobre un corpus de 261K tokens, frente a 4.712 de la referencia de 16 bits, con un 95,6% de coincidencia en el token top-1.

## Capacidades

- Generacion de texto en ingles con calidad cercana al modelo de referencia de 16 bits (perplejidad 4.716 vs 4.712).
- Generacion de codigo: pasa 12/12 tareas de programacion con tests unitarios a temperatura 0.
- Tool calling / function calling: 4/4 llamadas correctas en las pruebas funcionales del autor.
- Razonamiento multi-paso y soporte de agentes (implicito en el soporte de tools y en la arquitectura del modelo base).
- Capacidades multimodales: pipeline image-text-to-text, acepta imagenes como entrada.
- Modo "uncensored": 0/8 rechazos en prompts borderline que el Qwen original rechaza.
- Multilingue: limitado a ingles segun la model card.
- Decodificacion especulativa integrada (MTP + n-gram drafting) para acelerar la generacion.
- Servidor compatible con OpenAI, lo que permite usar clientes y SDKs estandar.

## Casos de uso

- Generacion de codigo en produccion: con 112 tok/s en tareas de codigo y 12/12 tests unitarios superados, el modelo es adecuado para autocompletado, generacion de funciones y refactorizacion en pipelines de CI/CD, integrándose via API OpenAI-compatible en herramientas como Continue o Aider.
- Asistente local sin censura para investigacion: investigadores que necesitan explorar respuestas sin rechazos en dominios sensibles (seguridad, contenido para adultos, analisis de sesgos) pueden desplegarlo en una DGX Spark sin depender de APIs externas.
- Procesamiento de documentos largos: con 96 tok/s tras un documento de 8K tokens, es viable para resumen y extraccion de informacion de informes tecnicos, contratos o papers, manteniendo el contexto en memoria.
- Atencion al cliente automatizada en ingles: el soporte de tool calling permite integrar el modelo con CRM y bases de conocimiento, gestionando conversaciones multi-turno con contexto extenso.
- Analisis de imagenes con texto: al ser image-text-to-text, puede describir capturas de pantalla, diagramas tecnicos o documentos escaneados, combinando vision y generacion de texto en una sola pasada.
- Despliegue multi-usuario en equipo pequeno: con 189 tok/s agregados para 4 usuarios y 228 tok/s para 6, una unica DGX Spark puede servir a un equipo de desarrollo o investigacion con latencias aceptables.
- Prototipado de agentes autonomos: la combinacion de tool calling, razonamiento multi-paso y API compatible con OpenAI permite construir agentes que ejecuten tareas de varios pasos (busqueda, calculo, escritura de codigo) en local.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido por el autor (temperature 0, respuestas de 768 tokens, `tools/speedbench.py`, una DGX Spark):

| Metrica | Codigo | Prosa | Tras documento de 8K tokens |
|---|---:|---:|---:|
| Esta build, 1 usuario | 112 tok/s | 96 tok/s | 96 tok/s |
| Esta build, total con 4 usuarios | 189 tok/s | - | - |
| Esta build, total con 6 usuarios | 228 tok/s | - | - |
| Build "Fastest", 1 usuario | 138 tok/s | 115 tok/s | 121 tok/s |
| llama.cpp Q8_0 (mismo modelo), 1 usuario | ~50 tok/s | ~50 tok/s | - |

Calidad (corpus de 261K tokens, `infernix-perplexity`):

| Build | Perplejidad | KL medio | Coincidencia top-1 |
|---|---:|---:|---:|
| Referencia (expertos NVFP4, resto 16-bit, KV 16-bit) | 4.712 | - | - |
| NVFP4 bit-exacto + KV 8-bit (suelo) | 4.713 | 0.0112 | 96.1% |
| Esta build (Fast + High Quality) | 4.716 | 0.0136 | 95.6% |
| Build "Fastest", A4=0 | 4.759 | 0.0415 | 92.1% |
| Build "Fastest", A4=1 | 4.794 | 0.0657 | 90.2% |

Pruebas funcionales a temperatura 0: 12/12 tareas de codigo con tests unitarios superados, 4/4 tool calls correctas, 0/8 rechazos en prompts borderline.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: ~70 GB de memoria libre durante la ejecucion (la DGX Spark GB10 comparte memoria unificada; no es VRAM dedicada al uso).
- Disco: ~49 GB libres para la descarga y el despliegue (el repo pesa 43,6 GB).
- GPU: exclusivamente NVIDIA DGX Spark o maquinas GB10 (ASUS Ascent GX10, Dell Pro Max GB10). No es compatible con GPUs consumer convencionales (RTX 4090, etc.) ni con A100/H100 en su forma actual, ya que el motor Infernix esta compilado para GB10.
- No cabe en GPUs consumer estandar: los 35B parametros y el formato propietario del motor lo limitan al hardware GB10.
- Despliegue: motor Infernix en Docker (instalacion via `./install.sh`, sin sudo), servidor compatible con OpenAI en `http://127.0.0.1:8000/v1`. No soporta vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia y throughput: 112 tok/s en codigo (1 usuario), 96 tok/s en prosa, 189 tok/s agregados con 4 usuarios, 228 tok/s con 6 usuarios. Tiempo de arranque del servidor: ~1-3 minutos. Instalacion inicial: ~20 minutos (build del motor en Docker).
- Requisitos de software: CUDA 13.0+, DGX OS / Ubuntu 24.04, usuario en el grupo `docker`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Velocidad (1 usuario) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B Uncensored Fast+HighQuality) | 35B | 3B | no disponible | 112 tok/s (codigo) | Apache 2.0 | Solo GB10 / DGX Spark |
| Build "Fastest" (mismo autor) | 35B | 3B | no disponible | 138 tok/s (codigo) | Apache 2.0 | Solo GB10 / DGX Spark |
| llama.cpp Q8_0 del mismo modelo | 35B | 3B | no disponible | ~50 tok/s | Apache 2.0 | Multiples GPUs (GGUF) |
| Qwen4-35B-A3B original (BF16) | 35B | 3B | no disponible | no disponible (114 GB de pesos) | Apache 2.0 | Multiples GPUs de datacenter |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores. La ventaja principal de esta build frente a llama.cpp Q8_0 es la velocidad (2,2x superior) manteniendo calidad practicamente identica. Frente a la build "Fastest", sacrifica un 19% de velocidad a cambio de una perplejidad menor (4.716 vs 4.759-4.794) y mayor coincidencia top-1 (95,6% vs 92,1-90,2%).

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): se han eliminado los rechazos en 26 capas de expertos, lo que implica que puede generar contenido que el Qwen original rechazaria. No es adecuado para aplicaciones que requieran filtros de seguridad estrictos sin capas de moderacion adicionales.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- La longitud maxima de contexto no se especifica en la informacion disponible; solo se documenta el rendimiento tras un documento de 8K tokens.
- Hardware extremadamente restrictivo: solo funciona en DGX Spark / GB10 con CUDA 13.0+. No es desplegable en GPUs consumer ni en clouds estandar sin ese hardware.
- Formato de pesos propietario del motor Infernix: no es portable a vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructuras existentes.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 4/8 bits introduce una deriva adicional (KL medio 0.0136, 95,6% de coincidencia top-1 frente a la referencia de 16 bits), aunque el autor la califica de no medible en la practica.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede conllevar riesgos legales o reputacionales segun la jurisdiccion y el caso de uso.
- Requiere ~70 GB de memoria libre durante la ejecucion, lo que deja poco margen para otros procesos en la misma maquina.
- El modelo tiene solo 89 descargas y 2 likes en el momento de la ficha; es un artefacto reciente con validacion comunitaria limitada.
- La build depende de un unico autor (rororova) y de un motor propietario (Infernix); no hay garantias de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Build "Fastest": https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release previa del mismo autor (Qwen3.8 DGX): https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference
