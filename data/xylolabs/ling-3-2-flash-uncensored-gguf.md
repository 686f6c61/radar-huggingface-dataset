# Xylolabs/Ling-3.2-flash-Uncensored-GGUF

## Resumen
Ling-3.2-flash-Uncensored-GGUF es una colección de cuantizaciones GGUF para llama.cpp del modelo base Ling-3.2-flash, un modelo de mezcla de expertos (MoE) nativo multimodal de inclusionAI. Esta variante concreta, publicada por Xylolabs, parte de la versión "abliterated" (sin censura) de hletrd y ofrece pesos cuantizados en múltiples niveles de precisión, además de sidecars de predicción multi-token (MTP) para decodificación especulativa.

El modelo base cuenta con 560B parámetros totales y 25B activos por token, con una ventana de contexto de 1M tokens y capacidad para procesar texto, imagen y vídeo. La arquitectura es un MoE híbrido con 63 capas KDA y 9 capas Gated MLA. Su relevancia radica en que permite ejecutar un modelo de esta escala en hardware con memoria limitada mediante cuantizaciones agresivas (hasta 2,39 bits por peso) y técnicas de offloading de expertos a CPU.

Esta ficha se centra en la versión cuantizada GGUF publicada por Xylolabs, que hereda las capacidades del modelo base pero con modificaciones para eliminar mecanismos de rechazo (abliteration).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 KDA + 9 Gated MLA, ratio 7:1) |
| Parámetros totales | 563.946.483.520 (~560B) |
| Parámetros activos | ~25B por token |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantización | IQ2_XXS, IQ2_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Expertos enrutados | 512 |
| Expertos compartidos | 1 |
| Expertos activados | 8 |
| Cabezas de atención | 64 |
| Hidden size | 4096 |
| Tamaño del repo | 2618.7 GB |
| Librería | llama.cpp (b13072+) |

## Arquitectura y entrenamiento
El modelo base Ling-3.2-flash emplea una arquitectura MoE híbrida que combina 63 capas de atención KDA (Kernelized Dual Attention) con 9 capas de Gated MLA (Multi-head Latent Attention), en proporción 7:1. Incluye 4 capas densas, 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token. El tamaño oculto es de 4096 y el tamaño intermedio de los expertos es de 1280, mientras que las capas densas tienen un tamaño intermedio de 10240.

La variante Uncensored ha sido sometida a un proceso de abliteration que elimina las direcciones de activación asociadas con el rechazo de peticiones. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización GGUF se realizó con llama.cpp y se midió el impacto en calidad mediante divergencia KL frente a la versión Q8_0 no censurada.

## Capacidades
- Generación de texto conversacional en múltiples turnos.
- Razonamiento multi-paso y resolución de tareas de ingeniería complejas (72,1% en DeepSWE según el modelo base).
- Procesamiento multimodal: entrada de texto, imagen y vídeo (según el modelo base).
- Extracción de texto, tablas y fórmulas de documentos (92,1 en OmniDocBench 1.5 según el modelo base).
- Ejecución de flujos de trabajo científicos en terminal (19,1% en Terminal-Bench-Science 0.1 según el modelo base).
- Capacidad de agente para convertir archivos fuente en hojas de cálculo, presentaciones y memorandos (Elo 1534 en AA-Briefcase v1.1 según el modelo base).
- Decodificación especulativa mediante sidecars MTP (Multi-Token Prediction) de capa 72.
- Modo sin censura: ausencia de rechazos en las pruebas realizadas (0/20 rechazos en todas las cuantizaciones).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de interacciones largas sin truncamiento. La variante uncensored evita rechazos ante consultas sensibles.
- Generación de código en producción: con un 72,1% de resolución de tareas de ingeniería multi-paso en DeepSWE, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores en repositorios existentes.
- Procesamiento de documentos profesionales: extracción de texto, tablas y fórmulas con una puntuación de 92,1 en OmniDocBench 1.5, adecuado para digitalización de contratos, informes financieros y documentación técnica.
- Agentes autónomos de oficina: conversión de archivos fuente en hojas de cálculo, presentaciones y memorandos (Elo 1534 en AA-Briefcase v1.1), útil para automatizar tareas administrativas repetitivas.
- Investigación científica asistida: ejecución de flujos de trabajo en terminal con un 19,1% de éxito en Terminal-Bench-Science 0.1, aplicable a entornos de laboratorio que requieren interacción con herramientas de línea de comandos.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2_XXS (168,16 GB) e IQ2_S (202,38 GB) permiten ejecutar el modelo en servidores con menos de 256 GB de RAM, usando offloading de expertos a CPU y manteniendo las capas no-expertas en GPU.
- Aceleración de inferencia con MTP: el sidecar Q4_K_M de 6,20 GB ofrece una tasa de aceptación del 59% y un incremento de velocidad de 1,12x (de 11,00 a 12,28 tok/s) en una NVIDIA H200, útil para reducir latencia en producción.

## Benchmarks y rendimiento
Los benchmarks disponibles corresponden a las métricas de cuantización medidas en llama.cpp (`-ngl 99 -ot 'exps=CPU'`, MTP desactivado) frente a la versión Q8_0 no censurada del mismo repositorio, sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512).

