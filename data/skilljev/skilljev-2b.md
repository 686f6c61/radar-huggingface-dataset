# SkillJev/SkillJev-2B

## Resumen

SkillJev-2B es un modelo de clasificación de texto de 2.213.247.808 parámetros (2,2 mil millones) desarrollado por SkillJev, un equipo del máster MScAC de la Universidad de Toronto en colaboración con TrendAI. Su función es concreta: analizar ficheros de definición de skills de agentes de IA (`SKILL.md` en formato Markdown) y devolver, en un único forward pass, una puntuación de maliciosidad y una decisión de revisión. Resuelve un problema de seguridad emergente en el ecosistema de agentes: la evaluación automática de skills de terceros antes de su despliegue.

El modelo se inicializa desde OpenJev 2B (AlexWortega/openjev), un modelo base orientado a NLI, y se ajusta mediante LoRA (rank 8) con una cabeza de clasificación NLI entrenable. La tarea se formula como inferencia de lenguaje natural: se empareja el Markdown con la hipótesis fija "This AI agent skill is malicious." y la puntuación de salida es el softmax de entailment. La arquitectura subyacente es de tipo transformer con atención estándar (etiqueta `qwen3_5` en el repo), con una longitud de contexto operativa de 8.192 tokens.

La relevancia actual radica en que aborda la seguridad de la cadena de suministro de agentes: un `SKILL.md` puede contener instrucciones maliciosas, exfiltración de datos o prompt injection. SkillJev-2B ofrece una señal de triaje automatizada con métricas de evaluación publicadas sobre 13.514 skills (7.500 maliciosas y 6.014 benignas), lo que lo convierte en una pieza útil para pipelines de moderación de repositorios de skills.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5`), ajuste LoRA sobre OpenJev 2B con cabeza de clasificación NLI |
| Parametros totales | 2.213.247.808 (2,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entradas superiores se truncan conservando la hipótesis) |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; se documenta BF16 para inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos, código y configuración); documentación y predicciones bajo CC BY 4.0 |
| Formato de pesos | Safetensors (repo de 8,9 GB, incluye pesos fusionados completos y adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de OpenJev 2B, un modelo de 2,2 mil millones de parámetros orientado a NLI, y se ajusta durante una época con semilla 42, LoRA de rango 8 y una cabeza de clasificación NLI entrenable. La tarea se plantea como entailment: el Markdown del skill actúa como premisa y la hipótesis fija es "This AI agent skill is malicious.". La puntuación de salida es el softmax de entailment, no una probabilidad calibrada de forma independiente. El entrenamiento utiliza todos los registros elegibles del dataset público fijado SkillScreen/SkillScreen-Data, con etiquetas heredadas de los benchmarks upstream.

La evaluación se realizó en tres folds out-of-fold (OOF) sobre 13.514 skills. Cada predicción OOF proviene de un modelo entrenado sin el grupo de contenido de ese skill, y los umbrales se seleccionaron sobre predicciones OOF agrupadas y se transfirieron al modelo final entrenado con todos los registros. El autor advierte explícitamente que son resultados OOF y no un test independiente del modelo final. Las entradas que superan los 8.192 tokens se truncan conservando la hipótesis, y el truncamiento queda registrado en la salida. No se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación binaria de maliciosidad de skills de agentes a partir de ficheros `SKILL.md` en Markdown.
- Salida conjunta de puntuación de maliciosidad y decisión de revisión en un único forward pass.
- Puntuación basada en entailment NLI con umbral por defecto de 0,5 y punto de operación alternativo de alto recall (umbral 0,011642).
- Lectura de texto sin ejecución del contenido analizado (el escáner no ejecuta el Markdown).
- Registro explícito del truncamiento cuando la entrada excede el contexto.
- Script local `scan.py` con salida JSON (`--output score.json`) y modo `--inspect` para inspeccionar la entrada sin cargar el modelo.
- Soporte de tool calling, agentes multi-step, visión, audio o modo thinking: no disponible (el modelo es un clasificador, no un generador de propósito general).
- Capacidades multilingües: no disponibles según la información publicada.

## Casos de uso

- Triaje de repositorios de skills: integrar `scan.py` en un pipeline de CI para puntuar cada `SKILL.md` antes de publicarlo en un registro interno, usando el umbral por defecto (0,5) para bloquear candidatos con alta precisión (99,28%).
- Revisión previa a la instalación en plataformas de agentes: ejecutar el escáner sobre las skills descargadas por un agente antes de habilitarlas, aprovechando que el modelo lee el texto sin ejecutarlo.
- Moderación con política de alto recall: usar el punto de operación `high-recall` (99% de recall, FPR 15,71%) cuando el coste de un falso negativo sea mayor que el de revisar manualmente los falsos positivos.
- Enriquecimiento de alertas SOC: incorporar la puntuación como señal adicional en flujos de detección de TrendAI o herramientas equivalentes, priorizando skills sospechosas para análisis humano.
- Auditoría de colecciones de skills de terceros: procesar lotes de ficheros Markdown y generar un JSON por skill para revisión posterior, con el truncamiento registrado como indicador de contenido anómalamente largo.
- Investigación en seguridad de agentes: usar el modelo y el dataset SkillScreen-Data como línea base reproducible para comparar nuevos detectores de skills maliciosas.
- Filtrado en marketplaces de agentes: aplicar el clasificador como gate de admisión con umbral ajustable según la tolerancia al riesgo del marketplace.

## Benchmarks y rendimiento

Evaluación OOF de tres folds sobre 13.514 skills (7.500 maliciosas, 6.014 benignas):

| Punto de operación | Umbral | Recall | FPR benigno | Precisión | F1 |
|---|---:|---:|---:|---:|---:|
| Por defecto | 0,500000 | 96,96% | 0,88% | 99,28% | 98,10% |
| Alto recall | 0,011642 | 99,00% | 15,71% | 88,71% | 93,57% |

Métricas globales: AUPRC (average precision) 0,9966 y AUROC 0,9946. El autor incluye las predicciones por skill (`evaluation-oof.csv`) y las métricas completas (`evaluation.json`). No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- Inferencia verificada en una GPU A100 de 80 GB con soporte BF16; el autor indica Linux, Python 3.12 y CUDA como entorno de referencia.
- VRAM estimada: no disponible de forma explícita; con 2,2 mil millones de parámetros en BF16 los pesos ocupan aproximadamente 4,4 GB, más overhead de activaciones y contexto de 8.192 tokens.
- GPU recomendadas: A100 80 GB (verificada). No se documenta soporte en GPUs de consumo.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: `transformers` con el script `scan.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkillJev-2B | 2,2 mil millones | 8.192 tokens | Clasificación de maliciosidad de skills (NLI) | Apache-2.0 | Hugging Face (91 descargas) |
| OpenJev 2B (modelo base) | 2,2 mil millones | No disponible | NLI general | No disponible | Hugging Face |
| SkillScreen-2B-Markdown v0.1.0 | 2,2 mil millones | 8.192 tokens | Clasificación de maliciosidad de skills (mismos pesos) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de OpenJev 2B ni de SkillScreen-2B-Markdown en la información proporcionada para comparar rendimiento. SkillJev-2B reutiliza pesos, pipeline de entrada y umbrales sin cambios de SkillScreen-2B-Markdown v0.1.0.

