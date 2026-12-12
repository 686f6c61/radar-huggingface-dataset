# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tensix-BFP8 es una cuantizacion del modelo Qwen2.5-14B de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura transformer decoder-only del original, con 14.770.033.664 parametros, pero almacena los pesos de atencion y MLP en formato block-floating-point bfloat8_b (BFP8) para aprovechar las unidades matriciales de los chips Tensix. El repositorio incluye tambien una variante BFP4 (bfloat4_b en gate/up del MLP) y copias empaquetadas en tiles Tensix.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: demuestra como llevar un LLM de 14B a hardware no-GPU con perdida de calidad controlada. El autor reporta una divergencia KL media frente a BF16 de 0.00178 para BFP8 y 0.08835 para BFP4, medidas sobre 8.184 posiciones de texto en ingles y coreano. Es un modelo base (no instruction-tuned), por lo que su uso principal es continuacion de texto y como punto de partida para fine-tuning o evaluacion de cuantizacion.

El contexto original de Qwen2.5-14B es de 32.768 tokens (ampliable a 131.072 con YaRN), aunque la model card de esta cuantizacion no lo especifica explicitamente. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5-14B soporta 32.768 tokens, ampliable a 131.072 con YaRN) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP), BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atencion y down), bf16 para el resto |
| Idiomas soportados | en (segun la model card; el base Qwen2.5 soporta multiples idiomas, incluido espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp8/`, `bfp4/`) y tiles Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`) |
| Tamano del repo | 82,2 GB |
| Tamano empaquetado BFP8 | 17,154 GB (17,161 GB en tiles) |
| Tamano empaquetado BFP4 | 13,756 GB (13,764 GB en tiles) |
| Precisión KL media vs BF16 | 0.00178 (BFP8), 0.08835 (BFP4) |
| Libreria | transformers, ttnn, tensix-runner |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-14B original: un transformer decoder-only con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU en el MLP y sesgos en las proyecciones QKV. No hay cambios estructurales; la intervencion de Xylolabs es exclusivamente de cuantizacion post-entrenamiento (PTQ) mediante block-floating-point, un esquema en el que cada bloque de valores comparte un exponente y los elementos se almacenan como mantisas de 8 o 4 bits. Esto encaja con el formato nativo bfloat8_b/bfloat4_b de los Tensix, que operan sobre tiles de 32x32.

El proceso de cuantizacion se describe en el repositorio `tensix-bfp-gptq` y aplica tecnicas de GPTQ para compensar el error de redondeo capa a capa. No se ha realizado entrenamiento adicional ni RLHF/DPO sobre esta version; el modelo es el checkpoint preentrenado de Qwen2.5-14B, por lo que no dispone de modo chat ni de etiquetas think. La model card indica explicitamente que "continua texto" y que, aunque el tokenizer conserva la plantilla de chat del base, el modelo no esta instruction-tuned.

La innovacion tecnica destacable es el empaquetado en tiles Tensix (`*-packed/`), que almacena los pesos como bytes de tile listos para cargar con `tensix-runner`, evitando la conversion en tiempo de carga. El autor verifica que los valores empaquetados coinciden tensor a tensor con los de la carpeta en cuadricula, salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision son aplicables a ambas variantes.

## Capacidades

- Generacion de texto y continuacion de secuencias: es un modelo base, no un asistente conversacional.
- Razonamiento y conocimiento general heredados de Qwen2.5-14B (el base obtiene buenos resultados en MMLU, GSM8K y HumanEval, aunque esta cuantizacion no publica sus propias cifras).
- Generacion de codigo y matematicas: capacidad presente en el base, pero degradada por la cuantizacion, especialmente en BFP4.
- Soporte multilingue: la model card declara solo `en`; el base Qwen2.5 cubre chino, espanol, frances, aleman, arabe, coreano y otros, pero no se garantiza en esta cuantizacion.
- Tool calling / function calling: no disponible en esta version (requiere un modelo instruction-tuned).
- Agentes y razonamiento multi-paso: no disponible por la misma razon.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Ejecucion sobre NPU Tenstorrent Tensix mediante ttnn y tensix-runner.

## Casos de uso

