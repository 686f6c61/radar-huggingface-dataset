# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx

## Resumen

DeepSeek-R1-Distill-Llama-70B-lecore-mlx es una cuantizacion de precision mixta en formato MLX del modelo DeepSeek-R1-Distill-Llama-70B, publicado por el usuario staccs dentro de su flota QwenCoin. El modelo base lo desarrollo DeepSeek a partir de Llama-3.3-70B-Instruct y lo entreno por destilacion del razonamiento de DeepSeek-R1. Esta version no reentrena nada: solo reduce el peso de los pesos mediante una asignacion por capa de anchos de bit (2, 3 o 4 bits) elegida por medicion de dano en la distribucion de siguiente token.

El interes practico esta en el compromiso entre tamano y calidad. Frente a una cuantizacion MLX afine de 3 bits uniforme (30,87 GB, 3,500 bpw), esta mezcla ocupa 26,77 GB con 3,033 bpw y conserva mucha mas fidelidad: perplejidad de 14,13 frente a 155,23 en WikiText-2 y 69,8 % en MMLU 5-shot frente al 25,3 % de la cuantizacion uniforme simulada. Es, por tanto, una opcion para ejecutar un modelo de 70.553.706.496 parametros en Apple Silicon de 36 GB o mas.

La relevancia es acotada pero clara: permite correr un modelo de razonamiento de 70B en un Mac de gama alta con mlx-lm, algo que la cuantizacion uniforme de 3 bits degrada hasta la inutilidad. La contrapartida es que solo funciona en MLX sobre Apple Silicon, el soporte para ROCm/MPS esta en pull requests abiertas y no se ha generado ni un token desde esos cargadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.3-70B-Instruct destilado, cuantizado en MLX) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | configurado para 8.192 tokens en el calculo de KV; longitud nativa del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX afine de precision mixta: 2, 3 y 4 bits por tensor lineal, grupo 64; embeddings 4 bits, lm_head 6 bits (histograma: 251 tensores a 2 bits, 205 a 3 bits, 102 a 4 bits, 2 a 16 bits) |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT (base DeepSeek) con aplicacion adicional de Llama 3.3 Community License Agreement |
| Formato de pesos | safetensors MLX (5 shards, 26,77 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Llama, en concreto Llama-3.3-70B-Instruct afinado por DeepSeek mediante destilacion del razonamiento de DeepSeek-R1. Esta publicacion no modifica la arquitectura ni reentrena pesos: aplica cuantizacion post-entrenamiento con `mlx_lm.convert` y un `quant_predicate` por capa.

La innovacion esta en el metodo de asignacion de bits, denominado leCore Unicron `requantize`. Cada tensor lineal del decoder se cuantiza de forma aislada a 2, 3 y 4 bits (MLX afine, grupo 64 durante la medicion) y se mide el dano como divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion: 3.066 tokens de train de WikiText-2, 1.022 tokens de codigo Python y una sonda estructurada con prosa, codigo, SQL y markdown. Despues se parte de 4 bits en todas las capas y se aplica un descenso codicioso: en cada paso se elige la degradacion con menor dano medido por byte ahorrado hasta que el tamano predicho encaja en el presupuesto. No hay RLHF, DPO ni ajuste adicional en esta publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base destilado de DeepSeek-R1.
- Razonamiento con cadena de pensamiento: el base usa etiquetas think para el modo de razonamiento, aunque la cuantizacion no altera el comportamiento funcional.
- Codigo y matematicas: el modelo base esta destilado especificamente para tareas de razonamiento logico y resolucion de problemas.
- Soporte de plantilla de chat incluida (`chat_template.jinja`) para formateo conversacional.
- Capacidades multilingues limitadas segun la model card: solo se declara ingles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Razonamiento local en Mac de gama alta: ejecutar tareas de razonamiento matematico y logico con un modelo de 70B en un Apple Silicon de 36 GB o mas usando mlx-lm, aprovechando que la mezcla de 3,033 bpw evita el colapso de calidad de la cuantizacion uniforme.
- Asistencia de codigo en estacion de trabajo: el modelo mantiene perplejidad de 6,90 en codigo Python (frente a 3,85 en bf16), suficiente para autocompletado y explicacion de fragmentos en un entorno de desarrollo local sin GPU dedicada.
- Prototipado de pipelines de razonamiento: validar flujos que requieran cadenas de pensamiento largas antes de desplegar en infraestructura mayor, con la ventaja de que el modelo cabe en memoria unificada de un solo equipo.
- Analisis de documentos con contexto medio: con 8.192 tokens de ventana y KV en fp16 de 2,50 GiB, sirve para resumir y extraer informacion de articulos o informes tecnicos de longitud moderada.
- Investigacion sobre cuantizacion: el repo documenta el metodo de asignacion de bits y las mediciones de perplejidad, por lo que es util como referencia reproducible para estudiar el impacto de la precision mixta en modelos de 70B.
- Evaluacion comparativa de formatos: junto con las builds GGUF y hrr del mismo autor, permite comparar el mismo modelo base en distintos motores de inferencia sobre el mismo hardware Apple.

## Benchmarks y rendimiento

Resultados medidos sobre los pesos enviados, dequantizados a bf16 en GPU, con lm-eval-harness 0.4.9. MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con ruido de muestreo de aproximadamente ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|---|
| bf16 referencia | no disponible | no disponible | no disponible | 8,2625 | 3,8528 |
| leCore mix (este repo) | 69,8 % | 83,0 % | 86,0 % | 14,1309 | 6,8978 |
| MLX 3-bit uniforme, grupo 64 | 25,3 % (simulado) | 0,0 % (simulado) | 0,0 % (simulado) | 155,2344 | 11,5845 |

## Requisitos de hardware

- Pesos: 26,77 GB en 5 shards safetensors; 24,94 GiB segun el indice de la flota.
- VRAM total estimada con KV en fp16 a 8.192 tokens: 27,44 GiB (2,50 GiB de KV, sin contar el estado de atencion lineal).
- No cabe en GPU de 24 GB. Cabe en 36 GB (con ajuste del limite de memoria cableada de GPU) y en un Strix Halo de 128 GB con pool HIP medido de 107,87 GiB.
- En Mac de 36 GB puede ser necesario elevar el limite con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Despliegue: mlx-lm sobre Apple Silicon mediante `mlx_lm.generate`. TensorFold para ROCm, MLX y MPS esta en pull requests abiertas y no se ha validado ninguna generacion con esos cargadores.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Calidad medida | Licencia |
|---|---|---|---|---|---|
| Este repo (lecore-mlx) | 70,55B | 8.192 configurado | MLX safetensors, 26,77 GB | MMLU 69,8 %, GSM8K 83,0 % | MIT + Llama 3.3 Community |
| DeepSeek-R1-Distill-Llama-70B-lecore-GGUF | 70,55B | no disponible | GGUF, 69,71 GB | no disponible | MIT + Llama 3.3 Community |
| DeepSeek-R1-Distill-Llama-70B-lecore-hrr | 70,55B | no disponible | gated-HRR, 23,9 KB (gates) | no disponible | MIT + Llama 3.3 Community |
| DeepSeek-R1-Distill-Llama-70B (base bf16) | 70,55B | no disponible | safetensors bf16 | perplejidad WikiText-2 8,2625 | MIT + Llama 3.3 Community |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La perplejidad en WikiText-2 sube de 8,26 (bf16) a 14,13, y en codigo Python de 3,85 a 6,90: hay degradacion medible frente al modelo sin cuantizar.
- Los benchmarks se ejecutaron sobre subconjuntos pequenos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido de ±2 a 4 puntos; no son comparables directamente con cifras de conjuntos completos.
- El autor advierte que la perplejidad de contexto corto no captura toda la calidad y recomienda validar las salidas en el caso de uso propio.
- Riesgo de alucinacion inherente al modelo base destilado, no cuantificado en esta publicacion.
- La licencia combina MIT con la Llama 3.3 Community License Agreement y su Acceptable Use Policy; el uso comercial esta sujeto a ambas.
- Solo ejecutable en MLX sobre Apple Silicon; los cargadores TensorFold para ROCm y MPS siguen en pull requests sin validacion.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y el modo circuits figura como pendiente.
- No se han documentado capacidades de tool calling ni de agentes; conviene no asumirlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Build GGUF: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF
- Build HRR: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-hrr
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Flota QwenCoin: https://github.com/staccDOTsol/qwencoin
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
