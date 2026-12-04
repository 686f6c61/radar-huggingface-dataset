# Serin-a/kanana-2-30b-a3b-instruct-2601-w4a16-awq-experts

## Resumen

Kanana-2-30b-a3b-instruct-2601-w4a16-awq-experts es una cuantizacion de 4 bits del modelo kakaocorp/kanana-2-30b-a3b-instruct-2601, publicado por el usuario Serin-a. Se trata de una version modificada en la que unicamente se cuantizan los pesos de los expertos enrutados de la arquitectura MoE, manteniendo el resto de componentes en bf16. El objetivo es reducir el peso en disco de 57 GB a 18 GB y hacer posible el despliegue en una unica GPU de 48 GB con contexto de 32K, algo que el modelo original en bf16 no permite.

El modelo base es un MoE de tipo DeepSeek V3 con 30.670.815.104 parametros totales y aproximadamente 3.000 millones de parametros activos por token (el sufijo "a3b" del nombre). La cuantizacion emplea el esquema AWQ W4A16 (pesos enteros de 4 bits, activaciones de 16 bits), simetrico y con tamano de grupo 128, almacenado en el formato pack-quantized de compressed-tensors, y esta pensada para servirse con vLLM 0.19.1 o superior usando los kernels Marlin.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion selectiva: al dejar en bf16 las proyecciones de atencion (MLA), los expertos compartidos, el router, el MLP denso de la capa 0, los embeddings y el lm_head, se preserva la calidad del modelo en tareas sensibles como el tool calling, mientras se recorta el coste de memoria del grueso de los parametros. La evaluacion interna del autor muestra una precision practicamente identica al original servido con pesos FP8 on-the-fly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo DeepSeek V3 (deepseek_v3) con atencion MLA |
| Parametros totales | 30.670.815.104 |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura a3b) |
| Longitud de contexto | 32.768 tokens (nativa, igual que el modelo original) |
| Tipos de cuantizacion | AWQ W4A16, simetrica, group size 128, solo expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Kanana License Agreement (other); usos comerciales especificos requieren licencia aparte de KAKAO |
| Formato de pesos | safetensors con compressed-tensors pack-quantized |
| Tamano del repo | 19,2 GB (pesos cuantizados: 18 GB) |
| Libreria recomendada | vLLM 0.19.1 o superior |
| Modelo base | kakaocorp/kanana-2-30b-a3b-instruct-2601 |
| Fecha de publicacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura deepseek_v3, un transformer con mezcla de expertos (MoE) y atencion con compresion latente (MLA, Multi-head Latent Attention). Cuenta con 30.670 millones de parametros totales, de los cuales solo se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La capa 0 mantiene un MLP denso y las capas superiores usan expertos enrutados mas expertos compartidos, con un router (mlp.gate) que decide la asignacion.

Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento. El autor aplico llm-compressor 0.15 con AWQModifier (mapeos MLA sin el router) seguido de QuantizationModifier W4A16, con moe_calibrate_all_experts=True para calibrar todos los expertos. El conjunto de calibracion consistio en 256 muestras de hasta 1.024 tokens: 192 procedentes de HuggingFaceH4/ultrachat_200k y 64 de texto en ingles de manuales de vuelo de aeronaves. Se eligio cuantizacion simetrica porque el kernel MoE de compressed-tensors (Marlin) en vLLM 0.19.1 solo acepta pesos simetricos. Los expertos enrutados (gate_proj, up_proj, down_proj) de la capa 1 en adelante se cuantizan a 4 bits; el resto de pesos permanece en bf16. La receta completa esta en recipe.yaml del repositorio.

## Capacidades

- Generacion de texto y razonamiento en modo instruct, heredadas del modelo base kanana-2-30b-a3b-instruct-2601.
- Soporte de tool calling / function calling: el autor valida el modelo con --enable-auto-tool-choice y --tool-call-parser hermes en vLLM, y lo evalua con un benchmark interno de comandos de control de aeronaves de uno y varios pasos.
- Razonamiento multi-paso y uso en agentes: la ventana de 32K tokens y el soporte de herramientas permiten flujos de varios turnos con llamadas encadenadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el autor no detalla los idiomas del modelo base).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Servicio con prefix caching en vLLM, util para cargas con prefijos de sistema repetidos.

## Casos de uso

