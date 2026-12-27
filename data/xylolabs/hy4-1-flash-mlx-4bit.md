# Xylolabs/Hy4.1-flash-MLX-4bit

## Resumen

Hy4.1-flash-MLX-4bit es una cuantización en 4 bits y formato MLX del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs el 24 de diciembre de 2026. El modelo original es un Mixture-of-Experts (MoE) de 220 000 millones de parámetros totales (incluidos 64 000 millones de parámetros Engram) con 12 000 millones de parámetros activos por token, ventana de contexto de hasta 1 048 576 tokens y entrada nativa de texto e imagen. Esta versión reduce el peso en disco a 131,8 GB, un 89,3 GB menos que la cuantización INT4 para oMLX de ddark-il (221,1 GB), manteniendo una divergencia KL inferior en los cuatro textos de prueba.

La ficha está pensada para desarrolladores que quieran ejecutar un modelo MoE multimodal de gran tamaño en Apple Silicon mediante MLX y oMLX. La cuantización propia de Xylolabs reporta una KL de 0,0182 frente al modelo BF16 en respuestas propias, 0,0344 en WikiText-2, 0,0395 en datos held-out y 0,0177 en modo thinking, con una coincidencia Top-1 del 97,2 %.

El modelo soporta modo de razonamiento activable y desactivable mediante `reasoning_effort: no_think` en el chat template, y está distribuido bajo la Tencent Hy License 1.0. No se han publicado datos de benchmarks de la cuantización específica más allá de las métricas de fidelidad KL respecto a BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas (1 densa + 41 MoE), Hyper-Connections con identidad (iHC) y encoder de visión SigLIP2-So400m-Patch16-Res512 con proyector MLP |
| Parámetros totales | 220 000 millones (64 000 millones Engram) |
| Parámetros activos | 12 000 millones por token |
| Longitud de contexto | Hasta 1 048 576 tokens |
| Tipos de cuantización | 4 bits (esta versión MLX); el autor publica también 3 bits, 6 bits, GGUF, NVFP4, INT4, EXL3 3.0bpw, Sushi STQ 4bpw, Basalt y Strata |
| Idiomas soportados | Inglés y chino |
| Licencia | Tencent Hy License, Version 1.0 (licencia `other`, `tencent-hy-license`) |
| Formato de pesos | MLX (`safetensors`), 131,8 GB en repo |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo MoE multimodal con un backbone lingüístico de 42 capas: una capa feed-forward densa y 41 capas MoE. El flujo de información entre capas se gestiona con Hyper-Connections con identidad (iHC). A este backbone se le acopla un encoder de visión adaptado de SigLIP2-So400m-Patch16-Res512 mediante un proyector MLP, lo que permite la entrada conjunta de texto e imágenes con salida en texto. El modelo suma 220 000 millones de parámetros totales, incluidos 64 000 millones de parámetros Engram, y activa 12 000 millones por token, lo que reduce el coste por inferencia pese al tamaño del repositorio.

