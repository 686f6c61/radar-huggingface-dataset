# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx

## Resumen

`staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx` es una cuantizacion en formato MLX del modelo `nvidia/Llama-3_3-Nemotron-Super-49B-v1_5`, publicada por el usuario staccs. Se trata de un derivado de pesos, no de un modelo entrenado desde cero: reproduce la arquitectura Nemotron NAS (familia `DeciLMForCausalLM`, `model_type: nemotron-nas`) del checkpoint original de NVIDIA, con 49.867 millones de parametros totales, y aplica una receta de cuantizacion por capas de 2, 3, 4 y 8 bits sobre los tensores lineales del decodificador.

El interes tecnico del repositorio no esta en el modelo base, sino en el procedimiento de asignacion de bits: cada tensor lineal se cuantiza por separado (MLX affine, grupo 64) y se mide el dano como divergencia KL frente a fp16 sobre un conjunto de calibracion, para despues asignar bits de forma codiciosa minimizando el dano por byte ahorrado. El resultado son pesos de 19,49 GB con un promedio de 3,127 bits por peso, frente a los 21,82 GB de una cuantizacion MLX 3-bit estandar.

Es relevante ahora porque permite ejecutar un modelo de casi 50.000 millones de parametros en Apple Silicon con memoria unificada de 24-36 GB, un escenario donde las cuantizaciones uniformes de 4 bits no caben. No obstante, la propia model card es inusualmente critica con el estado del artefacto: declara el "bake" como abierto, retira afirmaciones de versiones anteriores y reconoce que el cargador estandar falla porque `DeciLMForCausalLM` no existe en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion selectiva por capas (Nemotron NAS, `DeciLMForCausalLM`, `model_type: nemotron-nas`) |
| Parametros totales | 49.867.145.216 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 3-bit con mezcla por capas: histograma de bits en tensores lineales {'2': 149, '3': 226, '4': 59, '8': 2}; embeddings 4-bit, lm_head 6-bit, grupo 64 |
| Idiomas soportados | en (segun la model card) |
| Licencia | other (heredada del modelo base NVIDIA; requiere revision de los terminos de NVIDIA) |
| Formato de pesos | safetensors MLX (4 shards, 19,49 GB), con ficheros de soporte `modeling_decilm.py` y utilidades de transformers 4.44.2 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Nemotron NAS de NVIDIA, identificado en la model card como `DeciLMForCausalLM` con `model_type: nemotron-nas`. La arquitectura NAS implica que la configuracion de cada capa (por ejemplo, patrones de atencion) no es uniforme, lo que explica que el repositorio incluya `modeling_decilm.py` como fichero de codigo personalizado y que el cargador estandar de transformers no reconozca la clase. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original de NVIDIA.

La contribucion de este repositorio es exclusivamente de cuantizacion post-entrenamiento. El procedimiento descrito consta de tres pasos: primero, cada tensor lineal del decodificador se cuantiza de forma aislada a 2, 3 y 4 bits y se mide el dano como KL(fp16 || cuantizado) sobre una mezcla de calibracion de 3.066 tokens de WikiText-2 train, 1.022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown); segundo, los bits se asignan de forma codiciosa partiendo de 4 bits en todas las capas y aplicando la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano; tercero, la conversion se realiza con `mlx_lm.convert` y un `quant_predicate` por capa. La model card indica que no se ejecutaron benchmarks de tareas downstream mas alla de MMLU y GSM8K parciales.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado `text-generation`.
- Razonamiento y conocimiento general: el modelo base Nemotron Super esta orientado a tareas de razonamiento; la cuantizacion conserva MMLU al 72,1 % en el subconjunto medido.
- Generacion de codigo: la perplexity sobre codigo Python del checkpoint cuantizado es 7,8224 frente a 5,0725 en bf16, un deterioro notable pero muy inferior al de la receta MLX 3-bit estandar (30,7323).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (`en`); no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada. La model card menciona etiquetas think en el modelo base de NVIDIA, pero no se detalla su comportamiento en este checkpoint.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con soporte de limite de KV cache configurable (`--max-kv-size`).

## Casos de uso

