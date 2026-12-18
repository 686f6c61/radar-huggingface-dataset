# staccs/Seed-OSS-36B-Instruct-lecore-mlx

## Resumen

`staccs/Seed-OSS-36B-Instruct-lecore-mlx` es una cuantizacion experimental en formato MLX de 3 bits del modelo `ByteDance-Seed/Seed-OSS-36B-Instruct`, publicada por el usuario `staccs` (aparentemente vinculado al proyecto leCore/TensorFold). No es un modelo nuevo: es un checkpoint cuantizado derivado del modelo instruct de ByteDance, con pesos en safetensors MLX y una mezcla de precisiones por capa (2, 3 y 4 bits en tensores lineales, embeddings a 4 bits y `lm_head` a 6 bits) elegida mediante un algoritmo voraz de asignacion de bits basado en la divergencia KL medida.

La relevancia de esta ficha es mas documental que practica: el propio autor etiqueta el repositorio como "open bake" y su tabla de estado ("gate") marca la mayoria de comprobaciones como pendientes o fallidas, incluyendo la ausencia de un manifiesto de circuitos y de pruebas de carga con el loader estandar. El repositorio ocupa 22,0 GB y declara licencia Apache 2.0, heredada del modelo base. La model card incluye mediciones de perplejidad sobre WikiText-2 y codigo Python, pero no se han ejecutado benchmarks de tareas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SeedOssForCausalLM (`model_type: seed_oss`), transformer causal; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el ID sugiere 36B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de uso pasa `--max-kv-size 8192`, pero no se declara como contexto maximo del modelo) |
| Tipos de cuantizacion | MLX 3-bit affine, esquema "lecore": mezcla por capa de 2, 3 y 4 bits en lineales (histograma: 8 tensores a 2 bits, 116 a 3 bits, 324 a 4 bits), embeddings a 4 bits, `lm_head` a 6 bits, group size 64 |
| Idiomas soportados | Ingles (`en` en la model card); no disponibles otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 18,99 GB de pesos (17,68 GiB) |

## Arquitectura y entrenamiento

El modelo base es `ByteDance-Seed/Seed-OSS-36B-Instruct`, de la familia `SeedOssForCausalLM` (`model_type: seed_oss`). La informacion proporcionada no detalla la arquitectura interna del base (numero de capas, dimensiones, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card del modelo original de ByteDance.

Lo que si documenta esta ficha es el proceso de cuantizacion: cada tensor lineal del decoder se cuantizo de forma aislada (MLX affine, group 64) a 2, 3 y 4 bits, midiendo el dano como KL(fp16 || cuantizado) sobre una mezcla de calibracion de 3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y una sonda estructurada de leCore (prosa, codigo, SQL, markdown). Los bits se asignaron de forma voraz partiendo de 4 bits en todas las capas y aplicando la degradacion con menor dano por byte ahorrado hasta ajustar el presupuesto de tamano. La conversion se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. No hay innovaciones arquitectonicas propias: es una receta de cuantizacion mixta.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline `text-generation`, tags `conversational`).
- El modelo base es un instruct de ByteDance; las capacidades concretas de razonamiento, codigo o matematicas del base no estan detalladas en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (la model card menciona un "tool channel" de `SeedOssForCausalLM` como item pendiente de revisar, sin confirmar soporte).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Nota: la model card indica que no hay chat template upstream para esta familia; el repo incluye un `chat_template.jinja` propio.

## Casos de uso

