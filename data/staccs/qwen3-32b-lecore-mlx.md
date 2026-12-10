# staccs/Qwen3-32B-lecore-mlx

## Resumen

Qwen3-32B-lecore-mlx es una cuantizacion mixta en formato MLX del modelo Qwen3-32B, desarrollado originalmente por el equipo Qwen de Alibaba y redistribuido por el usuario staccs bajo el paraguas del proyecto QwenCoin. El modelo base es un transformer denso de 32.762.123.264 parametros (32,7 mil millones) con licencia Apache 2.0, pensado para generacion de texto, razonamiento y conversacion. Esta version concreta no reentrena ni modifica los pesos: solo aplica una cuantizacion de precision mixta para reducir el peso de 65 GB en bf16 a unos 13 GB.

La innovacion del repositorio esta en el metodo de asignacion de bits, denominado leCore Unicron `requantize`. En lugar de aplicar una profundidad de bits uniforme, cada tensor lineal del decoder se cuantiza por separado a 2, 3 y 4 bits y se mide el dano en terminos de divergencia KL sobre las distribuciones de siguiente token; despues se asignan los bits de forma codiciosa priorizando la reduccion de tamano con el menor dano medido. El resultado es una mezcla con histograma de 177 tensores a 2 bits, 190 a 3 bits y 81 a 4 bits, con embeddings a 4 bits y lm_head a 6 bits, grupo de 64 y un promedio de 3,173 bits por peso.

El modelo es relevante porque demuestra que una cuantizacion bien calibrada permite ejecutar un modelo de 32B en Apple Silicon de gama alta (36 GB o mas) y en placas con 24 GB de VRAM, manteniendo un MMLU del 80,0% en la evaluacion parcial realizada. Es una pieza util para desarrolladores que quieren probar Qwen3-32B en hardware de consumo sin recurrir a versiones de 4 bits uniformes, que degradan mas la perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizacion mixta MLX affine con grupo de 64 |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia del repo (Qwen3-32B soporta hasta 32.768 tokens nativos; el repo no documenta extension adicional) |
| Tipos de cuantizacion | MLX 3-bit mixto (2/3/4 bits por tensor lineal, embeddings 4 bits, lm_head 6 bits), 3,173 bpw |
| Idiomas soportados | en (segun la model card); el modelo base Qwen3 es multilingue, pero el repo declara solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 archivos, 13,00 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-32B es un transformer decoder-only denso con atencion por cabezas y RoPE, sin mezcla de expertos. Esta version no introduce cambios arquitectonicos: solo sustituye los tensores lineales por versiones cuantizadas en MLX. El proceso de cuantizacion, documentado en la model card, consistio en tres pasos: cuantizar cada tensor lineal por separado a 2, 3 y 4 bits con MLX affine y grupo 64, medir el dano como KL(fp16 || cuantizado) sobre un mix de calibracion de 3.066 tokens de WikiText-2 train, 1.022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown), y asignar bits de forma codiciosa partiendo de 4 bits en todos los tensores y aplicando la degradacion con menor dano por byte ahorrado hasta encajar en el presupuesto de tamano.