- Inferencia local en Mac con memoria unificada de 24-36 GB: el checkpoint ocupa 19,49 GB de pesos, por lo que cabe en un equipo de 24 GB y con holgura en uno de 36 GB, permitiendo ejecutar un modelo de casi 50.000 millones de parametros sin GPU dedicada. La model card documenta el ajuste `sudo sysctl iogpu.wired_limit_mb=30000` para Macs de 36 GB.
- Prototipado de asistentes conversacionales en ingles: el pipeline `text-generation` y el tokenizer incluido permiten montar un chat basico con `mlx_lm.generate` sin infraestructura de servidor.
- Evaluacion de recetas de cuantizacion: el repositorio sirve como referencia reproducible de cuantizacion mixta por capas guiada por KL, con histograma de bits y comparativa frente a recetas estandar (`mixed_2_6`, 3-bit uniforme), util para investigadores que quieran replicar el metodo en otros modelos.
- Generacion de codigo en local con requisitos moderados: la perplexity en Python (7,8224) sugiere que el modelo sigue siendo utilizable para autocompletado y generacion de scripts, aunque con perdida apreciable frente a bf16.
- Experimentacion con arquitecturas NAS: al incluir `modeling_decilm.py` y utilidades de transformers 4.44.2, el repo permite estudiar el comportamiento de un transformer con atencion no uniforme por capas en un entorno MLX.
- Docencia y demostraciones de cuantizacion: la tabla de perplexity y el desglose de bits por tensor son material didactico concreto sobre el compromiso entre tamano, bits por peso y calidad.
- Baseline para comparativas de cuantizacion en hardware Apple: sirve como punto de referencia medido (WikiText-2 ppl 37,3530; MMLU 72,1 %) frente a futuras recetas en MLX.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre los pesos enviados, dequantizados a bf16 en GPU. Perplexity sobre conjuntos held-out (WikiText-2 test, 32.704 tokens; slice de codigo Python, 8.176 tokens; secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|
| bf16 referencia | – | 16 | 13,0182 | 5,0725 |
| Este repo (leCore Unicron mix) | 19,49 | 3,127 | 37,3530 | 7,8224 |
| MLX 3-bit estandar, grupo 64 | 21,82 | 3,500 | 40,7840 | 30,7323 |
| MLX `mixed_2_6` estandar | 19,72 | 3,164 | 95,8463 | 14,1513 |

Benchmarks de tareas (lm-eval-harness 0.4.9, subconjuntos reducidos, ruido de muestreo estimado en ±2-4 puntos):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1 % | – | – |

No se han publicado resultados de GSM8K ni de otras tareas downstream en la informacion disponible. El autor advierte que la perplexity de contexto corto no predice por completo la calidad y recomienda verificar las salidas en el caso de uso propio.

## Requisitos de hardware

- VRAM/memoria estimada: 19,49 GB de pesos en safetensors 3-bit mixto; con overhead de runtime MLX y KV cache, se recomienda reservar al menos 22-24 GB de memoria unificada.
- Cabe en Apple Silicon de 24 GB (ajustado), 36 GB (holgado) y 128 GB (Strix Halo, segun la tabla del autor).
- GPU dedicadas: no se documenta soporte CUDA en este repositorio; el formato es MLX safetensors y la libreria declarada es `mlx`. El autor menciona TensorFold (ROCm, MLX, MPS) como trabajo futuro con PRs abiertos y sin tokens generados aun desde ningun checkpoint.
- Opciones de despliegue: `mlx-lm` en Apple Silicon mediante `mlx_lm.generate` con `--max-kv-size`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica: la model card reconoce que el cargador estandar falla (`DeciLMForCausalLM` no existe en transformers) y que la comprobacion `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos; conviene validar la carga antes de asumir que el modelo es ejecutable en un entorno dado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | WikiText-2 ppl | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (leCore mix) | 49,87 B | no disponible | MLX 3-bit mixto (3,127 bpw) | 37,3530 | other | Hugging Face, MLX |
| MLX 3-bit estandar del mismo base | 49,87 B | no disponible | MLX 3-bit uniforme (3,500 bpw) | 40,7840 | other | Hugging Face, MLX |
| MLX `mixed_2_6` del mismo base | 49,87 B | no disponible | MLX mixto (3,164 bpw) | 95,8463 | other | Hugging Face, MLX |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 (bf16) | 49,87 B | no disponible | bf16 | 13,0182 | other (NVIDIA) | Hugging Face |

La comparativa se limita a variantes de cuantizacion del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de tamano similar (por ejemplo, Llama 3.3 70B o Qwen 2.5 72B) medidos con la misma metodologia. No se dispone de comparaciones con modelos de otros fabricantes.

## Limitaciones y advertencias

- Estado del artefacto: la model card declara el "bake" como abierto y retira afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1; la compuerta `stock-loader` falla y `forward-reads-circuit` falla, por lo que la integridad del checkpoint no esta verificada.
- Perdida de calidad medible: la perplexity en WikiText-2 sube de 13,0182 (bf16) a 37,3530, y la de codigo Python de 5,0725 a 7,8224; el deterioro es sustancial aunque menor que en recetas estandar.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la degradacion de perplexity sugiere mayor probabilidad de salidas incorrectas que en bf16.
- Idiomas: solo se declara ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar ventanas largas.
- Licencia: `other`, heredada de NVIDIA; es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- Compatibilidad: requiere `mlx-lm` y Apple Silicon; no se documenta soporte CUDA, ROCm ni MPS funcional. El cargador estandar de transformers no reconoce la arquitectura.
- Ruido en benchmarks: MMLU se midio sobre las primeras 10 preguntas de cada una de las 57 materias y GSM8K sobre los primeros 100 problemas, con un margen declarado de ±2-4 puntos.
- Ficheros huerfanos: el repositorio incluye un `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, lo que anade incertidumbre sobre el contenido exacto del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web; los resultados de la busqueda corresponden a un juego de cartas homonimo sin relacion con el modelo.
