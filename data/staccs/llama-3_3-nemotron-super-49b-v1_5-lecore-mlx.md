# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx

## Resumen

Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx es una cuantizacion de precision mixta en formato MLX del modelo nvidia/Llama-3_3-Nemotron-Super-49B-v1_5, publicada por el usuario staccs. No es un modelo nuevo: solo se han cuantizado los pesos, sin reentrenamiento, y el objetivo es reducir el espacio en disco y la memoria necesaria para ejecutar un modelo de casi 50 000 millones de parametros en hardware Apple Silicon. El resultado pesa 19,49 GB y se ejecuta con la libreria mlx-lm.

La innovacion principal es el metodo de asignacion de bits por capa, denominado leCore Unicron requantize. En lugar de aplicar una receta fija, cada tensor lineal del decodificador se cuantiza de forma aislada a 2, 3 y 4 bits, se mide el dano en la distribucion de siguiente token mediante la divergencia KL frente a fp16, y despues los bits se asignan de forma codiciosa minimizando el dano por byte ahorrado. El histograma final combina 149 tensores a 2 bits, 226 a 3 bits, 59 a 4 bits y 2 a 8 bits, con embeddings a 4 bits y lm_head a 6 bits.

El modelo base es un transformer denso de la familia Nemotron, derivado de Llama-3.3-70B-Instruct y ajustado por NVIDIA con busqueda de arquitectura neuronal (nemotron-nas). Esta version cuantizada esta pensada para desarrolladores que quieran ejecutar un modelo de razonamiento y generacion de texto de gama alta en un Mac con memoria unificada de 32 GB o mas, a costa de una perdida de calidad medible en perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nemotron-nas), derivado de Llama-3.3-70B-Instruct |
| Parametros totales | 49 867 145 216 (49,87 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea max-kv-size 8192) |
| Tipos de cuantizacion | MLX affine de precision mixta, grupo 64; 2, 3, 4 y 8 bits por tensor lineal; embeddings 4 bits; lm_head 6 bits |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other (NVIDIA Open Model License + Llama 3.3 Community License Agreement) |
| Formato de pesos | safetensors (4 shards, 19,49 GB), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso de tipo nemotron-nas, una variante de Llama-3.3-70B-Instruct en la que NVIDIA aplico busqueda de arquitectura para reducir el numero de parametros manteniendo el rendimiento. El repositorio incluye ficheros de modelado especificos (modeling_decilm.py, transformers_4_44_2__modeling_outputs.py, transformers_4_44_2__cache_utils.py, transformers_4_44_2__modeling_rope_utils.py) que indican que el modelo requiere soporte especifico de nemotron-nas en mlx-lm y que emplea decodificacion con atencion RoPE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

El proceso de cuantizacion, en cambio, esta documentado con detalle. Cada tensor lineal del decodificador se cuantizo de forma independiente con MLX affine y grupo 64 a 2, 3 y 4 bits, y el dano se midio como la divergencia KL entre la distribucion fp16 y la cuantizada sobre una mezcla de calibracion de 3066 tokens de WikiText-2 de entrenamiento, 1022 tokens de codigo Python y una sonda estructurada de prosa, codigo, SQL y markdown. La asignacion de bits se hizo de forma codiciosa partiendo de 4 bits en todas las capas y aplicando repetidamente la degradacion con menor dano medido por byte ahorrado hasta ajustar el presupuesto de tamano. La conversion final se realizo con mlx_lm.convert y un quant_predicate por capa.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat propia del modelo base.
- Razonamiento de un solo turno y multi-turno, heredado del ajuste instructivo de Llama-3.3-70B-Instruct.
- Generacion de codigo y comprension de lenguajes de programacion, con perplejidad medida especificamente sobre codigo Python.
- Uso en pipelines de evaluacion tipo lm-eval-harness, incluida la tarea MMLU en modo 5-shot.
- Soporte de inferencia local en Apple Silicon mediante mlx-lm, con API compatible con OpenAI a traves de las herramientas del ecosistema qwencoin.
- Capacidad de ejecucion en vLLM y SGLang en formato safetensors, segun la model card.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: un desarrollador con un Mac de 36 GB de memoria unificada puede ejecutar un modelo de 49,87 B parametros en 19,49 GB de pesos, lo que permite iterar sobre prompts y plantillas sin depender de una GPU en la nube.
- Evaluacion de calidad de cuantizacion: el repositorio incluye perplejidad medida sobre WikiText-2 y codigo Python, de modo que sirve como banco de pruebas para comparar recetas de cuantizacion antes de desplegar en produccion.
- Generacion de codigo asistida en local: la perplejidad sobre codigo Python (7,82 frente a 5,07 en bf16) sugiere que el modelo conserva bastante calidad en ese dominio, adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo sin conexion.
- Razonamiento y respuesta a preguntas en ingles: con un MMLU 5-shot del 72,1 % en subconjunto, puede emplearse para tareas de clasificacion, extraccion y respuesta breve en ingles dentro de herramientas internas.
- Servicio de inferencia con vLLM o SGLang: al publicarse en safetensors, puede desplegarse en un servidor con GPU y servir peticiones mediante API compatible con OpenAI, con un footprint de pesos de aproximadamente 18,16 GiB.
- Educacion e investigacion: util para estudiar el impacto de la cuantizacion de precision mixta por capa en modelos grandes, ya que el autor documenta el histograma de bits y la metodologia de seleccion.
- Experimentacion con el ecosistema qwencoin y Leanify: la model card ofrece comandos para verificar circuitos en los pesos (qwencoin doctor) y para lanzar el modelo con una sola orden (uvx qwencoin run), lo que facilita pruebas reproducibles.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y fueron medidos sobre los pesos publicados, de cuantizados a bf16 en GPU. La perplejidad se calculo con secuencia de 512 tokens; bpw significa bits enteros mas 0,5 por la escala y el sesgo bf16 por grupo de 64.

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl (32 704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 13,0182 | 5,0725 |
| Este repositorio (leCore Unicron mix) | 19,49 | 3,127 | 37,3530 | 7,8224 |
| MLX 3-bit estandar, grupo 64 | 21,82 | 3,500 | 40,7840 | 30,7323 |
| Receta MLX mixed_2_6 estandar | 19,72 | 3,164 | 95,8463 | 14,1513 |

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repositorio) | 72,1 % | no disponible | no disponible |

