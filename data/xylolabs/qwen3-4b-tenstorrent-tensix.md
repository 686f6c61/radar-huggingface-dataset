# Xylolabs/Qwen3-4B-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen3-4B de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura NPU). La publica Xylolabs, que mantiene el repositorio de herramientas tensix-bfp-gptq con el que se generan los pesos. El objetivo no es un modelo nuevo, sino empaquetar los pesos del Qwen3-4B original en formatos de coma flotante por bloques (block floating point) nativos del hardware Tenstorrent: bfloat4_b y bfloat8_b, gestionados por la libreria ttnn y la pila tt-metal.

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con 4.000 millones de parametros y soporte de modo de razonamiento (etiquetas think) propio de la familia Qwen3. La relevancia de esta ficha esta en que permite ejecutar un modelo generativo de 4B en NPUs Tenstorrent con un coste de memoria muy reducido: la variante bfp4 ocupa 2,822 GB empaquetados frente a los 8,04 GB del BF16, con una degradacion medida de KL de 0,0711 y una coincidencia top-1 del 89,30 % respecto al modelo en BF16.

El repositorio agrupa tres formatos en carpetas independientes (bfp4, bfp4-mlp y bfp8), cada una con su propio LICENSE y NOTICE, e incluye scripts de empaquetado y verificacion (pack_tensix.py y verify_grid.py) para comprobar la integridad de los pesos sobre el dispositivo. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados para Tenstorrent Tensix |
| Parametros totales | 4.000 millones (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), BF16 para el resto de tensores; GPTQ con busqueda de exponente por bloque |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json), carpetas bfp4/, bfp4-mlp/, bfp8/; scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parametros con atención estándar y modo de razonamiento opcional. Esta distribucion no reentrena el modelo: parte del checkpoint Qwen/Qwen3-4B y aplica cuantizacion post-entrenamiento sobre las proyecciones de atención y MLP. La tecnica es block floating point (BFP), un formato en el que cada bloque de valores comparte un exponente y cada elemento conserva una mantisa de pocos bits (4 u 8). El repositorio usa GPTQ junto con una busqueda del exponente por bloque para minimizar el error de reconstruccion, y en la variante bfp4-mlp combina GPTQ en MLP con redondeo al mas cercano en atencion.

Los formatos se organizan por carpeta y el archivo quant4.json detalla el formato de cada proyeccion. La evaluacion de calidad se hizo sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, comparando la divergencia KL y la coincidencia top-1 frente al modelo BF16. Como referencia, el autor incluye una cuantizacion Q4_K_M generada con llama.cpp v0.9.0 sin importance matrix, con sha256 documentado. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados del modelo base.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) de la familia Qwen3.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del Qwen3-4B original.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn (bfloat4_b y bfloat8_b) y sobre GPU/CPU mediante transformers en BF16.
- Verificacion de integridad de pesos empaquetados con verify_grid.py y round-trip opcional con --device.
- Capacidades de tool calling y agentes: no documentadas en la informacion proporcionada para esta distribucion.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar las carpetas bfp4 o bfp8 en un acelerador Tensix para servir generacion de texto con un consumo de memoria de 2,8 a 4,6 GB empaquetados, muy por debajo del BF16.
- Prototipado en hardware de bajo consumo: usar bfp4 (2,822 GB) en entornos con DRAM limitada en la NPU, aceptando la perdida de calidad medida (top-1 del 89,30 %).
- Evaluacion de cuantizacion: comparar bfp4, bfp4-mlp y bfp8 frente a BF16 y Q4_K_M usando las metricas KL y top-1 ya publicadas para decidir el equilibrio precision/memoria.
- Verificacion de pipelines de cuantizacion: ejecutar pack_tensix.py y verify_grid.py para validar que los pesos empaquetados se reconstruyen correctamente en el dispositivo antes de pasar a produccion.
- Generacion de texto en ingles con transformers: cargar la carpeta bfp4 con AutoModelForCausalLM en dtype bfloat16 y device_map auto para pruebas rapidas en GPU sin necesidad de hardware Tenstorrent.
- Razonamiento y asistencia tecnica: aprovechar el modo de pensamiento del Qwen3-4B para tareas de analisis paso a paso, con la salvedad de que la calidad se reduce en las variantes de 4 bits.
- Benchmarking de hardware: medir latencia y throughput de un modelo de 4B en Tensix frente a alternativas en GPU, usando las tres carpetas como niveles de precision.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo BF16 publicadas por el autor (16.240 posiciones, ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Top-1 (%) |
|---|---|---|---|
| bfp4/ | 2,822 | 0,0711 | 89,30 |
| bfp4-mlp/ | 3,294 | 0,0513 | 90,78 |
| bfp8/ | 4,639 | 0,00120 | 98,63 |
| BF16 (Qwen/Qwen3-4B) | 8,04 | 0 | 100 |
| Q4_K_M (llama.cpp) | 2,497 | 0,06581 | 89,61 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 2,822 GB (bfp4), 3,294 GB (bfp4-mlp), 4,639 GB (bfp8) empaquetados; 8,04 GB en BF16.
- Hardware objetivo: NPUs Tenstorrent Tensix con la pila tt-metal y ttnn; el ejemplo de la model card usa ttnn.open_device y memoria DRAM del dispositivo.
- GPU consumer: al cargarse en transformers con dtype bfloat16, el modelo requiere aproximadamente 8 GB de VRAM, por lo que cabe en GPUs de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4090) para la ruta BF16.
- Opciones de despliegue: ttnn sobre Tensix para los formatos BFP; transformers para BF16; llama.cpp es viable solo con la cuantizacion Q4_K_M de referencia, no con las carpetas BFP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia |
|---|---|---|---|---|
| Qwen3-4B-Tenstorrent-Tensix (bfp4) | 4B | no disponible | BFP4, 2,822 GB, top-1 89,30 % | Apache 2.0 |
| Qwen/Qwen3-4B (BF16) | 4B | no disponible | BF16, 8,04 GB, top-1 100 % | Apache 2.0 |
| Qwen3-4B Q4_K_M (llama.cpp) | 4B | no disponible | Q4_K_M, 2,497 GB, top-1 89,61 % | Apache 2.0 |
| Qwen3-4B-Tenstorrent-Tensix (bfp8) | 4B | no disponible | BFP8, 4,639 GB, top-1 98,63 % | Apache 2.0 |

Las alternativas comparadas son variantes del mismo modelo base con distinta cuantizacion; no se dispone de datos de otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: bfp4 baja al 89,30 % de top-1 y KL de 0,0711; bfp4-mlp mejora a 90,78 %; solo bfp8 se acerca al BF16 (98,63 %).
- Dependencia de hardware: los formatos BFP4/BFP8 solo son utilizables en NPUs Tenstorrent Tensix con ttnn; en GPU deben cargarse en BF16, lo que anula el ahorro de memoria.
- Idiomas: la evaluacion cubre solo ingles y coreano; no hay datos de rendimiento en castellano ni de la lista completa de idiomas soportados.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B, no evaluado en esta distribucion.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Contexto: la longitud de contexto no se especifica en la model card; conviene consultar la del Qwen3-4B original antes de usarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero cada carpeta lleva su propio LICENSE y NOTICE y debe respetarse la atribucion de las herramientas de Xylolabs.
- Trazabilidad: el repositorio se creo el 2026-11-29 y no registra descargas ni likes; conviene validar los pesos con verify_grid.py antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Version v0.1.0 de las herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
