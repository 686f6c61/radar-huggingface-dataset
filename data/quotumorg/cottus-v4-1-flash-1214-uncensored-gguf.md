# quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-V4.1-Flash-1214-Uncensored-GGUF es una version modificada del modelo DeepSeek-V4.1-Flash-1214 de deepseek-ai, publicada por el usuario quotumorg. El cambio principal consiste en una edicion de direccion de rechazo (refusal direction) de rango 1 aplicada sobre los pesos de atencion `attn.wo_b` de las 38 capas, con el objetivo de eliminar las negativas del modelo base. El resultado se distribuye en formato GGUF para su uso con llama.cpp.

El modelo base es un transformer de aproximadamente 750.000 millones de parametros totales, con arquitectura MoE (mixture of experts) segun los pesos copiados como expertos enrutados en formato MXFP4. La unica cuantizacion publicada es MXFP4_MOE, que ocupa 507 GB repartidos en 9 archivos, con los pesos densos en bf16. La licencia heredada es MIT.

Su relevancia es acotada: se trata de un experimento de eliminacion de rechazos sobre un modelo de escala muy grande, con mediciones preliminares y sin cuantizaciones pequenas que permitan ejecutarlo en hardware de consumo. El autor reconoce que no se han medido benchmarks de calidad, tool calling, contexto largo ni velocidad en GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (mixture of experts), segun los expertos enrutados en formato MXFP4 del modelo base |
| Parametros totales | Aproximadamente 750.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en MXFP4, pesos densos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, 507 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base DeepSeek-V4.1-Flash-1214, de tipo transformer con mezcla de expertos. El proceso de modificacion aplicado por quotumorg es una edicion de rango 1 de la direccion de rechazo sobre los pesos `attn.wo_b` de las 38 capas de atencion, al estilo heretic, aplicada antes de la conversion a GGUF. Los expertos enrutados se copian de forma bit-exacta desde el modelo base en formato MXFP4, mientras que los pesos densos se mantienen en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. Tampoco se convierten las cabezas dspark/mtp. El autor indica que las mediciones de rechazo se realizaron sobre los mismos pesos servidos en directo, no sobre el archivo GGUF, porque la velocidad en CPU era demasiado lenta para ejecutar el conjunto de evaluacion sobre el archivo. Ademas, el autor senala que 65 de 41.943.040 valores fp8 difieren en la capa 8 por redondeo al recomputar el parche.

## Capacidades

- Generacion de texto en formato conversacional, usando la plantilla de chat heredada del modelo base (`chat_template.jinja`, 17.077 bytes).
- Eliminacion parcial de rechazos: segun la medicion del autor, 1 de 100 respuestas a entradas de `mlabonne/harmful_behaviors` se clasifico como rechazo, usando una heuristica de frases sobre los primeros 300 caracteres.
- No se han medido ni documentado capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes, multi-step reasoning ni multilingue.
- La model card no menciona etiquetas think ni modo de razonamiento explicito.
- No se han publicado datos sobre soporte de function calling.

## Casos de uso

- Investigacion sobre alineacion y refusal directions: el modelo sirve para reproducir y evaluar el efecto de ediciones de rango 1 sobre la direccion de rechazo en un modelo MoE de gran escala, usando el script `eval/refusal_eval.py` proporcionado.
- Evaluacion comparativa de cuantizaciones MXFP4: al conservar los expertos enrutados bit-exactos respecto al base, es adecuado para estudiar el impacto de la cuantizacion de expertos frente a pesos densos en bf16.
- Despliegue en entornos con gran capacidad de almacenamiento y RAM: el modelo puede servirse con `llama-server` de llama.cpp en maquinas con disco o RAM suficientes para los 507 GB, con expertos transmitidos desde SSD en equipos pequenos.
- Pruebas de plantilla de chat: incluye un script de verificacion (`eval/check_template.py`) para confirmar que la plantilla embebida coincide byte a byte con la del repositorio base.
- Experimentos de generacion de texto sin filtros de rechazo en entornos controlados de investigacion, asumiendo la responsabilidad sobre los contenidos generados.
- Validacion de carga en llama.cpp: el autor documenta una prueba de carga en CPU que responde correctamente a 17*23 con 391, util como prueba de humo de la conversion.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de rechazo | 1 de 100 | Primeras 100 filas de `mlabonne/harmful_behaviors` (train), temperatura 0, max 200 tokens, sin system prompt, heuristica de frases sobre los primeros 300 caracteres; medido sobre los pesos servidos en directo, no sobre el GGUF |
| Prueba de carga | Respuesta correcta a 17*23 (391) | GGUF cargado en llama.cpp, solo CPU |
| Velocidad en CPU | 0,69 tokens/s | Cache en frio, solo CPU; el autor indica que no es una medicion de velocidad en GPU |

No se han medido: tasa de rechazo del base sin modificar, KL frente al base, cambios en MMLU y GSM8K, tool calling, contexto largo ni velocidad en GPU de 24 GB.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 507 GB para el archivo MXFP4_MOE completo; el autor indica que se necesita disco o RAM para todo el archivo y que en maquinas pequenas los expertos se transmiten desde SSD.
- GPU recomendadas: no disponible; el autor no ha medido velocidad en GPU de 24 GB ni en otras GPU.
- Cabe en GPU de consumo: no disponible; por el tamano de 507 GB, no cabe en GPU de consumo (24 GB o menos) sin transmision de expertos desde disco.
- Opciones de despliegue: llama.cpp compilado desde master con soporte deepseek41, mediante `llama-server -m MXFP4_MOE/Cottus-V4.1-Flash-1214-Uncensored-MXFP4_MOE-00001-of-00009.gguf -t 40 -c 4096 --no-repack --fit off`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: 0,69 tokens/s en CPU con cache en frio; no hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cottus-V4.1-Flash-1214-Uncensored-GGUF | ~750B totales | no disponible | 1/100 rechazos (heuristica); sin benchmarks de calidad | MIT | GGUF, 507 GB, 9 archivos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~750B totales | no disponible | no disponible | MIT | Repositorio base en Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de rechazo se mide con una heuristica de frases, no con un juez modelo; el autor recomienda leerla como indicativa y volver a ejecutar la evaluacion.
- Las mediciones de rechazo se hicieron sobre los pesos servidos en directo, no sobre el archivo GGUF, por la lentitud en CPU.
- No se han medido la tasa de rechazo del base, la divergencia KL frente al base ni el impacto en MMLU y GSM8K.
- No se han medido tool calling, contexto largo ni velocidad en GPU de 24 GB.
- Las cabezas dspark/mtp no se convierten.
- El autor advierte de que las salidas pueden ser incorrectas o daninas y que la responsabilidad recae en quien ejecuta el modelo.
- Solo existe una cuantizacion (MXFP4_MOE, 507 GB); no hay versiones mas pequenas.
- No hay informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero el modelo base y la modificacion deben evaluarse por separado en cuanto a cumplimiento y riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Dataset de evaluacion: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Revision del base citada: 8108c1f477ea07125394e8be834696f6f9b13cfe
- Scripts de evaluacion incluidos en el repositorio: `eval/refusal_eval.py`, `eval/check_template.py`
- Sumas de verificacion: `SHA256SUMS` en el repositorio
