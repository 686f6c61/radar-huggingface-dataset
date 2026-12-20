# puretensor/OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly

## Resumen

OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly es una cuantizacion NVFP4 (4 bits) del modelo instruct de mezcla de expertos allenai/OLMoE-1B-7B-0125-Instruct, publicada por el usuario puretensor (PureTensor) como release de prueba y sin afiliacion con los autores originales. El modelo base es un transformer MoE con 16 bloques, 64 expertos por bloque y 8 expertos activos por token, disenado para generacion de texto conversacional en ingles.

La particularidad de esta cuantizacion es que solo se cuantizan las capas de expertos (3.072 capas, el 96 % de los pesos de cada bloque), mientras que las proyecciones de atencion, los routers de expertos, los embeddings, la cabeza de salida, las normas y todas las activaciones se mantienen en BF16. El resultado es un checkpoint de 4,58 GB frente a los 13,84 GB del BF16 original.

Es relevante porque demuestra que en un modelo MoE la atencion, que representa solo el 4 % de los pesos pero procesa todos los tokens, concentra una parte desproporcionada del error de cuantizacion; dejarla en 16 bits reduce la divergencia KL aproximadamente un tercio respecto a una version totalmente cuantizada, con un coste de solo 0,39 GB adicionales y una perdida de rendimiento en MMLU de 0,54 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE): 16 bloques, 64 expertos por bloque, 8 activos por token |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base se denomina 1B-7B) |
| Parametros activos | No disponible de forma explicita (8 de 64 expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (4 bits E2M1 con una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor); expertos en 4 bits, atencion y resto en BF16; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 16 bloques y 64 expertos por bloque, de los cuales se activan 8 por token. La cuantizacion se aplico sobre los pesos oficiales en BF16 con el metodo GPTQ (`block_size` 128, `dampening_frac` 0.01, `actorder` static) usando llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La calibracion utilizo 512 muestras con formato de chat del dataset mlabonne/open-perfectblend, de hasta 2.048 tokens cada una. Cada token de calibracion se paso por todos los expertos, de modo que los tokens que el router no enviaba a un experto contaban con peso 0,1 en las estadisticas de ese experto; el experto menos usado recibio unos 7.000 tokens enrutados. Se cuantizaron las 3.072 capas de expertos (96 % de los pesos de bloque) y se mantuvieron en BF16 las proyecciones de atencion (4 % de los pesos, 0,39 GB), los routers, embeddings, cabeza de salida, normas y activaciones. El autor justifica esta decision con mediciones: redondear solo la atencion a 4 bits produce una KL de 0,0616 en WikiText frente a 0,0760 al redondear solo los expertos, pese a representar solo el 4 % de los pesos.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat del modelo instruct base.
- Razonamiento y matematicas basicas: el checkpoint reporta 67,78 de exact match en GSM8K.
- Conocimiento general evaluado en MMLU (52,94 de accuracy).
- Ejecucion eficiente en vLLM mediante la ruta weight-only FP4 para los expertos, con atencion en BF16.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al ingles segun el campo `language` del modelo.

## Casos de uso

- Servicio de chat en produccion con vLLM: el checkpoint esta pensado para servirse con vLLM 0.34.0 o superior, donde ofrece entre 1,40x y 2,25x mas throughput que el BF16 segun concurrencia (1, 8 y 32 streams), lo que lo hace adecuado para endpoints conversacionales con presupuesto de GPU ajustado.
- Despliegue en GPU Blackwell con FP4 nativo: los expertos se ejecutan en la ruta weight-only FP4 de vLLM, aprovechando el soporte de NVFP4 de hardware con compute capability 12.0.
- Evaluacion de tecnicas de cuantizacion MoE: sirve como referencia reproducible para estudiar el impacto de cuantizar solo expertos frente a cuantizar todo el bloque, con metricas de KL, perplejidad y coincidencia de routing publicadas.
- Prototipado de asistentes en ingles con requisitos de memoria reducidos: el archivo de 4,58 GB frente a 13,84 GB en BF16 facilita cargar el modelo en entornos con VRAM limitada manteniendo la atencion en 16 bits.
- Tareas de generacion de texto general y respuesta a preguntas en ingles donde la perdida de 0,54 puntos en MMLU respecto a BF16 sea aceptable a cambio de velocidad y huella de memoria.
- Investigacion sobre enrutamiento de expertos: el autor publica que el 96,8 % de las elecciones de expertos coinciden con BF16, dato util para validar tecnicas de compresion que preserven el comportamiento del router.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) y comparaciones con el modelo BF16 de referencia:

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 53,48 | 52,94 | -0,54 | 597 perdidas, 521 ganadas, p = 0,025 |
| GSM8K offline (1.319 problemas) | 67,85 | 67,78 | -0,07 | 92 perdidas, 91 ganadas, p = 1,0 |
| GSM8K via API de completions de vLLM | 68,39 | 68,23 | -0,16 | 89 perdidas, 87 ganadas, p = 0,94 |
| Perplejidad WikiText-2 (65.536 tokens) | 11,33 | 11,60 | +0,27 | - |

