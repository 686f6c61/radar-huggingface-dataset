# zgcagi/ZGCM-1.5-27B

## Resumen

ZGCM-1.5-27B es un modelo de lenguaje multimodal con capacidades de agente, desarrollado por el ZGCM Team del Zhongguancun Academy y el Zhongguancun Institute of Artificial Intelligence. Se trata de un post-entrenamiento sobre Qwen3.8-27B que incorpora comprensión de imagen y texto, razonamiento paso a paso nativo, tool calling multi-paso y una ventana de contexto de 262.144 tokens (256K). El modelo está diseñado como un estudio abierto sobre cuándo el post-entrenamiento guiado por benchmarks mejora realmente la utilidad de los agentes en la práctica.

La innovación metodológica central es Environment–Task RSI (recursive self-improvement), un bucle que diagnostica carencias de capacidad a partir de fallos del modelo en benchmarks públicos, sintetiza nuevas tareas y entornos ejecutables cribados por contaminación y recoge trayectorias de ejecución verificadas para SFT supervisado. El modelo cubre dominios como ingeniería de software, operación de terminal, investigación financiera, flujos de oficina, uso procedimental de herramientas y análisis de datos biológicos.

Con 27.356.728.560 parámetros reales (según safetensors), licencia Apache 2.0 y pesos en safetensors, ZGCM-1.5-27B se posiciona como una alternativa abierta de escala media con enfoque agéntico. El equipo publica además el framework de entrenamiento SFT Megatron-LM FP8 a 262K sin parches (3,23× más rápido) y recetas de post-entrenamiento con cuantización MXFP4 (3,16× más rápido en inferencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), tag `qwen3_5`; no se detalla si es densa o MoE |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MXFP4 (quantization-aware post-training); FP8 en entrenamiento; no se listan GGUF ni otras |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se post-entrena con un pipeline de SFT supervisado sobre trayectorias de ejecución verificadas. La metodología Environment–Task RSI descompone capacidades a partir de fallos en benchmarks públicos, construye nuevas tareas ejecutables con validación de calidad y descontaminación, y recolecta trayectorias para el ajuste. El entrenamiento combina destilación directa del profesor, destilación del profesor asistida por habilidades y autodestilización asistida por habilidades, internalizando la guía procedimental en los pesos del estudiante para eliminar la necesidad de skills en tiempo de inferencia.

El harness de entrenamiento está optimizado por un agente AI4AI e incluye empaquetado THD a 262K con balance L², caché de replay asíncrono en host con FlashAttention-3 y FP8 por bloques, lo que reduce el tiempo de pared de 3 épocas de SFT conjunto en 64 GPUs de 40 h 58 m a 12 h 41 m (3,23× de aceleración). La receta MXFP4 con vLLM W4A8 reduce la memoria de pesos por GPU un 65,7% (de 50,22 a 17,23 GiB), baja el TTFT P95 un 75,4% y alcanza 3,16× de throughput en dos GPUs frente a BF16 (5.302 frente a 1.678 tokens/s). El modelo soporta razonamiento nativo mediante etiquetas think y tool calling multi-paso.

## Capacidades

- Generación de texto y razonamiento paso a paso nativo (etiquetas think).
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling multi-paso.
- Comportamiento agéntico: razonamiento multi-paso, operación de terminal, uso procedimental de herramientas.
- Generación y razonamiento sobre código (software engineering, NL2Repo, SWE Atlas QnA).
- Investigación financiera y análisis de datos (FrontierFinance, BioMysteryBench).
- Flujos de oficina y workspace (Workspace-Bench / Lite, OfficeQA-Pro V2).
- Capacidades multilingües limitadas a inglés y chino.
- Contexto largo de 262.144 tokens para tareas con documentación extensa o trayectorias largas.

## Casos de uso

