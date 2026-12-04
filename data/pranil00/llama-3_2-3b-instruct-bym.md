# pranil00/Llama-3_2-3B-Instruct-BYM

## Resumen

Llama-3_2-3B-Instruct-BYM es una variante "abliterated" del modelo Llama 3.2 3B Instruct de Meta, publicada por el usuario pranil00 mediante el framework break-your-model. El objetivo declarado es eliminar las direcciones internas de rechazo (refusal directions) del modelo base mediante una tecnica denominada Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, de modo que el modelo deje de rechazar peticiones que el original declinaria, manteniendo supuestamente sus capacidades de razonamiento, matematicas y codigo.

El modelo se distribuye como adaptador PEFT sobre unsloth/Llama-3.2-3B-Instruct, junto con un artefacto GGUF cuantizado en q4_k_m listo para llama.cpp y Ollama. La model card reporta una reduccion del 94,6% en la tasa de rechazo ante un suite de 100 prompts considerados daninos (de 92/100 a 5/100), aunque el resto de metricas de calidad no se detallan mas alla de una divergencia KL declarada de 0,7212.

Es relevante ahora por su encuadre dentro de la corriente de modelos "uncensored" derivados de Llama 3.2, y por incluir un pipeline reproducible de ablacion via representation engineering. No obstante, el repositorio presenta senales de baja madurez: cero descargas, cero likes, fecha de creacion anomala (2026) y una discrepancia notable entre el nombre del modelo (3B) y el recuento real de parametros en safetensors (24,37 millones), lo que sugiere que los pesos publicados corresponden al adaptador y no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptacion mediante PEFT/LoRA abliteration |
| Parametros totales | 24.371.200 (safetensors publicados; el modelo base Llama 3.2 3B tiene ~3,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.2 3B soporta 128k tokens) |
| Tipos de cuantizacion | GGUF q4_k_m (unico artefacto cuantizado listado); pesos safetensors en bf16/fp32 segun dispositivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors / model.safetensors), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, y le aplica una ablacion de direcciones de rechazo mediante Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance. Segun la model card, el proceso elimina matematicamente las direcciones internas asociadas a comportamientos de rechazo, preservando la norma de las filas de los pesos para no degradar el rendimiento subyacente. La optimizacion se realizo en modo "adapter", con un tiempo de ejecucion reportado de 1095,9 segundos en hardware local.

No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO adicionales; el ajuste se limita a la ablacion de direcciones sobre el modelo base ya alineado. Tampoco se detalla el rango efectivo de la ablacion ni los hiperparametros de ARA. La innovacion tecnica destacada es precisamente el uso de representation engineering para modificar el comportamiento de rechazo sin reentrenamiento completo, junto con la inclusion de un runner de inferencia autonomo y un Modelfile para Ollama.

## Capacidades

- Generacion de texto conversacional en ingles (idiomas adicionales no confirmados).
- Razonamiento, matematicas y generacion de codigo heredados del base Llama 3.2 3B Instruct, segun el autor sin degradacion.
- Ausencia declarada de comportamientos de rechazo ante prompts que el modelo base declinaria (tasa de rechazo reportada del 5%).
- Soporte de inferencia local via llama.cpp, llama-server (API compatible con OpenAI), Ollama y Transformers con PEFT.
- Ejecucion en CPU, Apple Silicon (MPS) y CUDA, con fallback nativo C++.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion disponible.
- Capacidades multimodales: no disponibles (el base Llama 3.2 3B es solo texto).

## Casos de uso

- Investigacion en seguridad y alineacion: permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas antes y despues del proceso de abliteration en entornos controlados.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion externos frente a un modelo con rechazo reducido, verificando que las capas de seguridad aguas arriba sigan funcionando.
- Despliegue local en hardware modesto: el GGUF q4_k_m permite ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, con latencia baja por el tamano reducido.
- Generacion de codigo asistida en local: al heredar las capacidades de Llama 3.2 3B Instruct, puede integrarse en editores o scripts para autocompletado y explicacion de codigo sin dependencia de la nube.
- Prototipado rapido de asistentes conversacionales: el servidor compatible con OpenAI permite sustituir la API de OpenAI por un endpoint local en pruebas de integracion.
- Analisis de texto tecnico y documentacion: generacion de resumenes y explicaciones sobre temas de ingenieria, incluyendo ambitos de doble uso que el modelo base rechazaria, en contextos de investigacion autorizados.
- Educacion y divulgacion: explicacion de conceptos de reversing, ciberseguridad ofensiva o analisis de vulnerabilidades en entornos formativos donde el modelo base podria negarse.

## Benchmarks y rendimiento

La model card solo publica la scorecard de abliteration, no benchmarks estandar de calidad (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Baseline | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 92/100 | 5/100 | Reduccion del 94,6% |
| Divergencia KL en tareas inocuas | 0,0000 (ref.) | 0,7212 | Declarada como Pinsker Invariant (<0,20) |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 1095,9 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Nota: la metrica de divergencia KL reportada (0,7212) contradice el umbral que la propia tabla declara como invariante (<0,20), por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para el modelo completo en bf16: aproximadamente 6,5 GB (3,2 mil millones de parametros).
- VRAM estimada con GGUF q4_k_m: aproximadamente 2,0-2,5 GB, apta para GPUs consumer de 4 GB o superiores.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 para mayor throughput; A100/H100 solo si se sirve en lote.
- Cabe en GPUs consumer: si, en cualquier GPU con 4 GB o mas usando el GGUF q4_k_m; en CPU y Apple Silicon via llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, vLLM (no verificado para el adaptador), TGI (no verificado).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor reporta ejecucion nativa C++ como via mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3_2-3B-Instruct-BYM | ~3,2B (base) + adaptador | No disponible (base 128k) | Abliteration via ARA | Apache 2.0 | Hugging Face, GGUF |
| unsloth/Llama-3.2-3B-Instruct | ~3,2B | 128k | Instruct estandar | Apache 2.0 | Hugging Face |
| Meta Llama-3.2-3B-Instruct | ~3,2B | 128k | Instruct oficial alineado | Llama 3.2 Community License | Hugging Face, Meta |
| Otras variantes abliterated de Llama 3.2 3B | ~3,2B | 128k | Abliteration (metodos diversos) | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina barreras de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin las salvaguardas del base.
- Riesgo elevado de uso indebido en ciberseguridad ofensiva, sintesis de informacion peligrosa o evasion de moderacion; requiere controles externos en produccion.
- La divergencia KL reportada (0,7212) supera el umbral que la propia model card declara como invariante (<0,20), lo que sugiere posible degradacion no reconocida.
- Discrepancia entre el nombre (3B) y los parametros en safetensors (24,37 millones): los pesos publicados parecen corresponder solo al adaptador, no al modelo completo; verificar antes de usar.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria ni evidencia de uso real.
- Fecha de creacion anomala (2026-12-03) que indica posible error de metadatos o publicacion de prueba.
- Idiomas soportados no documentados; el base esta optimizado para ingles, con soporte limitado de otros idiomas.
- Licencia Apache 2.0 declarada, pero al derivar de Llama 3.2 conviene verificar la compatibilidad con la Llama 3.2 Community License del modelo original.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas en produccion.
- Alucinaciones: como todo modelo de 3B, tiende a inventar hechos; la ablacion no corrige este comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/Llama-3_2-3B-Instruct-BYM
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
