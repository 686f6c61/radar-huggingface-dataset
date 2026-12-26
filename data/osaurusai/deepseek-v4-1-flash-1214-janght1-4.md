# OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4

## Resumen
DeepSeek-V4.1-Flash-1214-JANGHT1.4 es una cuantizacion mixta (JANGHT) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por OsaurusAI el 16 de diciembre de 2026. Se ha disenado expresamente para ejecutarse en Macs Apple Silicon con 128 GB de memoria unificada mediante el runtime Osaurus (version 1.0.22 o superior) y el framework MLX.

El modelo es un MoE de 40 capas con 384 expertos enrutados por capa (top-6 mas un experto compartido), atencion dispersa comprimida (CSA2), Hyper-Connections, dos capas Engram de n-gramas y una torre Vision-Language. El binario residente en RAM ocupa 94,58 GiB (nucleo + torre de vision 91,98 GiB + drafter especulativo DSpark de 2,60 GiB), mientras que las tablas Engram FP8 (189,13 GiB) permanecen en SSD y se transmiten por token mediante pread. Es relevante porque demuestra que un MoE de escala muy grande puede caber en hardware de consumo de Apple gracias a la combinacion de cuantizacion de 1,430 bits por peso, los expertos enrutados y el streaming de las tablas Engram.

