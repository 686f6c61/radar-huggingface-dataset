# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. La cuantizacion cubre 224 proyecciones lineales del transformer y produce un repositorio de 6,0 GB, aproximadamente la mitad del peso en BF16 del modelo original. El objetivo es reducir el coste de memoria y de ancho de banda para servir el modelo en GPUs Blackwell o en aceleradores compatibles con FP4 como NVIDIA H200 o NVIDIA DGX Spark.

La relevancia de esta ficha radica en que el formato NVFP4 es un paso mas agresivo que las cuantizaciones INT8/INT4 habituales (GGUF, AWQ, GPTQ clasico) y viene acompanado de datos de fidelidad medidos frente a BF16: divergencia KL media de 0,03255 y una coincidencia top-1 del 91,67% sobre ventanas de 512 tokens. El modelo mantiene la licencia Llama 3.1 Community y esta pensado para despliegue con vLLM, no para inferencia en CPU.

Al tratarse de una cuantizacion del modelo base, hereda su arquitectura, contexto y capacidades de generacion de texto e instrucciones; la unica diferencia sustancial es la precision numerica de los pesos y la necesidad de hardware y software concretos para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en NVFP4 (W4A16) sobre 224 proyecciones lineales |
| Parametros totales | No disponible de forma verificada (modelo base de 8.000 millones; el recuento de este repositorio no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4, etiquetado como 8-bit / nvfp4 / modelopt; pesos en formato FP4 (W4A16) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors, compatible con transformers y vLLM (`--quantization modelopt_fp4`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-llama/Llama-3.1-8B-Instruct (revision `0e9e39f2`). El proceso consiste en convertir los pesos originales a numeros de 4 bits optimizados para NVIDIA FP4 (NVFP4) mediante ModelOpt, con escalas de peso compartidas en las capas que vLLM fusiona. El repositorio no incluye escalas de activacion: la cuantizacion se ha realizado como W4A16 (pesos a 4 bits, activaciones en BF16/FP16), no como W4A4, y la model card advierte que si se activan activaciones de 4 bits la perplejidad empeora.

El pipeline concreto fue "OBS/GPTQ" segun la propia model card: cuantizacion post-entrenamiento mediante observacion de activaciones y GPTQ. No hay entrenamiento adicional ni ajuste fino, por lo que las capacidades del modelo cuantizado son las del original Llama 3.1 8B Instruct, con la perdida de precision inherente.

Los datos de validacion publicados miden la divergencia KL y la coincidencia top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas de retencion (held-out) de 512 tokens. Con los pesos cuantizados servidos en vLLM, la perplejidad sobre WikiText-2 pasa de 11,3 (BF16) a 11,7 (NVFP4) y en held-out de 12,7 a 13,0 en NVIDIA H200; en DGX Spark los valores con NVFP4 son 11,6 y 13,0.

## Capacidades

- Generacion de texto y de respuestas conversacionales siguiendo instrucciones, heredadas del modelo base Llama 3.1 8B Instruct.
- Razonamiento, matematicas y codigo en la medida en que los soporta el modelo base de 8B (exprimir aqui el detalle no esta documentado en esta ficha).
- Capacidades multilingues del modelo base, aunque el autor no detalla el conjunto de idiomas.
- Integracion con servidores TGI y con endpoints compatibles con la API de OpenAI via vLLM.
- Formato compatible con transformers y con `vllm serve ... --quantization modelopt_fp4`.

No se mencionan en la informacion disponible capacidades de vision, audio, tool calling explicito ni agentes multi-paso para esta cuantizacion en concreto.

## Casos de uso

- Servicio de chat de bajo coste en produccion: se despliega con `vllm serve Xylolabs/Llama-3.1-8B-Instruct-NVFP4 --quantization modelopt_fp4` sobre una NVIDIA H200 o DGX Spark, ocupando 6,0 GB de pesos y liberando memoria para batches grandes o cache KV.
- Evaluacion comparativa de precision de cuantizaciones: uso como punto de referencia NVFP4 frente a BF16, GGUF Q4 y otras variantes, gracias a los datos de divergencia KL y top-1 ya publicados en el repositorio.
- Infraestructura con GPUs Blackwell: despliegue donde el soporte de FP4 es nativo y se busca el mayor throughput por vatio para un modelo de 8B.
- Prototipado de aplicaciones conversacionales de bajo presupuesto de VRAM: permitir multiples instancias del modelo (por ejemplo, varias copias para A/B testing de prompts) en una sola GPU.
- Serving compatible con OpenAI: exponer el modelo como endpoint chat completions para consumo desde aplicaciones backend o SDK estándar.
- Pruebas de reentrenamiento ligero (LoRA/QLoRA): el repositorio usa safetensors y transformers, por lo que puede cargarse en pipelines de ajuste, aunque el soporte de LoRA sobre NVFP4 no esta documentado y requiere verificacion.

## Benchmarks y rendimiento

Los datos de fidelidad publicados por el autor (comparacion frente a BF16 con las escalas que aplica vLLM):

| Metrica | NVFP4 (Xylolabs) | BF16 |
|---|---|---|
| Tamano del modelo | 6,03 GB | No disponible |
| Divergencia KL WikiText-2 | 0,03424 | 0 (referencia) |
| Divergencia KL chat | 0,03006 | 0 (referencia) |
| Divergencia KL held-out | 0,03335 | 0 (referencia) |
| Divergencia KL media | 0,03255 | 0 (referencia) |
| Coincidencia top-1 | 91,67% | 100% (referencia) |
| Respuestas correctas | 6/7 (BF16: 6/7) | 6/7 |
| Perplejidad WikiText-2 (H200) | 11,7 | 11,3 |
| Perplejidad WikiText-2 (DGX Spark) | 11,6 | 11,3 |
| Perplejidad held-out (H200) | 13,0 | 12,7 |
| Perplejidad held-out (DGX Spark) | 13,0 | 12,7 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,0 GB en safetensors; a eso hay que sumar cache KV y overhead del runtime. Con 512 tokens de contexto y batch pequeno, un presupuesto razonable es de 8 a 12 GB, aunque no se han publicado cifras de VRAM en inferencia.
- GPU recomendadas: NVIDIA H200 (verificado por el autor), NVIDIA DGX Spark (verificado por el autor) y, en general, GPUs Blackwell con soporte de FP4. La ejecucion con `--quantization modelopt_fp4` en vLLM 0.35.0 esta probada en H200.
- Cabe en GPUs consumer: no confirmado. El tamaño de pesos (6 GB) sugiere que podria caber en GPUs con 8 GB o mas, pero el kernel FP4 no esta documentado para Ampere/Ada (RTX 4090) en esta ficha; habria que validarlo. No hay soporte documentado de llama.cpp/Ollama para NVFP4.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; carga directa con transformers; TGI listado en tags; compatible con endpoints estilo OpenAI.
- Latencia y throughput: no disponible. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Peso |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-NVFP4 (Xylolabs) | ~8B (no verificado) | No disponible | Llama 3.1 Community | Hugging Face, vLLM | 6,03 GB (FP4) |
| Llama-3.1-8B-Instruct (Meta, BF16) | 8B | No disponible en esta ficha | Llama 3.1 Community | Hugging Face, amplio ecosistema | Safetensors BF16 (mayor que 6 GB) |
| Cuantizaciones GGUF (Q4/Q8) de Llama 3.1 8B | 8B | Depende del runner | Llama 3.1 Community | llama.cpp, Ollama, LM Studio | Tamanos variables, ejecutables en CPU |
| Cuantizaciones AWQ/GPTQ INT4 de Llama 3.1 8B | 8B | Depende del runner | Llama 3.1 Community | vLLM, TGI | Tamanos variables, sin soporte nativo FP4 |

La ventaja de este modelo es el uso de FP4 nativo en hardware Blackwell/Hopper con kernels optimizados en vLLM; la desventaja es la dependencia de hardware NVIDIA especifico y la falta de soporte en runtimes consumer como llama.cpp.

## Limitaciones y advertencias

- Es una cuantizacion W4A16: la perdida de precision, aunque pequena (KL media 0,03255), existe y puede acumularse en tareas largas o delicadas. La model card advierte que activar cuantizacion de activaciones a 4 bits degrada mas la perplejidad (12,2 y 13,8 en DGX Spark en lugar de 11,6 y 13,0).
- Riesgo de alucinacion: heredado del Llama 3.1 8B Instruct base; no hay mitigacion especifica en la cuantizacion.
- Licencia Llama 3.1 Community: uso comercial permitido bajo condiciones, con Acceptable Use Policy (archivo `USE_POLICY.md`) y requisito de mencion "Built with Llama"; conviene revisar las clausulas antes de produccion.
- El recuento de parametros y el tamano del modelo no estan verificados oficialmente; no se deben inferir cifras de VRAM a partir de ellos sin validacion.
- La ultima actualizacion (2026-12-22) reemplaza los pesos y elimina escalas de activacion; versiones anteriores del repositorio pueden ser incompatibles.
- Hardware requerido: no hay garantia de funcionamiento en GPUs sin soporte FP4 nativo (Ampere/Ada) ni en CPU.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas.
- No hay benchmarks de tareas de razonamiento, codigo o matematicas en la informacion disponible; no se debe asumir rendimiento superior al modelo base.

## Enlaces

- [Hugging Face: Xylolabs/Llama-3.1-8B-Instruct-NVFP4](https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4)
- [Modelo base: meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- [Guia de ejecucion en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-nvfp4/)
- [Repositorio vllm-project/vllm](https://github.com/vllm-project/vllm)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/accuracy-by-size.csv)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
