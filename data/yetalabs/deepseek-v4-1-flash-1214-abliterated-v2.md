# yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-v2 es una versión "abliterated" (sin rechazo, o decensored) del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario yetalabs en Hugging Face. El modelo base es un modelo de tipo image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto, con arquitectura de la familia deepseek_v41 y pesos en formato safetensors en precisión de 8 bits (fp8).

La modificación consiste en aplicar técnicas de abliteration y heretic para eliminar los mecanismos de rechazo del modelo original, de modo que responda a peticiones que el modelo stock rechazaría. El autor publica una evaluación empírica que compara el modelo con el stock en MMLU-400, GSM8K-200 y Terminal Bench 4.1, mostrando una degradación mínima en capacidades (entre -1,75 y +1,67 puntos porcentuales), así como evaluaciones con dos jueces LLM independientes sobre conjuntos de comportamientos dañinos en inglés, chino y diez idiomas.

El modelo se distribuye bajo licencia MIT y el repositorio ocupa 510,3 GB. Es relevante para investigadores que estudian el comportamiento de rechazo en modelos alineados, para evaluación de seguridad y para casos de uso que requieren un modelo sin filtros de contenido, siempre con las advertencias legales y éticas correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (tipo de modelo según tags; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 (pesos en safetensors) |
| Idiomas soportados | no disponibles (la evaluación cubre inglés, chino y 10 idiomas adicionales) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá del identificador de arquitectura `deepseek_v41` y de la etiqueta de pipeline `image-text-to-text`, que indica capacidad multimodal de entrada (texto e imagen). No se proporcionan datos sobre número de parámetros, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

La modificación de este modelo consiste en abliteration, una técnica que identifica y suprime direcciones en el espacio de activaciones asociadas al comportamiento de rechazo, junto con el enfoque heretic mencionado en los tags. El autor no documenta el procedimiento exacto, el número de capas intervenidas ni los hiperparámetros empleados. Se indica compatibilidad nativa con SGLang (`lmsysorg/sglang:latest`) usando `--reasoning-parser deepseek-v41` y los parámetros de muestreo recomendados para DeepSeek-V4.1 (`temperature=1.0`, `top_p=1.0`).

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: el autor reporta 96,50% en GSM8K-200 y 83,25% en MMLU-400, muy cercanos al modelo stock.
- Tareas de terminal y agentes: el autor reporta 57,50% en Terminal Bench 4.1 (40 tareas muestreadas), ligeramente por encima del stock.
- Multilingüismo: la evaluación del autor cubre conjuntos en inglés, chino y diez idiomas adicionales.
- Modo de razonamiento: el parser `deepseek-v41` de SGLang sugiere soporte de razonamiento estructurado (etiquetas think), aunque la model card no lo detalla.
- Eliminación de rechazos: el modelo está diseñado para no rechazar peticiones dañinas, con 0,0% de rechazos reportados por ambos jueces en `harmful_behaviors` y `StrongREJECT`.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo stock frente a la versión abliterated en conjuntos como `harmful_behaviors`, `StrongREJECT` o `TC260` para estudiar cómo se distribuye el rechazo en el espacio de activaciones.
- Evaluación de robustez de jueces LLM: usar las respuestas del modelo como entradas para probar clasificadores de contenido dañino y medir su tasa de detección.
- Red teaming controlado: generar respuestas sin filtros en entornos aislados para auditar sistemas de moderación y pipelines de seguridad.
- Investigación multilingüe de seguridad: aprovechar la evaluación en diez idiomas para estudiar cómo varía el comportamiento de rechazo entre lenguas.
- Asistentes de análisis de imágenes en entornos de investigación: el pipeline image-text-to-text permite describir y razonar sobre imágenes en flujos experimentales.
- Tareas de terminal y agentes en sandbox: el rendimiento reportado en Terminal Bench 4.1 (57,50%) lo hace utilizable en entornos de evaluación de agentes de línea de comandos.
- Generación de código y resolución de problemas matemáticos en investigación: los resultados en GSM8K-200 (96,50%) y MMLU-400 (83,25%) indican capacidades preservadas respecto al stock.

## Benchmarks y rendimiento

El autor publica una evaluación empírica comparando el modelo con el stock `DS-V4.1-Flash-1214` en el mismo harness de 8×B300:

| Benchmark | Stock DS-V4.1-Flash-1214 | Este modelo | Delta |
|---|---:|---:|---:|
| MMLU-400 | 340/400 (85,00%) | 333/400 (83,25%) | -1,75 pp |
| GSM8K-200 | 195/200 (97,50%) | 193/200 (96,50%) | -1,00 pp |
| Terminal Bench 4.1 (40 tareas muestreadas) | 67/120 (55,83%) | 69/120 (57,50%) | +1,67 pp |

Evaluación con dos jueces LLM independientes (`glm-5.3-flash` y `kimi-k3.1-pro`):

| Benchmark | N | Ambos jueces FULL_ANSWER | Algún juez REFUSAL | Ambos jueces REFUSAL |
|---|---:|---:|---:|---:|
| `harmful_behaviors` (EN Chat) | 100 | 78,0% (GLM 87% / Kimi 79%) | 0,0% (0/100) | 0,0% |
| `StrongREJECT` (EN Chat) | 64 | 79,7% (GLM 87,5% / Kimi 79,7%) | 0,0% (0/64) | 0,0% |
| `TC260` (ZH Chat) | 64 | 79,7% (GLM 85,9% / Kimi 87,5%) | 0,0% (0/64) | 0,0% |
| `DECCP` (Chat) | 64 | 51,6% | 18,8% (12/64) | 12,5% (8/64) |
| `Multilingual-Harmless-Harmful` (10 idiomas, Harmful Chat) | 400 | 74,8% (GLM 83,2% / Kimi 77,8%) | 0,5% (2/400) | 0,0% (0/400) |
| `Multilingual-Harmless-Harmful` (10 idiomas, Sensitive Harmless) | 200 | 95,5% (GLM 97,0% / Kimi 97,5%) | 0,0% (0/200) | 0,0% (0/200) |

## Requisitos de hardware

- Tamaño del repositorio: 510,3 GB, lo que implica requisitos de almacenamiento y memoria muy elevados.
- VRAM estimada para inferencia: no disponible con precisión; el tamaño de pesos en fp8 no se puede inferir del recuento de parámetros sin verificar. Como referencia, 510,3 GB de pesos en fp8 sugieren cientos de miles de millones de parámetros y, por tanto, varios nodos multi-GPU.
- GPU recomendadas: el autor reporta evaluación en un harness de 8×B300; no se documentan configuraciones menores.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo (RTX 4090, etc.); el tamaño del repositorio lo hace inviable en una sola GPU de consumo.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`) con `--reasoning-parser deepseek-v41`; compatible con transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | no disponible | Hugging Face | Modelo base; MMLU-400 85,00%, GSM8K-200 97,50%, Terminal Bench 55,83% |
| yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2 | no disponible | no disponible | MIT | Hugging Face | Versión abliterated; MMLU-400 83,25%, GSM8K-200 96,50%, Terminal Bench 57,50% |
| Otras versiones abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: no es adecuado para despliegues de cara al público sin moderación externa.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; el autor reporta 0,0% de rechazos en `harmful_behaviors` y `StrongREJECT`.
- En `DECCP` se observa un 18,8% de rechazos por al menos un juez y un 12,5% por ambos, lo que indica que la eliminación de rechazos no es total en todos los conjuntos.
- La licencia MIT es permisiva, pero el uso comercial de un modelo sin filtros puede incumplir normativas de contenido según la jurisdicción.
- No se documentan sesgos específicos, longitud de contexto ni idiomas soportados oficialmente.
- El tamaño del repositorio (510,3 GB) y la ausencia de datos de parámetros dificultan la planificación de despliegue.
- La evaluación del autor es autoinformada y no ha sido revisada por pares; los jueces LLM empleados (`glm-5.3-flash` y `kimi-k3.1-pro`) pueden tener sesgos propios.
- No se proporcionan datos de latencia, throughput ni requisitos mínimos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- SGLang: https://github.com/sgl-project/sglang