- Automatizacion de control de aeronaves o sistemas de comandos: el autor evalua el modelo precisamente con un benchmark de comandos de control de aeronaves de uno y varios pasos, lo que lo hace adecuado para interfaces de lenguaje natural sobre sistemas de control con tool calling estructurado.
- Asistentes con tool calling en produccion: al integrarse en vLLM con --enable-auto-tool-choice y el parser hermes, puede gestionar llamadas a funciones en pipelines de agentes, con la ventaja de caber en una sola GPU de 48 GB.
- Despliegue en infraestructura de gama alta consumer/prosumer: con aproximadamente 24 GB de VRAM en vLLM a 32K de contexto en una A6000, permite servir un MoE de 30B en una unica GPU, algo inviable con el original en bf16 (57 GB de pesos).
- Atencion al cliente multi-turno: la ventana de 32.768 tokens y el prefix caching de vLLM permiten mantener conversaciones largas con contexto de sistema reutilizado, reduciendo latencia en el primer token.
- Procesamiento de documentos largos con extraccion estructurada: el contexto de 32K y el modo instruct permiten resumir o extraer campos de documentos extensos y devolver JSON mediante function calling.
- Prototipado e investigacion de tecnicas de cuantizacion MoE: el repositorio incluye la receta (recipe.yaml) y los detalles de calibracion, lo que lo convierte en una referencia practica para reproducir cuantizaciones selectivas de expertos con llm-compressor.
- Evaluacion comparativa de calidad tras cuantizacion: util para equipos que quieran medir la degradacion de AWQ W4A16 frente a FP8 on-the-fly en tareas de tool calling.

## Benchmarks y rendimiento

El autor publica un benchmark interno de tool calling (comandos de control de aeronaves de uno y varios pasos, macro-F1, dos ejecuciones por modelo):

| Modelo | Ejecucion 1 | Ejecucion 2 |
|---|---:|---:|
| Original con pesos FP8 on-the-fly (vLLM) | 91,4 | 91,8 |
| Esta cuantizacion W4A16 AWQ | 89,3 | 91,5 |

Latencia por paso: 1,50-1,54 s con pesos FP8 frente a 1,51-1,57 s con esta cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en vLLM: aproximadamente 24 GB con contexto de 32K en una NVIDIA RTX A6000 (48 GB), usando --gpu-memory-utilization 0.46 (unos 22 GiB para pesos mas KV cache).
- Los kernels Marlin requieren compute capability 8.0 o superior: validas Ampere (A100, A6000, RTX 30xx), Ada (RTX 40xx, L40) y Hopper (H100).
- Cabe en GPUs consumer de gama alta con 24 GB o mas solo ajustando contexto y utilizacion de memoria; el autor no confirma despliegue en RTX 4090, por lo que debe validarse.
- Opciones de despliegue: vLLM 0.19.1 o superior es la via probada y recomendada; no se mencionan llama.cpp, Ollama ni TGI para este formato compressed-tensors.
- Throughput y latencia: el autor reporta 1,51-1,57 s por paso en el benchmark interno, comparable al original con FP8.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Serin-a, AWQ W4A16) | 30,67 B (aprox. 3 B activos) | 32.768 | 4 bits, solo expertos | Kanana (other) | Hugging Face, 26 descargas |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 (bf16) | 30,67 B (aprox. 3 B activos) | 32.768 | bf16 | Kanana (other) | Hugging Face |
| Original servido con FP8 on-the-fly en vLLM | 30,67 B (aprox. 3 B activos) | 32.768 | FP8 runtime | Kanana (other) | Requiere vLLM |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se cuantizan los expertos enrutados; la calidad en tareas distintas al tool calling no esta validada por el autor.
- La calibracion usa 256 muestras, mayoritariamente de ultrachat_200k y 64 de manuales de vuelo en ingles: puede no representar dominios como codigo, matematicas o idiomas distintos del ingles.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede ampliarlo en dominios fuera de la distribucion de calibracion.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue equivalente al original.
- Licencia Kanana License Agreement: algunos usos comerciales (ofrecer el modelo a terceros via API o como parte de una solucion entregada) requieren licencia comercial separada de KAKAO (seccion 4). El uso debe cumplir las Guidelines for Responsible AI de KAKAO.
- Requiere vLLM 0.19.1 o superior y GPU con compute capability 8.0 o superior; no es portable a llama.cpp u otros runners sin conversion.
- El ajuste --gpu-memory-utilization 0.46 esta pensado para 48 GB; en GPUs menores hay que reducir contexto o utilizacion y validar estabilidad.
- Modelo con muy pocas descargas (26) y sin likes: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serin-a/kanana-2-30b-a3b-instruct-2601-w4a16-awq-experts
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Guidelines for Responsible AI de KAKAO: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Receta de cuantizacion: recipe.yaml en el repositorio del modelo
- Licencia y aviso: LICENSE y NOTICE en el repositorio del modelo
