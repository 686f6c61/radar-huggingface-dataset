# Xylolabs/Qwen3-32B-NVFP4

## Resumen

Qwen3-32B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de punto flotante con escala de bloque) publicada por Xylolabs sobre el modelo base Qwen/Qwen3-32B. El modelo original es un transformer denso de 32.000 millones de parametros desarrollado por Alibaba Qwen, orientado a generacion de texto, razonamiento y codigo, con un contexto nativo de 32K que los archivos cuantizados mantienen.

La relevancia de esta ficha radica en que permite servir un modelo de 32B en reglas de memoria mucho mas ajustadas: los pesos NVFP4 ocupan 20,7 GB frente a los ~64 GB en BF16, y la cache de KV para una ventana de 32K consume 8,6 GB adicionales. Xylolabs reporta una divergencia KL media de 0,0399 frente a BF16 y una concordancia top-1 del 92,1%, cifras que la sitúan como una reduccion cercana al modelo original en distribucion de salida.

El modelo se distribuye en `safetensors` con el formato de cuantizacion de NVIDIA ModelOpt (`modelopt_fp4`) y se ha probado explicitamente con vLLM 0.35.0 sobre una NVIDIA H200. La licencia es Apache 2.0 y hereda todas las capacidades del Qwen3-32B original, incluidas las etiquetas think de modo razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B), cuantizado en NVFP4 con ModelOpt |
| Parametros totales | 32B (modelo base Qwen/Qwen3-32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (configurado como `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante con escalas de bloque); pesos en 4 bits, activaciones en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (5 shards, 20,7 GB totales) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-32B, un transformer de atencion completa con grupos de query (GQA), normalizacion RMSNorm y capas MLP con activacion SwiGLU. Sobre el Qwen3-32B original no se dan en la informacion proporcionada detalles del dataset de preentrenamiento (numero de tokens, composicion), ni de las fases de post-entrenamiento (RLHF/DPO), por lo que se remite a la model card del modelo base.

La innovacion propia de Xylolabs es la cuantizacion NVFP4: se utiliza el formato FP4 E2M1 con escalas de bloque de grano fino, calibrado con la herramienta ModelOpt de NVIDIA. Los pesos ocupan 20,7 GB y las activaciones se mantienen en BF16. La fusion de capas que realiza vLLM permite compartir una unica escala entre los tensores que se fusionan en tiempo de ejecucion, lo que reduce el error de cuantizacion. La version publicada el 2026-12-23 sustituyo los cinco shards para introducir esta correccion; cualquier copia anterior deberia descargarse de nuevo.

## Capacidades

- Generacion de texto en modo conversacional y completado, con control de longitud de contextos de hasta 32K tokens.
- Modo razonamiento con etiquetas think activables (heredado de Qwen3-32B).
- Generacion de codigo y matemáticas, con tool calling y function calling en formatos compatible OpenAI (tags `endpoints_compatible`).
- Multi-turno conversacional y agentes de varios pasos; el modelo base Qwen3-32B esta entrenado para seguir instrucciones y usar herramientas.
- Compatibilidad con vLLM y con TGI/transformers gracias a la libreria `transformers` y la cuantizacion `modelopt_fp4`.
- Multilenguaje: no disponible en la informacion de esta ficha; consúltese la model card de Qwen/Qwen3-32B.

## Casos de uso

- Atencion al cliente automatizada: ventana de 32K tokens para mantener conversaciones largas con historial completo y contexto de cuenta, sirviendo el modelo con vLLM en una unica GPU de 48 GB.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante el endpoint compatible OpenAI, con tool calling para invocar compiladores, linters y runners de tests en un bucle de agente.
- Razonamiento en agentes multi-paso: el modo think permite pasos de planificacion visibles y verificables en flujos de trabajo largos, con la reduccion de memoria de NVFP4 permitiendo mayor concurrencia que BF16.
- Asistentes de analisis de documentos largos: resumenes y preguntas sobre contratos, informes tecnicos o documentacion de hasta ~32K tokens, usando la ventana completa sin trocear.
- Busqueda aumentada (RAG) con contexto extenso: los 32K tokens permiten incrustar varios documentos recuperados y dialogar sobre ellos en una sola llamada.
- Despliegue economico de un 32B: el uso de NVFP4 permite ejecutar un 32B con un solo GPU de 48 GB (L40S, A6000, H200 en una porcion) en lugar de requerir dos tarjetas para BF16, útil en entornos on-premise con presupuesto restringido.
- Evaluacion de modelos cuantizados: como referencia publica de cuantizacion NVFP4 con metricas de divergencia KL frente a BF16, útil para ingenieros que comparan estrategias de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles son las metricas de fidelidad frente a BF16 publicadas por Xylolabs:

| Metrica | Xylolabs NVFP4 |
|---|---:|
| Mean KL | 0,0399 |
| WikiText-2 KL | 0,0550 |
| Chat KL | 0,0351 |
| Held-out KL | 0,0297 |
| Mean Top-1 | 92,1% |
| Tamano de pesos | 20,67 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,7 GB de pesos + 8,6 GB de cache KV para 32K de contexto = ~29,3 GB, mas los buffers de vLLM; Xylolabs recomienda planificar para una GPU de 48 GB.
- GPU recomendadas: NVIDIA H200 (configuracion probada con vLLM 0.35.0); solicitara una GPU con soporte NVFP4/FP4, series H100/H200/Blackwell o L40S en la misma generacion.
- Cabe en GPU de consumo: no disponible con garantia; el formato NVFP4 precisa soporte hardware de FP4 y los 20,7 GB de pesos mas cache KV superan el rango de las RTX 4090 (24 GB) para contextos largos. En RTX 4090 solo cabria con contexto reducido y sin garantia de soporte NVFP4 en vLLM.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --max-model-len 32768`; tambien con `transformers` (etiqueta `transformers` y `modelopt_fp4`) y compatible con TGI. Otras herramientas (llama.cpp, Ollama) no estan verificadas en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

Comando de arranque probado:

```bash
vllm serve Xylolabs/Qwen3-32B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-NVFP4 | 32B denso | 32K | NVFP4 (ModelOpt), safetensors | Apache 2.0 | Hugging Face, probado en vLLM 0.35.0 + H200 |
| Qwen/Qwen3-32B (BF16 original) | 32B denso | 32K | BF16 safetensors | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Qwen3-32B (FP8, AWQ, GPTQ, etc.) | 32B denso | 32K | Variable | Apache 2.0 | No verificadas en esta ficha; Xylolabs enlaza un BENCHMARKS.md con comparativas |

La diferencia principal entre Xylolabs NVFP4 y el modelo BF16 es la memoria: 20,7 GB frente a ~64 GB de pesos, con una perdida de fidelidad medida de Mean KL 0,0399 y top-1 del 92,1%. Que el resto de comparativas publicadas por Xylolabs esten en `BENCHMARKS.md` sin resultados numericos transcritos aqui; para esas alternativas indicar "no disponible".

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad: Mean KL 0,0399 y top-1 92,1% frente a BF16; en tareas sensibles al detalle numerico o al codigo, conviene validar antes de produccion.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion; no extrapolar rendimiento del Qwen3-32B BF16 sin verificar.
- Idiomas soportados no disponible en la informacion de esta ficha; remitirse al modelo base.
- Riesgo de alucinacion: propio de los modelos de lenguaje; el modo think no elimina el problema.
- Requiere GPU con soporte NVFP4 y version de vLLM compatible con `modelopt_fp4`; versiones anteriores de vLLM o GPUs sin FP4 pueden no cargar los pesos.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el aviso NOTICE debe mantenerse segun la licencia.
- El shard del 2026-12-23 reemplaza a los anteriores; descargar copias actualizadas si se trabaja con archivos mas antiguos.
- El alcance del recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de esa cifra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Run guide de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-32b-nvfp4/
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio de assets/referencia: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/NOTICE