La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa. No hubo reentrenamiento, RLHF ni DPO en esta version; todas las capacidades de razonamiento y conversacion provienen del Qwen3-32B original. La innovacion tecnica destacable es el propio esquema de asignacion de bits por medida, que segun los datos del autor reduce la perplejidad en WikiText-2 de 39,0780 (MLX 3-bit uniforme) a 13,4162, acercandose al 9,7287 del bf16 de referencia, con un tamano ligeramente inferior (13,00 GB frente a 14,33 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas del Qwen3-32B base.
- Razonamiento y matematicas: el modelo base esta entrenado para tareas de razonamiento; el MMLU 5-shot medido en esta version es del 80,0% sobre un subconjunto.
- Generacion de codigo: la model card incluye perplejidad especifica sobre codigo Python (4,5586 frente a 3,5031 del bf16), lo que indica capacidad de modelado de codigo preservada.
- Tool calling y function calling: capacidad del Qwen3-32B base, no verificada de forma independiente en esta cuantizacion.
- Razonamiento multi-paso y uso como agente: heredado del modelo base, sin evaluacion especifica en el repo.
- Capacidades multilingues: el modelo base Qwen3 es multilingue, pero el repo declara solo `en`; no se han publicado evaluaciones multilingues de esta cuantizacion.
- Modo thinking: Qwen3-32B soporta modo de razonamiento con etiquetas think; esta version no documenta cambios al respecto.
- No incluye vision ni audio.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el modelo con `mlx-lm` en un Mac de 36 GB o mas para probar Qwen3-32B sin depender de la nube, gracias a los 13 GB de pesos y la compatibilidad documentada con MLX.
- Generacion de codigo en estaciones de trabajo: usar el modelo para autocompletar y explicar codigo Python en un entorno de desarrollo local, ya que la perplejidad sobre codigo se mantiene baja (4,5586) pese a la cuantizacion.
- Asistente conversacional en ingles: desplegar un chatbot multi-turno con contexto de hasta 8.192 tokens en una GPU de 24 GB o en un Mac de 36 GB, aprovechando que el modelo base esta afinado para conversacion.
- Evaluacion comparativa de tecnicas de cuantizacion: usar este repo como referencia frente a MLX 3-bit uniforme para medir el impacto de la asignacion de bits por capa en tareas propias, ya que el autor publica perplejidad y MMLU medidos.
- Razonamiento y respuesta a preguntas en ingles: emplear el modelo en pipelines de QA o resumen sobre documentos de hasta 8K tokens, con MMLU del 80,0% como indicador de calidad en conocimiento general.
- Experimentacion con agentes y tool calling: integrar el modelo en un bucle de agente que invoque funciones externas, aprovechando las capacidades del Qwen3-32B base, aunque conviene validar el comportamiento tras la cuantizacion en el caso de uso concreto.
- Base para despliegues en placas Strix Halo: el autor documenta que la version de 3 bits cabe en el pool HIP medido de 107,87 GiB de una placa de 128 GB, lo que permite servir el modelo en hardware AMD con suficiente memoria.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. MMLU se midio con lm-eval-harness 0.4.9 sobre las primeras 10 preguntas de cada una de las 57 materias (subconjunto, con ruido de muestreo de aproximadamente ±2-4 puntos). GSM8K no se reporta.

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl (32.704 tok) | Python-code ppl (8.176 tok) | MMLU 5-shot |
|---|---|---|---|---|---|
| bf16 referencia | – | 16 | 9,7287 | 3,5031 | no disponible |
| leCore mix (este repo) | 13,00 | 3,173 | 13,4162 | 4,5586 | 80,0% |
| MLX 3-bit uniforme, grupo 64 | 14,33 | 3,500 | 39,0780 | 7,4644 | no disponible |

GSM8K strict y flexible: no reportados. No se ejecutaron otros benchmarks de tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,00 GB de pesos; con KV en fp16 a 8.192 tokens el autor calcula 2,00 GiB adicionales, para un total de 14,10 GiB (sin contar el estado de atencion lineal).
- GPU recomendadas: funciona en Apple Silicon via MLX; el autor indica que cabe en GPUs de 24 GB y 36 GB, y en placas Strix Halo de 128 GB (pool HIP medido de 107,87 GiB).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (por ejemplo RTX 3090/4090) y en Macs de 36 GB o mas. En un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- Opciones de despliegue: `mlx-lm` en Apple Silicon es la via documentada y funcional. TensorFold (ROCm, MLX, MPS) esta en desarrollo con PRs abiertos y, segun el autor, ningun checkpoint ha generado tokens aun a traves de ese motor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repo; existen builds GGUF separados del mismo autor para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Qwen3-32B-lecore-mlx (este repo) | 32,7B | 8.192 (config del repo) | MLX mixta 3,173 bpw | 13,00 GB | 80,0% (subconjunto) | Apache 2.0 | safetensors MLX |
| Qwen3-32B-lecore-19g-mlx | 32,7B | no disponible | MLX (19g) | 18,64 GB | no disponible | Apache 2.0 | safetensors MLX |
| Qwen3-32B-lecore-GGUF | 32,7B | no disponible | GGUF | 32,88 GB | no disponible | Apache 2.0 | GGUF |
| Qwen3-32B-lecore-19g-GGUF | 32,7B | no disponible | GGUF (19g) | 38,40 GB | no disponible | Apache 2.0 | GGUF |

Las alternativas comparables mas directas son las otras builds del mismo autor sobre el mismo modelo base, ya que no se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada. La build GGUF de 32,88 GB es la opcion para llama.cpp; la de 18,64 GB en MLX es una cuantizacion menos agresiva que la de este repo.

## Limitaciones y advertencias

- El MMLU del 80,0% se midio sobre un subconjunto (10 preguntas por materia), con ruido de muestreo estimado de ±2-4 puntos; no es comparable directamente con cifras de MMLU completo de otros modelos.
- La perplejidad en WikiText-2 sube de 9,7287 (bf16) a 13,4162 tras la cuantizacion, y la de codigo Python de 3,5031 a 4,5586; hay degradacion medible respecto al modelo original.
- Solo se declara soporte de ingles en la model card, aunque el modelo base Qwen3 es multilingue; no hay evaluaciones multilingues de esta cuantizacion.
- La longitud de contexto documentada en el repo es de 8.192 tokens; no se confirma en la informacion disponible si se mantienen los 32.768 tokens nativos del Qwen3-32B.
- El despliegue esta limitado a `mlx-lm` en Apple Silicon; TensorFold (ROCm, MPS) esta en desarrollo y, segun el autor, ningun checkpoint ha generado tokens a traves de el.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, y el modo de circuitos figura como `pending bake`; conviene tratarlo con cautela.
- No se han publicado evaluaciones de tool calling, agentes ni GSM8K sobre esta cuantizacion concreta; el comportamiento en esos casos debe validarse antes de usarla en produccion.
- Riesgo de alucinacion y sesgos: inherentes al Qwen3-32B base; no se documentan evaluaciones de sesgo especificas para esta build.
- Licencia Apache 2.0, que permite uso comercial; aun asi, conviene revisar los terminos del modelo base Qwen3-32B por si hubiera condiciones adicionales no reflejadas en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Build GGUF de 19g: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Build MLX de 19g: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Build GGUF: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Build gated-HRR: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Proyecto QwenCoin: https://github.com/staccDOTsol/qwencoin
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de TensorFold para ROCm: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold para MLX: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold para MPS: https://github.com/staccDOTsol/TensorFold/pull/6
- Servicio de inferencia por pago: https://aichat.fyi
