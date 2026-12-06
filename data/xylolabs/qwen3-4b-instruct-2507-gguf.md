# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507, desarrollado originalmente por el equipo Qwen de Alibaba y redistribuido en formato GGUF por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), licenciado bajo Apache 2.0, orientado a generación de texto conversacional y tareas de instrucción.

La relevancia de esta ficha radica en que ofrece el modelo original en ocho niveles de cuantización (desde Q8_0 de 4,28 GB hasta Q2_K de 1,67 GB), lo que permite desplegarlo en hardware de consumo con requisitos de VRAM muy dispares. Xylolabs publica además métricas de fidelidad frente al GGUF BF16 de referencia (divergencia KL y acuerdo top-1 sobre WikiText-2, chat y un conjunto held-out), lo que facilita elegir el compromiso entre tamaño y calidad.

El repositorio incluye también ficheros imatrix (7,77 MB cada uno) para cuantización asistida por matriz de importancia, y los pesos están pensados para `llama-server` con soporte de plantillas Jinja (`--jinja`). La información disponible no detalla la longitud de contexto nativa del modelo base ni los idiomas soportados más allá de lo que se deduce del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); cuantización GGUF para llama.cpp |
| Parametros totales | 4.022.468.096 (dato real de safetensors del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; incluye ficheros imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 25,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parámetros desarrollado por el equipo Qwen. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se incluye en esta ficha. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí documenta esta ficha es el proceso de cuantización: Xylolabs genera los GGUF con llama.cpp (versión `caea914e9d05153aa32b96a846dca543e7cb16be` o superior) y publica métricas de fidelidad frente al GGUF BF16 de referencia usando llama.cpp `cd959ba`. La actualización del 2026-12-06 menciona que el fichero Q8_0 se regeneró con "Full-Hessian Block-OBS + Intra-Block GPTQ", una técnica de cuantización post-entrenamiento que busca reducir la divergencia KL respecto al modelo en BF16. Los ficheros `.imatrix` permiten cuantizaciones asistidas por matriz de importancia.

## Capacidades

- Generación de texto conversacional e instruccional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen3-4B-Instruct-2507.
- Compatible con endpoints (`endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Ejecución en CUDA, Metal y CPU mediante llama.cpp.
- Soporte de plantillas de chat Jinja mediante `--jinja` en `llama-server`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en un equipo de sobremesa usando la cuantización Q4_K_M (2,50 GB) con `llama-server` y una ventana de 32.768 tokens, adecuado para prototipos y uso personal sin depender de la nube.
- Generación de texto en CPU: con Q2_K (1,67 GB) o Q3_K_M (2,08 GB) puede ejecutarse en portátiles sin GPU dedicada, útil para herramientas de escritura asistida o resumen de documentos en local.
- Integración en pipelines de CI/CD: el tag `endpoints_compatible` y el servidor HTTP de llama.cpp permiten exponer el modelo como endpoint compatible con OpenAI para pruebas automatizadas de prompts o generación de documentación técnica.
- Chatbot de atención al cliente de bajo coste: desplegando Q5_K_M (2,89 GB) en una GPU de consumo se obtiene un asistente con contexto de 32k tokens para conversaciones con historial largo, con licencia Apache 2.0 que permite uso comercial.
- Experimentación e investigación: los ficheros imatrix y las métricas de KL/top-1 publicadas permiten estudiar el impacto de la cuantización en la calidad del modelo, comparando Q8_0 (KL 0,001135 en WikiText-2) frente a Q2_K (KL 0,318030).
- Despliegue en dispositivos Apple Silicon: el soporte Metal de llama.cpp permite ejecutar las cuantizaciones Q4_K_M o Q6_K en Macs con memoria unificada, útil para asistentes de desarrollo integrados en el entorno local.
- Prototipado de agentes con contexto medio: la ventana de 32k tokens documentada en el ejemplo de ejecución permite mantener conversaciones con documentos largos o cadenas de razonamiento multi-paso, aunque las capacidades de tool calling no están confirmadas en la información disponible.

## Benchmarks y rendimiento

Xylolabs publica métricas de fidelidad de cuantización frente al GGUF BF16 de referencia (WikiText-2, chat y held-out, con 40, 20 y 20 fragmentos de 512 tokens respectivamente). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98% | 0,001029 | 98,41% | 0,001171 | 98,33% |
| Q6_K | 3,31 GB | 0,003562 | 96,83% | 0,003293 | 97,08% | 0,004247 | 96,92% |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78% | 0,007662 | 96,33% | 0,008508 | 96,00% |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22% | 0,025308 | 93,20% | 0,028534 | 92,49% |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78% | 0,029378 | 92,65% | 0,033345 | 91,88% |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75% | 0,031469 | 92,41% | 0,038051 | 91,33% |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67% | 0,095613 | 87,41% | 0,122130 | 84,41% |
| Q2_K | 1,67 GB | 0,318030 | 76,89% | 0,299582 | 78,16% | 0,425826 | 70,82% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el overhead de contexto y KV cache. Con Q4_K_M (2,50 GB) y contexto de 32k, se recomienda al menos 6-8 GB de VRAM; con Q8_0 (4,28 GB), 8-10 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para las cuantizaciones mayores y contextos largos; GPUs de 6-8 GB (RTX 3060, RTX 4060) para Q4_K_M o inferiores.
- Cabe en GPU de consumo: sí, desde Q2_K (1,67 GB) hasta Q6_K (3,31 GB) en GPUs de 6-8 GB; Q8_0 requiere 8 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por compatibilidad de formato GGUF, también Ollama y otros frontends basados en llama.cpp. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información proporcionada menciona que el repositorio incluye ficheros de cuantización de bartowski, lmstudio-community, mradermacher y unsloth, pero no detalla sus especificaciones. Se comparan las cuantizaciones del propio repositorio y se indica el modelo base como referencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-GGUF (Q4_K_M) | 4,02B | no disponible (ejemplo con 32k) | Apache 2.0 | Hugging Face, 7.746 descargas |
| Qwen3-4B-Instruct-2507 (BF16, modelo base) | 4,02B | no disponible | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de bartowski / lmstudio-community / mradermacher / unsloth | 4,02B | no disponible | Apache 2.0 (heredada) | Hugging Face (referenciadas en BENCHMARKS.md) |

No se dispone de datos de rendimiento de tarea para comparar con modelos de otras familias (p. ej., Llama 3.2 3B o Gemma 3 4B) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: Q2_K muestra un acuerdo top-1 de solo 70,82% en held-out y KL de 0,425826, lo que la hace inadecuada para tareas sensibles a la precisión.
- Q3_K_M ya presenta una degradación notable (top-1 84,41% en held-out); para producción se recomienda Q4_K_M o superior.
- Riesgo de alucinación inherente a los modelos de 4B parámetros; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el ejemplo de ejecución fija 32.768 tokens, pero no se confirma que sea el máximo del modelo.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE del repositorio.
- Las capacidades de tool calling, agentes y multilingüismo no están confirmadas en la información disponible y deben validarse empíricamente antes de usarlas en producción.
- El repositorio tiene 0 likes y fue creado el 2026-11-26, por lo que la comunidad de validación es aún reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/blob/main/BENCHMARKS.md
- Gráfica de KL media por tamaño: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1 por tamaño: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/resolve/main/accuracy-top1-dark.png
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
