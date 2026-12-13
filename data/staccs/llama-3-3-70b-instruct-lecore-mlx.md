# staccs/Llama-3.3-70B-Instruct-lecore-mlx

## Resumen

`staccs/Llama-3.3-70B-Instruct-lecore-mlx` es una cuantizacion de 3 bits en formato MLX del modelo `meta-llama/Llama-3.3-70B-Instruct` de Meta, publicada por el usuario staccs. El objetivo es reducir el peso del modelo original (que en bf16 ocupa aproximadamente 141 GB) hasta unos 26,79 GB, de modo que pueda ejecutarse en Apple Silicon con memoria unificada de 36 GB o superior mediante la libreria `mlx-lm`. No es un modelo nuevo ni un fine-tuning: es una compresion con asignacion de bits por capa basada en la divergencia KL medida sobre un conjunto de calibracion.

La relevancia de esta ficha esta en que el autor documenta de forma inusualmente detallada el proceso de cuantizacion (seleccion de bits por tensor, perplexity sobre WikiText-2 y codigo Python, y una evaluacion parcial con lm-eval-harness) y, al mismo tiempo, incluye afirmaciones y artefactos que no estan verificados: un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado, referencias a "circuits" y a un "gate" de validacion que figura como pendiente. La model card retira explicitamente afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 embebidos en los pesos.

El modelo base es un transformer denso de 70.553.706.496 parametros con contexto nativo de 128.000 tokens y licencia Llama 3.3. Esta version cuantizada hereda esa licencia y declara unicamente el idioma ingles. La ficha debe leerse como lo que es: un artefacto de compresion con mediciones propias del autor, no como un modelo evaluado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), cuantizado en MLX affine |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta version; el modelo base declara 128.000 tokens |
| Tipos de cuantizacion | MLX 3-bit affine con grupo de 64; mezcla por capa de 2, 3, 4, 6 y 8 bits; embeddings a 4 bits, lm_head a 6 bits |
| Idiomas soportados | en (segun la model card) |
| Licencia | llama3.3 |
| Formato de pesos | safetensors (MLX), 6 shards, 26,79 GB en total |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.3 70B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Meta con datos mayoritariamente en ingles y sometido a un pipeline de ajuste supervisado y preferencia (RLHF/DPO). Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineamiento del modelo base; toda esa informacion pertenece a la model card original de Meta, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta version esta en el procedimiento de cuantizacion. Cada tensor lineal del decoder se cuantiza por separado a 2, 3 y 4 bits con grupo de 64 y se mide el dano como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion de 3.066 tokens de WikiText-2 de entrenamiento, 1.022 tokens de codigo Python y una sonda estructurada de prosa, codigo, SQL y Markdown. Partiendo de 4 bits en todas las capas, se aplica un descenso codicioso que rebaja bits donde el dano por byte ahorrado es menor, hasta encajar en el presupuesto de tamano. El histograma resultante de tensores lineales es `{'2': 274, '3': 195, '4': 90, '8': 1, '16': 0}`, con embeddings a 4 bits y lm_head a 6 bits. La conversion se hizo con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`chat_template.jinja` incluida en el repositorio).
- Razonamiento de proposito general y respuesta a instrucciones, heredados del modelo Instruct de Meta.
- Generacion de codigo, con perplexity medida especificamente sobre una porcion de codigo Python (4,9791 frente a 2,3760 en bf16).
- Matematicas basicas y de varios pasos, segun la evaluacion parcial de GSM8K reportada por el autor.
- Soporte de contexto largo: el modelo base admite 128.000 tokens; la model card de esta version no confirma el limite efectivo tras la cuantizacion.
- Capacidades multilingues: la model card declara solo ingles; no se documenta soporte de otros idiomas en esta version.
- Tool calling y function calling: no documentado en la informacion proporcionada para esta version.
- Modo thinking, vision o audio: no disponible.
- Ejecucion en Apple Silicon mediante `mlx-lm`; soporte de ROCm, MPS y otros backends anunciado como "coming" a traves de TensorFold, con PRs abiertos y sin que se haya generado ningun token desde esos checkpoints segun el propio autor.

## Casos de uso

- Prototipado local en Mac con 36 GB o mas: el modelo permite probar un 70B Instruct en un portatil Apple Silicon sin GPU dedicada, usando `mlx_lm.generate` con `--max-kv-size` ajustado. Es adecuado porque el peso cuantizado (26,79 GB) cabe en memoria unificada de 36 GB y en un Mac Studio de 128 GB.
- Generacion de codigo en local para desarrolladores con hardware Apple: la perplexity medida sobre codigo Python (4,9791) es la mitad que la de WikiText-2 (10,3008), lo que sugiere que la cuantizacion preserva relativamente bien ese dominio; util para autocompletado y explicacion de fragmentos sin enviar codigo a la nube.
- Asistente de documentacion tecnica y Markdown: la sonda de calibracion incluye prosa, SQL y Markdown, por lo que el artefacto esta optimizado para esos formatos; sirve para redactar y transformar documentacion en un flujo offline.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica perplexity y resultados parciales de lm-eval-harness sobre los pesos exactos enviados, lo que lo convierte en un punto de referencia util para quien investigue mezclas de bits por capa frente a la cuantizacion uniforme de MLX.
- Experimentacion con contextos medios (hasta 8.192 tokens segun el ejemplo de la model card): suficiente para resumir documentos, analizar ficheros de codigo largos o mantener conversaciones multi-turno acotadas.
- Inferencia de respaldo en estaciones de trabajo sin GPU NVIDIA: al no requerir CUDA, permite desplegar un 70B en entornos macOS donde vLLM o TGI no estan disponibles, aceptando el coste de latencia de MLX.

