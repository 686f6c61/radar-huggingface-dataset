# Xylolabs/Ling-3.3-flash-EXL3-2.25bpw

## Resumen
Ling-3.3-flash-EXL3-2.25bpw es una cuantización en formato EXL3 (2,25 bits por peso) del modelo Ling-3.3-flash de inclusionAI, un MoE nativo multimodal de 560.000 millones de parámetros totales y 25.000 millones activos por token. La cuantización la publica Xylolabs para su uso en TabbyAPI con el motor ExLlamaV3, en modalidad solo texto.

El modelo base resuelve tareas de razonamiento complejo, automatización de flujos multi-paso y comprensión de documentos profesionales, con una ventana de contexto de 1M tokens en el original (limitada a 32.768 tokens en esta configuración de despliegue). Su relevancia inmediata estriba en que permite ejecutar un MoE de 560B en dos GPU H200 con 178 GB de VRAM total, ocupando 168,4 GB de pesos, un 26 GB menos que el GGUF IQ2_M equivalente y con divergencia KL inferior en las cuatro pruebas medidas.

La cuantización se publica bajo licencia MIT, igual que el modelo original, y soporta únicamente inglés y chino.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (bailing_hybrid) multimodal en el base; cuantización EXL3 solo texto |
| Parametros totales | 560B (modelo base) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens en el base; 32.768 tokens en el despliegue documentado |
| Tipos de cuantizacion | EXL3 2.25 bpw (esta release); el autor publica además Q3_K_M, IQ3_M, IQ2_M, IQ2_S, IQ1_M, MLX 3-bit y EXL3 3.0 bpw |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3); repo de 171,9 GB |

## Arquitectura y entrenamiento
El modelo base es un mixture-of-experts híbrido (etiqueta `bailing_hybrid`) con 560B de parámetros totales y 25B activos por token, y admite entradas de texto, imagen y vídeo en una ventana de 1M tokens. La versión publicada aquí es una conversión EXL3 solo texto dirigida a TabbyAPI y al motor ExLlamaV3.

Los detalles concretos de composición del dataset de entrenamiento, número de tokens vistos y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada. Sí se documenta la disponibilidad de un drafter de decodificación especulativa, DSpark, del propio inclusionAI, que se carga aparte a 4 bpw (3 GB) y que en el despliegue documentado eleva el rendimiento de 26 a 54 tokens por segundo en peticiones individuales.

## Capacidades
- Generación de texto y razonamiento complejo (el base sube de 18,5 a 37,1 en HLE Diamond y de 19,1% a 39,0% en Terminal-Bench-Science 0.1 frente a Ling-3.2-flash).
- Comprensión de documentos profesionales (38,0% de cumplimiento total de requisitos en GDP.pdf frente al 24,8% de la versión anterior).
- Automatización de flujos multi-paso (AutomationBench-AA: 78,7 frente a 64,4).
- Modo de razonamiento activable mediante `enable_thinking` en el chat template; se desactiva pasando `enable_thinking: false` en `chat_template_kwargs`.
- Decodificación especulativa mediante el drafter DSpark opcional.
- Capacidades multimodales (texto, imagen y vídeo) presentes en el modelo base, pero no disponibles en esta cuantización, que es solo texto.
- Idiomas: inglés y chino únicamente.

## Casos de uso
- Atención al cliente automatizada multi-turno: el despliegue documentado admite 32.768 tokens de contexto, suficiente para mantener conversaciones largas con historial de soporte sin truncar; el modelo base soporta hasta 1M tokens si se dispone de hardware para ello.
- Automatización de flujos de trabajo multi-paso: con una puntuación de 78,7 en AutomationBench-AA, el modelo puede orquestar secuencias de acciones encadenadas en agentes de empresa.
- Comprensión de documentos profesionales: procesa documentos extensos y verifica requisitos formales (GDP.pdf al 38,0% de cumplimiento en todos los requisitos de cada tarea), útil para análisis de informes técnicos y contractuales.
- Asistente de razonamiento científico: el aumento en Terminal-Bench-Science 0.1 (39,0%) lo hace adecuado para tareas de análisis científico y resolución de problemas complejos.
- Generación de código y depuración asistida: el modelo base obtiene resultados evaluados en FrontierCode-AA 2.0 y ProgramBench v1.2.5; puede usarse como asistente de programación con la limitación de que la cuantización de 2,25 bpw degrada cierta prestación (top-1 de 88,3%).
- Despliegue de razonamiento batch en entornos con dos H200: con 178 GB de VRAM ocupados a 32K de contexto y la decodificación especulativa activada, sirve peticiones simultáneas con buen rendimiento en tareas de análisis de texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de la cuantización frente al modelo original (KL divergence, menor es mejor):

