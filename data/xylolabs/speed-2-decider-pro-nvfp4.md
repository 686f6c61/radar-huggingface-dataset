# Xylolabs/Speed-2-Decider-Pro-NVFP4

## Resumen

Speed-2-Decider-Pro-NVFP4 es una version cuantizada en NVFP4 (W4A16, formato ModelOpt, block size 16) del modelo sKT-Ai-Labs/Speed-2-Decider-Pro, publicada por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) ligero entrenado desde cero por sKT-Ai-Labs para un proposito muy concreto: tomar decisiones tipadas. Dado un estado y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima junto con probabilidades calibradas, en lugar de mantener una conversacion generica.

La relevancia de esta ficha radica en que el modelo no es un asistente generalista: la propia model card advierte de que ni la version BF16 ni esta cuantizacion responden a preguntas generales como la capital de un pais, y que su perplejidad sobre texto ordinario es alta por diseno. Su utilidad esta en pipelines de decision automatizada con opciones acotadas y probabilidades interpretables.

Esta build de Xylolabs convierte el layout `Speed2CausalLM` al layout estandar `MixtralForCausalLM` para poder servirse en vLLM con el backend `modelopt_fp4`, y publica metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre ventanas de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, layout `MixtralForCausalLM` |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks se evaluaron con ventanas de 512 tokens) |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt, block size 16); tambien disponibles GGUF, MLX 8-bit, 6-bit, 4-bit y 3-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0.6 GB; el archivo NVFP4 declarado ocupa 0.625 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. En esta build, Xylolabs convierte el modelo desde `Speed2CausalLM` al layout estandar `MixtralForCausalLM` para compatibilidad con vLLM. La cuantizacion aplica unicamente a los expertos: los embeddings, la atencion y los routers permanecen sin cuantizar. El modelo original mantiene matrices separadas para el input embedding y el `lm_head`, con 5.967 de sus 262.162 filas ligeramente distintas; esta build usa la matriz `lm_head` para ambas.

La cuantizacion se realizo en formato NVFP4 (W4A16) con ModelOpt y block size 16, redondeando solo los pesos. Segun la model card, una actualizacion del 22 de diciembre de 2026 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala y el archivo no contenga escalas de activacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Seleccion de opciones tipadas: dado un estado y una lista `Options:` con etiquetas y descripciones, elige la opcion optima.
- Probabilidades calibradas: la model card incluye una funcion `decide()` que normaliza probabilidades sobre todas las opciones candidatas, replicando el setup de evaluacion.
- Generacion de texto restringida al formato de decision (`### User:` / `### Assistant:`).
- No soporta tool calling, function calling ni razonamiento multi-paso: no hay evidencia en la informacion disponible.
- No se documentan capacidades multilingues, vision, audio ni modo de pensamiento.
- El modelo no responde a preguntas de conocimiento general; su proposito es exclusivamente la decision entre opciones acotadas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado del ticket y un conjunto de opciones (por ejemplo, `true: reembolsar` / `false: no reembolsar`) y devuelve la opcion con probabilidad calibrada, lo que permite fijar umbrales de confianza y escalar a revision humana los casos dudosos.
- Aprobacion o rechazo de reembolsos: tal como aparece en el ejemplo de la model card, se le pasa la instruccion y el estado del caso con opciones booleanas, y la probabilidad resultante puede usarse como score de riesgo en un flujo de backoffice.
- Clasificacion de intenciones con opciones etiquetadas: en lugar de un clasificador tradicional, se enumeran las intenciones candidatas como opciones y se usa la distribucion normalizada como salida multiclase, aprovechando la calibracion.
- Decisiones de moderacion con umbral: se plantean opciones como `allow`, `review` o `block` y se usa la probabilidad de cada una para decidir automaticamente o derivar a revision.
- Politicas de negocio deterministas: el modelo encaja en puntos de decision donde las reglas son discretas y acotadas (por ejemplo, aplicar descuento o no), y su acuerdo del 87,27% top-1 con BF16 permite sustituir la version de mayor precision en entornos con VRAM limitada.
- Evaluacion de agentes con arboles de decision: se integra como nodo de decision en pipelines donde cada paso requiere elegir entre alternativas explicitas, con la ventaja de que el archivo NVFP4 ocupa 0,625 GB y cabe en GPUs de consumo.

## Benchmarks y rendimiento

Metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0.625 GB | 0.03052 | 0.02821 | 0.01950 | 0.02608 | 87.27% |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Escalas | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 485.3 | 2044.3 |
| BF16 | - | 481.7 | 2014.4 |

La model card indica que, con activaciones de 4 bits ademas de pesos de 4 bits, la perplejidad en DGX Spark fue de 491.0 y 2125.2, y el acuerdo con BF16 bajo a 165 de 180 preguntas de decision. Con esta build W4A16, el acuerdo con BF16 fue de 170 de 180 preguntas de decision en vLLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo NVFP4 ocupa 0.625 GB, por lo que el peso en memoria es inferior a 1 GB; la model card no detalla el consumo total incluyendo KV cache.
- GPU recomendadas: la model card solo documenta ejecucion en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev499.
- GPU de consumo: por el tamano del archivo (0.625 GB) es razonable esperar que quepa en GPUs de consumo, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --gpu-memory-utilization 0.8`; existen builds GGUF y MLX (8, 6, 4 y 3 bits) en repos separados para otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-Pro-NVFP4 | no disponible | no disponible | Top-1 87,27% vs BF16; KL medio 0,02608 | Apache 2.0 | Hugging Face (NVFP4) |
| sKT-Ai-Labs/Speed-2-Decider-Pro (BF16) | no disponible | no disponible | Referencia de comparacion | Apache 2.0 (segun esta build) | Hugging Face |
| Xylolabs/Speed-2-Decider-Pro-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/Speed-2-Decider-Pro-MLX-8bit/6bit/4bit/3bit | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para decisiones y no responde a preguntas generales; la model card lo advierte explicitamente con el ejemplo de la capital de un pais.
- La perplejidad sobre texto ordinario es alta incluso en BF16 (481,7 en WikiText-2), lo que refleja su especializacion y no un fallo de la cuantizacion.
- La cuantizacion W4A16 introduce una divergencia media KL de 0,02608 y un acuerdo top-1 del 87,27% frente a BF16; con activaciones de 4 bits el acuerdo baja a 165 de 180 preguntas.
- Esta build usa la matriz `lm_head` tambien como input embedding, lo que difiere ligeramente del modelo original en 5.967 de 262.162 filas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del formato de decision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a sKT-Ai-Labs y esta build a Xylolabs; conviene verificar condiciones del modelo base antes de producción.
- No se documentan limites de contexto ni latencias, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4/blob/main/accuracy-by-size.csv
