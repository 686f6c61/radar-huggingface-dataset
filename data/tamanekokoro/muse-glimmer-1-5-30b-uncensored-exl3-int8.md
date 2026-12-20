# tamanekokoro/Muse-Glimmer-1.5-30B-Uncensored-EXL3-INT8

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-EXL3-INT8 es una cuantizacion EXL3-INT8 (4 bits por peso) del backbone de texto de `meta-models/Muse-Glimmer-1.5-30B`, fusionada con un LoRA rank-1 "uncensored" en formato GGUF procedente de `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF` e integrada con pesos destilados de un indexador QSA (Qwen Sparse Attention). El modelo lo publica el mantenedor `tamanekokoro` (mismo autor en GitHub como `Tamanekokko`) y esta pensado para ejecutarse con la rama `feat/muse-glimmer` de su runtime `shelf`.

La relevancia tecnica de esta ficha radica en dos aspectos: por un lado, es un checkpoint cuantizado a 4.0 bpw con validacion estructural de 416 tensores EXL3 y validacion en hardware real con tensor parallelism sobre dos RX 9060 XT de 16 GB (`gfx1200`); por otro, incorpora un indexador QSA que permite atencion dispersa sobre las 13 capas `full_attention` con un presupuesto de 2048, manteniendo paridad token a token frente a la atencion densa en pruebas NIAH de hasta 12K tokens.

El repositorio ocupa 17.4 GB e incluye unicamente el backbone de texto, la cabeza `lm_head` y los pesos del indexador; no incluye los pesos del codificador de vision, aunque `vision_config` permanezca en `config.json`. Se distribuye bajo licencia Apache 2.0, heredada del modelo base y del GGUF uncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa QSA (Qwen Sparse Attention) e indexador destilado; 13 capas `full_attention` en los indices [3, 7, ..., 51] |
| Parametros totales | No disponible de forma verificada. El recuento de parametros de la model card figura como no verificado y no debe usarse para inferir tamano de pesos ni VRAM. El nombre del checkpoint indica 30B, pero no se confirma en la informacion proporcionada |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita. Validado experimentalmente hasta 12K tokens (NIAH con 11.896 tokens); `indexer_budget = 2048` |
| Tipos de cuantizacion | EXL3-INT8 (4.0 bpw, `head_bits = 16`, `out_scales = always`); `embed_tokens` en `int8_w32`; indexador QSA en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 1.915 tensores, 17.381.691.800 bytes) + `model-qsa-indexer.safetensors` (105,64 MiB, 39 tensores BF16) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del backbone de texto de `meta-models/Muse-Glimmer-1.5-30B` mediante el cuantizador `shelf` (rama `feat/muse-glimmer`, fork de `kusuriya-labs/shelf`), en formato EXL3 v1.5.0 con `mul1 = 0x00DCD12D`. La calibracion se realizo con 250 filas por 2048 columnas y se valido estructuralmente con `tools/quantize/validate_exl3.py` (416 tensores EXL3 correctos). Sobre el modelo base se fusiono un LoRA rank-1 "uncensored" en GGUF (`Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf`) mediante `tools/quantize/merge_muse_glimmer_lora.py`.

La innovacion principal es la integracion del indexador QSA, un conjunto de 39 tensores BF16 repartidos en las 13 capas `full_attention` (indices 3, 7, ..., 51) con `indexer_budget = 2048`. El indexador se destilo en una A100 de Colab hasta alcanzar una divergencia KL de 0.1841 y un `Recall@2048` del 98,74%. El runtime `shelf` implementa kernels de atencion paginada optimizados para ventana deslizante y `q_per_kv=16`, con despacho nativo del indexador QSA. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo `text-generation`.
- Razonamiento de contexto largo con atencion dispersa QSA: validado con recuperacion de aguja (NIAH) al 100% en ventanas de 5.760 y 11.896 tokens.
- Paridad funcional con atencion densa `full_attention`: coincidencia exacta token a token en las pruebas realizadas (64/64 en contexto corto y 6K, 36/36 en 12K hasta la etiqueta de fin de mensaje).
- Comportamiento "uncensored": el LoRA fusionado reduce los rechazos respecto al modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingues.
- No se documenta modo de razonamiento extendido (etiquetas think), vision ni audio. Aunque `vision_config` permanece en `config.json`, los pesos del codificador de vision no estan incluidos en el repositorio.

## Casos de uso

