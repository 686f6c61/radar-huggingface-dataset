# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y cuantizado por Xylolabs. Se trata de un transformer de tipo mezcla de expertos (MoE) con 55.518 millones de parametros totales, del que solo una fraccion se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). La cuantizacion permite ejecutar el modelo en equipos Mac con memoria unificada, algo inviable con los pesos en BF16 dado su tamano.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo profesional de Apple, manteniendo una fidelidad numerica alta respecto a la referencia BF16: la model card reporta una divergencia KL media de 0,025963 en WikiText-2 y una concordancia top-1 del 93,30 %, con valores similares en el conjunto de validacion (KL 0,027813, top-1 93,79 %). La licencia Apache 2.0 facilita su uso comercial.

Es relevante ahora porque combina un modelo base de nueva generacion con un pipeline de cuantizacion especifico para MLX, lo que amplia el acceso a inferencia local de modelos MoE grandes sin depender de GPU NVIDIA. El repositorio ocupa 59,4 GB y requiere versiones recientes de `mlx` y `mlx-lm` con soporte para la arquitectura `qwen4_exp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`, variante `qwen4_exp`) |
| Parametros totales | 55.518.000.128 (55,5 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (segun nomenclatura A3B) |
| Longitud de contexto | hasta 128K en hardware de 256 GB; 64K con 128 GB; 32K con 96 GB |
| Tipos de cuantizacion | 8 bits afin con grupo de 64 (390 capas); componentes en BF16 (hiper-conexiones, GDN a/b, indexadores QSA, router, PLE conv1d) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 59,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 55,5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La model card de la cuantizacion menciona componentes especificos de la arquitectura: hiper-conexiones, capas GDN (con parametros a/b), indexadores QSA y un router, ademas de una convolucion PLE conv1d. Estos elementos se mantienen en BF16 durante la cuantizacion para preservar la precision, mientras que el resto de pesos se cuantiza a 8 bits con grupos de 64.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada corresponde unicamente a la cuantizacion. La innovacion destacable de esta version es el esquema de cuantizacion selectiva, que deja en BF16 las partes mas sensibles numericamente y cuantiza el resto, logrando una divergencia KL muy baja respecto a la referencia BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en un Mac Studio o MacBook Pro de 96 GB con contexto de 32K, lo que permite ejecutar un MoE de 55,5 mil millones de parametros en hardware de escritorio sin GPU dedicada.
- Prototipado de asistentes conversacionales en estaciones de trabajo Apple: gracias al pipeline `conversational` y a la plantilla de chat incluida (`chat_template.jinja`), se puede desplegar un chatbot multi-turno directamente con `mlx_lm.generate`.
- Procesamiento de documentos largos: con 128 GB de memoria unificada el contexto alcanza 64K tokens, y con 256 GB llega a 128K, adecuado para resumir o analizar contratos, informes o bases de codigo extensas.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL y concordancia top-1 permiten usar este modelo como referencia para medir el impacto de otras cuantizaciones sobre el mismo modelo base.
- Desarrollo de aplicaciones offline con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, los datos no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Investigacion en eficiencia de inferencia: la combinacion de MoE con cuantizacion selectiva (BF16 en router e indexadores, 8 bits en el resto) sirve como caso de estudio para analizar el equilibrio entre tamano y fidelidad numerica.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite integrar el modelo en servicios y aplicaciones propietarias sin obligaciones de apertura del codigo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8bit |
|---|---|
| Tamano | 59,35 GB |
| WikiText-2 KL | 0,025963 |
| WikiText-2 top-1 | 93,30 % |
| Held-out KL | 0,027813 |
| Held-out top-1 | 93,79 % |

Las metricas se calcularon sobre 80 fragmentos de WikiText-2 y 40 fragmentos de validacion, con contexto de 512 tokens, incluyendo el suelo de BF16 entre runtimes de forma equitativa. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 59,4 GB; se necesita al menos 96 GB de memoria unificada para contexto de 32K.
- Mac Studio o MacBook Pro con 96 GB: ejecuta el modelo con contexto de 32K.
- Mac Studio con 128 GB: contexto de 64K.
- Mac Studio Ultra con 256 GB: contexto de 128K.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable; el formato MLX esta pensado para Apple Silicon y no se indica soporte en CUDA.
- Despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y soporte `qwen4_exp`, PR #2140 de ml-explore/mlx-lm o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de alternativas comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit | 55,5 mil millones | aprox. 3 mil millones | hasta 128K (segun memoria) | Apache 2.0 | MLX safetensors 8 bits |
| Qwen4-35B-A3B (base, BF16) | 55,5 mil millones | aprox. 3 mil millones | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia respecto al modelo original: KL de 0,025963 en WikiText-2 y concordancia top-1 del 93,30 %, por lo que un pequeño porcentaje de tokens difiere del BF16.
- Requiere versiones muy concretas de software (`mlx >= 0.32.5` y una rama especifica de `mlx-lm`), lo que puede complicar el despliegue en entornos con dependencias fijadas.
- Solo es ejecutable en Apple Silicon; no hay soporte declarado para CUDA ni para otros runtimes de inferencia.
- El contexto maximo depende de la memoria del equipo: 32K con 96 GB, 64K con 128 GB y 128K con 256 GB.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones especificas en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si hubiera terminos adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte `qwen4_exp` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
