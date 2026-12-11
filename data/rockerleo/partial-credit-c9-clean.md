# Rockerleo/partial-credit-c9-clean

## Resumen

partial-credit-c9-clean es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por Rockerleo como uno de los siete miembros del ensemble "Partial Credit E7". El modelo está especializado en verificación de hechos (fact-verification) y atribución de evidencia, y fue entrenado para la competición White Circle Halo (track ft-hf), con MohitGoyal09 como líder de equipo y isthatananya como colaborador. Su propósito es responder a afirmaciones con una etiqueta de veracidad y una lista de identificadores de evidencia que la respaldan.

El modelo parte de la arquitectura transformer de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales, y se ha adaptado mediante SFT con LoRA (r=64, 2 épocas) sobre el conjunto de entrenamiento de WiCE, excluyendo 342 afirmaciones cuyo etiquetado fue contestado por gemini-pro-latest. El resultado es un modelo de generación de texto con un formato de respuesta JSON estricto: `{"label": ..., "evidence": [ids]}`.

Es relevante ahora porque aborda una tarea concreta y medible —la verificación de afirmaciones con atribución de evidencia— con métricas publicadas en su model card (macro-F1 de 0,726 y accuracy de 0,757 en el test de WiCE), y porque forma parte de un ensemble que mejora la robustez mediante voto mayoritario. Su licencia Apache 2.0 y su compatibilidad con text-generation-inference lo hacen desplegable en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B-Instruct-2507, un modelo denso de aproximadamente 4.000 millones de parámetros. Sobre esta base se aplicó un ajuste supervisado (SFT) con LoRA de rango 64 durante 2 épocas, y posteriormente se fusionaron los pesos LoRA en el modelo base, dando como resultado un checkpoint único en safetensors. El entrenamiento se realizó con la herramienta Halo y se centró en el conjunto de entrenamiento de WiCE, del cual se eliminaron 342 afirmaciones cuyo etiquetado fue contestado por gemini-pro-latest; esas filas se descartaron y no se reetiquetaron.

La innovación principal no está en la arquitectura, sino en la especialización de la tarea y en el formato de salida: el modelo genera un objeto JSON con una etiqueta de veracidad y una lista de identificadores de evidencia, usando la función `prompt_messages(...)` de `partial_credit/task.py`, decodificación greedy y un máximo de 96 tokens nuevos. El sistema presentado a la competición es el voto mayoritario de los siete miembros del ensemble, ejecutado mediante `python -m partial_credit.eval_ensemble`. Los datos de entrenamiento derivan de WiCE (anotaciones ODC-BY; texto bajo CC BY-SA y términos de Common Crawl), y se debe citar a Kamoi et al., EMNLP 2023.

## Capacidades

- Verificación de hechos: clasifica afirmaciones como soportadas o no soportadas, con una etiqueta de veracidad.
- Atribución de evidencia: devuelve una lista de identificadores de evidencia que respaldan la etiqueta asignada.
- Generación de texto estructurado: produce respuestas en formato JSON estricto (`{"label": ..., "evidence": [ids]}`).
- Razonamiento conversacional: al estar basado en Qwen3-4B-Instruct-2507, conserva capacidades de conversación multi-turno e instrucciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio; el modelo está orientado a la tarea de verificación con atribución.

## Casos de uso

- Verificación automática de afirmaciones en medios: el modelo puede recibir una afirmación y un conjunto de pasajes candidatos, y devolver la etiqueta de veracidad junto con los identificadores de evidencia, lo que permite a un sistema de fact-checking priorizar revisiones humanas.
- Moderación de contenido basada en hechos: en plataformas de contenido generado por usuarios, se puede usar para marcar afirmaciones no soportadas por las fuentes citadas, usando el formato JSON para integrarse en un pipeline de revisión.
- Asistentes de investigación documental: dado un corpus de documentos con identificadores, el modelo puede indicar qué fragmentos respaldan una afirmación concreta, facilitando la trazabilidad de citas.
- Ensemble de verificación en producción: al formar parte de un ensemble de siete miembros con voto mayoritario, se puede desplegar junto a los otros modelos para mejorar la robustez de la decisión final, tal como se hizo en la competición.
- Generación de informes de atribución: integrado en herramientas de análisis, puede producir informes estructurados que asocien cada afirmación con sus fuentes, útil en auditorías de contenido.
- Evaluación de calidad de respuestas de LLM: se puede emplear para verificar si las respuestas de otro modelo están respaldadas por el contexto proporcionado, usando la etiqueta y la evidencia devueltas.
- Clasificación de reclamaciones en atención al cliente: en un flujo donde el cliente presenta una queja con documentación, el modelo puede etiquetar si la reclamación está soportada por los documentos adjuntos y señalar los identificadores relevantes.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden al test de WiCE (358 afirmaciones, decodificación greedy, una sola semilla de entrenamiento) para este miembro individual del ensemble:

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,726 |
| Accuracy | 0,757 |
| False assurance | 0,154 |
| Supported recall | 0,721 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.022 millones de parámetros, en precisión FP16 requiere aproximadamente 8 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: para FP16, una GPU con al menos 8-10 GB de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores; para despliegues de mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en FP16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: compatible con transformers, text-generation-inference (TGI) y endpoints compatibles; también podría desplegarse con vLLM o llama.cpp si se generan los pesos en los formatos correspondientes, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| partial-credit-c9-clean | 4.022 M | no disponible | Macro-F1 0,726 en WiCE (individual) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros miembros del ensemble Partial Credit E7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3-4B-Instruct-2507, puede heredar sesgos del modelo base y de los datos de WiCE.
- Riesgo de alucinación: el modelo genera etiquetas y evidencias; aunque el formato es estricto, podría producir identificadores de evidencia inexistentes o etiquetas incorrectas, especialmente en afirmaciones fuera de la distribución de WiCE.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; el entrenamiento se realizó sobre WiCE, que está en inglés, por lo que su rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia es Apache 2.0, lo que permite uso comercial, pero los datos de entrenamiento derivan de WiCE (anotaciones ODC-BY; texto CC BY-SA y términos de Common Crawl), por lo que se deben respetar las condiciones de esas fuentes y citar a Kamoi et al., EMNLP 2023.
- Caveat para producción: el rendimiento publicado corresponde a un único miembro del ensemble con una sola semilla; el sistema presentado usa voto mayoritario de siete miembros, por lo que el rendimiento individual no representa el del sistema completo. Además, el modelo está especializado en una tarea muy concreta y su uso fuera de ella puede degradarse.
- El formato de respuesta requiere usar `prompt_messages(...)` de `partial_credit/task.py` y decodificación greedy con un máximo de 96 tokens nuevos; desviarse de este protocolo puede afectar a los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Rockerleo/partial-credit-c9-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de WiCE (Kamoi et al., EMNLP 2023): no disponible en la información proporcionada
- Repositorio del ensemble o competición: no disponible en la información proporcionada
