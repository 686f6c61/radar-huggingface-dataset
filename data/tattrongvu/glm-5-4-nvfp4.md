# tattrongvu/GLM-5.4-NVFP4

## Resumen

GLM-5.4-NVFP4 es una cuantizacion post-entrenamiento en NVFP4 del modelo GLM-5.4 de Z.ai, generada por el usuario tattrongvu a partir de los pesos BF16 originales (zai-org/GLM-5.4-BF16) mediante NVIDIA Model Optimizer 0.48.0. El objetivo es reducir el peso del checkpoint a 465,5 GB (434 GiB), aproximadamente 3,2 veces menos que la version BF16, manteniendo la calidad del release oficial MXFP8 de Z.ai.

El modelo es un transformer con mezcla de expertos (MoE) y mecanismo de atencion DSA (indexer de atencion dispersa), con capacidad de vision, razonamiento y uso de herramientas, y una capa de borrador MTP (EAGLE) conservada en BF16 para decodificacion especulativa. Esta orientado a GPUs NVIDIA Blackwell y a despliegue con SGLang, donde se ha validado frente a la version MXFP8 con resultados equivalentes o ligeramente superiores en tareas agenticas.

Es relevante ahora porque permite servir un modelo de gran escala con precision FP4 en los expertos enrutados manteniendo atencion, embeddings y cabezal en BF16, lo que reduce la huella de memoria sin degradar de forma significativa el rendimiento en tareas de contexto largo, razonamiento y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DSA y capa de borrador MTP (EAGLE); cuantizacion mixta NVFP4/FP8/BF16 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en el checkpoint; el ejemplo de despliegue usa 838.860 con `SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1` |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE enrutados), FP8 E4M3 W8A8 (MLP densa de las 3 primeras capas), BF16 (atencion, indexer DSA, expertos compartidos, router, loop gates, embeddings, lm_head, encoder de vision y capa MTP), KV cache FP8 E4M3 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | GLM-5.4 License (licencia "other", derivada de zai-org/GLM-5.4) |
| Formato de pesos | safetensors, compatible con transformers y con SGLang |
| Tamano del repositorio | 465,5 GB (434 GiB) |
| Modelo base | zai-org/GLM-5.4-BF16 |

## Arquitectura y entrenamiento

El checkpoint parte de GLM-5.4 en BF16 y aplica una cuantizacion mixta con NVIDIA Model Optimizer 0.48.0. Los expertos MoE enrutados se cuantizan a NVFP4 W4A4: pesos y activaciones en FP4 (formato E2M1), con bloques de 16 elementos, escalas FP8 (E4M3) y una escala por tensor en FP32. La MLP densa de las tres primeras capas se mantiene en FP8 E4M3 W8A8 con escalas por tensor. El resto de componentes criticos (atencion completa, indexer DSA, expertos compartidos, router, loop gates, embeddings, lm_head, encoder de vision y capa de borrador MTP) permanecen en BF16, y la KV cache se sirve en FP8 E4M3.

La calibracion se realizo con max calibration sobre 112 muestras de 8.192 tokens cada una (918.000 tokens en total), aplicando la plantilla de chat de GLM-5.4 con herramientas incluidas. Las muestras son de contexto largo, multilingues, de razonamiento y agenticas, procedentes de zai-org/LongAlign-10k (ingles y chino), nvidia/Nemotron-SFT-Multilingual-v1, nvidia/Nemotron-Post-Training-Dataset-v2 y nvidia/Nemotron-SFT-Agentic-v2. No se detalla informacion sobre datos de preentrenamiento, RLHF o DPO del modelo base en la informacion disponible. La decodificacion especulativa se soporta mediante la capa MTP (EAGLE) conservada en BF16 en la misma carpeta.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Soporte de function calling y tool calling, con parser de llamadas a herramientas `glm47` en SGLang.
- Modo de razonamiento con parser dedicado (`glm45`) para el formato de etiquetas think y respuesta.
- Capacidades agenticas y de razonamiento multi-paso, evaluadas con Terminal-Bench 4.1 y BFCL v4.
- Procesamiento de contexto largo, con ventana de 262.144 tokens en el checkpoint y hasta 838.860 en el ejemplo de despliegue.
- Vision: el checkpoint incluye encoder de vision en BF16 y el ejemplo de SGLang configura hasta 10 imagenes por peticion con un maximo de 2.048 tokens de imagen.
- Decodificacion especulativa con capa MTP (EAGLE) integrada para reducir latencia.
- Cuantizacion NVFP4 optimizada para GPUs NVIDIA Blackwell.

## Casos de uso

- Atencion al cliente multilingue: conversaciones multi-turno en ingles y chino con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentacion de producto sin truncar.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante function calling y el parser de herramientas de SGLang, con la capa MTP para reducir la latencia en generaciones largas.
- Agentes autonomos de terminal y automatizacion de operaciones: el modelo esta evaluado en Terminal-Bench 4.1 con tareas agenticas de dos horas, por lo que encaja en flujos donde el modelo ejecuta comandos y toma decisiones multi-paso.
- Analisis de documentos extensos: con 262.144 tokens de contexto y KV cache en FP8, se pueden procesar contratos, informes o bases de codigo completas en una sola pasada.
- Asistentes con vision: el encoder de vision en BF16 permite describir imagenes, extraer datos de capturas o diagramas y combinarlos con razonamiento textual.
- Razonamiento matematico y resolucion de problemas: los resultados en AIME 2026 (0,900) y GSM8K (0,972) lo hacen adecuado para tutoria automatizada o generacion de explicaciones paso a paso.
- Despliegue en clusters Blackwell con alta concurrencia: el ejemplo de SGLang con TP 8, cuatro grupos de data parallel de atencion y hasta 256 peticiones concurrentes sirve para cargas de produccion con muchos usuarios simultaneos.

