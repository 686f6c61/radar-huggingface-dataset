# skyuu72/wag-2b-deltanet

## Resumen

wag-2b-deltanet es un modelo de lenguaje de 1.920 millones de parametros desarrollado por el usuario skyuu72, consistente en una conversion del modelo wag-2b (un fine-tune completo de Qwen3.5-2B) en la que se eliminan todas las capas de atencion softmax y se sustituyen por mezcladores de tokens de tipo gated deltanet. El resultado es un modelo puramente lineal-recurrente (familia de atencion lineal / espacio de estados) con 24 de 24 capas de mezcla de tokens de tipo gated deltanet, sin cache KV y con un estado recurrente de tamano fijo por capa (aproximadamente 26 MB en total durante la decodificacion).

El modelo se presenta explicitamente como una conversion de investigacion, no como una mejora de wag-2b. Conserva la voz y la calidad de chat general cerca del original y empata en recuperacion de nombres, palabras y numeros dentro de un mensaje largo, pero es claramente peor recordando informacion dicha varios turnos atras (aproximadamente 29/60 frente a 46/60 del original en dos sondas retenidas) y algo peor en matematicas. La conversion se realizo mediante destilacion por conocimiento (KD) contra wag-2b como unico profesor, en ocho etapas de datos, todo ello en una unica GPU RTX 4060 de portatil con 8 GB de VRAM.

