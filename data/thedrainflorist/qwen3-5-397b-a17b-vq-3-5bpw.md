# TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3.5bpw

## Resumen

Qwen3.5-397B-A17B-VQ-3.5bpw es una cuantización por cuantización vectorial (VQ) del modelo Qwen/Qwen3.5-397B-A17B, publicada por el usuario TheDrainFlorist. No es un modelo entrenado desde cero, sino un artefacto de compresión pensado para ejecutar un modelo de mezcla de expertos (MoE) de gran tamaño en Apple Silicon mediante MLX. El objetivo es ofrecer la mayor fidelidad posible respecto al modelo base bf16 a un tamaño manejable: 141,2 GiB de pesos de texto, con una torre de visión bf16 de 0,85 GiB y una cabeza MTP opcional de 5,41 GiB (147,4 GiB de descarga total).

La relevancia de esta ficha reside en que demuestra una técnica de cuantización alternativa a la afin (la habitual en GGUF/MLX) basada en cuantización vectorial con codebooks, y en que reporta métricas de divergencia KL frente al profesor bf16 en lugar de perplejidad, argumentando que la perplejidad no es monótona en calidad para esta familia de modelos. El artefacto está pensado exclusivamente para macOS con Apple Silicon y requiere una máquina con al menos 192 GB de memoria unificada, o bien dos o más Macs repartiendo capas mediante Knurlogic.

El modelo base es un MoE de Qwen con 397B de parámetros nominales y 17B activos (según el nombre), aunque el dato real de safetensors del artefacto cuantizado es de 68.727.817.360 parámetros almacenados. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen3_5_moe), pesos cuantizados por cuantización vectorial (VQ) |
| Parametros totales | 397B nominales (nombre del modelo); 68.727.817.360 parametros almacenados en safetensors del artefacto |
| Parametros activos | 17B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ-3.5bpw (mixed-codebook, d2/K256 en capas 42-59; vq-skipzero en 138 modulos); tambien existen variantes VQ-2.2, 2.4, 2.6 y 3.1bpw de la misma familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con model.py de runtime VQ incluido en el repo |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo base Qwen3.5-397B-A17B, un transformer de mezcla de expertos. La tecnica aplicada es cuantizacion vectorial: en lugar de escalas afines por grupo, se usan codebooks vectoriales. En esta revision v2 (mixed-codebook) se reajustan las proyecciones de los expertos enrutados (gate/up/down) de las capas 42-59 (las 18 ultimas de 60) a d2/K256 a partir del profesor bf16, mientras que las capas 0-41 conservan exactamente los bytes de la version 3.1bpw. Se aplica vq-skipzero a los 138 modulos elegibles.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). La model card se centra en la metodologia de cuantizacion y en las metricas de fidelidad, no en el entrenamiento original. Como innovacion destacable, el artefacto incluye un runtime VQ propio (model.py) con una guarda que aborta si un codebook llega cortado a la ruta de forward, evitando el fallo silencioso tipico de un cluster mal configurado. Tambien incluye la cabeza MTP del modelo para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, conversational).
- Razonamiento y codigo: la model card evalua la fidelidad de la cuantizacion sobre corpus de prosa, codigo publico y texto literario.
- Vision: incluye la torre de vision completa de 333 tensores a precision de origen (0,85 GiB), cargable mediante Knurlogic (no con mlx-lm, que es solo texto para esta arquitectura).
- Decodificacion especulativa mediante la cabeza MTP incluida (5,41 GiB), con salidas identicas al modelo base por rejection sampling.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamano en Apple Silicon: el caso principal del artefacto. Con 141,2 GiB residentes, se ejecuta en un Mac con 192 GB o mas de memoria unificada, permitiendo usar un modelo de 397B nominales sin GPU dedicada.
- Despliegue distribuido entre dos Macs: mediante Knurlogic se reparten las capas entre una maquina de 96 GB y otra de 128 GB conectadas por Thunderbolt, lo que permite aprovechar hardware ya existente en lugar de comprar un equipo de gama alta.
- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como referencia para estudiar cuantizacion vectorial frente a afin, con metricas KL publicadas por corpus y comparaciones pareadas con significancia estadistica.
- Generacion de codigo asistida: la cuantizacion reporta su mejor resultado en el corpus de codigo (24,9 millinats por token), por lo que es el dominio donde la perdida respecto al profesor es menor.
- Procesamiento de imagenes en local: la torre de vision incluida permite tareas multimodales a traves de Knurlogic, sin depender de mlx-vlm ni de servicios en la nube.
- Servicio local con API compatible: Knurlogic expone endpoints compatibles con OpenAI, Anthropic y Ollama en 127.0.0.1:8080, lo que permite integrar el modelo en clientes y herramientas existentes sin adaptadores.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite probar tecnicas de drafting en un cluster de Macs, aunque la model card advierte que el pipeline estandar de esta familia no degrada con la longitud de generacion, por lo que la ganancia esperada es de paridad.