| Cuantizacion | Tamano | KL chat | KL WikiText-2 | KL held-out | KL 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q3_K_M | 277,7 GB | 0,0950 | 0,0670 | 0,0460 | 0,0608 | 90,8% |
| Xylolabs MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0614 | 0,0837 | 90,1% |
| Xylolabs IQ3_M | 255,2 GB | 0,1247 | 0,0903 | 0,0639 | 0,0991 | 89,5% |
| Xylolabs EXL3 3.0 bpw | 225,3 GB | 0,0823 | 0,0634 | 0,0439 | 0,0563 | 91,0% |
| Xylolabs IQ2_M | 194,4 GB | 0,2112 | 0,2223 | 0,1361 | 0,1899 | 85,7% |
| Xylolabs IQ2_S | 171,0 GB | 0,2637 | 0,3267 | 0,1743 | 0,2592 | 84,1% |
| **Xylolabs EXL3 2.25 bpw** | **168,4 GB** | **0,1423** | **0,1639** | **0,0979** | **0,1452** | **88,3%** |
| Xylolabs IQ1_M | 139,1 GB | 0,4246 | 0,6822 | 0,3596 | 0,5224 | 78,8% |

El resultado de chat es la media de 39 ventanas (40 en la fila MLX). El modelo base Ling-3.3-flash obtiene 41 en el Artificial Analysis Intelligence Index v5.1.1, frente a 30 de Ling-3.2-flash.

## Requisitos de hardware
- VRAM estimada: 168,4 GB de pesos; 178 GB de memoria GPU totales en el despliegue documentado con 32.768 tokens de contexto.
- GPU recomendadas: dos NVIDIA H200 para la configuración de referencia; en general se necesita más de 178 GB de VRAM NVIDIA.
- No cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: TabbyAPI con motor ExLlamaV3 (rama de Xylolabs; la versión 1.7.6 estándar de ExLlamaV3 no carga este modelo), commit fijado `e3fead4f08b309e40693da7ecf071ce48c17bbd4` de TabbyAPI y `3adcc5681d00d302192fc82870aea1d2d9e1af8c` de exllamav3. Formatos GGUF y MLX están disponibles como releases separadas del mismo autor.
- Latencia y throughput: 26 tokens/s en una petición sin drafter; 54 tokens/s con `--draft-mode mtp` y el drafter DSpark (4 bpw, 3 GB). Con ocho peticiones concurrentes el drafter aporta poco.
- Requisito de software: git, Python 3.10 a 3.14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano de pesos | Notas |
|---|---|---|---:|---:|---|
| Ling-3.3-flash (base) | 560B totales / 25B activos | 1M tokens | MIT | no disponible | Multimodal completo; índice 41 AA |
| EXL3 2.25 bpw (este) | 560B / 25B | 32K en despliegue documentado | MIT | 168,4 GB | Solo texto; top-1 88,3% |
| EXL3 3.0 bpw | 560B / 25B | no disponible | MIT | 225,3 GB | Top-1 91,0%, mejor fidelidad |
| IQ2_M GGUF | 560B / 25B | no disponible | MIT | 194,4 GB | Top-1 85,7%, KL superior en las cuatro pruebas |
| IQ2_S GGUF | 560B / 25B | no disponible | MIT | 171,0 GB | Top-1 84,1% |

## Limitaciones y advertencias
- Esta cuantización es solo texto: no ofrece las capacidades multimodales (imagen, vídeo) del modelo base.
- Solo soporta inglés y chino; el castellano no está entre los idiomas declarados.
- La cuantización a 2,25 bpw introduce degradación: top-1 del 88,3% frente al 91,0% de la versión de 3,0 bpw, y divergencia KL de 0,1423 en chat.
- La ventana de contexto práctico queda limitada a 32.768 tokens en la configuración documentada, lejos del 1M del modelo base.
- Requiere la rama de ExLlamaV3 de Xylolabs; la release estándar 1.7.6 no carga el modelo.
- El repositorio tiene 171,9 GB; la descarga y el almacenamiento requieren planificación previa.
- Riesgo de alucinación: el modelo base reduce la tasa de alucinación en AA-Omniscience del 34,7% al 20,8%, pero sigue existiendo; la cuantización puede amplificarla.
- Licencia MIT, sin restricciones de uso comercial conocidas; consultar el archivo NOTICE del repositorio.
- El rendimiento del drafter DSpark es marginal en concurrencia alta (ocho peticiones simultáneas).

## Enlaces
- Repositorio Hugging Face de la cuantización: https://huggingface.co/Xylolabs/Ling-3.3-flash-EXL3-2.25bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Variante Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Guía de despliegue: https://modelzoo.xylolabs.com/m/ling-3.3-flash-exl3-2.25bpw/
- Repositorio TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Rama de ExLlamaV3 de Xylolabs: https://github.com/XylolabsInc/exllamav3
- ModelScope del modelo base: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Metodología de benchmarks: archivo BENCHMARKS.md dentro del repositorio de la cuantización.
