# thalientlabs/Muse-Glimmer-1.5-30B-SubFP4

## Resumen
Muse-Glimmer-1.5-30B-SubFP4 es una version cuantizada a 2,125 bits con celosia E8 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por Thalient Labs bajo licencia Apache 2.0. Su objetivo es reducir de forma drastica la huella de memoria y acelerar la inferencia de un modelo de 30B con ventana de contexto de 262.144 tokens sobre GPU NVIDIA Blackwell.

La cuantizacion emplea el formato propietario SubFP4 (combinacion de NVFP4 y celosia E8), con una capa de cache KV hibrida denominada E8-KV que solo se aplica a las 13 capas de atencion global, mientras que las 39 capas de ventana deslizante mantienen cache BF16. Los pesos textuales seleccionados ocupan 7,63 GB en disco y aproximadamente 7,3 GiB cargados en vLLM.

Es relevante porque demuestra que un modelo de 30B con contexto de 262K puede servirse en una sola GPU de consumo o profesional con un pico de VRAM inferior a 11 GiB, algo imposible en BF16 denso (57,82 GiB en la misma tarjeta), manteniendo tool calling nativo, decodificacion con etiquetas think y pruebas de recuperacion en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (13 capas de atencion global con cache E8-KV y 39 capas de ventana deslizante con cache BF16); no se especifica mas detalle en la model card |
| Parametros totales | 7.545.194.816 (según metadatos del Hub; el modelo base se denomina 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (los metadatos del checkpoint se recortan de 1.048.576 a 262.144) |
| Tipos de cuantizacion | SubFP4 2,125 bits con celosia E8; capa de salida en NVFP4+r64; cache KV E8-KV en formatos `e8_k4v2` y `e8_k2v2_qjl` |
| Idiomas soportados | Ingles y multilingue (etiqueta generica `multilingual`; no se detalla lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards); libreria vLLM con extension `subfp4`; tambien admite cuantizacion QAT segun etiquetas |

## Arquitectura y entrenamiento
La model card no detalla el proceso de entrenamiento del modelo base ni del checkpoint cuantizado. Se sabe que deriva de `meta-models/Muse-Glimmer-1.5-30B`, que el checkpoint integra 809 tensores de vision preservados en BF16 (3,84 GB) y que la cuantizacion es del tipo QAT (quantization-aware training) combinada con una seleccion de pesos textuales por dispositivo. La innovacion principal es el esquema SubFP4 con celosia E8 y la cache KV E8-KV: los 4 shards suman 14,16 GB en disco, de los cuales 7,63 GB corresponden a pesos textuales seleccionados para GPU.

El checkpoint se ha validado para despliegue en vLLM 0.36.0 sobre Blackwell (`sm_120a`), con streaming de `embed_tokens` desde CPU fijada (`SUBFP4_CPU_EMBED=1`) que evita picos de carga en GPU. No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades
- Generacion de texto conversacional con contexto de 262.144 tokens.
- Razonamiento multi-paso mediante el parser `muse` de razonamiento (soporta etiquetas think en la salida).
- Tool calling y function calling nativos: soporta `--enable-auto-tool-choice` y parser `muse`, con 12/12 pruebas de `tools=[]` superadas.
- Capacidades de agente y ejecucion multi-turbo con prefijo cacheado (`--enable-prefix-caching`).
- Recuperacion de informacion en contexto largo: 3/3 pruebas de retrieval a 31,7K, 127,7K y 249,7K tokens.
- Capacidades multilingues (segun etiquetas del modelo).
- Vision: los tensores estan presentes en disco, pero la inferencia multimodal no ha sido probada.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a sus 262.144 tokens de contexto y a la cache de prefijos, con un pico de VRAM inferior a 11 GiB que permite desplegarlo en una tarjeta unica.
- Analisis de documentos extensos: informes legales, normativa o documentacion tecnica de hasta 250K tokens caben en una sola pasada; las pruebas de recuperacion a 249,7K tokens confirman que el modelo localiza informacion enterrada.
- Generacion de codigo con herramientas: el soporte nativo de tool calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD que invoquen APIs o ejecuten comandos.
- Asistentes con agentes: con `--enable-auto-tool-choice` y modo de razonamiento, es adecuado para agentes que encadenan busquedas, llamadas a funciones y reflexion intermedia.
- Despliegue en estacion de trabajo Blackwell: cabe en RTX PRO 6000 (96 GB) con margen amplio y, segun los calculos, potencialmente en tarjetas de 12 o 16 GB (aunque no probado), lo que habilita entornos de desarrollo local para investigacion.
- Evaluacion de cuantizacion en investigacion: util como referencia para estudiar el impacto de SubFP4 frente a BF16 en tareas de contexto largo (el autor reporta 77,75 tok/s frente a 24,32 tok/s en BF16).
- Servicio single-stream de alta concurrencia: con `--max-num-seqs` ajustable, puede atender varias peticiones simultaneas en GPU de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los datos tecnicos disponibles corresponden a mediciones del autor sobre 1× RTX PRO 6000 (96 GB) con vLLM 0.36.0, `subfp4==0.6.0` y ~249,6K tokens de prompt:

| Medicion (1× RTX PRO 6000) | `e8_k4v2` | `e8_k2v2_qjl` |
|---|---|---|
| Pesos GPU (safetensors textuales) | 7,63 GB (7,10 GiB) | 7,63 GB (7,10 GiB) |
| Capacidad KV | 282.800 tok (1,08× 262K) | 299.764 tok (1,14× 262K) |
| VRAM en reposo | 9,29 GiB | 9,15 GiB |
| Pico en arranque en frio | 9,91 GiB | 9,78 GiB |
| Pico activo a 250K | 10,13 GiB | 9,997 GiB |
| Decodificacion (128 tok) | 77,75 tok/s (116,7 s TTFT, 4.754 mJ/tok) | 66,87 tok/s (133,6 s TTFT, 5.044 mJ/tok) |
| Pruebas de recuperacion (31,7K / 127,7K / 249,7K) | 3/3 | 3/3 |
| API y tool calling | 7/7 API, 12/12 tools | 7/7 API, 12/12 tools |

Frente a BF16 denso en la misma GPU: -82,5 % de pico de VRAM, 3,20× mas rapido en decodificacion y -70,7 % de energia por token (4.754 frente a 16.239 mJ/tok).

## Requisitos de hardware
- VRAM estimada: pico activo de 10,13 GiB (`e8_k4v2`) o 9,997 GiB (`e8_k2v2_qjl`) con contexto de 250K; en reposo 9,29 / 9,15 GiB; arranque en frio 9,91 / 9,78 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB, `sm_120a`) probada; NVIDIA B200 (`sm_100a`) con soporte experimental; RTX 5090 y B300 incluidas en las etiquetas del modelo aunque no se detallan resultados.
- Compatibilidad: Hopper, Ada y Ampere no soportados. Tarjetas fisicas de 12 o 16 GB no han sido probadas, aunque la huella medida sugiere que podrian encajar.
- Metodo de despliegue: vLLM 0.36.0 con `--quantization subfp4_e8`, `subfp4==0.6.0` o `0.6.1`, y flags `--kv-cache-dtype e8_k4v2` o `e8_k2v2_qjl`. No se mencionan otras opciones (llama.cpp, Ollama, TGI).
- Rendimiento: 77,75 tok/s (`e8_k4v2`) y 66,87 tok/s (`e8_k2v2_qjl`) tras prompt de ~250K; TTFT de 116,7 s y 133,6 s respectivamente; consumo de 4.754 / 5.044 mJ por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SubFP4 | 30B (7,54B segun Hub; 2,125 bits) | 262.144 | Apache 2.0 | Cuantizacion SubFP4/E8 para Blackwell, solo vLLM |
| Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | no disponible | 57,82 GiB y 24,32 tok/s en la misma GPU segun el autor |
| Alternativas comparables de 30B | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias
- Solo se ha verificado la inferencia en modo texto: es obligatorio pasar `--language-model-only`. Los tensores de vision estan en disco pero el multimodal no ha sido probado.
- Compatibilidad restringida a NVIDIA Blackwell (`sm_120a`); B200 es experimental y Hopper, Ada y Ampere no estan soportados.
- Requiere fijar vLLM 0.36.0: las versiones posteriores pueden cambiar los valores por defecto de bloques KV en `sm_120a`.
- No se ha probado en GPU fisicas de 12 o 16 GB; los picos de memoria se midieron en una RTX PRO 6000 de 96 GB.
- Los resultados de OpenEvals son preliminares (estimaciones basadas en `gguf_memory.py` y ejecuciones en Docker con limite de 100 turnos sobre una muestra de 50 tareas); los resultados oficiales sin limite estan pendientes.
- El modelo se describe como 30B pero los metadatos del Hub reportan 7.545.194.816 parametros; conviene verificar la arquitectura real del modelo base antes de dimensionar recursos.
- Riesgo de alucinacion inherente a modelos de lenguaje, no medido en la informacion disponible. Sesgos no documentados.
- El autor no detalla lista de idiomas ni calidad en idiomas distintos del ingles.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el formato SubFP4 depende de una extension propietaria (`subfp4`) que hay que instalar por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/thalientlabs/Muse-Glimmer-1.5-30B-SubFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se ha verificado disponibilidad)
- Extension `subfp4` (pip): no disponible enlace directo en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
