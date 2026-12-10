# Sultang116/Llama-3.1-8B-Instruct-AWQ-W8A16-PTQ-LSS

## Resumen

Este checkpoint es una cuantizacion AWQ de solo pesos (W8A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. No se trata de un modelo nuevo entrenado desde cero, sino de una version comprimida del Llama 3.1 de 8.000 millones de parametros de Meta, pensada para reducir el uso de memoria en inferencia manteniendo la calidad del modelo original en bfloat16. Forma parte de una coleccion controlada de checkpoints cuantizados (PTQ-LSS) construida para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de los LLM en tareas de simulacion social.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantizacion reproducible con receta, datos de calibracion y huellas de integridad verificables; por otro, sirve como ejemplo de buenas practicas a la hora de publicar variantes cuantizadas de un modelo base. El checkpoint conserva la licencia Llama 3.1 Community License y se distribuye en formato safetensors compatible con compressed-tensors y vLLM.

Al estar basado en Llama 3.1 8B Instruct, hereda la arquitectura transformer decoder-only del modelo original, su ventana de contexto de 128.000 tokens y sus capacidades de instruccion, tool calling y multilingueismo. La cuantizacion solo afecta a los pesos (8 bits, grupo de 128, simetrica), dejando las activaciones en bfloat16 y la capa `lm_head` sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con AWQ |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones bfloat16), grupo 128, simetrica, `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.1 es multilingue, con enfasis en ingles y otros idiomas oficiales) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors, formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct, un transformer decoder-only con atencion multi-cabeza agrupada (GQA), normalizacion RMSNorm y activacion SwiGLU. No se ha reentrenado: el checkpoint es una cuantizacion post-entrenamiento del modelo base en su revision `0e9e39f249a16976918f6564b8830bc894c89659`. La cuantizacion se aplico con AWQ (Activation-aware Weight Quantization) usando `duo_scaling: true` y `n_grid: 20`, con mapeos de suavizado por defecto entre capas de normalizacion y proyecciones (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj). Los pesos se almacenan como enteros de 8 bits con grupo de 128 y esquema simetrico; las activaciones permanecen en bfloat16 y la capa `lm_head` se mantiene en bfloat16.

El conjunto de calibracion fue C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens muestreadas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0. La model card documenta una modificacion en memoria durante la calibracion (`AWQModifier._run_samples` conserva solo `output[0]`), sin cambios en los valores de retorno, registrada en `agent30_build.json`. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`.

## Capacidades

- Generacion de texto e instruccion: hereda las capacidades del Llama 3.1 8B Instruct original.
- Razonamiento y matematicas: soporta tareas de razonamiento de varios pasos y problemas matematicos, con el rendimiento del modelo base.
- Generacion de codigo: capacitado para completar y explicar codigo, aunque la model card no lo evalua especificamente.
- Tool calling / function calling: el modelo base Llama 3.1 soporta llamadas a herramientas; esta variante cuantizada conserva la interfaz, si bien no se ha validado en la model card.
- Capacidades multilingues: el modelo base es multilingue; la model card no detalla idiomas concretos.
- Contexto largo: ventana de 128.000 tokens heredada del modelo base.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Vision o audio: no soportado (modelo solo de texto).

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como la cuantizacion de solo pesos afecta a tareas de prediccion de respuestas de encuesta y de efectos de tratamiento. Se usaria como una celda del grid experimental PTQ-LSS, comparando sus salidas con las del modelo en bfloat16.
- Investigacion academica sobre PTQ: util para reproducir los resultados de la coleccion, ya que la receta, los datos de calibracion y las huellas de integridad estan documentados, lo que permite verificar la reproducibilidad.
- Despliegue con vLLM en entornos con memoria limitada: al reducir el peso de los pesos a int8, permite servir el modelo con menos VRAM que la version bfloat16, manteniendo activaciones en 16 bits. Adecuado para prototipos y entornos de investigacion con una sola GPU.
- Evaluacion comparativa de metodos de cuantizacion: sirve como referencia AWQ W8A16 frente a variantes RTN y GPTQ del mismo modelo base dentro de la coleccion, para analizar diferencias de calidad (PPL y MMLU).
- Generacion de texto instructivo en ingles: el modelo base esta optimizado para instrucciones en ingles, por lo que puede usarse en tareas de resumen, redaccion y respuesta a preguntas en ese idioma.
- Base para experimentos de agentes y tool calling: aunque no validado en la model card, el modelo base soporta function calling, por lo que puede integrarse en pipelines de agentes siempre que se valide el comportamiento tras la cuantizacion.

## Benchmarks y rendimiento

La model card reporta perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens) y exactitud MMLU 5-shot, comparando con el modelo base en bfloat16:

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (AWQ W8A16) | 7,217 | +0,02% | 0,6830 | 100,04% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,2 GB, por lo que los pesos en int8 requieren aproximadamente 8-9 GB de VRAM, mas el overhead de activaciones y cache KV. Con contexto largo la cache KV crece de forma significativa.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en una sola GPU consumer con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con al menos 12-16 GB de VRAM para contextos cortos; con contexto de 128.000 tokens se necesita mucha mas memoria para la cache KV.
- Opciones de despliegue: vLLM (verificado con la version 0.25.0), y en general cualquier runtime compatible con compressed-tensors y cuantizacion AWQ W8A16. No se documenta soporte para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W8A16) | 8,03 B | 128.000 | W8A16, grupo 128 | Llama 3.1 Community | Hugging Face (Sultang116) |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128.000 | ninguna (bf16) | Llama 3.1 Community | Hugging Face (Meta) |
| Otras variantes PTQ-LSS (RTN, GPTQ, 4 bits) | 8,03 B | 128.000 | RTN / GPTQ, 4 y 8 bits | Llama 3.1 Community | Coleccion PTQ-LSS de Sultang116 |

No se dispone de datos de benchmarks de las otras variantes en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la tabla de la seccion anterior.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social, por lo que su uso en produccion no esta respaldado por evaluaciones.
- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.1, no documentados en esta model card.
- Riesgo de alucinacion: el modelo base puede generar contenido incorrecto; la cuantizacion no corrige este comportamiento y podria alterarlo de forma no medida.
- Limitaciones de contexto e idioma: aunque el modelo base soporta 128.000 tokens y es multilingue, la model card no documenta evaluaciones de contexto largo ni de idiomas distintos del ingles.
- Restricciones de licencia: se rige por la Llama 3.1 Community License, que incluye la Acceptable Use Policy de Llama 3.1; el uso comercial esta sujeto a los terminos de dicha licencia.
- Caveat de produccion: la validacion se limita a vLLM 0.25.0 y a las metricas PPL y MMLU; no se han medido latencia, throughput ni calidad en tareas generativas abiertas.
- Integridad: la model card proporciona `ckpt_sha` y hashes SHA-256 por fichero en `SHA256SUMS`, utiles para verificar la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