La ficha se centra en las caracteristicas y datos publicados en la model card; el modelo base y las cifras de parametros totales del base no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con CSA2 (atencion dispersa comprimida), Hyper-Connections, 2 capas Engram n-gram, torre Vision-Language y drafter DSpark de 3 etapas |
| Parametros totales | no disponible (la model card indica ~552B fuera de las tablas Engram, con 98% en expertos enrutados, pero el recuento oficial del base no se detalla) |
| Parametros activos | no disponible (top-6 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | Mixta JANGHT: JANGT 1/1,5/2/2,5 bits + Hadamard-128 para expertos enrutados; MXFP8 bit-exact para atencion, expertos compartidos, indexer/compresor y proyecciones Engram; 6-bit affine g64 GPTQ para embeddings, lm_head, vision y aligner; BF16 en patch embeddings, norms y biases; media 1,430 bits/peso en el shard residente |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors + MLX (43 shards alineados a 16 KiB), tablas Engram FP8 E4M3/E8M0 en SSD, drafter DSpark en safetensors |

## Arquitectura y entrenamiento
La arquitectura combina un MoE de 40 capas con dimensión oculta 5120 y 384 expertos enrutados por capa, seleccionando top-6 mas un experto compartido por token. Incluye Hyper-Connections (residuales multi-flujo), atencion dispersa comprimida CSA2 y dos capas Engram de n-gramas que actuan como memoria de contexto externa. La torre Vision-Language permite procesar imagenes con el aligner en BF16 y patch embeddings en BF16.

La cuantizacion se ha hecho con una mezcla JANGHT (Trellis JANGT + Hadamard-32 JANGH). En expertos enrutados se aplica Hadamard-128 con ganancias por fila y columnas de outliers; los coeficientes se eligieron por optimizacion exacta de KL por unidad a lo largo de las 40 capas. Atencion, expertos compartidos, indexer/compresor y proyecciones Engram se reempaquetan en MXFP8 sin perdida (bit-exact). El drafter especulativo DSpark de 3 etapas usa JANGT 1-bit en gate/up y 1,5-bit en down, con atencion y expertos compartidos en MXFP8. No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento en tres niveles de esfuerzo (low, high, max) mediante etiquetas think.
- Codigo multi-lenguaje, frontend/UI y tareas de seguridad y sistemas.
- Razonamiento matematico y de largo horizonte.
- Vision-Language: OCR, graficos y UI, segun los dominios evaluados en la model card.
- Tool calling nativo en formato DSML y orquestacion de agentes multi-turno y multi-paso.
- Recuperacion en contexto largo (hasta 1M tokens).
- Decodificacion especulativa con el drafter DSpark incluido.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso
- Asistente de codigo local en Mac Studio M3/M4 con 128 GB: el binario residente de 94,58 GiB permite mantener el modelo cargado permanentemente en memoria unificada, con tool calling nativo para editar ficheros y ejecutar tests desde el IDE o el terminal.
- Agente autonomo de sistemas y seguridad: los 108.289 tokens evaluados en ese dominio muestran 87,04% top-1 y 99,12% top-5 frente al modelo de referencia, adecuado para tareas de triaje de logs, analisis de configuraciones y auditoria de codigo.
- Analisis de documentacion en contexto largo: la ventana de 1M tokens permite cargar repositorios completos o manuales extensos y hacer preguntas de recuperacion; en el dominio de long-context retrieval se observa 86,22% top-1.
- Automatizacion agentica en terminal: con razonamiento multi-paso y tool calling DSML se puede integrar en pipelines que ejecutan comandos, interpretan su salida y corrigen errores en bucle.
- Procesamiento de capturas de pantalla y graficos: la torre Vision-Language evaluada en OCR, charts y UI alcanza 90,27% top-1, adecuada para extraer datos de capturas o analizar interfaces.
- Generacion de codigo frontend y UI: 89,89% top-1 en el dominio frontend/UI, util para eliminar boilerplate y generar componentes a partir de especificaciones.
- Razonamiento matematico asistido: 87,91% top-1 en razonamiento y matematicas, apropiado para tutoria o comprobacion de derivaciones con nivel de esfuerzo ajustable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion de fidelidad de la cuantizacion frente al modelo de referencia sobre 206 conversaciones retenidas (312.219 tokens de asistente, 511.386 tokens totales):

| Conjunto | Mean KL | Top-1 | Top-5 | ΔNLL |
|---|---:|---:|---:|---:|
| Todos los tokens de asistente | 0,1309 | 88,14% | 99,28% | +0,1134 |
| Todos los tokens puntuados | 0,4010 | 80,11% | 95,37% | +0,1046 |
| Coding (multilenguaje) | 0,1107 | 90,28% | 99,45% | +0,0949 |
| Security & systems | 0,1395 | 87,04% | 99,12% | +0,1354 |
| Frontend & UI | 0,1241 | 89,89% | 99,18% | +0,1034 |
| Reasoning & math | 0,1387 | 87,91% | 99,29% | +0,1191 |
| Terminal & agentic multi-turno | 0,1226 | 87,24% | 99,44% | +0,0930 |
| Long-context retrieval | 0,1643 | 86,22% | 99,17% | +0,0479 |
| Vision-Language | 0,1279 | 90,27% | 99,81% | -0,0162 |
| General & multilingual | 0,2587 | 83,04% | 98,48% | +0,1594 |

El drafter DSpark conserva el 96,7% de la aceptacion del original (τ = 2,933). Los resultados por nivel de esfuerzo solo se detallan parcialmente (off: 90,30% top-1; low: 0,1428 mean KL).

## Requisitos de hardware
- Memoria unificada: 94,58 GiB (101,56 GB) residentes en RAM; requiere Mac Apple Silicon de 128 GB con margen para la cache KV.
- Almacenamiento: 283,71 GiB (304,63 GB) en SSD para el bundle completo; se recomienda SSD interno o NVMe Thunderbolt por el streaming de las tablas Engram (189,13 GiB) con pread por token.
- GPU: no aplica a GPUs NVIDIA; el modelo esta empaquetado en MLX para Apple Silicon, por lo que no se ha disenado para A100, H100 ni RTX 4090.
- Opciones de despliegue: runtime Osaurus 1.0.22+ (unico runtime declarado en la model card); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el streaming de las tablas Engram desde SSD anade coste por token segun la velocidad del almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-JANGHT1.4 | ~552B fuera de Engram (no oficial) | 1M | Cuantizacion JANGHT para Apple Silicon 128 GB | MIT | Hugging Face (MLX, Osaurus) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible en informacion | 1M | Modelo base en FP8 | no disponible en informacion | Hugging Face (modelo base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para realizar una comparativa numerica.

## Limitaciones y advertencias
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en espanol no esta documentado.
- Solo usable en Apple Silicon mediante Osaurus 1.0.22+; no hay soporte declarado para GPUs NVIDIA ni para runners como vLLM.
- El streaming de 189,13 GiB de tablas Engram desde SSD puede dominar la latencia si el disco no es lo suficientemente rapido.
- La cuantizacion de 1,430 bits/peso introduce degradacion medible: 0,1309 de KL medio en tokens de asistente y 83,04% top-1 en el dominio general/multilingual, el peor de los dominios evaluados.
- Riesgo de alucinacion propio de modelos de lenguaje grande, no cuantificado en la model card; conviene validar salidas en produccion.
- Licencia MIT: permite uso comercial, pero no se detallan garantias sobre el modelo base; el repositorio esta participado por un tercero (OsaurusAI) no vinculado al autor original.
- El aviso de la model card indica que el recuento de parametros no esta verificado y que no deben inferirse tamanos de pesos ni VRAM a partir del mismo.
- El modelo base no detalla en la informacion disponible ni el dataset ni los procedimientos de alineacion, lo que limita evaluar sesgos sistematicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/DeepSeek-V4.1-Flash-1214-JANGHT1.4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Osaurus: https://osaurus.ai
- Paper o repositorio de JANGHT: no disponible
- Paper o repositorio de DSpark: no disponible
- Demo: no disponible