Divergencia KL respecto a BF16:

| Texto | Tokens | KL media | Percentil 99 KL | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 65.536 | 0,074 | 0,62 | 87,9 % |
| Chat (ultrachat_200k, test_sft, 128 conversaciones) | 111.884 | 0,035 | 0,36 | 92,7 % |

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0), generaciones greedy de 256 tokens:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| Throughput, un stream | 1,00x | 1,40x |
| Throughput, 8 concurrentes | 1,00x | 2,11x |
| Throughput, 32 concurrentes | 1,00x | 2,25x |

El autor indica que los benchmarks usan las configuraciones por defecto de lm-evaluation-harness 0.4.13 sin plantilla de chat, y que la calibracion se hizo con una sola semilla.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 4,58 GB; el autor no publica una cifra de VRAM total en inferencia.
- GPU recomendadas: el autor midio sobre una GPU NVIDIA Blackwell (compute capability 12.0), necesaria para la ruta FP4 nativa de vLLM; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no hay datos publicados sobre ejecucion en GPUs consumer.
- Despliegue: vLLM 0.34.0 o superior es el motor recomendado. Cargar el checkpoint de la forma habitual en Transformers produce salidas incorrectas sin error, segun advierte el autor.
- Latencia y throughput: 1,40x con un stream, 2,11x con 8 concurrentes y 2,25x con 32 concurrentes frente a BF16 en la GPU Blackwell medida, con generaciones greedy fijas de 256 tokens; el autor advierte que variara en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (NVFP4A16 experts only) | MoE 16 bloques, 64 expertos, 8 activos; total no disponible | No disponible | MMLU 52,94; GSM8K 67,78; 4,58 GB | Apache 2.0 | Hugging Face (puretensor) |
| allenai/OLMoE-1B-7B-0125-Instruct (BF16) | Mismo modelo base | No disponible | MMLU 53,48; GSM8K 67,85; 13,84 GB | Apache 2.0 | Hugging Face (allenai) |
| Version totalmente cuantizada del mismo recipe (no publicada) | Mismo modelo base | No disponible | MMLU 52,78; GSM8K 67,63 offline / 67,17 servido; 4,19 GB | Apache 2.0 | No publicada |

No se dispone en la informacion proporcionada de comparaciones con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- Es un release de prueba del usuario puretensor, sin afiliacion ni respaldo de los autores de OLMoE.
- Cargar el checkpoint de la forma habitual en Transformers produce salidas incorrectas sin lanzar ningun error; debe usarse vLLM.
- Perdida de 0,54 puntos en MMLU respecto a BF16, estadisticamente significativa (p = 0,025); en GSM8K la diferencia esta dentro del ruido.
- La cuantizacion se calibro con una sola semilla y una unica extraccion de datos; no hay estimacion de varianza entre calibraciones.
- La medicion de KL en el conjunto de chat es optimista porque procede de la misma familia de dataset que parte de los datos de calibracion (filas distintas).
- Las cifras de throughput se midieron en una sola GPU Blackwell con generaciones greedy de 256 tokens y no son extrapolables a otro hardware.
- Solo soporta ingles; no hay datos sobre sesgos, alucinacion ni comportamiento en contextos largos.
- Licencia Apache 2.0, permisiva para uso comercial, pero al ser una cuantizacion de terceros conviene verificar la procedencia de los pesos antes de desplegarla en produccion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Paper OLMoE (arxiv:2406.08155): https://arxiv.org/abs/2406.08155
- Paper GPTQ (arxiv:2310.16795): https://arxiv.org/abs/2310.16795
- Paper NVFP4 (arxiv:2505.03804): https://arxiv.org/abs/2505.03804
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion KL en chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
