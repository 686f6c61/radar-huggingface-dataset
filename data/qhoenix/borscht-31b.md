# qhoenix/borscht-31b

## Resumen

borscht-31b es un modelo de lenguaje de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) creado por el usuario qhoenix mediante la técnica de *model soup*: la fusión por promedio ponderado de los pesos de tres fine-tunes distintos. No se trata de un modelo entrenado desde cero, sino de una mezcla de pesos derivada de la arquitectura Gemma 4 31B-it, concretamente de la familia karpo-decision-31B. El modelo fue presentado a la pista Generalist de REAX (Bittensor subnet 92), ronda 2.

La relevancia de este modelo es metodológica más que de rendimiento bruto: demuestra un flujo de trabajo de fusión reproducible (pesos promediados en float32 y almacenados en bfloat16, incluida la capa de lectura lineal) sobre tres fine-tunes con pesos casi idénticos (0,34, 0,33 y 0,33). El resultado hereda la configuración, el tokenizer y la plantilla de chat del primer padre, por lo que se ejecuta en el mismo entorno que karpo-decision-31B.

Al tratarse de una fusión sin entrenamiento adicional, no incorpora datos nuevos ni capacidades que no estuvieran presentes en los modelos progenitores. Su interés principal reside en el ecosistema de competiciones descentralizadas (Bittensor) y en servir como referencia para experimentos de *model merging* sobre arquitecturas Gemma 4 de 31B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it, familia karpo-decision-31B) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es una *model soup*: cada tensor, incluida la capa de lectura lineal (`readout.safetensors`), se calcula como la media ponderada de los tensores correspondientes de los tres modelos progenitores. El cálculo se realiza en float32 y el resultado se almacena en bfloat16. No hay entrenamiento adicional, ni RLHF, ni DPO, ni ajuste fino posterior a la fusión. La configuración, el tokenizer y la plantilla de chat se toman del primer padre (`draven123/sn92-gen-r2-k6`).

Los tres progenitores son fine-tunes de karpo-decision-31B (arquitectura Gemma 4 31B-it) con las siguientes participaciones: `draven123/sn92-gen-r2-k6` (revisión 35f2dafc, 0,34), `whynotBeTop/gemma4-31b-choice-ft` (revisión 772b5276, 0,33) y `popstar2026/popstar-r2-final` (revisión c54c811d, 0,33). Al tratarse de una media aritmética de pesos, la innovación técnica es la reproducibilidad del proceso de fusión y el registro de linaje (`reax-lineage.json`), no una arquitectura nueva. No se dispone de información sobre el número de tokens de entrenamiento de los progenitores ni sobre la composición de sus datasets.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de la arquitectura Gemma 4 31B-it y de los fine-tunes progenitores.
- Capacidades de decisión y elección, dado que los tres modelos base pertenecen a la familia karpo-decision y a la pista Generalist de REAX.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Ejecución dentro del entorno de karpo-decision-31B, con su plantilla de chat y tokenizer.

## Casos de uso

- Experimentación en *model merging*: sirve como caso de referencia para reproducir una fusión por media ponderada de tres fine-tunes sobre una misma arquitectura, con pesos documentados y linaje registrado.
- Evaluación comparativa de fusiones: permite medir si una *soup* de tres fine-tunes supera, iguala o degrada el rendimiento de cada progenitor por separado en tareas de decisión.
- Participación en competiciones descentralizadas: encaja en el flujo de REAX (Bittensor subnet 92) como candidato de la pista Generalist, donde se evalúa el comportamiento del modelo frente a otros envíos.
- Investigación sobre robustez de pesos promediados: al promediar tres fine-tunes con participaciones casi idénticas, se puede estudiar cómo afecta la media aritmética a la calibración y a la varianza de las respuestas.
- Base para fine-tuning posterior: al estar bajo Apache-2.0 y en safetensors, puede servir como punto de partida para un ajuste adicional sobre un dominio concreto, partiendo de un modelo ya fusionado.
- Despliegue en entornos de investigación con requisitos de licencia permisiva: la licencia Apache-2.0 facilita su uso en proyectos académicos y comerciales internos, siempre que se respeten las obligaciones de atribución del NOTICE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62,5 GB solo para pesos (31,3 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- Cuantización a 8 bits: alrededor de 31 GB de VRAM para pesos; a 4 bits: alrededor de 16 GB, aunque no se confirman formatos de cuantización publicados para este modelo.
- GPU recomendadas para bfloat16 completo: A100 80 GB, H100 80 GB, o múltiples GPU consumer con suficiente VRAM agregada.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriría cuantización agresiva no confirmada para este modelo.
- Opciones de despliegue: vLLM, TGI o llama.cpp si se generan pesos GGUF a partir de los safetensors; no se proporcionan artefactos de cuantización en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qhoenix/borscht-31b | 31,3 B | no disponible | Apache-2.0 | Hugging Face | Model soup de tres fine-tunes |
| MachinePulseAI/karpo-decision-31B | no disponible | no disponible | no disponible | Hugging Face | Modelo base de la familia |
| draven123/sn92-gen-r2-k6 | no disponible | no disponible | no disponible | Hugging Face | Progenitor con participación 0,34 |
| whynotBeTop/gemma4-31b-choice-ft | no disponible | no disponible | no disponible | Hugging Face | Progenitor con participación 0,33 |
| popstar2026/popstar-r2-final | no disponible | no disponible | no disponible | Hugging Face | Progenitor con participación 0,33 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Al ser una media de pesos sin entrenamiento adicional, el modelo no incorpora conocimiento nuevo respecto a sus progenitores y puede heredar sus sesgos y errores.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones específicas de fidelidad para esta fusión.
- La media aritmética de pesos puede degradar capacidades especializadas si los progenitores divergen en sus representaciones internas; no hay métricas publicadas que confirmen o descarten este efecto.
- Longitud de contexto, idiomas soportados y capacidades de tool calling no están documentados en la información disponible, lo que dificulta su uso en producción sin evaluación previa.
- El repositorio tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución recogidas en el archivo NOTICE y en el directorio `licenses/`.
- El modelo se ejecuta en el entorno de karpo-decision-31B; cambiar la plantilla de chat o el tokenizer puede alterar el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qhoenix/borscht-31b
- Progenitor 1: https://huggingface.co/draven123/sn92-gen-r2-k6
- Progenitor 2: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
- Progenitor 3: https://huggingface.co/popstar2026/popstar-r2-final
- Modelo base de la familia: https://huggingface.co/MachinePulseAI/karpo-decision-31B