| Cuantización | Tamaño | Bits/peso | KL medio | Top-1 | Respuestas | Rechazos (20) |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 168,16 GB | 2,39 | 0,55101 | 78,00% | 5/7 | 0/20 |
| IQ2_S | 202,38 GB | 2,87 | 0,45299 | 80,34% | 7/7 | 0/20 |
| IQ3_M | 264,06 GB | 3,75 | 0,29154 | 85,48% | 7/7 | 0/20 |
| Q3_K_M | 286,54 GB | 4,06 | 0,18603 | 88,61% | 6/7 | 0/20 |
| IQ4_XS | 317,92 GB | 4,51 | 0,13187 | 91,04% | 7/7 | 0/20 |
| Q4_K_M | 345,84 GB | 4,91 | 0,12407 | 91,41% | 7/7 | 0/20 |
| Q5_K_M | 415,23 GB | 5,89 | 0,09324 | 92,75% | 6/7 | 0/20 |
| Q8_0 | 599,64 GB | 8,51 | 0,00000 | 100,00% | 6/7 | 0/20 |

Rendimiento de los sidecars MTP (capa 72) contra Q8_0 en una NVIDIA H200 (`-ngl 99 -ot 'exps=CPU' --spec-draft-ngl 99`, `--spec-draft-n-max 3`):

| Sidecar | Tamaño | Tasa de aceptación | Decodificación (tok/s) |
|---|---:|---:|---:|
| mtp-Q4_K_M.gguf | 6,20 GB | 59,0% | 1,12x (11,00 -> 12,28) |
| mtp-Q8_0.gguf | 10,07 GB | 59,0% | 0,89x (11,00 -> 9,81) |

Benchmarks del modelo base (según la model card de inclusionAI/Ling-3.2-flash):
- DeepSWE: 72,1% de tareas de ingeniería multi-paso resueltas (frente a 59,7% de Ling-3.1-flash-1019).
- Terminal-Bench-Science 0.1: 19,1% de flujos científicos en terminal (frente a 4,3% del modelo anterior).
- Artificial Analysis Intelligence Index v5.0.2: 33 (frente a 30 del modelo anterior).
- GDP.pdf: 24,8% de tasa de todos-los-requisitos-cumplidos (frente a 12,6% del modelo anterior).
- OmniDocBench 1.5: 92,1 (el más alto de los siete modelos comparados).
- AA-Briefcase v1.1: Elo 1534 (frente a 1448 de GLM-5.3-Flash en esfuerzo máximo).

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantización y del offloading. Con `-ot 'exps=CPU'`, las capas no-expertas se mantienen en GPU. La model card indica que Q4_K_M necesita 384 GB+ de RAM de host con capas no-expertas en una GPU de 24 GB+.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones de MTP), A100, H100. Para cuantizaciones grandes se requiere offloading de expertos a CPU.
- Cabe en GPU consumer: sí, parcialmente, con offloading de expertos a CPU. Una RTX 4090 (24 GB) puede alojar las capas no-expertas mientras los expertos residen en RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con soporte para decodificación especulativa MTP mediante `--spec-type draft-mtp`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: en una NVIDIA H200 con Q8_0 y MTP desactivado, 11,00 tok/s. Con el sidecar MTP Q4_K_M, 12,28 tok/s (1,12x). Con el sidecar Q8_0, 9,81 tok/s (0,89x, es decir, más lento).
- Tamaño del repositorio completo: 2618,7 GB, lo que refleja la inclusión de todas las cuantizaciones y sidecars.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-GGUF (este) | 560B totales / 25B activos | 1M tokens | MIT | Hugging Face (GGUF) | Variante uncensored, cuantizada para llama.cpp |
| inclusionAI/Ling-3.2-flash | 560B totales / 25B activos | 1M tokens | MIT | Hugging Face | Modelo base original, con censura |
| hletrd/Ling-3.2-flash-Uncensored | 560B totales / 25B activos | 1M tokens | MIT | Hugging Face | Versión uncensored sin cuantizar (FP8) |
| GLM-5.3-Flash (max effort) | no disponible | no disponible | no disponible | no disponible | Comparado en AA-Briefcase v1.1 (Elo 1448 vs 1534) |
| Ling-3.1-flash-1019 | no disponible | no disponible | no disponible | Hugging Face | Predecesor; 59,7% en DeepSWE vs 72,1% |

## Limitaciones y advertencias
- La variante uncensored elimina los mecanismos de rechazo, lo que puede producir respuestas inapropiadas o peligrosas en entornos de producción sin filtros adicionales.
- El proceso de abliteration puede degradar ligeramente la calidad del modelo en tareas que requieren matices éticos o de seguridad.
- Los idiomas soportados no están disponibles en la información proporcionada; no se puede confirmar el rendimiento multilingüe.
- El riesgo de alucinación no está cuantificado en la información disponible.
- Las cuantizaciones de baja precisión (IQ2_XXS, IQ2_S) muestran una divergencia KL significativa (0,55101 y 0,45299 respectivamente) y una tasa de respuestas correctas inferior (5/7 y 7/7), lo que puede afectar la fiabilidad en tareas complejas.
- El despliegue requiere hardware de gama alta: incluso la cuantización más pequeña (168,16 GB) necesita más de 168 GB de almacenamiento y RAM suficiente para el offloading de expertos.
- La decodificación especulativa con MTP Q8_0 resulta más lenta que sin MTP (0,89x), por lo que solo el sidecar Q4_K_M ofrece una mejora real de velocidad.
- El repositorio completo ocupa 2618,7 GB, lo que puede ser prohibitivo para descargas completas; se recomienda descargar solo la cuantización deseada.
- La licencia MIT permite uso comercial, pero el modelo base y la variante uncensored pueden estar sujetos a las políticas de uso de inclusionAI y hletrd, no detalladas en la información disponible.
- El modelo base es multimodal (texto, imagen, vídeo), pero la información proporcionada no confirma si la versión GGUF conserva todas las capacidades multimodales.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Repositorio GGUF de referencia (hletrd): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- Computrix: https://computrix.ai/sg/models/modelservice-1793847516851001818
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF/blob/main/NOTICE
