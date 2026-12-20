# puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly

## Resumen

Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly es una cuantizacion NVFP4 de tipo "experts only" del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer de mezcla de expertos (MoE) de Qwen con 30.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario puretensor (PureTensor) como release de prueba, sin afiliacion con los autores originales del modelo, y mantiene la licencia Apache 2.0 del modelo base.

La particularidad de esta build es que solo cuantiza a 4 bits las capas de expertos (18.432 capas, el 97 % de los pesos del bloque), mientras que las proyecciones de atencion, los routers de expertos, los embeddings, la cabeza de salida, las normas y todas las activaciones permanecen en BF16. El resultado es un checkpoint de 19,40 GB frente a los 61,08 GB del BF16 original, con una divergencia KL media de 0,0199 frente al BF16 en WikiText-2 y un MMLU de 79,90 (estadisticamente indistinguible del BF16, p = 0,12).

Es relevante porque demuestra que es posible reducir un MoE de 30B a menos de un tercio de su tamano manteniendo la fidelidad al modelo original, a costa de 1,3 GB adicionales y una velocidad entre un 4 y un 11 % menor que su version hermana totalmente cuantizada. Requiere vLLM para funcionar correctamente: cargarlo de forma estandar en Transformers produce salidas incorrectas sin lanzar ningun error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-MoE): 48 bloques, 128 expertos por bloque, 8 activos por token |
| Parametros totales | 30B (denominacion del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | 3B (denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (4 bits E2M1 en expertos, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor); atencion, routers, embeddings, cabeza, normas y activaciones en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 bloques y 128 expertos por bloque, de los cuales se activan 8 por token. Esta build no reentrena el modelo: parte de los pesos BF16 oficiales de Qwen/Qwen3-30B-A3B-Instruct-2507 y aplica cuantizacion GPTQ con `block_size` 128, `dampening_frac` 0,01 y `actorder` estatico sobre las 18.432 capas de expertos. El esquema NVFP4A16 usa valores de 4 bits en formato E2M1, una escala FP8 E4M3 por cada grupo de 16 elementos y una escala FP32 por tensor.

La calibracion se realizo con 512 muestras en formato chat de `mlabonne/open-perfectblend`, de hasta 2.048 tokens cada una. Cada token de calibracion se pasa por todos los expertos, y los tokens que el router no envio a un experto cuentan con peso 0,1 en las estadisticas de ese experto. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO); esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base instruct.
- Razonamiento y matematicas: GSM8K con 88,25 de exact match a traves de la API de completions de vLLM.
- Conocimiento general y comprension del lenguaje: MMLU 79,90, ARC-Challenge 59,90, HellaSwag 60,83, Winogrande 73,16.
- Veracidad: TruthfulQA (mc2) 60,94.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Eficiencia de inferencia: al activar solo 8 de 128 expertos por bloque, el coste computacional por token corresponde a un modelo de 3B activos.

## Casos de uso

- Despliegue en produccion con vLLM: el checkpoint esta pensado para servirse con vLLM 0.34.0 en GPU NVIDIA Blackwell (compute capability 12.0), donde rinde entre 1,3 y 2,1 veces mas rapido que el BF16 y ofrece una fidelidad al original superior a la de la build totalmente cuantizada.
- Servicio de chat conversacional multi-turno: el modelo base es instruct y el checkpoint conserva el formato chat; se usaria como backend de un asistente conversacional con la ventaja de ocupar 19,40 GB en disco frente a 61,08 GB del BF16.
- Razonamiento matematico en pipelines de evaluacion: con GSM8K en 88,25 de exact match servido por vLLM, es adecuado para tareas de resolucion de problemas aritmeticos donde se prioriza la fidelidad al modelo original sobre la velocidad.
- Clasificacion y respuesta a preguntas de conocimiento general: los resultados de MMLU (79,90), ARC-Challenge (59,90) y Winogrande (73,16) lo hacen utilizable en tareas de QA y comprension lectora en entornos con VRAM limitada.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse junto a su hermana totalmente cuantizada y al BF16 de referencia, sirve como caso de estudio reproducible de compromiso entre tamano, velocidad y fidelidad (KL de 0,0199 frente a 0,0292 de la hermana).
- Prototipado en estaciones de trabajo con GPU Blackwell: al requerir menos de un tercio del espacio del BF16, permite ejecutar un MoE de 30B en una unica GPU de gama profesional donde el BF16 no cabria.
- Investigacion sobre routers de expertos: el checkpoint conserva el 96,3 % de las elecciones de expertos del BF16, lo que lo hace util para estudiar el impacto de la cuantizacion en el enrutamiento.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados). La comparativa incluye el BF16 de referencia y la build hermana totalmente cuantizada, medida con el mismo harness (lm-evaluation-harness 0.4.13, configuracion por defecto, sin plantilla de chat, en Transformers salvo GSM8K, que se sirve por vLLM).

