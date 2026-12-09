# Nickyang/Qwen3.6-35B-A3B-Razor-19B-A4B-E128of256

## Resumen

Qwen3.6-35B-A3B-Razor-19B-A4B-E128of256 es un derivado podado del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicado por el usuario Nickyang en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture-of-experts) al que se le ha aplicado RAZOR, un metodo de poda de expertos sin entrenamiento (training-free) descrito en el paper arXiv:2609.30465 de Mingyang Song y Mao Zheng. Cada capa MoE conserva 128 de los 256 expertos enrutados originales, incluida la capa de prediccion multi-token (MTP), mientras que atencion, experto compartido, embeddings, LM head y las filas restantes del router permanecen intactos.

El resultado reduce los parametros totales de 35B a 19,4B (19,0B excluyendo el modulo MTP) sin cambiar los parametros activos por token, que siguen en aproximadamente 3B con top-k de 8 expertos activos y 1 experto compartido. El computo por token es esencialmente identico al del modelo base, pero el almacenamiento de expertos se reduce a la mitad, lo que facilita el despliegue en hardware con VRAM limitada. El checkpoint se distribuye en bfloat16 con tensores de expertos apilados y requiere una build de Transformers con la implementacion nativa `qwen3_5_moe`.

La relevancia de esta ficha radica en que ejemplifica una tecnica de compresion post-entrenamiento aplicable a modelos MoE de gran tamano: en lugar de preguntar con que frecuencia o intensidad se activa un experto, RAZOR mide si el resto de la mezcla puede sustituir su funcion. El modelo tiene 25 descargas y 1 like en el momento de la consulta, y su licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), 40 capas decoder MoE, 1 experto compartido, top-k 8, capa MTP |
| Parametros totales | 19.432.294.256 (19,4B; 19,0B excluyendo MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, tensores de expertos apilados) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos: 40 capas decoder MoE, cada una con 256 expertos enrutados, 1 experto compartido y seleccion top-k de 8 expertos por token. Incluye una capa de prediccion multi-token (MTP). El checkpoint derivado mantiene esa estructura pero reduce el pool de expertos enrutados a 128 por capa, es decir, una poda del 50 % sobre el pool enrutado. Atencion, experto compartido, embeddings, LM head y las filas del router correspondientes a los expertos retenidos no se modifican. No hubo actualizaciones de gradiente ni entrenamiento de recuperacion: los pesos retenidos son los del modelo base.

La seleccion de expertos sigue el criterio RAZOR. Para un token enrutado al conjunto S con pesos normalizados w_j, se define la mezcla enrutada c = suma de w_j f_j y el residuo de consenso de cada experto r_j = f_j - c. Al eliminar un experto seleccionado i, el router promueve al experto no seleccionado mejor rankeado r, con pseudo-peso w_r igual a su score dividido por la suma original de scores seleccionados. Con lambda como escala de salida enrutada, el cambio local exacto de salida es delta_i = lambda * ||w_i r_i - w_r r_r||_2 / (1 - w_i + w_r). Las puntuaciones se agregan por raiz cuadratica media condicional sobre los tokens de calibracion enrutados a cada experto, y se retienen los expertos con mayor puntuacion por capa. La calibracion uso filas de 32.768 tokens de RazorCal, un corpus multidominio de 2.048 muestras publicado con RAZOR. El procedimiento es reproducible con la herramienta `razor-moe` (comandos `saliency`, `prune` y `verify`), aunque la seleccion depende del muestreo de calibracion, por lo que una ejecucion independiente reproduce el procedimiento, no exactamente este conjunto de expertos.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.6-35B-A3B.
- Procesamiento image-text-to-text segun el tag del repositorio, aunque la model card no detalla el soporte de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.
- Eficiencia de almacenamiento: mismo computo por token que el base con la mitad de expertos almacenados.

## Casos de uso