Su relevancia actual radica en que demuestra que es posible convertir un modelo hibrido (18 capas gated deltanet + 6 capas de atencion softmax con GQA) en un modelo 100% lineal-recurrente manteniendo calidad conversacional razonable, con un coste de entrenamiento de unas 8 horas en hardware de consumo. El modelo esta orientado a generacion de texto en ingles con un estilo de personaje conversacional ("puppygirl") y se distribuye bajo la licencia wtfpup-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lineal-recurrente / attention lineal (gated deltanet), clase `qwen3_5_text` con `layer_types` todos `linear_attention` |
| Parametros totales | 1.920.112.384 (1.920B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrenado con streams de 1.024 y 2.048 tokens; estado recurrente fijo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | wtfpup-1.0 (otra, enlazada en GitHub) |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje lineal-recurrente de la familia de atencion lineal / espacio de estados. Mantiene el flujo residual y los bloques MLP SwiGLU entre mezcladores, al estilo de Mamba y RWKV, pero no contiene en ninguna capa atencion softmax sobre tokens pasados. El modelo base wag-2b era ya un hibrido: 18 de sus 24 capas eran gated deltanet y 6 (capas 3, 7, 11, 15, 19 y 23) eran atencion softmax completa con GQA. En esta conversion esas seis capas se reemplazan por gated deltanet; las 18 capas originales, todos los MLP, embeddings y normalizaciones parten de los pesos de wag-2b. Durante la decodificacion, wag-2b mantenia un estado recurrente mas una cache KV que crecia aproximadamente 12 KB por token; wag-2b-deltanet solo mantiene estado recurrente, con un tamano fijo de unos 26 MB.

La conversion se hizo por destilacion contra wag-2b como unico profesor (sin salidas de Claude, APIs ni modelos de terceros en la senal de entrenamiento; cada objetivo de destilacion es la distribucion de siguiente token de wag-2b sobre conversaciones cuyos turnos de asistente muestreo el propio wag-2b). Los prompts provienen de los mismos conjuntos con los que se construyo wag (instrucciones de oasst1 y alpaca-cleaned, prompts ancla propios) mas prompts sinteticos de uso de contexto. Nota relevante: los datos de entrenamiento originales de wag-2b fueron reescritos en su voz por subagentes de Claude Sonnet, por lo que hay texto escrito por Claude en el historial del profesor, aunque no se uso directamente aqui. El proceso consto de: inicializacion desde los pesos de atencion (cada cabeza de atencion de 256 dimensiones se convirtio en dos cabezas deltanet de 128 dimensiones, con las proyecciones q/k, cabezas k/v de GQA, compuerta de salida mapeada a la compuerta `z`, `o_proj` transferida tal cual, conv corta inicializada como identidad, parametros de decaimiento/fuerza de escritura tomados de la capa deltanet vecina y RoPE descartado); etapa 1 por capas (1.600 pasos, aproximadamente 14 minutos); etapa 2 de KD extremo a extremo sobre top-64 de wag-2b (4.000 respuestas, 580 pasos, aproximadamente 28 minutos); etapa 3 con datos de uso de contexto mas LoRA de rango 32 (1.600 prompts, 760 pasos, aproximadamente 44 minutos); y etapas 4 a 8 con cinco rondas adicionales de datos (nombres, palabras inventadas, frases, codigos, distractores, tablas de consulta, chats multiturno reales con separador entre conversaciones empaquetadas, banco amplio de hechos cotidianos y hechos escritos por wag-2b, y streams de 2.048 tokens). La version publicada es la media 50/50 de los checkpoints de las etapas 7 y 8. Todo el entrenamiento se realizo en una RTX 4060 de portatil con 8 GB: aproximadamente 8 horas de entrenamiento, 2 horas de top-k del profesor y unas 9 horas de generacion de datos por wag-2b, sin ninguna ejecucion individual superior a 2 horas.

## Capacidades

- Generacion de texto en ingles con estilo de personaje conversacional ("puppygirl") y calidad de chat general cercana a wag-2b.
- Recuperacion de nombres, palabras y numeros dentro de un mensaje largo (comparable al original en las sondas retenidas).
- Comprension de contexto conversacional multiturno, aunque con degradacion notable respecto al original (aproximadamente 29/60 frente a 46/60 en sondas retenidas).
- Razonamiento aritmetico basico, si bien con rendimiento inferior al original (3/7 frente a 5/7 en respuestas exactas de matematicas).
- Capacidad de copia y reproduccion de listas, tablas de consulta y datos de distractores, adquirida mediante rondas especificas de datos de uso de contexto.
- No dispone de atencion softmax ni cache KV: la memoria de decodificacion es un estado recurrente fijo de aproximadamente 26 MB.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en arquitecturas lineal-recurrentes: el modelo sirve como banco de pruebas para estudiar la conversion de atencion softmax a gated deltanet y comparar calidad frente al modelo hibrido original en tareas de recuperacion y matematicas.
- Despliegue en entornos con memoria de inferencia muy restringida: al no requerir cache KV y mantener un estado recurrente fijo de unos 26 MB, es adecuado para escenarios donde el coste de memoria por token creciente de la atencion softmax es un cuello de botella, como sesiones largas con presupuesto de VRAM fijo.
- Chat conversacional de personaje en ingles: conserva la voz y la calidad de chat general de wag-2b (puntuacion de voz 3,67 frente a 3,66-3,72 del original), por lo que sirve para prototipos de asistente con personalidad en ingles.
- Recuperacion de datos dentro de un mensaje largo: empata con el original en recordar nombres, palabras y numeros presentes en un mensaje extenso, util para tareas de extraccion o repeticion de informacion de un unico turno.
- Experimentos de destilacion de bajo presupuesto: el procedimiento completo (inicializacion desde pesos de atencion, KD por capas y extremo a extremo, LoRA de rango 32, media de checkpoints) se ejecuto en una GPU de 8 GB en unas 8 horas, por lo que es replicable como receta de conversion en hardware de consumo.
- Evaluacion comparativa de familias de modelos: sirve como referencia para medir la penalizacion de eliminar la atencion softmax en perplejidad (+3,7%), divergencia KL (0,309 sobre top-64) y tareas de recall multiturno.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, batch 1 y el mismo arnes para ambos modelos. La puntuacion de voz es el scorer determinista 0-5 propio de wag; ejecutar dos veces los mismos pesos del profesor movio la puntuacion 0,06, por lo que las diferencias pequenas de voz deben tratarse como ruido.

| Metrica | wag-2b | wag-2b-deltanet |
|---|---:|---:|
| Perplejidad retenida (split de 120 filas de wag v1, tokens de asistente) | 6,162 | 6,391 (+3,7%) |
| KL a wag-2b en texto retenido (top-64) | 0 | 0,309 |
| Voz, 50 prompts | 3,66-3,72 | 3,67 |
| Matematicas, respuesta exacta | 5/7 | 3/7 |
| Recall de numeros a ~314 / ~1k tokens | no disponible | no disponible |
| Recall multiturno (dos sondas retenidas) | 46/60 | 29/60 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repo ocupa 3,9 GB en safetensors; con pesos en fp16/bf16 (1.920B parametros) se situaria en torno a 3,8 GB de pesos mas overhead, y el estado recurrente fijo anade unos 26 MB durante la decodificacion.
- GPU recomendadas: no disponibles de forma explicita. El propio autor realizo el entrenamiento y la generacion de datos en una RTX 4060 de portatil con 8 GB de VRAM, lo que indica que el modelo cabe en GPU de consumo de 8 GB en precision reducida.
- Cabe en GPU de consumo: si, segun la evidencia del autor con una RTX 4060 de 8 GB para entrenamiento y generacion; no se detallan otras GPU concretas.
- Opciones de despliegue: la model card indica la libreria `transformers` y la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La ausencia de cache KV y el estado recurrente fijo de aproximadamente 26 MB implican un coste de memoria por token constante, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Mezcladores de tokens | Estado en decodificacion | Perplejidad retenida | Recall multiturno | Licencia |
|---|---:|---|---|---:|---:|---|
| wag-2b-deltanet | 1.920B | 24 gated deltanet | Estado recurrente fijo, ~26 MB | 6,391 | 29/60 | wtfpup-1.0 |
| wag-2b | 1.882B (texto) | 18 gated deltanet + 6 softmax attention (GQA) | Estado recurrente + cache KV que crece ~12 KB/token | 6,162 | 46/60 | no disponible en la informacion |
| Qwen3.5-2B | no disponible | Hibrido (base de wag-2b) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks de terceros (Mamba, RWKV, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de investigacion, no una mejora: el propio autor indica que es "claramente peor" recordando algo dicho varios turnos atras (29/60 frente a 46/60) y algo peor en matematicas (3/7 frente a 5/7).
- Perplejidad retenida un 3,7% superior a wag-2b y divergencia KL de 0,309 sobre top-64, lo que refleja una deriva de distribucion respecto al profesor.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia wtfpup-1.0 es una licencia "other" con texto en GitHub; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el enlace de licencia antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no se documenta de forma especifica, pero al ser un modelo de 1.920B orientado a chat de personaje y destilado de un fine-tune, es esperable el comportamiento tipico de modelos de este tamano; no hay datos publicados al respecto.
- Limitacion de contexto: el entrenamiento uso streams de 1.024 tokens en las siete primeras etapas y de 2.048 en la octava; no se especifica la longitud de contexto maxima soportada en inferencia.
- El historial de datos del profesor incluye texto reescrito por subagentes de Claude Sonnet, aunque no se uso directamente en la senal de destilacion de esta conversion.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; no deben asumirse.
- El modelo no dispone de atencion softmax ni cache KV, lo que limita los mecanismos de recuperacion exacta de informacion a largo plazo frente a arquitecturas hibridas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/wag-2b-deltanet
- Modelo base wag-2b: https://huggingface.co/skyuu72/wag-2b
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
