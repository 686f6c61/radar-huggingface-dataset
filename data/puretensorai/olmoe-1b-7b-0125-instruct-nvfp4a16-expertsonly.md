# PureTensorAI/OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly

## Resumen

OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly es una cuantizacion NVFP4 de 4 bits del modelo instruct allenai/OLMoE-1B-7B-0125-Instruct, publicada por PureTensorAI. El modelo base es un transformer de mezcla de expertos (MoE) con 16 bloques, 64 expertos por bloque y 8 activos por token, disenado para generacion de texto conversacional en ingles. La cuantizacion reduce el checkpoint de 13,84 GB (BF16) a 4,58 GB, manteniendo en BF16 la atencion, los routers, los embeddings, la cabeza de salida, las normas y todas las activaciones; solo las 3.072 capas de expertos (96 % del peso de los bloques) se almacenan en 4 bits.

La relevancia de esta ficha radica en que documenta una receta de cuantizacion selectiva con mediciones empiricas: el autor demuestra que cuantizar unicamente la atencion (4 % de los pesos) genera casi la mitad del error de cuantizacion total, por lo que dejar la atencion en 16 bits es una decision de compromiso eficaz entre tamano y calidad. El checkpoint se sirve con vLLM (ruta weight-only FP4 para expertos, atencion en BF16) y alcanza entre 1,40x y 2,25x de throughput frente a BF16 segun concurrencia.

Se trata de una publicacion de prueba, no afiliada ni avalada por los autores del modelo original. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE): 16 bloques, 64 expertos por bloque, 8 activos por token |
| Parametros totales | 1B activos / 7B totales (segun nomenclatura del modelo base; el recuento de parametros de esta ficha no esta verificado) |
| Parametros activos | 8 de 64 expertos por bloque (aproximadamente 1B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16: valores 4-bit E2M1, una escala FP8 E4M3 por grupo de 16, una escala FP32 por tensor; solo capas de expertos; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 16 bloques, 64 expertos por bloque y 8 expertos activos por token. La cuantizacion se aplico exclusivamente a las 3.072 capas de expertos (96 % del peso de los bloques), dejando en BF16 las proyecciones de atencion (4 % del peso de los bloques, lo que anade 0,39 GB), los routers de expertos, los embeddings de token, la cabeza de salida, todas las normas y todas las activaciones.

El metodo de cuantizacion es GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estatico. Para la calibracion se usaron 512 muestras con formato de chat de `mlabonne/open-perfectblend`, de hasta 2.048 tokens cada una. Cada token de calibracion se paso por todos los expertos: los tokens que el router no envio a un experto cuentan con peso 0,1 en las estadisticas de ese experto. El experto menos usado recibio aproximadamente 7.000 tokens enrutados. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La innovacion tecnica destacable es la cuantizacion selectiva con justificacion empirica: al redondear a 4 bits solo la atencion (sin calibracion), la divergencia KL en WikiText es 0,0616 y cambian el 4 % de las elecciones de expertos del router, aunque los routers no se tocan. Al redondear solo los expertos, la KL es 0,0760. Al redondear ambos, la KL sube a 0,1204. Es decir, el 4 % de los pesos causa casi la mitad del dano total, lo que motiva mantener la atencion en 16 bits. El autor tambien construyo una version totalmente cuantizada (atencion tambien a 4 bits, no publicada) que ocupa 4,19 GB frente a 4,58 GB, con KL de 0,106 / 0,053 (WikiText / chat) frente a 0,074 / 0,035 de este checkpoint, y throughput de 1,53x / 2,29x / 2,36x frente a 1,40x / 2,11x / 2,25x.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (etiquetas think no mencionadas en la informacion disponible).
- Razonamiento y matematicas basicas: GSM8K con 67,78 de exact match (flexible-extract) offline.
- Conocimiento general: MMLU con 52,94 de accuracy.
- Mezcla de expertos con enrutamiento disperso: 8 expertos activos de 64 por bloque.
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Servicio de chat en produccion con vLLM: el checkpoint esta pensado para servirse con vLLM 0.34.0 o superior, donde los expertos usan la ruta weight-only FP4 y la atencion corre en BF16. El throughput medido es de 1,40x a 2,25x frente a BF16 segun concurrencia (1, 8 y 32 streams), lo que lo hace adecuado para despliegues con multiples usuarios concurrentes.
- Despliegue en GPU consumer con VRAM limitada: al ocupar 4,58 GB de pesos, el modelo cabe en GPUs de 8 GB o mas con cuantizacion NVFP4, siempre que el hardware soporte FP4 (el autor lo probo en una GPU Blackwell con compute capability 12.0).
- Evaluacion de tecnicas de cuantizacion selectiva: el checkpoint sirve como referencia reproducible para estudiar el impacto de cuantizar expertos frente a atencion en arquitecturas MoE, con metricas de KL, perplejidad y acuerdo de enrutamiento documentadas.
- Prototipado de asistentes conversacionales en ingles: el modelo base esta ajustado para instrucciones y conversacion, adecuado para tareas de generacion de texto en entornos de investigacion o pruebas internas.
- Investigacion sobre enrutamiento MoE: el autor reporta que el 96,8 % de las elecciones de expertos coinciden con las del modelo BF16, lo que permite estudiar la estabilidad del router bajo cuantizacion.
- Pipeline de evaluacion comparativa: el checkpoint puede integrarse en lm-evaluation-harness 0.4.13 (configuraciones por defecto de `mmlu` y `gsm8k`, sin plantilla de chat) para validar degradacion de calidad en entornos propios.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index y model card), no verificados de forma independiente:

| Benchmark | BF16 (referencia) | Este checkpoint | Cambio | Prueba pareada |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 53,48 | 52,94 | -0,54 | 597 perdidas, 521 ganadas, p = 0,025 |
| GSM8K, offline (1.319 problemas, flexible-extract) | 67,85 | 67,78 | -0,07 | 92 perdidas, 91 ganadas, p = 1,0 |
| GSM8K via API de completions de vLLM | 68,39 | 68,23 | -0,16 | 89 perdidas, 87 ganadas, p = 0,94 |
| Perplejidad WikiText-2 (65.536 tokens) | 11,33 | 11,60 | +0,27 | - |

| Texto | Tokens | KL media | Percentil 99 KL | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 65.536 | 0,074 | 0,62 | 87,9 % |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 128 conversaciones) | 111.884 | 0,035 | 0,36 | 92,7 % |

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0), generaciones greedy fijas de 256 tokens:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API | 68,39 | 68,23 |
| Throughput, 1 stream | 1,00x | 1,40x |
| Throughput, 8 concurrentes | 1,00x | 2,11x |
| Throughput, 32 concurrentes | 1,00x | 2,25x |

Notas del autor: los benchmarks usan las configuraciones por defecto de lm-evaluation-harness 0.4.13 sin plantilla de chat; la prueba pareada es un test exacto de McNemar sobre correccion por pregunta; la KL se calculo sobre la distribucion completa del siguiente token, con teacher forcing y ventanas de 1.024 tokens; la fila de chat proviene de la misma familia de dataset que parte de los datos de calibracion (filas distintas), por lo que es favorable; se uso una sola extraccion de calibracion sin semillas repetidas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4,58 GB en disco; con overhead de activaciones y cache KV, el modelo cabe en GPUs de 8 GB o superiores en cuantizacion NVFP4, siempre que el hardware soporte FP4 (el autor lo probo en GPU Blackwell con compute capability 12.0).
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) para la ruta weight-only FP4 de vLLM; en hardware anterior a Blackwell la compatibilidad de NVFP4 no esta documentada en la informacion disponible.
- GPU consumer: el tamano de pesos (4,58 GB) permite teoricamente su ejecucion en GPUs consumer de 8 GB o mas, pero la informacion disponible no documenta pruebas en RTX 4090 ni en otras GPUs consumer.
- Opciones de despliegue: vLLM 0.34.0 o superior es el motor recomendado por el autor. El autor advierte explicitamente que cargar el checkpoint de la forma habitual en Transformers produce salidas incorrectas sin ningun error.
- Latencia y throughput: medidos en vLLM sobre GPU Blackwell con generaciones greedy de 256 tokens: 1,40x (1 stream), 2,11x (8 concurrentes) y 2,25x (32 concurrentes) frente a BF16. El autor indica que el throughput variara en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (NVFP4A16 ExpertsOnly) | 1B activos / 7B totales | no disponible | 52,94 | 67,78 (offline) / 68,23 (vLLM) | Apache 2.0 | Hugging Face, 4,58 GB |
| OLMoE-1B-7B-0125-Instruct (BF16) | 1B activos / 7B totales | no disponible | 53,48 | 67,85 (offline) / 68,39 (vLLM) | Apache 2.0 | Hugging Face, 13,84 GB |
| Version totalmente cuantizada (no publicada) | 1B activos / 7B totales | no disponible | 52,78 | 67,63 (offline) / 67,17 (servido) | Apache 2.0 | No publicada, 4,19 GB |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion de prueba: el autor indica explicitamente que es una release de test y que no esta afiliada ni avalada por los autores del modelo original.
- Carga incorrecta en Transformers: cargar el checkpoint de la forma habitual en Transformers produce salidas incorrectas sin ningun error; es obligatorio usar vLLM para un funcionamiento correcto.
- Degradacion en MMLU: la caida de 0,54 puntos frente a BF16 es pequena pero estadisticamente significativa (p = 0,025).
- Dependencia de hardware: la ruta FP4 de vLLM requiere hardware compatible (probado en Blackwell, compute capability 12.0); no hay datos de compatibilidad en generaciones anteriores.
- Solo ingles: el modelo declara unicamente el idioma ingles, sin soporte multilingue documentado.
- Riesgo de alucinacion: no se documenta informacion especifica sobre alucinacion en la model card; aplican las limitaciones generales de un modelo de 1B parametros activos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Calibracion con una sola extraccion: el autor advierte que se uso una unica extraccion de calibracion sin semillas repetidas, y que la metrica de KL en chat es favorable porque el dataset de chat comparte familia con parte de los datos de calibracion.
- Longitud de contexto no disponible: no se especifica la ventana de contexto en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y esta cuantizacion son trabajos distintos; verificar los terminos del modelo base si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/OLMoE-1B-7B-0125-Instruct-NVFP4A16-ExpertsOnly
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Paper OLMoE (arxiv:2406.08155): https://arxiv.org/abs/2406.08155
- Paper GPTQ (arxiv:2310.16795): https://arxiv.org/abs/2310.16795
- Paper NVFP4 (arxiv:2505.03804): https://arxiv.org/abs/2505.03804
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
