# SkillScreen/SkillScreen-2B-Package-Experimental

## Resumen

SkillScreen-2B-Package-SBR es un modelo de clasificación de texto de 2.213 millones de parámetros (aproximadamente 2B) especializado en la detección de *skills* de agentes maliciosas. Lo desarrolla el equipo SkillScreen (Jerrold Huang, Junwei Quan, Saiyue Lyu, Zihan Guo y Yingqiang Ge) y se presenta como un modelo de decisión para evaluar el contenido de ficheros `SKILL.md` y sus ficheros auxiliares asociados, un formato habitual en ecosistemas de agentes que cargan habilidades desde repositorios.

El modelo parte de OpenJev 2B (a su vez derivado de la familia Qwen) y se afina mediante un adaptador LoRA más una cabeza de clasificación, formulando la tarea como inferencia de lenguaje natural (NLI): la puntuación nativa es el softmax de la clase de implicación (*entailment*), y un umbral de 0,5 marca el paquete como sospechoso. Se entrena sobre el *split* de entrenamiento SBR (source-balanced-random) de MaliciousSkillBench, con un presupuesto de entrada de 32.768 tokens y semilla 42.

Su relevancia actual radica en la seguridad de agentes: a medida que los agentes cargan habilidades de terceros, la detección de paquetes maliciosos se convierte en una necesidad de producción. El modelo reporta un recall del 99,80 % con una tasa de falsos positivos del 0,66 % en el conjunto de test interno, aunque su rendimiento cae de forma notable en el conjunto externo SkillsBench-1650. La licencia Apache-2.0 permite uso comercial, ajuste fino y redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre OpenJev 2B, derivado de Qwen) con cabeza de clasificación NLI |
| Parámetros totales | 2.213.247.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (presupuesto de entrada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y código); CC BY 4.0 (model card y documentación) |
| Formato de pesos | safetensors (pesos completos en la raíz; adaptador LoRA y cabeza en `adapter/`) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 2B parámetros construido sobre OpenJev 2B, que a su vez desciende de la familia Qwen. El ajuste se realiza con un adaptador LoRA y una cabeza de clasificación añadida, y el modelo resultante se exporta como pesos completos fusionados en la raíz del repositorio, manteniendo el adaptador original y la cabeza en el subdirectorio `adapter/`. La tarea se plantea como NLI: la puntuación nativa de maliciosidad es el softmax de la clase de implicación, y se marca como sospechoso cuando es mayor o igual a 0,5.

El entrenamiento utiliza el *split* de entrenamiento SBR (source-balanced-random) de MaliciousSkillBench, concretamente los paquetes SRC010 recuperados, con semilla 42 y un presupuesto de entrada de 32.768 tokens. La entrada combina el contenido de `SKILL.md` con ficheros auxiliares elegibles (por ejemplo, scripts). El checkpoint de referencia es `package-sbr-s42-r001`, actualización 180. Los umbrales de evaluación (0,5 por defecto y 0,99748853624125544 para el objetivo de 99 % de recall en validación) se fijaron antes de puntuar los conjuntos de test y externo. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación binaria de paquetes de habilidades de agentes como maliciosos o benignos, a partir de `SKILL.md` y ficheros auxiliares.
- Procesamiento de entradas largas de hasta 32.768 tokens, lo que permite incluir documentación y scripts en una sola pasada.
- Puntuación continua de maliciosidad (softmax de *entailment*) que permite ajustar el umbral según el equilibrio deseado entre recall y falsos positivos.
- Detección de contenido malicioso en ficheros auxiliares, no solo en el Markdown principal.
- Integración con el ecosistema `transformers` y con el script de puntuación del proyecto (`score.py`).
- Capacidades multilingües: no disponible.
- Soporte de *tool calling*, agentes, razonamiento multi-paso, visión o audio: no disponible (el modelo es un clasificador, no un generador).

## Casos de uso

- Filtrado en pipelines de carga de habilidades: antes de que un agente instale un paquete de terceros, el modelo puntúa el `SKILL.md` y sus scripts y bloquea los que superan el umbral, reduciendo el riesgo de ejecución de código malicioso.
- Moderación de repositorios internos de skills: integrado en CI/CD, se ejecuta sobre cada *pull request* que añade o modifica una habilidad y marca los paquetes sospechosos para revisión humana.
- Cuarentena automatizada en marketplaces de agentes: el modelo actúa como primera barrera de triaje, derivando a revisión manual solo los paquetes con puntuación superior a 0,5 y manteniendo un flujo de publicación ágil.
- Monitorización de dependencias de agentes en producción: se reescanea periódicamente el catálogo de habilidades instaladas para detectar paquetes que hayan cambiado de comportamiento o contenido.
- Investigación en seguridad de agentes: permite etiquetar grandes corpus de skills para construir datasets de entrenamiento o evaluar la prevalencia de paquetes maliciosos en ecosistemas públicos.
- Ajuste del umbral según el coste del error: en entornos de alto riesgo se puede subir el umbral hacia el valor de 0,9974 para priorizar recall, aceptando un mayor volumen de falsos positivos; en entornos de alto volumen se puede mantener 0,5.
- Generación de señales para sistemas de decisión compuestos: la puntuación continua puede combinarse con otras heurísticas (análisis estático, firmas) en un *ensemble* de seguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor para el checkpoint LoRA de origen `package-sbr-s42-r001` (semilla 42, actualización 180), usando predicciones retenidas originales:

