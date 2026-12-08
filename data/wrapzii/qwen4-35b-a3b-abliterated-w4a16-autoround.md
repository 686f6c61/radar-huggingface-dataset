# Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Abliterated-W4A16-AutoRound es una compilación cuantizada y "abliterated" (dirección de rechazo eliminada) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Wrapzii. Se trata de un modelo MoE multimodal (image-text-to-text) de 35B parámetros totales con 3B activos, adaptado para su ejecución en GPUs Intel Arc mediante el motor de inferencia Xenithium, escrito en C++/SYCL. La cuantización es W4A16 (pesos int4, activaciones bf16) con expertos enrutados ajustados mediante AutoRound.

El interés de esta ficha es doble: por un lado documenta un proceso de abliteración realizado en BF16 antes de la cuantización, lo que permite editar también los pesos de los 256 expertos enrutados (algo imposible en una edición post-cuantización); por otro, emplea un formato de ficheros propio de Xenithium que no es compatible con transformers, vLLM, SGLang ni llama.cpp. El repositorio ocupa unos 45 GB y la licencia es Apache-2.0.

La relevancia actual radica en su carácter experimental: demuestra una cadena completa de abliteración + cuantización AutoRound + despliegue en hardware Intel Arc, con métricas de divergencia KL frente al modelo BF16 de referencia. No obstante, el soporte de Qwen4 en Xenithium está en pull requests abiertos y no fusionados, y el autor no ha validado el checkpoint con los runners estándar del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido: 3 capas de atención lineal por cada capa de atención completa; 40 capas) |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (8 expertos enrutados activos de 256, más experto compartido) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | W4A16: expertos enrutados int4 simétrico g128 (auto-gptq packing, AutoRound); tronco bf16 convertido a int8 en carga; tabla PLE int8 con escala fp32 por fila; torre de visión bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio de Xenithium (expertos por capa en `experts-LNN.safetensors`, tronco en `trunk-00/01.safetensors`, PLE en `ple-int8-00..07.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alterna atención lineal y atención completa en proporción 3:1, 256 expertos enrutados con 8 activos por token más un experto compartido, tamaño oculto de 2048 y una ventana de contexto de 1.048.576 posiciones. Incluye una capa MTP (multi-token prediction), una tabla de embeddings PLE (n-gram) y una torre de visión, lo que lo convierte en un modelo multimodal image-text-to-text. La arquitectura incorpora Gated DeltaNet y mezcladores de hiper-conexión en el tronco.

Sobre esa base, el autor aplicó una edición de rango 1 en BF16 para eliminar una dirección de rechazo de todas las escrituras al flujo residual, incluyendo el `down_proj` de los 256 expertos enrutados de cada capa (129 tensores en total). Posteriormente ajustó los expertos int4 con AutoRound (`xenithium-bake tune`), usando MSE de salida de bloque sobre las cuatro corrientes de hiper-conexión, optimizador signSGD con 200 iteraciones por capa, learning rate 1/200 y ajuste min-max de alpha/beta. La calibración empleó 256 muestras de 2048 tokens (seed 42) procedentes de pile-10k, ultrachat_200k, Mixture-of-Thoughts, hermes-function-calling-v1 y Fable-5.1-Max-Reasoning-Filtered-10000x, con 16 muestras reservadas para evaluación. El coste fue de aproximadamente 4 h 27 min en 2x Intel Arc Pro B60 para las 40 capas, más 4,8 min para los expertos MTP.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en bf16 y merger de tokens de imagen también abliterado.
- Soporte de tool calling y function calling, evidenciado por el uso de hermes-function-calling-v1 en la calibración.
- Razonamiento agéntico, según la inclusión de Fable-5.1-Max-Reasoning-Filtered en el dataset de calibración.
- Modo de razonamiento extendido (etiquetas think) presumiblemente heredado del modelo base, aunque no se detalla en la model card.
- Multilingüismo: no disponible (no se especifican idiomas).
- Comportamiento sin rechazo (uncensored): el modelo sigue peticiones que el original rechazaría, por diseño de la abliteración.

## Casos de uso

- Investigación sobre alineación y direcciones de rechazo: el repositorio incluye `abliteration-direction.safetensors`, `abliteration-edits.json` y `ABLITERATION.md`, lo que permite reproducir y estudiar la edición de rango 1 sobre los expertos enrutados.
- Evaluación de cuantización AutoRound en MoE: los ficheros `bake-log.tsv` y `QUANTIZATION_MANIFEST.json` documentan pérdidas por capa, útiles para comparar RTN frente a AutoRound en arquitecturas con muchos expertos.
- Despliegue en hardware Intel Arc: el layout está pensado para Xenithium con tensor parallel 2 sobre dos Arc Pro B60 de 24 GB, un escenario poco cubierto por el ecosistema CUDA.
- Procesamiento multimodal de documentos: al ser image-text-to-text con contexto de 1M tokens, podría emplearse para extraer información de lotes grandes de imágenes y texto combinados, aunque sin validación fuera de Xenithium.
- Generación de código y razonamiento con tool calling: el modelo conserva las capacidades del base y puede integrarse en pipelines agénticos, siempre que se ejecute en Xenithium.
- Estudio de robustez y sesgos: al ser una versión sin rechazo, sirve para analizar qué contenidos emergen al eliminar la dirección de rechazo y cómo afecta la cuantización a esos comportamientos.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas de divergencia KL frente al modelo abliterado en BF16, medidas sobre 16 muestras reservadas de 2047 posiciones cada una, dentro de Xenithium.

| Build | Ruta | KL media | KL p99 | Acuerdo top-1 | Perplejidad (referencia 11,105) |
|---|---|---|---|---|---|
| Este modelo (AutoRound) | prefill, W4A8 | 0,1249 | 2,43 | 89,9% | 11,245 |
| Este modelo (AutoRound) | decode, W4A16 | 0,1290 | 2,50 | 89,7% | 11,069 |
| RTN int4 de los mismos pesos abliterados | decode, W4A16 | 0,1594 | 3,06 | 88,2% | 11,033 |

El ajuste AutoRound reduce la KL de decode un 19% frente a RTN y mejora el acuerdo top-1 en 1,6 puntos. La perplejidad no es una buena guía en este conjunto: el build RTN tiene una perplejidad ligeramente inferior pese a mayor KL. La mayor parte de la KL restante proviene del tronco int8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 45 GB; en el layout Xenithium se reparte entre dos GPUs de 24 GB con tensor parallel 2.
- GPU recomendadas: 2x Intel Arc Pro B60 (24 GB cada una), configuración validada por el autor. No se ha probado en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay datos; el tamaño y el layout propio de Xenithium hacen improbable su carga en una sola GPU consumer sin adaptación.
- Opciones de despliegue: exclusivamente Xenithium (C++/SYCL), con soporte de Qwen4 en pull requests no fusionados. El autor indica que transformers, vLLM, SGLang y llama.cpp probablemente no cargarán el checkpoint tal cual.
- Latencia y throughput: no disponible. El tiempo de ajuste fue de 4 h 27 min en 2x Arc Pro B60, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Apache-2.0 | Hugging Face, ecosistema estándar | Modelo original sin abliterar ni cuantizar; compatible con transformers, vLLM, etc. |
| Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound | 35B totales, 3B activos | 1.048.576 | Apache-2.0 | Hugging Face, solo Xenithium | Abliterado en BF16, expertos int4 AutoRound, layout propietario |
| Alternativas abliteradas de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información disponible.

## Limitaciones y advertencias

- El modelo sigue peticiones que el original rechaza; el autor lo advierte explícitamente y remite a la sección de uso responsable. No es apto para producción sin filtros externos.
- El soporte de Qwen4 en Xenithium está en pull requests abiertos y no fusionados; la estabilidad del runtime no está garantizada.
- El layout de ficheros es propio de Xenithium; no se ha probado con transformers, vLLM, SGLang ni llama.cpp, y se espera que no cargue directamente.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la model card.
- La cuantización introduce divergencia respecto al BF16: KL media de 0,129 en decode y acuerdo top-1 del 89,7%, con p99 de KL de 2,50.
- Idiomas soportados no especificados; no hay evaluación multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero la abliteración puede implicar obligaciones adicionales según la jurisdicción y el caso de uso.
- Solo 161 descargas y 0 likes en el momento de la consulta; comunidad y validación externa mínimas.
- El autor reconoce que usó 256 muestras de calibración en lugar de 512 por limitaciones de RAM del host.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wrapzii/Qwen4-35B-A3B-Abliterated-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Xenithium: https://github.com/Niluthon/Xenithium
- Dataset NeelNanda/pile-10k: https://huggingface.co/datasets/NeelNanda/pile-10k
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset open-r1/Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