## Benchmarks y rendimiento

La model card no reporta benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.); indica explicitamente que no se han ejecutado en esta build. Lo que si publica es una tabla de divergencia KL frente al profesor bf16 de la familia (top-64 cacheado, 12288 tokens por corpus, tres corpus internos), en millinats por token (menor es mejor):

| Build | GiB (texto) | Prosa | Codigo | Literario | Media |
|---|---|---|---|---|---|
| VQ-2.2bpw (v2, mixed) | 88,7 | 276,4 | 98,6 | 183,1 | 186,0 |
| VQ-2.4bpw | 95,7 | 230,4 | 87,7 | 134,1 | 150,7 |
| VQ-2.6bpw | 105,5 | 164,1 | 58,1 | 60,5 | 94,2 |
| VQ-3.1bpw (re-scored 2026-10-02) | 125,3 | 91,2 | 33,3 | 16,8 | 47,1 |
| VQ-3.5bpw (este) | 141,2 | 58,7 | 24,9 | 5,3 | 29,6 |
| spicyneuron 2.6bit (affine) | 120,6 | 332,1 | 98,4 | 241,0 | 223,8 |
| spicyneuron 3.5bit (affine) | 165,6 | 87,0 | 28,6 | 16,8 | 44,1 |

Deltas pareados en posiciones identicas: frente a VQ-3.1bpw mejora en prosa (-32,5, t=-18,6), codigo (-8,4, t=-9,2) y literario (-11,5, t=-7,6). Frente a spicyneuron 3.5bit es mejor en prosa (t=13,2) y literario (t=7,9) con 24,4 GiB menos de texto; en codigo (24,9 frente a 28,6) la diferencia no es significativa (t=2,0, umbral |t|>2) y se reporta como empate. La velocidad de esta revision no se ha medido.

## Requisitos de hardware

- VRAM/memoria: 141,2 GiB de pesos de texto residentes con mlx-lm (que ignora la torre de vision). Descarga completa de 147,4 GiB.
- No cabe en una maquina de 128 GB. Se requiere un Apple Silicon con 192 GB o mas de memoria unificada, o dos o mas Macs con Knurlogic (por ejemplo, 96 GB + 128 GB por Thunderbolt).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el artefacto es MLX para Apple Silicon.
- Cabe en consumer GPU: no. Solo en Apple Silicon de gama alta o en cluster de Macs.
- Despliegue: mlx-lm >= 0.31.3 (solo texto), o Knurlogic (texto, vision, MTP y cluster). No compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; Ollama solo como cliente de la API de Knurlogic.
- Latencia y throughput: no medidos para esta revision. La model card advierte que la decodificacion especulativa MTP probablemente solo alcance paridad en esta familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VQ-3.5bpw (este) | 397B nominales / 17B activos | no disponible | 29,6 millinats/token | Apache 2.0 | MLX, Apple Silicon |
| VQ-3.1bpw (misma familia) | idem | no disponible | 47,1 millinats/token | Apache 2.0 | MLX, Apple Silicon |
| spicyneuron 3.5bit (affine) | idem | no disponible | 44,1 millinats/token | no disponible | MLX, Apple Silicon |
| Qwen3.5-397B-A17B (bf16 base) | 397B nominales / 17B activos | no disponible | referencia (0) | Apache 2.0 | MLX y otros runtimes |

## Limitaciones y advertencias

- Requiere hardware Apple Silicon con al menos 192 GB de memoria unificada, o un cluster de Macs; no es desplegable en GPU convencionales.
- La cuantizacion introduce degradacion respecto al bf16, medida en KL; el corpus literario es el que conserva mejor la fidelidad y el de prosa el que peor.
- Los codebooks VQ deben replicarse entre maquinas, no dividirse; un runtime que los divida genera texto fluido pero incorrecto. La guarda incluida en model.py mitiga este riesgo, pero solo si se usa el runtime del repo.
- Solo idioma ingles declarado; el rendimiento en castellano no esta evaluado.
- No se han ejecutado benchmarks de tareas, por lo que no hay datos de MMLU, HumanEval ni GSM8K para esta build.
- La velocidad no se ha medido; no hay cifras de latencia ni throughput.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto depende de mlx-lm y Knurlogic para funcionar; conviene verificar la licencia de esas herramientas.
- El pipeline estandar de mlx-lm no carga la torre de vision ni la cabeza MTP; para multimodalidad y decodificacion especulativa hace falta Knurlogic.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Variante VQ-3.1bpw: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-3.1bpw
- Knurlogic (repositorio): https://github.com/noahzelezny/Knurlogic