| Benchmark | BF16 | Hermana totalmente cuantizada | Este checkpoint | Este checkpoint frente a BF16 |
|---|---:|---:|---:|---|
| MMLU (14.042 preguntas) | 80,12 | 79,66 | 79,90 | 193 perdidas, 163 ganadas, p = 0,12 |
| ARC-Challenge | 60,84 | 60,07 | 59,90 | p = 0,20 |
| HellaSwag | 61,15 | 60,98 | 60,83 | p = 0,02 |
| Winogrande | 72,93 | 72,69 | 73,16 | p = 0,81 |
| TruthfulQA (mc2) | 61,67 | 60,53 | 60,94 | p = 0,02 |
| GSM8K via API de completions de vLLM (1.319 problemas) | 88,70 | 89,46 | 88,25 | 34 perdidas, 28 ganadas, p = 0,53 |
| Divergencia KL media frente a BF16, WikiText-2 | 0 | 0,0292 | 0,0199 | - |
| Divergencia KL media frente a BF16, chat | 0 | 0,0238 | 0,0153 | - |
| Mismas elecciones de expertos que BF16 | 100 % | 95,3 % | 96,3 % | - |
| Tamano de fichero | 61,08 GB | 18,09 GB | 19,40 GB | - |

Notas del autor: el test pareado es un McNemar exacto sobre correccion por pregunta; la KL se calcula sobre la distribucion completa del siguiente token con 48 ventanas de WikiText-2 y 96 conversaciones de `HuggingFaceH4/ultrachat_200k` (`test_sft`) de 1.024 tokens cada una; la fila de chat es favorable porque ese conjunto proviene de la misma familia de datos que parte de la calibracion. Frente a la hermana totalmente cuantizada, este checkpoint obtiene 211 ganadas y 177 perdidas en MMLU (p = 0,09) y 21 ganadas y 37 perdidas en GSM8K servido (p = 0,05), sin diferencias fiables en el resto (p = 0,08 a 0,90), con seis tests sin correccion por comparaciones multiples. Una segunda extraccion de calibracion de la receta hermana movio MMLU en 0,04 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el tamano del repositorio es de 19,4 GB, por lo que el peso de los parametros ocupa ese orden de magnitud y la VRAM total dependera de la longitud de contexto y del presupuesto de KV cache.
- GPU recomendadas: el autor ha servido el modelo con vLLM 0.34.0 en una GPU NVIDIA Blackwell (compute capability 12.0) de estacion de trabajo; el soporte de NVFP4 requiere hardware compatible, por lo que GPUs anteriores a Blackwell no estan indicadas en la informacion disponible.
- Cabe en GPU consumer: no disponible; no se especifica que GPUs consumer soporten NVFP4.
- Opciones de despliegue: vLLM es el motor indicado por el autor; cargar el checkpoint de forma estandar en Transformers produce salidas incorrectas sin error, por lo que no se recomienda ese camino.
- Latencia y throughput: este checkpoint sirve entre un 4 y un 11 % mas lento que su hermana totalmente cuantizada, que a su vez es entre 1,3 y 2,1 veces mas rapida que el BF16 en vLLM. No se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (BF16, base) | 30B totales / 3B activos | no disponible | 80,12 | 61,08 GB | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16 (hermana totalmente cuantizada) | 30B totales / 3B activos | no disponible | 79,66 | 18,09 GB | Apache 2.0 | Hugging Face (PureTensorAI) |
| Este checkpoint (NVFP4A16 ExpertsOnly) | 30B totales / 3B activos | no disponible | 79,90 | 19,40 GB | Apache 2.0 | Hugging Face (puretensor) |

Frente a la hermana totalmente cuantizada, este checkpoint es 1,3 GB mas grande y entre un 4 y un 11 % mas lento, pero su divergencia KL frente al BF16 es un tercio menor (0,0199 frente a 0,0292) y conserva el 96,3 % de las elecciones de expertos frente al 95,3 %. Frente al BF16, reduce el tamano a menos de un tercio con un MMLU estadisticamente indistinguible (p = 0,12). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Release de prueba: el autor indica explicitamente que se trata de un test release y que no esta afiliado ni respaldado por los autores del modelo original.
- Requiere vLLM: cargar el checkpoint de la forma estandar en Transformers produce salidas incorrectas sin lanzar ningun error; es un caveat critico para produccion.
- Dependencia de hardware: el formato NVFP4 necesita hardware compatible; el autor solo documenta su uso en GPU NVIDIA Blackwell (compute capability 12.0).
- Regresiones pequenas pero significativas: HellaSwag y TruthfulQA (mc2) muestran diferencias estadisticamente significativas frente al BF16 (p = 0,02 en ambos casos), con caidas de 0,32 y 0,73 puntos respectivamente.
- Divergencia de enrutamiento: el modelo conserva el 96,3 % de las elecciones de expertos del BF16, por lo que un 3,7 % de las decisiones de router difieren del original.
- Calibracion limitada: se uso una unica extraccion de 512 muestras en formato chat de `mlabonne/open-perfectblend`; la evaluacion de KL en chat emplea conversaciones de la misma familia de datos, lo que el propio autor califica de favorable.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; TruthfulQA (mc2) de 60,94 da una referencia parcial de veracidad.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales declaradas para uso comercial.
- Sin soporte documentado de tool calling, agentes o multimodalidad: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Build hermana totalmente cuantizada: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16
- Dataset de calibracion: `mlabonne/open-perfectblend` (no se proporciona URL)
- Dataset de evaluacion KL en chat: `HuggingFaceH4/ultrachat_200k` (no se proporciona URL)
- Referencias arXiv citadas en los tags: arxiv:2406.08155, arxiv:2605.23078, arxiv:2606.17118 (no se proporcionan titulos ni URLs)