## Benchmarks y rendimiento

Los resultados proceden de la model card y se obtuvieron sirviendo ambos checkpoints con la misma configuracion de SGLang en 8 x NVIDIA B200, con las mismas semillas y limites. Las puntuaciones van de 0 a 1.

| Benchmark | Muestras | GLM-5.4-NVFP4 (este modelo) | GLM-5.4 MXFP8 (Z.ai) |
|---|---|---|---|
| AIME 2026 | 30 problemas x 4 | 0,900 | 0,833 |
| AA-LCR (contexto largo) | 100 | 0,810 | 0,790 |
| BFCL v4 (function calling, subconjunto) | 170 | 0,665 | 0,659 |
| GSM8K | 1.319 | 0,972 | 0,978 |
| Terminal-Bench 4.1 (tasa media de exito) | 54 tareas | 47,8 % | 44,4 % |

La comparacion por muestra emparejada no encuentra diferencias significativas entre ambos checkpoints en ninguna tarea. En Terminal-Bench 4.1, la cifra de NVFP4 es la media de 5 intentos (rango de 40,7 % a 53,7 % por intento) y la de MXFP8 es la media de 2 intentos; la dispersion entre intentos es mayor que la diferencia, por lo que debe leerse como "al menos al mismo nivel".

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 465,5 GB (434 GiB) en disco; el ejemplo de despliegue usa un nodo con 8 x NVIDIA B200 en TP 8 y `--mem-fraction-static 0.82`.
- GPU recomendadas: NVIDIA B200 (Blackwell) para NVFP4 nativo; se requiere una build de SGLang con soporte para GLM-5.4.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, etc.) por el tamano del checkpoint y la necesidad de FP4 en Blackwell.
- Opciones de despliegue: SGLang es el motor documentado. No se mencionan vLLM, llama.cpp ni Ollama en la model card. La libreria es transformers, pero no se documenta un camino de despliegue con ella.
- Memoria de host: el ejemplo con `--hicache-size 160` reserva 160 GB de RAM por rank; en hosts con menos RAM hay que reducir ese valor o eliminar los flags `--hicache-*` y `--enable-hierarchical-cache`.
- Latencia y throughput: no se publican cifras de latencia o throughput; solo se indica que las pruebas se ejecutaron con decodificacion especulativa EAGLE (`--speculative-num-steps 4`, `--speculative-eagle-topk 1`, `--speculative-num-draft-tokens 5`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4 (este) | no disponible | 262.144 (838.860 en deploy) | Terminal-Bench 4.1: 47,8 %; AIME 2026: 0,900 | GLM-5.4 License | Hugging Face (tattrongvu/GLM-5.4-NVFP4) |
| GLM-5.4 MXFP8 (zai-org/GLM-5.4) | no disponible | no disponible | Terminal-Bench 4.1: 44,4 %; AIME 2026: 0,833 | GLM-5.4 License | Hugging Face (zai-org/GLM-5.4) |
| GLM-5.4-BF16 (zai-org/GLM-5.4-BF16) | no disponible | no disponible | no disponible | GLM-5.4 License | Hugging Face (zai-org/GLM-5.4-BF16) |
| GLM-5.4 (base, citado en el reporte) | no disponible | no disponible | no disponible | GLM-5.4 License | Hugging Face |

Otras alternativas de la misma categoria y tamano no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo es directamente eficiente en GPUs NVIDIA Blackwell; en hardware no Blackwell el checkpoint no esta pensado para ejecutarse con optimizaciones nativas.
- La calibracion incluye principalmente ingles y chino; el comportamiento en otros idiomas no esta verificado.
- La licencia GLM-5.4 License es una licencia "other" derivada de la del modelo base; hay que revisar el texto completo (LICENSE en el repositorio) antes de usar el modelo en produccion comercial, ya que las condiciones no se detallan en la model card.
- La cuantizacion W4A4 introduce riesgo de degradacion en tareas no representadas en el conjunto de calibracion; se recomienda validar sobre el dominio concreto antes de desplegar.
- Las diferencias observadas en los benchmarks no son estadisticamente significativas entre NVFP4 y MXFP8; en Terminal-Bench la dispersion entre intentos es mayor que la diferencia entre checkpoints.
- El ejemplo documentado requiere 8 x B200 y una build especifica de SGLang con soporte GLM-5.4; sin esa build el modelo no se sirve correctamente.
- No se publican datos de sesgos, alucinacion ni tasas de fallo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/GLM-5.4-NVFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Release MXFP8 de Z.ai: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Cookbook de SGLang para GLM-5.4: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Dataset LongAlign-10k: https://huggingface.co/datasets/zai-org/LongAlign-10k
- Dataset Nemotron-SFT-Multilingual-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Multilingual-v1
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset Nemotron-SFT-Agentic-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
- Informe tecnico GLM-5 (referencia arXiv): arxiv:2602.15763
