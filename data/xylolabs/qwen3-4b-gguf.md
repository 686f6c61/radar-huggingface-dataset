# Xylolabs/Qwen3-4B-GGUF

## Resumen
Xylolabs/Qwen3-4B-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B) desarrollado por el equipo Qwen de Alibaba, orientado a generación de texto y conversación. Esta ficha describe la versión cuantizada, no el modelo original.

La relevancia de esta publicación radica en la calidad de las cuantizaciones: el autor documenta métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia para cada nivel de cuantización, además de matrices de importancia (imatrix) e innovaciones como la optimización con GSQ (Gumbel-softmax code search) del IST Austria para el nivel IQ3_XXS. Esto permite a los desarrolladores elegir el compromiso entre tamaño y fidelidad con datos objetivos.

El repositorio ocupa 26,8 GB e incluye ocho archivos GGUF que van desde 1,670 GB (IQ3_XXS) hasta 4,280 GB (Q8_0), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo con memoria unificada. La licencia Apache 2.0 del modelo base se mantiene en esta redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (según la tabla de hardware del autor) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_XS-imat, IQ3_XXS |
| Idiomas soportados | en, ko (según etiquetas del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); referencia BF16 en el modelo base |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-4B, un transformer denso de aproximadamente 4B parámetros. La model card de esta publicación no detalla la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO; esa información corresponde a la model card original de Qwen/Qwen3-4B, a la que el autor remite para el informe técnico y la cita.

La innovación técnica de esta publicación está en el proceso de cuantización. El autor parte de pesos BF16 de referencia y genera los GGUF con llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior). Para los niveles Q5_K_M e IQ4_XS actualizados el 2026-12-06 se empleó Full-Hessian Block-OBS combinado con GPTQ intra-bloque. El nivel IQ3_XXS se optimizó con una implementación propia del GSQ (Gumbel-softmax code search) del IST Austria, con calibración de la escala de salida. Se publican además dos matrices de importancia (`Qwen3-4B-2m.imatrix` y `Qwen3-4B-imat.imatrix`, 7,75 MB cada una) usadas para los niveles cuantizados.

## Capacidades
- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-4B.
- Razonamiento y matemáticas: capacidades propias del modelo base; no se documentan métricas específicas en esta publicación.
- Generación de código: capacidad del modelo base; no se detalla en la model card de la cuantización.
- Soporte de tool calling y function calling: no documentado en esta model card; debe verificarse en la del modelo base.
- Modo thinking (etiquetas think): no documentado en esta model card; debe verificarse en la del modelo base.
- Multilingüismo: las etiquetas del repositorio declaran inglés (en) y coreano (ko); no se listan otros idiomas.
- Ejecución en llama.cpp sobre CUDA, Metal y CPU, con soporte de plantilla Jinja (`--jinja`) para el chat.

## Casos de uso
- Asistente conversacional local en estación de trabajo: con el archivo Q5_K_M (2,890 GB) y una ventana de 8K configurada en `llama-cli -c 8192`, se puede desplegar un chatbot privado sin conexión a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rápido en GPU de consumo: el archivo Q4_K_M (2,497 GB) cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y permite iterar sobre prompts y plantillas de chat con latencia baja antes de pasar a producción.
- Despliegue en servidores con `llama-server`: el mismo binario acepta los flags de `llama-cli`, de modo que se puede exponer una API compatible con endpoints para integrar el modelo en aplicaciones web internas.
- Inferencia en CPU para entornos sin GPU: el archivo IQ3_XXS (1,670 GB) permite ejecutar el modelo en portátiles o servidores sin acelerador, aceptando una pérdida de fidelidad mayor (KL 0,198634, top-1 82,760% en WikiText-2).
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas por el autor permiten seleccionar el nivel de cuantización según el presupuesto de memoria y la tolerancia a la degradación, sin necesidad de reentrenar ni recalibrar.
- Procesamiento por lotes de textos en coreano e inglés: dado que el repositorio declara ambos idiomas, se puede usar para tareas de resumen o clasificación en esas lenguas, verificando previamente la calidad en coreano con el modelo base.
- Investigación sobre cuantización: la publicación de imatrix y de la metodología GSQ para IQ3_XXS sirve como referencia para estudiar el impacto de distintas técnicas de cuantización en modelos de ~4B.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001566 | 98,407% | 0,001625 | 98,147% |
| Q6_K | 3,306 GB | 0,006034 | 96,887% | 0,006976 | 96,676% |
| Q5_K_M | 2,890 GB | 0,011236 | 95,456% | 0,010252 | 95,980% |
| Q4_K_M | 2,497 GB | 0,042454 | 91,598% | 0,041984 | 91,676% |
| Q4_K_S | 2,383 GB | 0,048107 | 91,152% | 0,048118 | 91,020% |
| IQ4_XS | 2,271 GB | 0,048621 | 91,529% | 0,037710 | 92,441% |
| IQ4_XS-imat | 2,271 GB | 0,058079 | 90,539% | 0,052823 | 90,931% |
| IQ3_XXS | 1,670 GB | 0,198634 | 82,760% | 0,183483 | 82,931% |

| Cuantización | Tamaño | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 4,280 GB | 0,001453 | 98,686% |
| Q6_K | 3,306 GB | 0,006422 | 97,627% |
| Q4_K_M | 2,497 GB | 0,043744 | 93,980% |
| Q4_K_S | 2,383 GB | 0,049789 | 93,539% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,670 GB (IQ3_XXS) y 4,280 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana configurada.
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada o dos GPUs de 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: sí, cualquier archivo desde IQ3_XXS hasta Q8_0 cabe en GPUs de 8 GB o más; el autor recomienda Q8_0 para 24 GB o más.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) aparecen en la tabla del autor con Q8_0 y contexto de 32K.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con flags `--jinja -c 8192 -ngl 99`; requiere el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior. No se documentan otros motores como vLLM, TGI u Ollama en esta model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
La model card menciona que el 2026-11-29 se añadieron archivos de MaziyarPanahi y Unsloth, y remite a BENCHMARKS.md para la comparación completa con cuantizaciones rivales, pero no se incluyen aquí los datos de esos rivales.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-GGUF (esta ficha) | 4,02B | 32K | apache-2.0 | GGUF | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible en esta información | apache-2.0 | safetensors/BF16 | Hugging Face |
| Cuantizaciones de MaziyarPanahi para Qwen3-4B | 4,02B | no disponible | apache-2.0 (heredada) | GGUF | Hugging Face |
| Cuantizaciones de Unsloth para Qwen3-4B | 4,02B | no disponible | apache-2.0 (heredada) | GGUF | Hugging Face |

No se dispone de datos de rendimiento de tareas para establecer una comparación cuantitativa con modelos de otros tamaños o familias.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos del modelo base; deben consultarse en la ficha de Qwen/Qwen3-4B.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se cuantifica en esta publicación.
- Idiomas: las etiquetas solo declaran inglés y coreano; el rendimiento en castellano no está verificado en esta ficha.
- La cuantización introduce degradación medible: en IQ3_XXS el acuerdo top-1 cae al 82,760% en WikiText-2, frente al 98,407% de Q8_0; para tareas sensibles a la fidelidad conviene usar Q6_K o Q8_0.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y las obligaciones de atribución.
- El contexto de 32K indicado por el autor depende de la memoria disponible; configurar ventanas mayores en hardware limitado puede provocar fallos por falta de memoria.
- La model card no documenta soporte de tool calling ni de modo thinking en esta cuantización; conviene validarlo antes de usarla en pipelines de agentes.
- Requiere una versión concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior); versiones anteriores pueden no cargar correctamente los archivos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