- Evaluacion de cuantizacion mixta en Apple Silicon: el checkpoint sirve para reproducir las mediciones de perplejidad del autor (WikiText-2 test y codigo Python) y comparar la receta leCore frente a la cuantizacion MLX 3-bit estandar con group 64.
- Prototipado local de generacion de texto en Mac con 24 GB o mas de memoria unificada: el autor indica que los pesos (18,99 GB) caben en 24 GB, 36 GB y 128 GB Strix Halo, y ofrece un comando `mlx_lm.generate` listo para usar.
- Experimentos de investigacion sobre asignacion de bits por capa: el histograma de bits y el metodo de seleccion permiten estudiar el compromiso entre tamano y calidad en modelos instruct de ~36B.
- Generacion de codigo en local (experimental): la perplejidad medida en codigo Python (4,5305 frente a 4,4792 en bf16) sugiere degradacion moderada, aunque el autor advierte que la perplejidad de contexto corto no garantiza calidad en tareas reales.
- Banco de pruebas para el proyecto TensorFold: la model card menciona PRs abiertos para cargar estos pesos en ROCm, MLX y MPS; el repo puede usarse como caso de prueba una vez que los loaders esten disponibles.
- Referencia para auditoria de repositorios: la tabla "gate" con estados pendientes/fallidos y los commits de upstream y bake documentados lo convierten en un ejemplo de trazabilidad de artefactos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta perplejidad sobre conjuntos de evaluacion held-out (WikiText-2 test, 32704 tokens; codigo Python, 8176 tokens; secuencia 512), calculada con los pesos exactos del repo desquantizados a bf16 en GPU:

| Modelo | Tamano pesos (GB) | bpw | Perplejidad WikiText-2 | Perplejidad codigo Python |
|---|---|---|---|---|
| Referencia bf16 | no disponible | 16 | 11,2952 | 4,4792 |
| Este repo (mezcla leCore) | 18,99 | 4,201 | 10,8602 | 4,5305 |
| MLX 3-bit estandar, group 64 | 15,82 | 3,500 | 12,1364 | 4,8896 |

El autor advierte explicitamente que la perplejidad de contexto corto no informa de todo sobre la calidad y recomienda comprobar las salidas en el caso de uso propio.

## Requisitos de hardware

- VRAM/memoria para inferencia: los pesos ocupan 18,99 GB (17,68 GiB); el repo completo ocupa 22,0 GB. La model card indica que cabe en 24 GB, 36 GB y 128 GB Strix Halo.
- GPU recomendadas: el unico backend operativo declarado es `mlx-lm` en Apple Silicon. Los backends ROCm, MLX y MPS de TensorFold estan "coming" mediante PRs abiertos y, segun el autor, todavia no se ha generado ningun token desde ningun checkpoint.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada; en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`).
- Opciones de despliegue: `mlx-lm` (comando de ejemplo en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Seed-OSS-36B-Instruct-lecore-mlx) | no verificado (ID sugiere 36B) | no disponible | Perplejidad WikiText-2 10,8602; codigo 4,5305 (bpw 4,201) | Apache 2.0 | Hugging Face, solo MLX en Apple Silicon |
| ByteDance-Seed/Seed-OSS-36B-Instruct (base) | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (heredada) | Hugging Face |
| MLX 3-bit estandar (misma base, group 64) | no verificado | no disponible | Perplejidad WikiText-2 12,1364; codigo 4,8896 (bpw 3,500) | Apache 2.0 | Conversion local con `mlx_lm.convert` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: la model card marca el bake como "OPEN" y la tabla "gate" registra `forward-reads-circuit` como fallido y `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` como pendientes. El autor retira las afirmaciones de la version anterior de la card sobre circuitos en los pesos.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre; el autor lo senala como inconsistencia.
- No hay pruebas de carga completa con el loader estandar (`from_pretrained` no ejecutado) ni de generacion desde los checkpoints de TensorFold.
- La cuantizacion mixta de 2-4 bits puede degradar tareas downstream aunque la perplejidad de contexto corto sea similar o mejor que la referencia; el autor recomienda validar con el caso de uso propio.
- Solo se declara ingles; no hay informacion sobre otros idiomas.
- No hay chat template upstream para la familia `SeedOssForCausalLM`; el repo aporta uno propio que puede no coincidir con el formato esperado por el modelo base.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada (dependen del modelo base de ByteDance).
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- La model card contiene enlaces promocionales a un sitio externo (radio en streaming) ajenos al modelo; no deben interpretarse como parte de la documentacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Seed-OSS-36B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales de la model card (no relacionados con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de busqueda web proporcionados corresponden al juego de cartas STACCS y no son relevantes para este modelo.