| Conjunto de test | Regla de umbral | Umbral nativo | Recall (%) | FPR (%) |
|---|---|---:|---:|---:|
| SRC010 recovered-package test (811 skills: 510 maliciosas, 301 benignas) | Por defecto | 0,5 | 99,80 | 0,66 |
| SRC010 recovered-package test | Objetivo 99 % recall en validación | 0,99748853624125544 | 99,02 | 0,33 |
| SkillsBench-1650 external (1.650 skills: 150 maliciosas, 1.500 benignas) | Por defecto | 0,5 | 66,67 | 0,40 |
| SkillsBench-1650 external | Objetivo 99 % recall en validación | 0,99748853624125544 | 32,67 | 0,13 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un clasificador especializado y no un modelo generativo de propósito general.

## Requisitos de hardware

- Requiere CUDA con soporte BF16 según la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; con 2.213 millones de parámetros, en BF16 los pesos ocupan aproximadamente 4,4 GB, por lo que se necesita algo más de esa cifra para activaciones y contexto (el repositorio pesa 4,5 GB).
- GPU recomendadas: no disponibles; por tamaño, el modelo cabe en GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en BF16, aunque el autor no lo confirma.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más en cuantizaciones de 8 bits, aunque no se documentan cuantizaciones.
- Opciones de despliegue: `transformers` con el script `score.py` del proyecto; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor referencia dos releases relacionadas del mismo proyecto:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SkillScreen-2B-Package-SBR (este) | ~2,2B | 32.768 | Apache-2.0 | Entrenado solo con el split SBR; resultados de paquete no incluidos en el paper |
| SkillScreen-2B-Package | no disponible | no disponible | no disponible | Release de despliegue con todos los datos, según la model card |
| OpenJev 2B (modelo base) | ~2B | no disponible | no disponible | Modelo base sobre el que se aplica el LoRA |

## Limitaciones y advertencias

- Caída acusada de rendimiento en el conjunto externo: el recall baja del 99,80 % al 66,67 % con umbral 0,5 en SkillsBench-1650, y al 32,67 % con el umbral ajustado, lo que indica una generalización limitada fuera de la distribución de entrenamiento.
- El modelo está entrenado únicamente con el *split* SBR de MaliciousSkillBench; su comportamiento en otros formatos de skills o ecosistemas no está caracterizado.
- Es un clasificador binario, no un generador: no razona ni explica sus decisiones de forma nativa; la puntuación es un softmax de NLI.
- Riesgo de falsos negativos en paquetes maliciosos que no se parezcan a los del conjunto de entrenamiento, especialmente en el conjunto externo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, ajuste fino y redistribución, pero se deben preservar los avisos de atribución de OpenJev y Qwen (véanse `THIRD_PARTY_NOTICES.md`, `LICENSE-OPENJEV` y `LICENSE-QWEN`).
- La model card solicita citar el paper de SkillScreen si se usan el código, los modelos o las predicciones, aunque aclara que estas peticiones de citación no añaden condiciones a las licencias.
- Los resultados de contexto de paquete de esta release no están reportados en el paper original.
- Requiere CUDA con BF16; no se documenta soporte para CPU ni para cuantizaciones de baja precisión.

## Enlaces

- Hugging Face: https://huggingface.co/SkillScreen/SkillScreen-2B-Package-Experimental
- Release de despliegue completa: https://huggingface.co/SkillScreen/SkillScreen-2B-Package
- Modelo base OpenJev 2B: https://huggingface.co/AlexWortega/openjev
- Paper (arXiv): https://arxiv.org/abs/2610.17727
- Página del proyecto: https://jerroldh.github.io/SkillScreen-webpage/
- Código: https://github.com/JerroldH/SkillScreen
- Dataset MaliciousSkillBench: https://huggingface.co/datasets/ProtectSkills/MaliciousSkillBench
- Dataset externo SkillsBench-1650: https://huggingface.co/datasets/zenith6888/SkillsBench-1650