- Despliegue en servidores con VRAM ajustada: al reducir el almacenamiento de expertos a la mitad manteniendo ~3B parametros activos por token, el modelo puede servirse en GPUs donde el base de 35B no cabe, con un coste de computo por token practicamente identico.
- Sustitucion directa del modelo base en pipelines existentes: la interfaz de Transformers y la plantilla de chat son las del base, por lo que se puede cambiar el identificador del modelo sin reescribir el codigo de inferencia.
- Generacion de texto conversacional en produccion: el modelo mantiene la plantilla de chat y la generacion autoregresiva estandar, adecuado para asistentes de texto con requisitos de memoria moderados.
- Investigacion sobre poda de expertos: sirve como referencia reproducible para comparar el criterio RAZOR frente a metodos basados en frecuencia de activacion, usando el manifiesto `kept_expert_indices.json` y `razor verify`.
- Evaluacion de retencion de capacidades tras compresion: util para medir en un workload propio cuanto rendimiento se conserva al eliminar el 50 % de los expertos enrutados antes de adoptar la tecnica en un modelo mayor.
- Experimentacion con arquitecturas MoE en entornos academicos: el checkpoint de 38,9 GB en bfloat16 es mas manejable que el base para pruebas de enrutamiento, analisis de residuos de consenso y estudios de fidelidad predictiva.
- Prototipado de aplicaciones image-text-to-text: el tag de pipeline sugiere soporte multimodal, aunque debe validarse empiricamente antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas frente al modelo base; solo indica que la retencion de benchmarks y la fidelidad predictiva no garantizan una generacion estable.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 38,9 GB solo para pesos, mas overhead de activaciones y cache KV; el repo ocupa 38,9 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 19-20 GB para pesos, segun el tamano de parametros; en 4 bits, alrededor de 10-11 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; A100 40 GB o L40S para cuantizacion de 8 bits; RTX 4090 (24 GB) viable en cuantizacion de 8 o 4 bits, con posible offload.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion, aunque la model card solo documenta pesos bfloat16 y no publica recetas de cuantizacion.
- Opciones de despliegue: Transformers con soporte nativo de `qwen3_5_moe` (requisito explicito de la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El computo por token es esencialmente el del base (~3B activos), por lo que la latencia deberia ser similar, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Expertos enrutados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Razor-19B-A3B-E128of256 | 19,4B | ~3B | 128 de 256 | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | 35B | ~3B | 256 | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B-Razor-28B-A3B-E192of256 | 28B | ~3B | 192 de 256 | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base y al checkpoint hermano con poda del 25 % (192 de 256 expertos), ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La poda de expertos es con perdida (lossy): la retencion de benchmarks y la fidelidad predictiva no garantizan una generacion estable.
- El paper reporta que las respuestas cambian en diversidad, formato y comportamiento de terminacion incluso cuando la precision en tareas se conserva en gran medida.
- El corpus de calibracion es multidominio pero finito; el comportamiento en dominios alejados de el no esta caracterizado por las mediciones publicadas.
- La seleccion de expertos depende del muestreo de calibracion: una ejecucion independiente reproduce el procedimiento, no este conjunto exacto de expertos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe evaluarse en el workload propio antes de desplegar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta longitud de contexto ni lista de idiomas.
- Licencia Apache-2.0: permite uso comercial y modificacion, con obligacion de atribucion al modelo base Qwen3.6-35B-A3B y al metodo RAZOR.
- Los registros de RazorCal estan sujetos a sus terminos upstream, distintos de la licencia del modelo.
- Requiere una build de Transformers con la implementacion nativa `qwen3_5_moe`; versiones antiguas no cargaran el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nickyang/Qwen3.6-35B-A3B-Razor-19B-A4B-E128of256
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint hermano con poda del 25 %: https://huggingface.co/Nickyang/Qwen3.6-35B-A3B-RAZOR-28B-A3B-E192of256
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Repositorio de codigo RAZOR: https://github.com/nick7nlp/Razor
- Corpus de calibracion RazorCal: https://github.com/nick7nlp/Razor/tree/main/data
- Licencia de datos RazorCal: https://github.com/nick7nlp/Razor/blob/main/data/LICENSE-DATA
