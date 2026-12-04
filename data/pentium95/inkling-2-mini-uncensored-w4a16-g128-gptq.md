# Pentium95/Inkling-2-Mini-Uncensored-W4A16-g128-gptq

## Resumen

Inkling-2-Mini-Uncensored-W4A16-g128-gptq es una recuantización INT4 GPTQ del modelo OpenUncensored/Inkling-2-Mini-Uncensored, publicada por el usuario Pentium95. El modelo original es Inkling 2 Mini de Thinking Machines Lab, al que la comunidad OpenUncensored aplicó abliteration (eliminación de rechazos) editando únicamente las 20 proyecciones de salida de atención. Esta versión cuantizada reduce los pesos de los expertos enrutados a INT4 con grupos de 128 y calibración GPTQ asimétrica, empaquetado AWQ para los kernels Marlin, con el objetivo de que el modelo quepa en una única GPU Ampere de 24 GB (RTX 3090 o 3090 Ti).

El modelo tiene 26.770.847.232 parámetros totales y una arquitectura MoE con capacidades multimodales (pipeline image-text-to-text), incluyendo una torre de visión y un drafter DSpark para decodificación especulativa. El repositorio ocupa 17,2 GB en disco, frente a los aproximadamente 20 GB del checkpoint original. Es relevante porque permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo de gama alta, algo que las versiones en NVFP4/MXFP8 del modelo fuente no permitían en tarjetas Ampere.

La ficha corresponde a una recuantización, no a un modelo nuevo: la arquitectura, el tokenizador y las capacidades son las del modelo base. Requiere el servidor HyperInkling (un fork parcheado de vLLM) para cargarse, ya que vLLM estándar no reconoce el formato de expertos. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con torre de visión y drafter DSpark; detalles completos de capas no disponibles |
| Parametros totales | 26.770.847.232 |
| Parametros activos | no disponible |
| Longitud de contexto | ~349k tokens con DFlash2, 8 peticiones y torre de visión en GPU |
| Tipos de cuantizacion | Expertos enrutados INT4 GPTQ (grupo 128, asimétrico, empaquetado AWQ/Marlin); atención, LM head y embeddings en bf16 (HyperInkling los convierte a INT8 g128 en carga); FP8 KV opcional |
| Idiomas soportados | no disponible (la calibración incluyó datos en italiano, pero no se declara una lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ INT4) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal. Según la model card, las capas 0-19 del modelo fuente almacenaban los expertos enrutados en NVFP4 y las capas 20-23 en MXFP8; esta recuantización convierte todos los expertos enrutados a INT4 GPTQ con grupos de 128 y calibración asimétrica. La atención (incluidas las proyecciones de salida abliteradas), el LM head y los embeddings de tokens permanecen en bf16 en el checkpoint, y HyperInkling los transforma a INT8 g128 en el momento de la carga. La torre de visión, el drafter DSpark, los routers, las normas y los controladores de bucle quedan sin cambios respecto al modelo fuente.

El proceso de calibración GPTQ se ejecutó sobre los pesos ya desquantizados de NVFP4/MXFP8, de modo que la referencia es el propio modelo fuente. Se usaron 338.000 tokens en dos rondas procedentes de NousResearch/hermes-function-calling-v1, pixparse/docvqa-single-page-questions, ise-uiuc/Magicoder-Evol-Instruct-110K, wikimedia/wikipedia 20231101.it y HuggingFaceH4/ultrachat_200k, con respuestas generadas por el propio modelo sin censura y capturando entradas y routing del MoE. Una sola ronda de calibración (166.000 tokens) produjo un KL de 0,0026, por lo que duplicar los datos no aportó mejora medible.

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta ~349k tokens en la configuración de referencia).
- Razonamiento con modo de pensamiento (el servidor expone `--reasoning-parser inkling`).
- Capacidades de visión: procesamiento de imágenes en pipeline image-text-to-text.
- Tool calling / function calling nativo (`--tool-call-parser inkling`).
- Uso como agente con razonamiento multi-paso y llamadas a herramientas.
- Generación de código (la calibración incluyó Magicoder-Evol-Instruct, lo que sugiere competencia en código, aunque no se declaran métricas).
- Modelo abliterated: no aplica rechazos por contenido, lo que amplía el rango de respuestas pero elimina salvaguardas.
- Decodificación especulativa mediante el drafter DSpark/DFlash2.
- Soporte multilingüe no declarado oficialmente; los datos de calibración incluyen italiano.

## Casos de uso