## Benchmarks y rendimiento

Perplexity medida por el autor sobre los pesos enviados, de-cuantizados a bf16 en GPU (secuencia 512; "bpw" = bits enteros mas 0,5 por escala y sesgo bf16 cada 64):

| Modelo | Tamano pesos (GB) | bpw | WikiText-2 ppl (32.704 tok) | Codigo Python ppl (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 5,4322 | 2,3760 |
| Este repositorio (mezcla leCore) | 26,79 | 3,038 | 10,3008 | 4,9791 |
| MLX 3-bit uniforme, grupo 64 | 30,87 | 3,500 | 9,4365 | 4,3447 |

Evaluacion con lm-eval-harness 0.4.9 sobre subconjuntos (MMLU 5-shot con las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot con los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat; el autor advierte de un ruido de muestreo de ±2 a ±4 puntos):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| Mezcla leCore (este repositorio) | 72,6 % | 82,0 % | 84,0 % |
| MLX 3-bit affine uniforme, grupo 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks independientes ni del modelo base en la informacion disponible. La comparacion con la cuantizacion uniforme simulada procede del propio autor y no ha sido replicada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 26,79 GB solo de pesos; el autor indica un total de 27,45 GiB incluyendo overhead. Para contexto de 8.192 tokens hay que sumar la cache KV, no cuantificada en esta publicacion.
- Caben en 36 GB de memoria unificada (Mac con M-series Pro/Max) y en 128 GB (Mac Studio, Strix Halo). No caben en 24 GB.
- En un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU: `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU recomendadas: no hay datos para CUDA; el artefacto esta pensado para Apple Silicon. El soporte de ROCm y MPS via TensorFold figura como pendiente y sin validar.
- Despliegue: `mlx-lm` es la unica via documentada y funcional (`mlx_lm.generate --model staccs/Llama-3.3-70B-Instruct-lecore-mlx`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio | 70,55 B | no confirmado (base: 128k) | MLX mixta 2-8 bits, 3,038 bpw | 26,79 GB | llama3.3 | Hugging Face, requiere `mlx-lm` |
| `meta-llama/Llama-3.3-70B-Instruct` | 70,55 B | 128.000 | bf16 | ~141 GB | llama3.3 | Hugging Face, repo con acceso restringido |
| MLX 3-bit uniforme del mismo base | 70,55 B | no disponible | MLX affine 3 bits, grupo 64 | 30,87 GB | llama3.3 | disponible como receta de `mlx_lm.convert` |
| Otros 70B cuantizados (GGUF Q4_K_M, AWQ, GPTQ) | 70,55 B | 128.000 | 4 bits | ~40 GB | llama3.3 | llama.cpp, vLLM, TGI |

La ventaja frente a la cuantizacion uniforme de MLX es el menor tamano (26,79 frente a 30,87 GB) y, segun el autor, una calidad muy superior en MMLU y GSM8K, aunque esa comparacion se hizo contra una simulacion. Frente a GGUF de 4 bits, esta version ocupa menos pero solo funciona en Apple Silicon y no tiene ecosistema de servidores.

## Limitaciones y advertencias

- La model card incluye afirmaciones no verificadas: un fichero `model-qwencoin-circuits.safetensors` sin manifiesto, referencias a "circuits mode" y a un "gate" de validacion cuyas dos filas (`stock-loader` y `base-identity`) figuran como pendientes por errores 403 al acceder al repo restringido de Meta. El propio autor retira afirmaciones anteriores sobre circuitos embebidos en los pesos.
- El estado de validacion es incompleto: no se ha confirmado la identidad del modelo base ni que los pesos carguen correctamente con el loader estandar.
- Los benchmarks son subconjuntos pequenos (570 preguntas de MMLU, 100 de GSM8K) con ruido declarado de ±2 a ±4 puntos; no sustituyen a una evaluacion completa.
- La perplexity de WikiText-2 empeora un 89 % respecto a bf16 (10,3008 frente a 5,4322), y la de codigo Python se duplica (4,9791 frente a 2,3760). La cuantizacion introduce degradacion medible.
- La comparacion con la cuantizacion uniforme simulada (24,2 % en MMLU, 0,0 % en GSM8K) es tan extrema que deberia tratarse con cautela hasta que sea replicada de forma independiente.
- Solo se declara ingles; no hay evidencia de comportamiento multilingue en esta version.
- La licencia llama3.3 impone restricciones de uso comercial y requiere aceptar los terminos de Meta; al derivar de un repo con acceso restringido, el cumplimiento recae en el usuario.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta cuantizacion; deben asumirse los del modelo base.
- El soporte fuera de Apple Silicon (ROCm, MPS) esta anunciado pero no validado; no se ha generado ningun token desde esos checkpoints segun el autor.
- El repositorio tiene muy poca traccion (655 descargas, 1 like) y no hay senales de mantenimiento independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- PRs de TensorFold para ROCm, MLX y MPS: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Libreria de inferencia MLX: https://github.com/ml-explore/mlx-lm
- Paper de referencia de Llama 3 (no citado en la model card): no disponible en la informacion proporcionada.
