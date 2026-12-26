# Xylolabs/Speed-2-Decider-MLX-3bit

## Resumen

Speed-2-Decider-MLX-3bit es una cuantizacion en 3 bits (group_size=64) para Apple Silicon MLX del modelo Speed-2-Decider de sKT-Ai-Labs, una mezcla de expertos (MoE) de tipo Mixtral entrenada desde cero para tomar decisiones tipadas. El modelo recibe un estado y una lista de opciones y devuelve la opcion optima junto con probabilidades calibradas, lo que lo orienta a tareas de enrutamiento, clasificacion y decision estructurada en lugar de generacion libre.

La version cuantizada la publica Xylolabs y mapea de forma sin perdidas la arquitectura original Speed2CausalLM a MixtralForCausalLM estandar (PCC = 1.000000). Los embeddings atados y la atencion se mantienen en 8 bits, mientras que los routers MoE permanecen en FP16 para preservar la precision en la seleccion de expertos. Con 0,416 GB de pesos, esta pensada para entornos con memoria muy limitada.

Su relevancia actual radica en ofrecer un modelo de decision ligero, ejecutable en portatiles Apple Silicon, con probabilidades calibradas que permiten integrar decisiones automatizadas en pipelines de agentes y sistemas de enrutamiento sin depender de infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, mapeada desde Speed2CausalLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; numero de expertos activos no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX (group_size=64); embeddings atados y atencion en 8-bit; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es una mezcla de expertos entrenada desde cero especificamente para decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, selecciona la opcion optima y produce probabilidades calibradas sobre todas las alternativas. La version MLX-3bit preserva la arquitectura MixtralForCausalLM estandar tras un mapeo sin perdidas desde Speed2CausalLM (PCC = 1.000000), con embeddings atados y capas de atencion en 8 bits y routers MoE en FP16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion emplea un esquema de 3 bits con group_size=64, orientado a reducir el peso a 0,416 GB manteniendo la fidelidad de los routers y de la atencion.

## Capacidades

- Decision tipada: selecciona la opcion optima de un conjunto de alternativas etiquetadas dado un estado y unas instrucciones.
- Probabilidades calibradas: devuelve distribuciones normalizadas sobre todas las opciones candidatas, aptas para umbrales y enrutamiento.
- Generacion de texto conversacional en formato de prompt estructurado (secciones User y Assistant).
- Razonamiento de un solo paso orientado a clasificacion y enrutamiento, no a generacion libre extensa.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (billing, shipping, technical) y devuelve la opcion mas probable con su distribucion de probabilidades, lo que permite asignar automaticamente cada incidencia.
- Decisiones de negocio con umbral: en flujos como aprobar o rechazar un reembolso, el modelo devuelve probabilidades calibradas que pueden compararse con un umbral configurable para automatizar la decision o escalarla a revision humana.
- Clasificacion de intenciones en asistentes conversacionales: dado un turno del usuario y un conjunto cerrado de intenciones, selecciona la mas adecuada antes de invocar la accion correspondiente.
- Filtrado y moderacion de contenido: con opciones tipadas como permitir, revisar o bloquear, el modelo actua como clasificador ligero en pipelines de moderacion.
- Agentes ligeros en Apple Silicon: al ocupar 0,416 GB en formato MLX-3bit, puede ejecutarse en portatiles con chip Apple para tareas de decision locales sin conexion a la nube.
- Enrutamiento de consultas en sistemas RAG: decide a que indice o fuente recuperar antes de lanzar la busqueda, reduciendo el coste de recuperacion.
- Control de calidad en pipelines de datos: clasifica registros con etiquetas cerradas (valido, duplicado, corrupto) antes de su ingesta.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente al modelo base, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K no disponibles).

| Build | Pesos (GB) | Mean KL | Mean top-1 | Decision en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0.416 | 0.045838 | 81.67% | 53/64 (82.8%) |
| MLX-4bit | 0.491 | 0.024807 | 87.34% | 58/64 (90.6%) |
| MLX-6bit | 0.642 | 0.015532 | 90.19% | 59/64 (92.2%) |
| MLX-8bit | 0.793 | 0.014588 | 90.58% | 60/64 (93.8%) |

La build 3-bit queda por debajo de 4,5 bpw y esta declarada como orientada a entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas generales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,416 GB de pesos en MLX-3bit; el consumo real depende del contexto y de los buffers de ejecucion.
- GPU recomendadas: Apple Silicon (serie M) mediante MLX y mlx-lm; no se indica soporte para GPU NVIDIA en esta build.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se especifican modelos concretos de RTX.
- Opciones de despliegue: mlx-lm (libreria mlx); tambien existen builds GGUF y NVFP4 del mismo modelo base para otros entornos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Pesos (GB) | Mean top-1 | Decision en 64 prompts | Licencia |
|---|---|---:|---:|---:|---|
| Speed-2-Decider-MLX-3bit | MLX 3-bit | 0.416 | 81.67% | 53/64 (82.8%) | apache-2.0 |
| Speed-2-Decider-MLX-4bit | MLX 4-bit | 0.491 | 87.34% | 58/64 (90.6%) | apache-2.0 |
| Speed-2-Decider-MLX-6bit | MLX 6-bit | 0.642 | 90.19% | 59/64 (92.2%) | apache-2.0 |
| Speed-2-Decider-MLX-8bit | MLX 8-bit | 0.793 | 90.58% | 60/64 (93.8%) | apache-2.0 |

Alternativas de otros modelos de la misma categoria (decisiones tipadas o clasificacion ligera): no disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad frente a la build 8-bit (Mean KL 0.045838 frente a 0.014588; top-1 81.67% frente a 90.58%), por lo que puede ser insuficiente en aplicaciones sensibles a la precision.
- La build 3-bit esta declarada para entornos con memoria limitada; si la memoria lo permite, las builds 4, 6 u 8-bit ofrecen mayor fidelidad.
- El modelo esta disenado para decisiones tipadas con opciones cerradas; no debe usarse como generador de texto libre extenso.
- Riesgo de alucinacion en la seleccion de opciones fuera del conjunto proporcionado: no disponible en la informacion.
- Sesgos conocidos e idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- Es una cuantizacion de terceros (Xylolabs) sobre el modelo base de sKT-Ai-Labs; la fidelidad del mapeo se declara sin perdidas (PCC = 1.000000), pero conviene validar en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Build GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
