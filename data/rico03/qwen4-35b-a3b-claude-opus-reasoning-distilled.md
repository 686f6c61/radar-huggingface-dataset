# rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled

## Resumen

Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled es un ajuste fino mediante LoRA del modelo base Qwen/Qwen4-35B-A3B, un transformer disperso (MoE) de tipo vision-lenguaje con 35.000 millones de parametros totales y 3.000 millones activos por token. El autor, rico03, lo entrena con Unsloth sobre trazas de razonamiento (chain-of-thought) generadas por Claude Opus 4.6 y 4.7, con el objetivo de transferir el estilo de razonamiento profundo y estructurado caracteristico de Opus a un modelo de pesos abiertos que el usuario puede ejecutar por su cuenta.

El modelo resuelve un problema concreto: obtener capacidades de razonamiento extendido de un modelo propietario en un checkpoint abierto y desplegable localmente. El entrenamiento se realizo sobre 12.492 ejemplos (8,06 millones de tokens) y el adaptador resultante ocupa 7,4 GB en disco, con 1.862 millones de parametros entrenables (4,99% del total). Se distribuye bajo licencia Apache 2.0 y solo en ingles.

Es relevante ahora porque combina una arquitectura MoE eficiente en inferencia (3.000 millones de parametros activos) con tecnicas de atencion hibrida, y porque el autor documenta de forma transparente las limitaciones del proceso de destilacion, incluido que aproximadamente el 57% de las trazas de razonamiento son reconstruidas a posteriori y no pensamiento interno real de Opus. El modelo no ha sido evaluado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-lenguaje con atencion lineal Gated DeltaNet, Qwen sparse attention, 256 expertos (8 enrutados + 1 compartido activos), residuales hyper-connection y tabla de embeddings n-gram (unos 20B parametros, congelada) |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 1.862.205.440 parametros entrenables (4,99%) |
| Parametros activos | 3.000 millones (MoE) |
| Longitud de contexto | no disponible (la model card no especifica la ventana del modelo base; el entrenamiento uso secuencias de 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 a Q2_K disponibles en repositorio separado; adaptador en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con un stack hibrido que combina atencion lineal Gated DeltaNet con Qwen sparse attention. Emplea 256 expertos con 8 enrutados y 1 compartido activos por token, residuales de tipo hyper-connection y una tabla de embeddings n-gram de aproximadamente 20.000 millones de parametros que en este ajuste permanece congelada. El ajuste fino se aplica exclusivamente sobre la ruta de razonamiento textual: la torre de vision no se modifica ni se incluye en el entrenamiento.

El entrenamiento se realizo con LoRA de rango 32 y alpha 64 mediante Unsloth, en precision bf16 (sin QLoRA) e incluyendo los expertos MoE fusionados. Se aplico enmascaramiento solo-respuesta, de modo que la perdida se calcula unicamente sobre los turnos del asistente. Se ejecutaron 1.312 pasos en 2 epocas sobre el dataset completo, con empaquetado de secuencias (12.392 ejemplos empaquetados en 1.968 secuencias de 4.096 tokens, 3 secuencias empaquetadas por paso de optimizador, unos 19 ejemplos), tasa de aprendizaje 1e-4 con schedule coseno y 3% de warmup, y AdamW de 8 bits. La perdida de entrenamiento reportada promedia 0,60 en toda la ejecucion y aproximadamente 0,54 en los ultimos 14 puntos registrados (pasos 1245-1310). El entrenamiento completo tardo unas 1,2 horas en una RTX PRO 6000 Blackwell Max-Q de 96 GB.

Los datos de entrenamiento combinan tres fuentes: 5.348 ejemplos de trazas genuinas de pensamiento extendido de Claude Opus 4.7 (dataset lordx64/reasoning-distill-claude-opus-4-7-max), 7 ejemplos de Opus 4.7 con razonamiento reconstruido a posteriori y 7.137 ejemplos del mismo metodo de inversion de trazas sobre Opus 4.6. El autor advierte que aproximadamente el 57% de los ejemplos conservados tienen respuesta final genuina de Opus pero traza de razonamiento reconstruida, no pensamiento interno real. La limpieza elimino prompts duplicados entre fuentes y ejemplos con pensamiento vacio, salida truncada, rechazos, peticiones de aclaracion o mas de 4.096 tokens.

## Capacidades

- Generacion de texto y razonamiento estructurado mediante cadenas de pensamiento extensas, al estilo de Claude Opus.
- Razonamiento multi-paso orientado a problemas que requieren descomposicion explicita.
- Capacidad de vision heredada del modelo base, aunque no fue entrenada ni ajustada en este fine-tune (torre de vision intacta).
- Capacidades multilingues limitadas al ingles, unico idioma declarado en la model card.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Modo de pensamiento (thinking mode): el entrenamiento se orienta a reproducir trazas de razonamiento extensas, con etiquetas think en el formato de los datos de destilacion.
- Generacion conversacional (pipeline text-generation, tag conversational).

## Casos de uso

- Razonamiento asistido en investigacion: el modelo puede generar cadenas de pensamiento largas y estructuradas para descomponer problemas complejos, aprovechando el estilo de razonamiento de Opus transferido mediante destilacion.
- Generacion de explicaciones paso a paso: util para producir documentacion tecnica o tutoriales donde se requiere justificar cada decision intermedia, gracias a las trazas de razonamiento entrenadas.
- Prototipado de asistentes conversacionales en ingles: el modelo soporta generacion conversacional multi-turno y puede servir como base para experimentar con estilos de razonamiento profundos antes de invertir en modelos propietarios.
- Investigacion sobre destilacion de razonamiento: el repositorio documenta de forma transparente la composicion del dataset y las limitaciones del proceso, lo que lo convierte en material de estudio para quienes investigan transferencia de capacidades de chain-of-thought.
- Despliegue local con cuantizacion: al disponer de versiones GGUF de Q8_0 a Q2_K, puede ejecutarse en entornos con recursos limitados para tareas de razonamiento en ingles sin depender de APIs externas.
- Experimentacion con arquitecturas MoE hibridas: al ser un adaptador sobre un modelo con atencion lineal Gated DeltaNet y sparse attention, sirve para evaluar el comportamiento de estas arquitecturas en tareas de razonamiento.
- Base para ajustes posteriores: el adaptador LoRA puede combinarse o servir de punto de partida para fine-tunes adicionales en dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado de forma independiente y que no se ha ejecutado ninguna comparacion antes/despues contra el modelo base. Se conservaron 100 ejemplos como conjunto de validacion (run_artifacts/holdout.jsonl), pero no se han reportado metricas sobre ellos. Las tablas oficiales de benchmarks del modelo base estan en la model card de Qwen/Qwen4-35B-A3B.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35.000 millones de parametros totales; en bf16 requiere aproximadamente 70 GB, en cuantizacion Q8_0 unos 35-37 GB, en Q4_K_M unos 20-22 GB y en Q2_K unos 13-15 GB (estimaciones orientativas segun el tamano del checkpoint; no confirmadas en la model card).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB. Para inferencia en bf16 se recomienda A100 80 GB o H100. Para cuantizaciones Q4 o inferiores puede ser suficiente una RTX 4090 de 24 GB o una RTX 3090.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores en GPUs de 24 GB; las versiones Q8_0 requieren al menos 40 GB.
- Opciones de despliegue: llama.cpp y Ollama para las versiones GGUF; vLLM y TGI para el modelo completo en precision alta; el adaptador PEFT requiere cargar primero el modelo base.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3.000 millones de parametros activos deberia ofrecer un throughput superior al de un modelo denso de 35.000 millones, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled | 35B (MoE) | 3B | no disponible | Apache 2.0 | Adaptador LoRA; sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | 3B | no disponible | Apache 2.0 | Modelo base; benchmarks oficiales en su model card |
| Qwen3.8-27B-Claude-Opus-Reasoning-Distilled (rico03) | 27B | no disponible | no disponible | no disponible | Fine-tune previo del mismo autor; ejecucion parcial del dataset |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No ha sido evaluado de forma independiente: no existe comparacion antes/despues contra el modelo base, por lo que no se puede afirmar que mejore el rendimiento del base.
- Calidad de los datos de destilacion: aproximadamente el 57% de los ejemplos conservados (7.144 de 12.492) tienen traza de razonamiento reconstruida a posteriori, no pensamiento interno real de Opus; solo el 43% (5.348 ejemplos) corresponde a trazas genuinas.
- Solo ingles: la model card declara unicamente el idioma ingles, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el estilo de razonamiento extenso no garantiza correccion factual.
- Sesgos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base y de los datos de destilacion.
- Capacidad de vision no entrenada: la torre de vision queda intacta y no forma parte del ajuste, por lo que no se garantiza su comportamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de destilacion pueden tener condiciones adicionales que conviene verificar.
- Requiere el modelo base: el repositorio contiene solo el adaptador (7,4 GB); es necesario descargar Qwen/Qwen4-35B-A3B para utilizarlo.
- Longitud de contexto de entrenamiento limitada a 4.096 tokens: los ejemplos mas largos se descartaron en lugar de truncarse, lo que puede reducir la calidad en tareas que requieran contextos extensos.
- Los datos de entrenamiento no cubren tool calling ni comportamiento agentico de forma explicita.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled
- Versiones GGUF: https://huggingface.co/rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune previo del mismo autor: https://huggingface.co/rico03/Qwen3.8-27B-Claude-Opus-Reasoning-Distilled
- Dataset lordx64/reasoning-distill-claude-opus-4-7-max: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Artefactos de entrenamiento: https://huggingface.co/rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled/tree/main/run_artifacts
- Unsloth: https://github.com/unslothai/unsloth