- Asistencia conversacional de contexto largo: con ~349k tokens de ventana, el modelo puede mantener conversaciones o analizar documentos extensos sin truncar, adecuado para atención al cliente con historial completo.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, formularios o diagramas combinándola con texto (la calibración usó DocVQA).
- Agente con herramientas en producción: el soporte de tool calling y reasoning parser permite integrarlo en flujos de automatización que consultan APIs, ejecutan código o encadenan pasos.
- Generación de código en pipelines: puede integrarse en entornos de desarrollo para autocompletar, refactorizar o explicar código, con la ventaja de ejecutarse en una sola RTX 3090.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve para estudiar comportamiento sin rechazos, sesgos y riesgos de contenido, en entornos controlados.
- Prototipado local de aplicaciones multimodales: desarrolladores con una 3090 pueden desplegar un servidor compatible con OpenAI (`/v1`, modelo `inkling-2-mini`) para probar aplicaciones de visión y texto sin depender de la nube.
- Procesamiento de documentación técnica multilingüe: la ventana larga y los datos de calibración en italiano e inglés permiten resumir o consultar corpus extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al modelo fuente, medidas con teacher forcing sobre 22 transcripciones reservadas (imágenes, tool calls, código, italiano, chat), una petición a la vez:

| Configuracion | KL mediana | KL media | Acuerdo top-1 |
|---|---|---|---|
| Expertos INT4 GPTQ (este checkpoint) | 0,0025 | 0,111 | 92,8% |
| + atención INT8, head, embeddings, KV FP8 (defaults de HyperInkling) | 0,0027 | 0,115 | 92,6% |

El ruido de medida del servidor se estimó en 0,0003 (mediana) y 0,060 (media). La media está dominada por posiciones donde pequeñas diferencias cambian el experto seleccionado; por eso debe compararse la mediana.

## Requisitos de hardware

- VRAM estimada: 17,2 GB de pesos en disco; con overhead de servidor, KV cache y torre de visión, el objetivo es encajar en 24 GB.
- GPU soportadas: exclusivamente una RTX 3090 o 3090 Ti (Ampere, 24 GB). El autor indica explícitamente que no hay soporte para otras generaciones ni multi-GPU.
- No cabe en GPUs de consumo con menos de 24 GB (RTX 4090 tiene 24 GB pero es Ada; el autor restringe a Ampere por los kernels de Ar4ikov para FP8 KV).
- Despliegue: servidor HyperInkling (fork parcheado de vLLM) mediante Docker Compose; vLLM estándar no carga el formato de expertos. Interfaz compatible con OpenAI en `/v1`.
- Contexto y concurrencia: ~349k tokens con DFlash2, 8 peticiones simultáneas y la torre de visión en GPU.
- Latencia y throughput: no disponibles; la model card remite a la del checkpoint original y al README de HyperInkling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este checkpoint (Inkling-2-Mini-Uncensored INT4 GPTQ) | 26,77B | ~349k | INT4 GPTQ g128 + bf16/INT8 | Apache-2.0 | 1x RTX 3090/3090 Ti |
| OpenUncensored/Inkling-2-Mini-Uncensored (fuente) | 26,77B | no disponible | NVFP4/MXFP8/bf16 | Apache-2.0 | GPUs con soporte NVFP4/MXFP8 |
| Pentium95/Inkling-2-Mini-W4A16-g128-gptq | 26,77B | ~349k | INT4 GPTQ g128 | Apache-2.0 | 1x RTX 3090/3090 Ti |
| Qwen 3.8 27B (mencionado en discusiones de la comunidad) | ~27B | no disponible | múltiples | no disponible | no disponible |

La comparación con Qwen 3.8 27B aparece solo en un hilo de Reddit sin datos verificables; no se dispone de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated: no aplica rechazos, lo que implica riesgo de generar contenido dañino, ilegal o sesgado sin filtro. No apto para producción orientada al público sin moderación externa.
- Requiere HyperInkling: no funciona con vLLM estándar ni con llama.cpp/Ollama; el despliegue depende de un fork mantenido por un particular.
- Hardware restringido: solo RTX 3090/3090 Ti; sin soporte multi-GPU ni otras generaciones.
- Bucles de razonamiento largos: la model card advierte de que el modelo base tiende a bucles de razonamiento; recomienda limitar `max_tokens` y los turnos del agente.
- Riesgo de alucinación: no cuantificado; la cuantización INT4 introduce una divergencia media de KL de 0,111 respecto al fuente, con un 7,2% de desacuerdo top-1.
- Idiomas no declarados oficialmente; el rendimiento fuera de inglés e italiano es incierto.
- Proyecto personal sin promesa de soporte; 568 descargas y 4 likes en el momento de la consulta.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pentium95/Inkling-2-Mini-Uncensored-W4A16-g128-gptq
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint hermano (no uncensored): https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Servidor HyperInkling: https://github.com/Pento95/HyperInkling
- OpenUncensored: https://openuncensored.com
- PR de soporte vLLM: https://github.com/vllm-project/vllm/pull/69028
- PR FP8 KV en Ampere (Ar4ikov): https://github.com/vllm-project/vllm/pull/69165
- PR FP8 KV en Ampere (Ar4ikov): https://github.com/vllm-project/vllm/pull/70581
- Enfoque de porting HyperQwen: https://github.com/syv-ai/HyperQwen
- Hilo de discusión en Reddit: https://www.reddit.com/r/LocalLLaMA/comments/1y4va46/inkling_2_mini_aint_qwen_38_27b/