- Ingeniería de software asistida: el modelo puede resolver tareas de reparación y generación de repositorios (evaluado en NL2Repo y SWE-bench Pro) integrándose en pipelines de CI/CD para proponer parches y validar cambios con contexto de 256K tokens.
- Operación de terminal y automatización de sistemas: con soporte de tool calling multi-paso, puede ejecutar secuencias de comandos, diagnosticar fallos y encadenar acciones sobre entornos de shell (Terminal-Bench 2.1, AutomationBench).
- Investigación financiera automatizada: análisis de documentos y datos financieros con razonamiento multi-paso y contexto largo, adecuado para informes y extracción de métricas (FrontierFinance).
- Análisis de datos biológicos: resolución de preguntas y tareas de análisis sobre datos biomédicos (BioMysteryBench), con capacidad de razonar sobre resultados experimentales.
- Flujos de oficina y workspace: automatización de tareas documentales y hojas de cálculo con comprensión de imagen y texto (Workspace-Bench / Lite, OfficeQA-Pro V2).
- Agentes de atención al cliente multi-turno: gestión de conversaciones largas gracias a la ventana de 262K tokens y al razonamiento estructurado con etiquetas think.
- Asistente multimodal de documentación técnica: extracción de información de capturas, diagramas y texto combinados en tareas de soporte o auditoría.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| GDPval-AA v2 | 1602 Elo (mejor entre modelos abiertos <400B) |
| NL2Repo | 50,01% (mejor entre modelos abiertos <400B) |
| SWE Atlas QnA | 58,06% (mejor entre modelos abiertos <400B) |
| FrontierFinance | 59,02% (mejor entre modelos abiertos <400B) |
| SkillsBench | 51,82% (mejor entre modelos abiertos <400B) |
| BioMysteryBench | 62,20% (mejor entre modelos abiertos <400B) |
| Terminal-Bench 2.1 | 83,15% (segundo puesto) |
| AutomationBench | 50,08% (segundo puesto) |
| OfficeQA-Pro V2 (OOD) | +10,00 pts sobre la base |
| SWE-bench Pro (OOD) | +5,50 pts sobre la base |
| HLE w/ Tools (OOD) | +4,70 pts sobre la base |
| ALE pass rate (OOD) | 21,50% (desde 17,14%) |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54,7 GB de pesos, por lo que requiere al menos 2 GPUs de 40 GB o una de 80 GB para inferencia cómoda.
- Con cuantización MXFP4 (W4A8): memoria de pesos reducida a 17,23 GiB por GPU, lo que permite inferencia en una sola GPU de 24 GB.
- GPUs recomendadas: A100 80 GB, H100 80 GB para BF16; RTX 4090 (24 GB) viable con MXFP4.
- Despliegue: vLLM con soporte W4A8 para MXFP4; el framework de entrenamiento es Megatron-LM con FP8. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput MXFP4 en dos GPUs: 5.302 tokens/s frente a 1.678 tokens/s en BF16 (3,16×); TTFT P95 reducido un 75,4%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ZGCM-1.5-27B | 27,36B | 262K | Apache 2.0 | Multimodal, agéntico, tool calling |
| Qwen3.8-27B (base) | 27B aprox. | no disponible | no disponible | Modelo base del post-entrenamiento |
| Alternativas <400B open-weight | no disponible | no disponible | no disponible | ZGCM-1.5 supera a la base en 16 settings; mejor en GDPval-AA v2, NL2Repo, SWE Atlas QnA, FrontierFinance, SkillsBench y BioMysteryBench |

No se dispone en la información proporcionada de datos concretos de otros modelos comparables (nombres, parámetros, contexto y licencia) para completar una comparativa detallada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación inherente a modelos generativos, especialmente en tareas de razonamiento financiero o biomédico.
- El estudio se centra en los límites del benchmaxxing: las mejoras en benchmarks pueden no traducirse íntegramente en utilidad real; el propio equipo documenta esta cautela.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (dataset ZGCM-1.5-Data).
- Contexto de 262K tokens: el rendimiento puede degradarse en los extremos de la ventana; no se publican curvas de degradación.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El soporte de cuantización se limita a MXFP4 y FP8; no hay pesos GGUF publicados para despliegue en CPU o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Dataset: https://huggingface.co/datasets/zgcagi/ZGCM-1.5-Data
- Tech report (arXiv): https://arxiv.org/abs/2612.09708
- Project page: https://zgcagi.github.io/ZGCM-1.5/
- Vídeo de introducción: https://zgcagi.github.io/ZGCM-1.5/#video
- Póster: https://zgcagi.github.io/ZGCM-1.5/poster/
- Código de entrenamiento: https://github.com/zgcagi/ZGCM-1.5
- Discusiones: https://huggingface.co/zgcagi/ZGCM-1.5-27B/discussions
