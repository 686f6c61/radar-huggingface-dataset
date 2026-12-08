# openmetalio/Qwen4-35B-A3B-REAP50-SysAdmin-26340

## Resumen

Qwen4-35B-A3B-REAP50-SysAdmin-26340 es una variante podada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por openmetalio (OpenMetal). Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) al que se le ha aplicado la técnica REAP (Router-weighted Expert Activation Pruning), descrita en el paper arXiv:2510.13999, eliminando la mitad de los expertos enrutados de cada capa MoE: de 256 a 128. No hay reentrenamiento ni cuantización: los pesos conservados son los del modelo base en bf16.

El objetivo declarado es conservar el rendimiento en tareas de administración de sistemas, shell, Linux e infraestructura reduciendo el coste de memoria. El checkpoint pasa de 113,7 GB a 80,6 GB (-29 %) y la VRAM de pesos cargados de 68,0 GiB a 37,2 GiB, manteniendo la ventana de contexto de 1M tokens y la capacidad de leer imágenes. El precio es una pérdida notable de conocimiento científico general.

Es relevante porque demuestra que una poda selectiva por capa, calibrada sobre un dominio concreto, puede mantener casi intacto el rendimiento en ese dominio (InterCode-ALFA 0.733 frente a 0.730 del base) mientras reduce drásticamente los requisitos de memoria, permitiendo más peticiones simultáneas de 1M de tokens por GPU (3,41 frente a 2,09 en una H200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de visión y cabeza MTP |
| Parametros totales | 39.848.023.920 (~39,85 B) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (sobre 128 enrutados por capa) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible (publicado en bf16; sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 256 expertos enrutados por capa, de los que se activan 8 más 1 compartido por token, encoder de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. Esta variante aplica REAP: para cada capa MoE se calcula la saliencia de cada experto ponderada por la activación del router sobre un conjunto de calibración, y se conservan los 128 expertos más relevantes de esa capa (la selección es por capa, no un conjunto compartido). El router se renormaliza y se usa semilla 42.

No hay fine-tuning posterior a la poda: los pesos conservados son los del base en bf16. La calibración empleó una mezcla propia de administración de sistemas, terminal e infraestructura, observada a 2K y 16K tokens por muestra (el conjunto no se publica). El encoder de visión es el del base, sin cambios. La cabeza MTP se conserva del base, con sus expertos recortados a 128 por saliencia REAP medida sobre la propia cabeza en vLLM. Con MTP activo (3 tokens de borrador) se midieron 293,9 tokens/s sobre 32 prompts de sysadmin, con una tasa de aceptación de borradores de 0,428 (2,28 tokens por paso). Los ficheros `config.json`, `tokenizer_config.json` y `generation_config.json` los generó transformers 5.26.0 al guardar el modelo podado.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`reasoning_effort`: `off`, `high` por defecto).
- Generación y ejecución de comandos de shell y bash; InterCode-ALFA a la par del base.
- Generación de código en Python: HumanEval, HumanEval+, MBPP, MBPP+ y LiveCodeBench evaluados.
- Entrada de imágenes (pipeline image-text-to-text) mediante el encoder de visión del base; sin benchmark de visión publicado.
- Tool calling y function calling: la receta de vLLM incluye `--tool-call-parser qwen4 --enable-auto-tool-choice`.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento `qwen4`.
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante la cabeza MTP incluida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Administración de sistemas y operaciones en terminal: traducción de lenguaje natural a comandos bash con formato fiable (0,733 en InterCode-ALFA, sin apenas deslices de formato), adecuado para asistentes de operaciones que proponen comandos antes de ejecutarlos en contenedores.
- Automatización de infraestructura: generación de scripts de aprovisionamiento, diagnóstico de logs largos y análisis de configuraciones aprovechando la ventana de 1M tokens para volcar ficheros completos en el contexto.
- Asistente de shell interactivo: integración en terminales o IDE con tool calling para ejecutar comandos, leer salidas y encadenar pasos de resolución de incidencias.
- Generación de código en pipelines: HumanEval 0.963 y LiveCodeBench 0.434 permiten usarlo para autocompletar y generar tests en CI/CD, aunque con cautela en tareas de código muy específicas donde MBPP cae 4 puntos respecto al base.
- Despliegue de agentes con contexto largo en hardware limitado: con 37,2 GiB de pesos cabe en una sola GPU de 80 GB dejando espacio para caché KV de peticiones de 1M tokens, lo que habilita agentes que mantienen historiales extensos.
- Servicio de atención técnica especializada: clasificación y resolución de tickets de infraestructura con instrucciones estrictas (IFEval prompt-level strict 0.739), siempre dentro del dominio de sistemas.
- Procesamiento de documentación técnica con imágenes: diagramas de red o capturas de consola como entrada gracias al encoder de visión, para extraer procedimientos o diagnosticar estados.

## Benchmarks y rendimiento

Mediciones del autor sobre una H200 NVL con vLLM, greedy (temperatura 0), una ejecución por benchmark.

| Benchmark | Base | REAP50 |
|---|---|---|
| InterCode-ALFA (NL a bash, 300 tareas), juzgado | 0.730 | 0.733 |
| GPQA Diamond (198) | 0.803 | 0.414 |
| - física (86) | 0.87 | 0.67 |
| - química (93) | 0.76 | 0.22 |
| - biología (19) | 0.68 | 0.21 |
| HumanEval / HumanEval+ | 0.939 / 0.909 | 0.963 / 0.921 |
| MBPP / MBPP+ | 0.907 / 0.783 | 0.868 / 0.741 |
| LiveCodeBench (2025-01..07, 182) | 0.396 (72) | 0.434 (79) |
| IFEval (541), prompt-level strict | no ejecutado | 0.739 |
| Terminal-Bench 2.1 (89 tareas) | 0.551 (49/89) | no ejecutado |

Notas del autor: GPQA con thinking on y respuestas de REAP50 limitadas a 160.000 tokens (29 respuestas alcanzaron el tope, 10 de ellas con la letra correcta ya razonada pero sin responder; 41 nunca nombraron letra). IFEval con tope de 32.768 tokens (56 de 541 lo alcanzaron; las 485 que terminaron puntúan 0.819). Con MTP activo: 293,9 tokens/s y 0,428 de aceptación de borradores.

## Requisitos de hardware

- VRAM de pesos cargados: 37,2 GiB en bf16 (frente a 68,0 GiB del base).
- Caché KV para una petición de 1M tokens: 24,1 GiB.
- Peticiones simultáneas de 1M tokens en una H200: 3,41 (frente a 2,09 del base).
- GPU recomendadas: H200 (medida por el autor); cualquier GPU con al menos ~62 GiB libres para pesos más caché de una petición larga, como A100 80 GB o H100 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; no se documentan cuantizaciones que lo permitan.
- Despliegue: vLLM con `--max-model-len 1048576 --trust-remote-code --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`; decodificación especulativa opcional con la cabeza MTP incluida.
- Throughput con MTP (3 tokens de borrador): 293,9 tokens/s en una petición, 2,28 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | InterCode-ALFA | GPQA | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~39,85 B MoE, 256 expertos | 1M | 0.730 | 0.803 | Apache 2.0 |
| Este modelo (REAP50) | ~39,85 B MoE, 128 expertos | 1M | 0.733 | 0.414 | Apache 2.0 |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación natural es contra el propio base: misma arquitectura y contexto, menor huella de memoria y rendimiento en shell equivalente, a costa de la mayor parte del conocimiento científico general.

## Limitaciones y advertencias

- Pérdida severa de conocimiento científico general: GPQA cae de 0.803 a 0.414; química y biología bajan a cerca de un quinto del base.
- Tendencia a no comprometerse con una respuesta final en razonamiento largo: 41 respuestas de GPQA sin letra y 29 alcanzando el tope de tokens.
- IFEval con aproximadamente una de cada diez respuestas agotando el tope de 32.768 tokens.
- MBPP 4 puntos por debajo del base; los resultados de código son de una sola ejecución greedy, sin barras de error.
- No hay benchmark de visión pese a conservar el encoder; el rendimiento multimodal no está medido.
- El conjunto de calibración no se publica, lo que dificulta reproducir la selección de expertos.
- Idiomas soportados no documentados; no asumir cobertura multilingüe sin evaluar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado.
- Sin cuantizaciones publicadas: el despliegue en GPU de consumo no está soportado de forma documentada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/openmetalio/Qwen4-35B-A3B-REAP50-SysAdmin-26340
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper REAP: https://arxiv.org/abs/2510.13999
- OpenMetal: https://openmetal.io
