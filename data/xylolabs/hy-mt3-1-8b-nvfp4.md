# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una version cuantizada a NVFP4 (W4A16) del modelo tencent/Hy-MT3-1.8B, un modelo denso de generacion de texto de 1.800 millones de parametros con arquitectura `hunyuan_v1_dense`. La cuantizacion la ha realizado Xylolabs mediante ModelOpt con GPTQ/OBS en grupos de 16 pesos, fijando una revision concreta del modelo base (`3e6f986e50bc`) y compartiendo escalas FP4 globales entre proyecciones fusionadas por vLLM.

El modelo ocupa 1,36 GB en disco (el repositorio completo pesa 1,4 GB), frente a los pesos BF16 del modelo original, lo que permite desplegarlo en una unica GPU de consumo o en nodos como la NVIDIA DGX Spark con memoria compartida CPU/GPU. Segun la model card, la cuantizacion mantiene una perplejidad de 23,7 en WikiText-2 frente a 22,7 del BF16 y un 88,17% de acuerdos top-1, con un KL medio de 0,05724.

Es relevante porque demuestra que la cuantizacion FP4 de nueva generacion (NVFP4, con escalas de bloque cada 16 pesos) ya es utilizable en inferencia real con vLLM (`--quantization modelopt_fp4`) sin degradacion severa, y ofrece una ruta de despliegue directa para entornos con poca VRAM o GPU de baja capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan v1 dense (transformer denso, `hunyuan_v1_dense`) |
| Parametros totales | 1.8B (segun identificador del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (valor configurado en el ejemplo de vLLM; no confirmado en la model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits de peso, 16 bits de activacion), grupos de 16 pesos, escalas FP4 globales compartidas entre proyecciones fusionadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de la revision fijada del modelo base) |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo denso `tencent/Hy-MT3-1.8B` (familia Hunyuan, arquitectura `hunyuan_v1_dense`). La cuantizacion usa ModelOpt en modo NVFP4 W4A16: pesos en FP4 agrupados de 16 en 16 con GPTQ/OBS para compensar el error de redondeo, y activaciones en BF16. Las proyecciones que vLLM fusiona comparten escalas FP4 globales, lo que permite ejecutar el modelo cutilizando kernels FP4 nativos sin reinterpretar escalas por proyeccion.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card de Xylolabs no incluye informacion de entrenamiento adicional; se limita a documentar la metodologia de cuantizacion y las metricas de fidelidad frente al BF16.

## Capacidades

- Generacion de texto conversacional en modo `text-generation`.
- Soporte de cuantizacion FP4 con aceleracion hardware via vLLM (`modelopt_fp4`).
- Ejecucion en memoria reducida: 1,36 GB de pesos frente a los ~3,6 GB de BF16.
- Fidelidad alta frente al modelo base: 88,17% de acuerdos top-1 y KL medio de 0,05724 en los bloques evaluados.
- Capacidades de tool calling, agentes, razonamiento multi-paso, codigo o matematicas: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no se especifican).
- Capacidades de vision o audio: no disponibles (el tag es text-generation).

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: los 1,36 GB de pesos permiten ejecutar el modelo en tarjetas de 8 GB o menos con margen para el contexto y los buffers de vLLM.
- Inferencia en edge o nodos compactos como NVIDIA DGX Spark: el modelo arranca con `--gpu-memory-utilization 0.8` dejando memoria a la CPU compartida, segun la guia oficial.
- Servicio de generacion de texto de bajo coste en produccion: al reducir a ~1/3 el espacio de pesos, se puede aumentar el numero de replicas por GPU o el tamano de lote.
- Prototipado rapido con transformers: el checkpoint es compatible con la libreria transformers, lo que permite cargarlo en scripts de evaluacion sin infraestructura de servidores.
- Evaluacion comparativa de cuantizacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten reproducir la curva de fidelidad frente a BF16 y usar el modelo como referencia en estudios de cuantizacion.
- Aplicaciones de chat o asistencia conversacional con requisitos de contexto medio: la configuracion de ejemplo en vLLM usa `--max-model-len 32768`, adecuada para conversaciones multi-turno largas.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente al modelo BF16 (KL y acuerdo top-1 sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out de 512 tokens, posiciones 256-510):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,36 GB | 0,04649 | 0,04612 | 0,07913 | 0,05724 | 88,17% |

Perplejidad servida en vLLM:

| Version | GPU | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | solo pesos | 23,7 | 11,3 |
| BF16 | NVIDIA H200 | - | 22,7 | 10,8 |
| Xylolabs NVFP4 | NVIDIA DGX Spark | solo pesos | 23,6 | 11,2 |
| BF16 | NVIDIA DGX Spark | - | 22,7 | 10,8 |

Adicionalmente, con activaciones de 4 bits (no solo pesos), la perplejidad en DGX Spark sube a 25,8 y 12,5 frente a 23,6 y 11,2.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB solo para pesos en NVFP4; el total depende del contexto y de los buffers de vLLM. La configuracion oficial usa `--gpu-memory-utilization 0.8`.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark aparecen en las mediciones oficiales; cualquier GPU con soporte NVFP4 (Blackwell o posterior) es la via natural para los kernels `modelopt_fp4`.
- Cabe en consumer GPU: por tamano de pesos si, pero el soporte NVFP4 en consumer depende del hardware; en GPUs sin soporte FP4 habria que recurrir a otras cuantizaciones del modelo base.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Hy-MT3-1.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`) probado en vLLM 0.35.0rc1.dev499; transformers para carga directa. Otros motores (llama.cpp, Ollama, TGI) no estan documentados en la model card.
- Latencia y throughput: no disponibles.
- Memoria: 1,36 GB de pesos en disco; el repositorio completo pesa 1,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1.8B (denso) | No confirmado (32768 en ejemplo vLLM) | NVFP4 W4A16, safetensors | Apache 2.0 | Hugging Face, vLLM |
| tencent/Hy-MT3-1.8B (BF16) | 1.8B (denso) | No disponible | BF16, safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo modelo base | 1.8B (denso) | No disponible | No disponible | Apache 2.0 | No disponible |
| Alternativas de ~1-2B en FP4 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: perplejidad 23,7 frente a 22,7 en BF16 en WikiText-2 y 11,3 frente a 10,8 en held-out; con activaciones de 4 bits la degradacion aumenta notablemente (25,8 y 12,5).
- El checkpoint fija una revision concreta del modelo base (`3e6f986e50bc`); cambios posteriores en `tencent/Hy-MT3-1.8B` no se reflejan en esta cuantizacion.
- El soporte NVFP4 requiere hardware compatible (H200, DGX Spark y GPUs con soporte FP4); en otras GPUs el checkpoint no sera ejecutable con los kernels `modelopt_fp4`.
- El modelo base es de 1.800 millones de parametros, por lo que su capacidad de razonamiento complejo, codigo o conocimiento factual sera limitada en comparacion con modelos mayores; no se aportan benchmarks de tareas.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con atribucion; las noticias incluidas en el repositorio acreditan al modelo upstream y a Xylolabs.
- Se recomienda no usar el modelo para tareas criticas sin evaluacion propia, dado que no hay benchmarks de tareas publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B (revision fijada: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d)
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Benchmarks raw: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio del modelo.