El MMLU se evaluo con lm-eval-harness 0.4.9 sobre las primeras 10 preguntas de cada una de las 57 materias, por lo que el autor advierte de un ruido de muestreo de aproximadamente ±2 a 4 puntos. No se ejecutaron benchmarks de tareas posteriores (GSM8K u otros) sobre estos pesos.

## Requisitos de hardware

- Espacio en disco: 19,49 GB de pesos cuantizados en 4 shards safetensors; el repositorio completo ocupa 22,6 GB.
- Memoria minima indicada por el autor: 25 GiB de RAM o VRAM para el formato safetensors con vLLM, SGLang o Transformers.
- Apple Silicon: funciona con mlx-lm; en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU con sudo sysctl iogpu.wired_limit_mb=30000.
- GPU dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada; el footprint de 18,16 GiB de pesos en safetensors cabe en GPUs consumer con 24 GB de VRAM, aunque no hay confirmacion del autor.
- Opciones de despliegue: mlx-lm (Apple Silicon), vLLM, SGLang y Transformers para safetensors; el ecosistema qwencoin ofrece un comando de arranque con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe una build GGUF para llama.cpp de 49,94 GB y una build de puertas gated-HRR de 3,3 MB, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (leCore MLX) | 49,87 B | no disponible | safetensors MLX, 19,49 GB | NVIDIA Open Model License + Llama 3.3 | Hugging Face, 474 descargas |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 (base) | 49,87 B | no disponible | safetensors bf16 | NVIDIA Open Model License + Llama 3.3 | Hugging Face, oficial de NVIDIA |
| MLX 3-bit estandar del mismo base | 49,87 B | no disponible | MLX, 21,82 GB | heredada del base | receta generica de mlx-lm |
| Receta MLX mixed_2_6 del mismo base | 49,87 B | no disponible | MLX, 19,72 GB | heredada del base | receta generica de mlx-lm |

La comparativa relevante es frente a las recetas de cuantizacion estandar de mlx-lm sobre el mismo modelo base: este repositorio obtiene menor perplejidad en WikiText-2 (37,35 frente a 40,78 y 95,85) y en codigo Python (7,82 frente a 30,73 y 14,15) con un tamano similar o inferior. No se dispone de datos para comparar con otros modelos de 50 B de otras familias.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad medible: la perplejidad en WikiText-2 pasa de 13,02 en bf16 a 37,35, casi el triple, aunque el autor senala que la perplejidad de contexto corto no refleja toda la calidad.
- Solo se realizo cuantizacion; no hay reentrenamiento ni ajuste fino, por lo que los sesgos y limitaciones del modelo base se heredan intactos.
- El modelo esta documentado solo para ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La licencia es "other" y combina la NVIDIA Open Model License con la Llama 3.3 Community License Agreement; el uso comercial esta sujeto a ambas, y el texto completo no se reproduce en la informacion disponible, por lo que conviene revisarlo antes de desplegar.
- El repositorio incluye codigo personalizado (custom_code) y ficheros de modelado especificos de nemotron-nas, lo que exige versiones compatibles de mlx-lm o Transformers y puede romper con actualizaciones.
- La model card incluye comandos de arranque y verificacion del ecosistema qwencoin; deben tratarse como material del autor y revisarse antes de ejecutarlos en entornos de produccion.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como en cualquier modelo generativo, se recomienda validacion humana en aplicaciones criticas.
- El MMLU reportado es un subconjunto de 10 preguntas por materia, con ruido de ±2 a 4 puntos, por lo que no debe compararse directamente con resultados de MMLU completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Build GGUF: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Build gated-HRR: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- Demo en navegador: https://aichat.fyi/?model=staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Plugin de navegador: https://aichat.fyi/buzz?model=staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Script de arranque: https://aichat.fyi/run.sh
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