- Evaluacion de cuantizacion en hardware no-GPU: el modelo sirve para medir la perdida de calidad (KL frente a BF16) al desplegar un LLM de 14B en NPUs Tensix, comparando BFP8 y BFP4 en tareas de continuacion de texto.
- Fine-tuning sobre hardware Tenstorrent: al ser un modelo base con licencia Apache 2.0, se puede adaptar con LoRA o full fine-tuning para dominios especificos (legal, medico, industrial) y luego cuantizar de nuevo a BFP8 para inferencia en el chip.
- Generacion de texto a gran escala en entornos con restricciones energeticas: el formato BFP8 de 17 GB cabe en la memoria de un acelerador Tensix y reduce el consumo frente a una GPU equivalente, adecuado para pipelines de generacion de contenido por lotes.
- Prototipado de asistentes tecnicos: partiendo del modelo base, se puede aplicar un template de chat y un ligero ajuste supervisado para crear un asistente de documentacion tecnica que corra en infraestructura Tenstorrent.
- Investigacion en formatos block-floating-point: el repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` que permiten reproducir el empaquetado y verificar la equivalencia tensor a tensor, util para estudiar el impacto de bfloat4_b frente a bfloat8_b.
- Despliegue en edge con NPUs: el tamano BFP4 (13,7 GB) permite ejecutar un modelo de 14B en un solo dispositivo Tensix con memoria DRAM suficiente, habilitando inferencia local en estaciones de trabajo o equipos industriales.
- Benchmarking de toolchains: sirve como caso de prueba para validar la madurez de tt-metal, ttnn y tt-forge frente a stacks CUDA, comparando latencia y throughput en tareas de generacion de texto.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16, no resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproduce la tabla disponible:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 13,756 | 0,08835 |
| BFP4 packed | 13,764 | 0,08835 |
| BFP8 | 17,154 | 0,00178 |
| BFP8 packed | 17,161 | 0,00178 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el formato BFP8 ocupa 17,2 GB y el BFP4 13,8 GB en disco; en memoria del dispositivo Tensix se requiere al menos esa cantidad de DRAM. En una GPU convencional, cargar los safetensors en bf16 requiere unos 29,5 GB de VRAM (14,77B parametros x 2 bytes), y en 8 bits unos 14,8 GB.
- GPU recomendadas: para inferencia en GPU con los pesos sin empaquetar, una A100 40 GB, H100 80 GB o RTX 4090 24 GB (esta ultima solo en bf16 con cuantizacion adicional o descarga por capas). Para el formato nativo Tensix, se requiere un acelerador Tenstorrent (por ejemplo, Wormhole o Grayskull) con ttnn.
- Cabe en consumer GPU: si, en RTX 4090 24 GB usando la variante BFP8 desempaquetada en bf16 con `device_map="auto"` y descarga parcial, o mediante llama.cpp si se convierte a GGUF (no incluido en el repo).
- Opciones de despliegue: transformers con `device_map="auto"`, ttnn + tensix-runner para Tensix, y potencialmente vLLM o TGI tras conversion a un formato compatible (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tensix-BFP8 | 14,77B | no disponible (base: 32.768) | Apache 2.0 | safetensors BFP8/BFP4, Tensix | Cuantizacion para NPU Tenstorrent, KL 0.00178 |
| Qwen/Qwen2.5-14B | 14,77B | 32.768 (131.072 con YaRN) | Apache 2.0 | safetensors bf16, GPU | Modelo base original, sin cuantizar |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 (131.072 con YaRN) | Apache 2.0 | safetensors bf16, GPU | Version instruction-tuned, soporta chat y tool calling |
| Meta-Llama-3.1-8B | 8,03B | 131.072 | Llama 3.1 Community | safetensors bf16, GPU | Alternativa de tamano similar, contexto mayor, licencia mas restrictiva |

La comparativa directa con modelos cuantizados para GPU (GPTQ, AWQ) no esta disponible en la informacion proporcionada. La diferencia clave frente al Qwen2.5-14B original es el hardware objetivo y la perdida de precision; frente al Instruct, la ausencia de ajuste conversacional.

## Limitaciones y advertencias

- No es un modelo instruction-tuned: no responde a instrucciones ni mantiene conversaciones; solo continua texto. Usarlo como asistente sin fine-tuning produce resultados pobres.
- La cuantizacion BFP4 introduce una divergencia KL de 0.08835, unas 50 veces mayor que BFP8; puede degradar tareas de razonamiento y codigo. Se recomienda BFP8 para produccion.
- La model card declara solo ingles; el rendimiento en espanol u otros idiomas del base no esta verificado y puede ser inferior.
- Riesgo de alucinacion inherente a los modelos base de 14B, agravado por la cuantizacion en BFP4.
- Sesgos conocidos: no documentados en la model card; hereda los del dataset de preentrenamiento de Qwen2.5, que no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en `NOTICE` y la atribucion a Qwen y Xylolabs.
- Dependencia de hardware: el formato empaquetado solo carga con tensix-runner e4361257 o posterior; fuera de Tensix hay que usar las carpetas desempaquetadas y convertir a bf16, con el coste de memoria asociado.
- El repositorio pesa 82,2 GB por incluir todas las variantes; descargar solo la carpeta necesaria para evitar consumo innecesario de disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8/blob/main/LICENSE