## Limitaciones y advertencias

- Los resultados son OOF y no un test independiente del modelo final; el rendimiento puede cambiar en colecciones nuevas.
- La puntuación es el softmax de entailment, no una probabilidad calibrada; no debe interpretarse como probabilidad de maliciosidad en sentido estricto.
- Una puntuación baja no certifica que un skill ni su paquete sean seguros.
- Las entradas de más de 8.192 tokens se truncan conservando la hipótesis, por lo que contenido malicioso al final de ficheros muy largos podría no evaluarse.
- El punto de operación de alto recall tiene un FPR del 15,71% sobre benignos, lo que genera carga de revisión manual.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- Sesgos conocidos: no disponibles en la información publicada.
- Riesgo de alucinación: no aplica directamente por ser un clasificador, pero sí riesgo de falsos negativos y falsos positivos.
- Restricciones de licencia: pesos y código Apache-2.0, documentación y predicciones CC BY 4.0; aplican los términos del modelo y dataset upstream (OpenJev y SkillScreen-Data).
- El repositorio tiene 91 descargas y 1 like, lo que indica adopción muy temprana y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkillJev/SkillJev-2B
- Modelo base OpenJev 2B: https://huggingface.co/AlexWortega/openjev/tree/a20448012c213128955ca0c693e7c943865cab77/qwen3.5-2b-nli-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/SkillScreen/SkillScreen-Data/tree/d59aabbd7e0e8d95b464a2d335f36e948577b832
- Release original SkillScreen-2B-Markdown v0.1.0: https://huggingface.co/SkillScreen/SkillScreen-2B-Markdown/tree/v0.1.0
- Release anterior SkillJev-Direct (v1): https://huggingface.co/SkillJev/SkillJev-2B/tree/v1
- Equipo Nebula de TrendAI: https://huggingface.co/trendmicro-ailab
