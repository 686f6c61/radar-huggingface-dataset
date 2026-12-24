# Xylolabs/Qwen2.5-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-32B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen2.5-32B-Instruct, desarrollada por Xylolabs. El modelo base, de 32 000 millones de parametros y arquitectura transformer densa, lo publica el equipo Qwen de Alibaba. Esta version reduce el peso de los pesos a 4 bits (NVFP4) manteniendo activaciones en 16 bits (A16), con el objetivo de desplegar un modelo de 32B en hardware con memoria limitada sin renunciar a una calidad cercana al BF16.

La cuantizacion se realizo con ModelOpt (W4A16_NVFP4), con `embed_tokens`, `lm_head` y layer norms en BF16. El repositorio ocupa 20,67 GB repartidos en 5 shards. La model card reporta una divergencia KL media de 0,03923 y una tasa de acierto top-1 del 93,34% frente al modelo BF16, lo que la posiciona como una alternativa relevante para servir Qwen2.5-32B en vLLM sobre GPU con soporte NVFP4.

El modelo conserva la ventana de contexto de 32 768 tokens configurada para la inferencia, la licencia Apache 2.0 del original y la finalidad conversacional de la familia Qwen2.5-Instruct. La relevancia actual radica en que permite servir un 32B en un unico nodo (la model card cita una NVIDIA DGX Spark) con una perdida de calidad medida y publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, Qwen2.5-32B-Instruct) |
| Parametros totales | 32B (heredados del modelo base; recuento de parametros sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (configurado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (`modelopt_fp4` en vLLM); embebidos, LM head y layer norms en BF16 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB) |
| Libreria | transformers, text-generation-inference, endpoints_compatible |
| Modelo base | Qwen/Qwen2.5-32B-Instruct (revision 5ede1c97bb) |
| Pipeline | text-generation |
| Descargas / likes | 433 descargas, 0 likes |
| Creado / actualizado | 2026-12-13 / 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-32B-Instruct es un transformer denso de 32B parametros con decodificacion autoregresiva, pre-entrenado por Alibaba y ajustado con instrucciones (SFT y alineamiento RL). Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento con ModelOpt en formato NVFP4 (pesos en FP4, activaciones en 16 bits, W4A16), manteniendo `embed_tokens`, `lm_head` y layer norms en BF16.

La innovacion tecnica desta­cable es la metodologia de evaluacion de la cuantizacion: la model card mide la divergencia KL y la concordancia top-1 contra BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, aplicando las mismas escalas que vLLM. La actualizacion del 23 de diciembre de 2026 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala. No se detallan datos de entrenamiento adicionales (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instructiva heredada de Qwen2.5-32B-Instruct.
- Razonamiento y resolucion de problemas en multiples pasos.
- Generacion y comprension de codigo.
- Matematicas y tareas cuantitativas (propiedades del modelo base; no hay benchmarks detallados en la info).
- Instrucciones en formato conversacional y multi-turno, con contexto de hasta 32 768 tokens en la configuracion de vLLM documentada.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5 es multilingue, pero no se detalla aqui).
- Modo de razonamiento extendido, vision o audio: no disponible para esta version segun los tags.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32 768 tokens de contexto, suficiente para incorporar historial de cliente y documentacion de soporte sin truncar.
- Generacion de codigo en produccion: se puede integrar en pipelines de desarrollo mediante vLLM, y el modelo base soporta tool calling, lo que permite conectar ejecutores de codigo o linters externos.
- Asistente interno de documentacion: desplegado en un solo nodo DGX Spark o GPU con soporte NVFP4, responde consultas sobre base de conocimiento de la empresa con la ventana de 32k.
- Analisis y resumen de documentos largos: 32 768 tokens permiten ingestas de informes, contratos o expedientes completos en una pasada.
- Agentes de multiples pasos: el formato instructivo y la capacidad de tool calling del base permiten construir flujos de agentes con llamadas a herramientas encadenadas.
- Traduccion y reescritura de contenido: generacion de texto de alta calidad para marketing y soporte multilingue (siempre que la evaluacion de idiomas no documentada se valide en el caso concreto).
- Prototipado y evaluacion de modelos: util para laboratorios que necesitan un 32B cuantizado con perdida medida (KL 0,03923) para comparar decisiones de despliegue frente a BF16.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tarea como MMLU o HumanEval).

| Metrica | NVFP4 (W4A16) |
|---|---|
| Tamano | 20,67 GB |
| WikiText-2 KL | 0,05132 |
| Chat KL | 0,05074 |
| Held-out KL | 0,01564 |
| Mean KL | 0,03923 |
| Concordancia top-1 | 93,34% |
| Respuestas correctas | 7/7 (BF16 7/7) |

| Servido en vLLM | Escalas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---|
| NVFP4, DGX Spark | weights only | 5,0 | 8,3 |
| BF16, DGX Spark | - | 4,6 | 8,3 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en NVFP4 ocupan 20,67 GB (5 shards), por lo que aproximadamente 21-24 GB de VRAM cubren los pesos; el margen adicional depende de la longitud de contexto y del batch.
- GPU recomendadas: NVIDIA DGX Spark (verificado en la model card con vLLM 0.35.0rc1.dev1031); GPUs NVIDIA con soporte de NVFP4 en vLLM (arquitecturas recientes de NVIDIA, entre ellas Blackwell/Hopper segun soporte de la version de vLLM).
- GPU de consumo: no hay confirmacion en la informacion proporcionada de que se ejecute en GPUs consumer; NVFP4 depende de soporte hardware y las GPUs consumer de NVIDIA actuales no lo garantizan.
- Despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`; la model card tambien enlaza el Model Zoo de Xylolabs. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-32B-Instruct-NVFP4 | 32B (base) | 32 768 | NVFP4 W4A16, 20,67 GB | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen2.5-32B-Instruct (BF16) | 32B | 32 768 (recomendado en base) | BF16 | Apache 2.0 | Hugging Face, vLLM, TGI |
| Qwen2.5-32B-Instruct en detalle | - | - | - | - | - |

No se dispone de otros modelos cuantizados comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida medible: KL media de 0,03923 y concordancia top-1 del 93,34% frente a BF16. Aunque el authorship la considera aceptable, no es identica al modelo original.
- Riesgo de alucinacion: como todo modelo generativo de 32B, puede producir contenido facturado incorrecto, especialmente en tareas sin verificacion.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base Qwen2.5 tiene sesgos de entrenamiento no detallados aqui.
- Idiomas soportados: no disponibles en la informacion proporcionada; hay que validar en el idioma objetivo antes de produccion.
- Soporte limitado de motores de inferencia: documentado para vLLM (`modelopt_fp4`) y TGI; llama.cpp/Ollama/GGUF no estan confirmados.
- Dependencia de hardware: NVFP4 requiere soporte especifico en la GPU y una version de vLLM reciente (0.35.0rc1.dev1031 en el ejemplo).
- El repositorio tiene pocas descargas (433) y 0 likes; la verificacion de calidad por la comunidad es limitada.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero debe revisarse el NOTICE y la licencia del modelo base.
- El recuento de parametros del repo esta sin verificar; no se debe inferir tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-32b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de herramientas Xylolabs (citado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