La model card del modelo base indica mejoras en tres frentes: trabajo cotidiano de conocimiento, desarrollo de frontend y uso de ordenador (computer use). También menciona soporte de decodificación especulativa mediante DFly2.1. No se detallan en la información disponible el volumen exacto de tokens de preentrenamiento, la composición del dataset ni las fases de ajuste (RLHF, DPO u otras). La cuantización de Xylolabs usa un método propio de cuantización (repo `tensix-bfp-gptq`) y el autor publica una comparación de fidelidad KL frente a BF16, pero no describe el algoritmo en detalle en la model card.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable; el modo se desactiva con `reasoning_effort: no_think` en el chat template.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`).
- tarea de conversación multi-turno con contexto de hasta 1 048 576 tokens.
- Desarrollo de frontend y capacidades de computer use, según la model card del base.
- Capacidad multilingüe limitada a inglés y chino.
- Uso con agente de código: la model card propone lanzar el modelo desde un agente de programación pasándole un prompt de arranque rápido.
- Servidor compatible con la API OpenAI en `/v1`, con nombre de modelo `Hy4.1-flash-MLX-4bit`.
- Soporte de decodificación especulativa con DFly2.1 en el modelo base.

## Casos de uso

- Asistencia en desarrollo frontend: el modelo está específicamente mejorado para esta tarea según la model card y puede generar y revisar componentes en un bucle de conversación con contexto largo.
- Computer use y automatización de UI: el modelo base incorpora capacidades de uso de ordenador, útil para tareas de agente sobre interfaces.
- Análisis de documentos con imágenes: la entrada nativa de imagen y texto permite procesar capturas, diagramas o documentos escaneados con hasta 1M de tokens de contexto.
- Atención al cliente multilingüe (inglés y chino): la ventana de 1M tokens permite arrastrar historiales largos y documentación de producto en la misma conversación.
- Generación y revisión de código en pipelines: como modelo servido por API compatible con OpenAI, puede integrarse en herramientas de revisión y generación automática.
- Investigación sobre cuantización y fidelidad: el repositorio incluye `BENCHMARKS.md` con metodología y textos de prueba, útil para comparar cuantizaciones MLX.
- Ejecución local en Apple Silicon: oMLX y el formato MLX permiten servir el modelo en estaciones de trabajo Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

Solo se han publicado métricas de fidelidad de la cuantización respecto al modelo BF16, no resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | KL respuestas propias | KL WikiText-2 | KL held-out | KL thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 131,8 GB | 0,0182 | 0,0344 | 0,0395 | 0,0177 | 97,2 % |
| ddark-il INT4 para oMLX | 221,1 GB | 0,0367 | 0,0617 | 0,0558 | 0,0330 | 96,2 % |

## Requisitos de hardware

- Memoria para pesos: 131,8 GB, más la memoria adicional para el contexto; el autor advierte explícitamente de que la cifra de 131,8 GB es solo de pesos.
- Orientado a Apple Silicon por el formato MLX; el repositorio no recomienda GPU concretas.
- En NVIDIA: ejecutar con `--max-concurrent-requests 1` en oMLX porque MLX CUDA 0.32.5 y 0.33.0 mezcla peticiones concurrentes; en CUDA 0.32.5 reducir los chunks de prompt de 4 096 a 2 048 tokens.
- Si el equipo no llega a 131,8 GB, el autor publica MLX 3-bit y 6-bit como alternativas de menor y mayor huella.
- Despliegue: oMLX 0.8.9 o superior (`omlx serve --model-dir ~/models`), con servidor OpenAI en `http://localhost:8000/v1`. No se documenta soporte de vLLM, llama.cpp ni Ollama para esta cuantización MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Hy4.1-flash-MLX-4bit | 220B totales, 12B activos | 1M tokens | KL 0,0182–0,0395 frente a BF16; Top-1 97,2 % | Tencent Hy License 1.0 | Hugging Face, formato MLX |
| ddark-il Hy4.1-flash-INT4-oMLX-g64 | 220B totales, 12B activos | 1M tokens | KL 0,0330–0,0617; Top-1 96,2 % | Tencent Hy License 1.0 | Hugging Face, 221,1 GB |
| Xylolabs Hy4.1-flash-MLX-3bit / 6bit | 220B totales, 12B activos | 1M tokens | El 6-bit se acerca más a BF16; el 3-bit encaja en equipos menores | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4.1-flash (base) | 220B totales, 12B activos | 1M tokens | Modelo de referencia BF16 | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |

## Limitaciones y advertencias

- Solo incluye inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de un modelo de generación de texto multimodal; la cuantización a 4 bits introduce además una deriva medible (KL 0,0182–0,0395) que puede afectar a tareas sensibles.
- La licencia Tencent Hy License 1.0 es de tipo `other`: hay que revisar sus términos antes de uso comercial o de redistribución; no es una licencia open source estándar.
- La memoria necesaria (131,8 GB de pesos más contexto) excluye su uso en GPU consumer convencionales.
- El modo de concurrencia de MLX CUDA está limitado: se recomienda una sola petición concurrente y ajustar el tamaño de chunk en CUDA 0.32.5.
- La model card no documenta el algoritmo de cuantización de forma detallada; los datos de fidelidad provienen del autor de la cuantización y no de una evaluación independiente.
- No hay benchmarks de tarea publicados para esta cuantización, por lo que no se puede confirmar que el rendimiento en razonamiento, código o mates se mantenga intacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- oMLX: https://github.com/jundot/omlx
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantización comparable INT4 para oMLX: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64
- Otras cuantizaciones MLX: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit y https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit
- Otros formatos: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF, https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4, https://huggingface.co/Xylolabs/Hy4.1-flash-INT4, https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw, https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw, https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt, https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Página oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