- Recuperacion de informacion en documentos largos: el modelo mantiene 100% de precision en NIAH hasta casi 12K tokens con el indexador QSA activo, lo que lo hace adecuado para preguntas y respuestas sobre contratos, informes o expedientes que caben en esa ventana.
- Generacion de texto en produccion con requisitos de privacidad: al ejecutarse en local sobre dos GPU de consumo con 16 GB (RX 9060 XT) mediante el runtime `shelf`, permite desplegar generacion de texto sin enviar datos a servicios externos.
- Asistentes conversacionales sin filtros de contenido: el LoRA uncensored reduce los rechazos, util en entornos de investigacion sobre seguridad, red teaming o generacion creativa sin restricciones editoriales.
- Evaluacion de tecnicas de atencion dispersa: el checkpoint sirve como banco de pruebas reproducible para comparar QSA frente a atencion densa, ya que el autor publica metricas de latencia, throughput y paridad token a token.
- Prototipado de pipelines de contexto largo en ROCm: al estar validado en `gfx1200` con TP=2, es una opcion para equipos que desarrollan sobre GPUs AMD y necesitan un modelo cuantizado con soporte nativo de kernels paginados.
- Base para destilacion o ajuste fino posterior: al ser un checkpoint Apache 2.0 con pesos safetensors y separacion clara entre backbone e indexador (`model-qsa-indexer.safetensors`), permite reentrenar el indexador o aplicar nuevos LoRA sin tocar el backbone cuantizado.

## Benchmarks y rendimiento

El autor publica mediciones en hardware real (2x RX 9060 XT 16 GB, `gfx1200`, TP=2, temperatura 0) comparando atencion densa frente a QSA con `indexer_budget=2048`:

| Prueba | Denso (`full_attention`) | QSA (`indexer_budget=2048`) | Paridad |
|---|---|---|---|
| Corto (14 a 64 tokens) | 56,7 ms / 29,31 tok/s | 63,3 ms / 28,89 tok/s | 64/64 tokens exactos |
| NIAH 6K (5.760 tokens) | 2.777,5 ms / 25,52 tok/s | 3.522,5 ms / 25,44 tok/s (3.477,3 ms / 25,45 tok/s integrado) | Aguja 100%, 64/64 tokens exactos |
| NIAH 12K (11.896 tokens) | 6.165,4 ms / 24,29 tok/s | 6.823,4 ms / 25,19 tok/s (+3,7% en decodificacion) | Aguja 100%, 36/36 tokens exactos hasta la etiqueta de fin de mensaje |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros figura como no verificado en la model card y el autor advierte explicitamente de no inferir VRAM a partir de el. Como referencia objetiva, el repositorio pesa 17,4 GB en disco, lo que da una cota inferior del espacio de pesos en memoria.
- GPU validadas por el autor: 2x AMD RX 9060 XT de 16 GB (`gfx1200`) con tensor parallelism (TP=2). No se documentan pruebas en NVIDIA.
- GPU recomendadas: no disponibles; el runtime `shelf` se compila para objetivos HIP/ROCm o CUDA, segun indica el autor.
- Cabe en GPU de consumo: si, segun la validacion del autor con dos RX 9060 XT de 16 GB. No se documenta ejecucion en una sola GPU de consumo.
- Opciones de despliegue: `shelf-compute` y `shelf-server` desde la rama `feat/muse-glimmer` de `Tamanekokko/shelf`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,31 tok/s en generacion corta y 24,29 a 25,52 tok/s en contexto largo (TP=2, 2x RX 9060 XT, temperatura 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-EXL3-INT8 | No verificado (nombre indica 30B) | Validado hasta 12K | NIAH 100% hasta 12K; 24 a 29 tok/s en 2x RX 9060 XT | Apache 2.0 | Hugging Face, runtime `shelf` |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face |
| tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer | No disponible (solo indexador, 105,64 MiB) | No aplica | No disponible | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias del mismo tamano o categoria.

## Limitaciones y advertencias

- Solo contiene backbone de texto e indexador QSA: los tensores del codificador de vision no estan presentes aunque `vision_config` figure en `config.json`, por lo que no debe esperarse funcionamiento multimodal.
- El comportamiento de contexto largo solo se ha validado hasta 12K tokens; no hay evaluaciones por encima de ese limite.
- No se han evaluado suites de perplexidad ni benchmarks estandar (MMLU, codigo, matematicas).
- El LoRA uncensored reduce los rechazos frente al modelo base; el autor recomienda desplegar con salvaguardas a nivel de aplicacion.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM ni tamano de pesos.
- Requiere un runtime especifico (rama `feat/muse-glimmer` de `shelf`); no hay soporte documentado en ecosistemas estandar como vLLM o llama.cpp, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede implicar riesgos legales y reputacionales que deben gestionarse en la capa de aplicacion.
- No se documentan sesgos conocidos ni idiomas soportados; la ausencia de informacion sobre multilingueismo impide asumir cobertura fuera del idioma de entrenamiento del modelo base.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-Uncensored-EXL3-INT8
- Indexador QSA independiente: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF uncensored de origen: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Runtime `shelf` (rama `feat/muse-glimmer`): https://github.com/Tamanekokko/shelf/tree/feat/muse-glimmer
- Fork original de `shelf`: https://github.com/kusuriya-labs/shelf
