# Xylolabs/Speed-2-Decider-NVFP4

## Resumen

Speed-2-Decider-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, ModelOpt, block size 16) del modelo Speed-2-Decider de sKT-Ai-Labs, publicada por Xylolabs. El modelo original es un Mixture-of-Experts (MoE) ligero entrenado desde cero para toma de decisiones tipadas: dado un estado y un conjunto de opciones, selecciona la opcion optima junto con probabilidades calibradas. La cuantizacion convierte los pesos del modelo base de la clase `Speed2CausalLM` al layout estandar `MixtralForCausalLM` para poder servirse en vLLM.

La relevancia de esta ficha radica en que es un caso de cuantizacion agresiva (4 bits en pesos, 16 bits en activaciones) de un modelo especializado, con metricas de fidelidad frente a BF16 publicadas por el autor. El repo ocupa 0,6 GB y el archivo cuantizado pesa 0,625 GB. No es un modelo de proposito general: el propio autor advierte que ni esta version ni el BF16 responden preguntas generales como la capital de un pais, y que su perplejidad sobre texto ordinario es alta incluso en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), layout `MixtralForCausalLM` (convertido desde `Speed2CausalLM`) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se debe inferir el tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt, block size 16); pesos de expertos cuantizados, embeddings, atencion y routers sin cuantizar; embedding y `lm_head` comparten matriz |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tambien GGUF y MLX 8/6/4/3-bit en repos separados |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts ligero entrenado desde cero para decisiones tipadas. Esta version cuantizada mantiene la estructura MoE pero reemplaza la implementacion original `Speed2CausalLM` por el layout estandar de Mixtral, de modo que puede cargarse con `MixtralForCausalLM` en transformers y servirse en vLLM con el backend `modelopt_fp4`. Solo los expertos estan cuantizados a FP4; las capas de embeddings, atencion y routers permanecen en precision original, y el embedding y la cabeza de salida comparten una unica matriz, igual que en el modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base indica que fue entrenado especificamente para decisiones tipadas, lo que explica que su perplejidad sobre texto general sea alta. La cuantizacion se realizo con ModelOpt en formato NVFP4 con block size 16 y escalas de peso compartidas entre capas que vLLM fusiona; el archivo no incluye escalas de activacion.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, selecciona la opcion optima.
- Probabilidades calibradas sobre las opciones candidatas mediante normalizacion de log-probabilidades (la model card incluye una funcion `decide` de referencia).
- Generacion de texto condicionada al formato de prompt `### User:` / `### Assistant:` con bloque `Options:`.
- No soporta, segun el autor, preguntas de conocimiento general (por ejemplo, capitales de paises).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de decisiones binarias en backend: el modelo recibe un estado textual y opciones como `true: yes` / `false: no`, y devuelve la opcion con probabilidad calibrada; es adecuado porque fue entrenado especificamente para ese formato y la model card incluye la funcion de normalizacion.
- Clasificacion de solicitudes de reembolso o incidencias: con un estado que describa el caso y opciones etiquetadas, el modelo selecciona la accion; su tamano de 0,625 GB permite desplegarlo en hardware modesto.
- Filtrado previo en pipelines de atencion al cliente: usar el modelo como clasificador rapido de la siguiente accion antes de invocar un LLM mayor, aprovechando su baja huella de memoria.
- Control de flujos deterministas con opciones acotadas: en lugar de generar texto libre, se le presentan opciones cerradas y se consume la etiqueta elegida, reduciendo el riesgo de salidas no parseables.
- Evaluacion de politicas de negocio en entornos de simulacion: el modelo puede puntuar opciones candidatas con probabilidades y servir como componente de un sistema de decision mas amplio.
- Despliegue en vLLM sobre NVIDIA DGX Spark: la model card documenta el arranque con `vllm serve Xylolabs/Speed-2-Decider-NVFP4 --quantization modelopt_fp4 --gpu-memory-utilization 0.8`, pensado para entornos donde CPU y GPU comparten memoria.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 publicados en la model card (ventanas de 512 tokens; 80 de WikiText-2, 39 de chat y 40 held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0.625 GB | 0.03104 | 0.02728 | 0.01907 | 0.02580 | 87.57% |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Version | Escalas | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 489.7 | 2026.8 |
| BF16 | - | 485.5 | 2000.3 |

Con activaciones tambien en 4 bits, la perplejidad en DGX Spark fue de 496.8 y 2128.6, y la coincidencia con BF16 bajo a 154 de 180 preguntas de decision (frente a 161 de 180 con solo pesos en 4 bits). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 0,625 GB, por lo que cabe holgadamente en cualquier GPU consumer; la model card no publica una cifra de VRAM total con overhead.
- GPU recomendadas: la model card valida el arranque en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, dado el tamano del archivo, aunque no hay validacion publicada en tarjetas consumer concretas.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (documentado); transformers con `MixtralForCausalLM`; formatos alternativos GGUF y MLX 8/6/4/3-bit en repos separados de Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-NVFP4 | no disponible | no disponible | Mean KL 0.02580, Top-1 87.57% frente a BF16 | Apache 2.0 | Hugging Face, vLLM |
| sKT-Ai-Labs/Speed-2-Decider (BF16) | no disponible | no disponible | Referencia de fidelidad | no disponible en la informacion | Hugging Face |
| Xylolabs/Speed-2-Decider-GGUF | no disponible | no disponible | no disponible | Apache 2.0 (segun repo NVFP4) | Hugging Face |
| Xylolabs/Speed-2-Decider-MLX-8bit | no disponible | no disponible | no disponible | Apache 2.0 (segun repo NVFP4) | Hugging Face |

No se dispone de datos de modelos comparables de la misma categoria (decisores MoE especializados) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: el autor indica explicitamente que ni esta version ni el BF16 responden preguntas generales como la capital de un pais.
- Perplejidad alta sobre texto ordinario incluso en BF16 (485.5 en WikiText-2), lo que refleja su entrenamiento especifico para decisiones.
- La cuantizacion introduce degradacion: Top-1 del 87.57% frente a BF16 y coincidencia en 161 de 180 preguntas de decision; con activaciones en 4 bits baja a 154 de 180.
- El formato NVFP4 requiere soporte de `modelopt_fp4` en vLLM; no es portable a backends sin ese backend de cuantizacion.
- Los pesos fueron reemplazados el 2026-12-22 para compartir escala entre capas que vLLM fusiona y eliminar escalas de activacion; versiones anteriores del archivo pueden comportarse distinto.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright (Jiyong Youn / Xylolabs Inc.) y el archivo NOTICE.
- Idiomas soportados: no disponibles; no hay garantia de comportamiento multilingue.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Guia de despliegue: https://modelzoo.xylolabs.com/m/speed-2-decider-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets/scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks brutos y CSV: BENCHMARKS.md y accuracy-by-size.csv en el repo de Hugging Face
