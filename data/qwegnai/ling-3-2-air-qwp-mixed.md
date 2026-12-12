# qwegnai/Ling-3.2-air-QWP-Mixed

## Resumen

Ling-3.2-air-QWP-Mixed es un pack de pesos cuantizados del modelo multimodal inclusionAI/Ling-3.2-air, publicado por el usuario qwegnai para su motor de inferencia Qwegn, un runtime escrito en Swift 6.2 y Metal 4 orientado exclusivamente a Apple Silicon. El modelo base es un transformer MoE multimodal de 124.000 millones de parametros totales con 5.500 millones activos por token, arquitectura bailing_moe_v3_vl, con vision integrada y una ventana de contexto nativa de 262.144 tokens.

La relevancia de este pack reside en la compresion: reduce el modelo original a 52,23 GiB mediante una mezcla de cuantizacion propietaria (SHVQ3_G64 para los expertos enrutados y HQ8_G32 para el tronco KDA/MLA, denso, NextN y ViT), alcanzando 3,41 bits por parametro. Esto permite ejecutar el modelo con residencia completa en memoria unificada de un Mac de 128 GB, algo imposible con los pesos en BF16.

No es un archivo safetensors, GGUF ni MLX: utiliza el contenedor propio QWP1 y solo carga en el motor Qwegn (version minima v0.36.0, recomendada v0.52.0 o superior). Por tanto, su interes practico esta acotado al ecosistema Apple Silicon con ese runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal con KDA, MLA y ViT) |
| Parametros totales | 124 B |
| Parametros activos | 5,5 B por token |
| Longitud de contexto | 262.144 tokens (rope_theta = 6.000.000) |
| Tipos de cuantizacion | SHVQ3_G64 (expertos enrutados, 3,25 bpw), HQ8_G32 (tronco y ViT, 8,50 bpw), BF16 y F32 (embeddings, normas, routers); media 3,41 bits/parametro |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no compatible con safetensors, GGUF ni MLX |
| Tamano del pack | 52,23 GiB (56.078.829.356 bytes, 64.116 tensores) |
| Hidden size | 2.560 |
| Vocabulario | 157.184 tokens |
| Capas del tronco | 42 (35 KDA full-rank no_kda_lora + 7 MLA con RoPE desacoplado) |
| MoE | 40 capas Group-Limited: 512 expertos enrutados top-8 + 1 compartido de 768, n_group=8, topk_group=4 |
| Vision | ViT de 27 capas, 1.152 dimensiones, 16 cabezas, VideoRoPE 3D [8, 12, 12] |
| Capa NextN | 1 capa MTP (L42) para decodificacion especulativa |
| KV cache | q4 (2.800 B/token), q8 (4.508 B/token), f16 (8.064 B/token) |

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de atencion: 35 capas con KDA (Kimi Delta Attention) de rango completo sin adaptadores LoRA de baja dimension, con conv_k=4 y cota inferior kda_lower_bound=-5, y 7 capas con MLA (Multi-head Latent Attention) de 512 dimensiones latentes, 32 cabezas, 128 dimensiones NoPE y 64 dimensiones con RoPE intercalado. El tronco se completa con 2 capas densas de 6.144 dimensiones y 40 capas MoE con enrutamiento limitado por grupos (top-8 sobre 512 expertos y grupo topk de 4), ademas de una capa NextN de prediccion multi-token en la posicion L42 que habilita decodificacion especulativa. La torre de vision es un ViT de 27 capas y 1.152 dimensiones con proyeccion lineal GELU de dos capas y RoPE 3D para video.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si documenta el autor del pack es el proceso de cuantizacion: los expertos enrutados (62.976 tensores) se comprimen con SHVQ3_G64, una cuantizacion vectorial esferica con transformada de Hadamard, mientras que las proyecciones KDA, MLA, el lm_head, la capa NextN y el ViT se mantienen en HQ8_G32. El autor reporta una comprobacion contra un oraculo PyTorch en FP16 con diferencia absoluta maxima inferior a 5e-3 y paridad del 100% en argmax greedy tanto en texto como en multimodal con MRoPE 3D.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento multimodal image-text-to-text: procesa imagenes y video mediante el ViT integrado con RoPE 3D.
- Recuperacion en contexto largo: el autor reporta 3/3 en la prueba de tres agujas a 16,9K, 67,0K y 137,4K tokens con KV en q4.
- Decodificacion especulativa mediante la capa NextN (MTP), con hasta 1,98 tokens por paso en modo predecible.
- Generacion de codigo: 79/100 en Code-100 (45/50 HumanEval, 34/50 MBPP) segun el autor.
- Capacidades agenticas: 64/88 (72,7%) en la evaluacion agentica reportada.
- Conformidad de API: 291/291 (100%) en llmprobe --full, segun el autor.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 128 GB: el pack cabe completamente en memoria unificada (51,40-52,82 GiB en CLI), lo que permite tener un modelo de 124 B ejecutandose sin acceso a disco ni a la nube. Adecuado para entornos con requisitos de privacidad estrictos.
- Analisis de documentos extensos: con 262.144 tokens de contexto nativo y recall verificado a 137,4K tokens, sirve para resumir contratos, informes tecnicos o expedientes completos en una sola pasada.
- Procesamiento de imagenes y video: la torre ViT de 27 capas con RoPE 3D permite tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de fotogramas de video, siempre que se active la carga de vision.
- Generacion de codigo en local: los resultados reportados en HumanEval y MBPP lo hacen util para autocompletado y generacion de funciones en entornos de desarrollo sin conexion, con la salvedad de que requiere el runtime Qwegn.
- Servicio HTTP local con cache de prefijo: el modo qwg serve reporta 7 ms en cache caliente de prefijo (540,1x de aceleracion), lo que lo hace viable como backend de un asistente personal con prompts de sistema largos y repetidos.
- Investigacion sobre cuantizacion extrema: el pack documenta con detalle la mezcla SHVQ3_G64 + HQ8_G32 y las metricas de fidelidad frente a un oraculo FP16, por lo que resulta util como referencia para estudiar el impacto de la cuantizacion mixta en modelos MoE multimodales.
- Prototipado agentico en Apple Silicon: el rendimiento en batching (151,0 tok/s con B=4, 205,4 tok/s con B=8 en decodeSum) permite experimentar con pipelines de agentes en una sola maquina.

## Benchmarks y rendimiento

Resultados reportados por el autor del pack, medidos en un Apple M5 Max (Mac17,6) con 128 GB de memoria unificada y GPU Apple10 NAX de 40 nucleos, con --kv-mode q4 --temperature 0 --no-profile:

| Metrica | Resultado |
|---|---|
| Prefill CLI (7,4K) | 3.204,1 tok/s |
| Prefill llmprobe (508 / 4,1K / 8,2K / 16,3K / 32,9K / 65,5K) | 2.320 / 3.128 / 2.856 / 2.410 / 1.774 / 1.135 tok/s |
| TTFT en frio / cache de prefijo caliente | 87 ms / 7 ms (540,1x) |
| Decodificacion estandar (CLI mtp=0) | 80,10 tok/s |
| Decodificacion especulativa NextN (CLI mtp=1) | 103,12 tok/s |
| Decodificacion especulativa (qwg serve) | 105,4 tok/s (rango 104,2-107,1, deriva 0,0%) |
| llmprobe especulativo predecible / novel | 118,5 tok/s (1,98 tok/step) / 89,8 tok/s (1,32x) |
| Batching B=4 / B=8 (decodeSum) | 151,0 / 205,4 tok/s |
| Fidelidad frente a oraculo PyTorch FP16 | diff max abs < 5e-3, 100% paridad argmax |
| API / capacidad / fidelidad llmprobe | 291/291 (100%) / 37/37 (100%, strong) / 36/36 (100%) |
| Agentico | 64/88 (72,7%) |
| Code-100 | 79/100 (45/50 HumanEval, 34/50 MBPP) |
| Core-10 | 10/10 (100%) |
| Recall de 3 agujas a 16,9K / 67,0K / 137,4K | 3/3 en las tres profundidades |

No se han publicado resultados de benchmarks independientes del modelo base en la informacion disponible; todas las cifras anteriores son autoevaluaciones del autor del pack.

## Requisitos de hardware

- Memoria: minimo 128 GB de memoria unificada en Apple Silicon para residencia completa. El pack ocupa 52,23 GiB y el uso residente reportado va de 51,40 a 54,96 GiB segun configuracion (CLI sin vision, CLI con NextN, o qwg serve con ViT y 4 GiB de cache).
- GPU: el autor midio sobre Apple M5 Max con GPU Apple10 NAX de 40 nucleos. No se documentan pruebas en M1, M2, M3 o M4; dado el requisito de 128 GB, solo los chips con esa configuracion de memoria son candidatos.
- GPU de consumo tipo RTX 4090 o A100/H100: no aplicable, porque el runtime Qwegn es exclusivo de Apple Silicon y Metal.
- Despliegue: exclusivamente mediante Qwegn (v0.52.0+ recomendado, v0.36.0 minimo), instalable desde github.com/qwegnai/qwegn. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Cache KV: modos q4 (2.800 B/token), q8 (4.508 B/token) y f16 (8.064 B/token), configurables con --kv-mode.
- Throughput: 80,10 tok/s en decodificacion estandar y 103-105 tok/s con NextN en el hardware citado; prefill de 3.204,1 tok/s a 7,4K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-QWP-Mixed (este pack) | 124 B totales / 5,5 B activos | 262.144 | QWP1, solo Qwegn en Apple Silicon | MIT | Hugging Face, 33 descargas |
| inclusionAI/Ling-3.2-air (modelo base) | 124 B totales / 5,5 B activos | 262.144 | Pesos originales del autor | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de tamano y categoria similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Compatibilidad restringida: el pack solo carga en el motor Qwegn y no es convertible directamente a safetensors, GGUF ni MLX. Queda inutilizado fuera del ecosistema Apple Silicon con ese runtime.
- Requisito de memoria elevado: 128 GB de memoria unificada como minimo para residencia completa; en configuraciones menores el modelo no cabe.
- Madurez del runtime: Qwegn es un proyecto con versionado reciente (v0.52.0) y el pack depende de una version minima concreta; cambios en el motor pueden romper la compatibilidad.
- Adopcion muy baja: 33 descargas y 1 like en el momento de la consulta, sin validacion independiente de las metricas reportadas.
- Metricas autoevaluadas: todos los benchmarks proceden del autor del pack; no hay verificacion externa.
- Idiomas soportados: no disponibles en la informacion proporcionada, lo que impide garantizar un rendimiento adecuado en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones especificas de factualidad.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Tool calling y modo thinking: no se confirma su soporte en la informacion disponible.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base (inclusionAI/Ling-3.2-air) no esta confirmada en la informacion proporcionada y podria imponer condiciones adicionales.
- Vision opcional: la carga del ViT se controla con --[no-]load-vision; sin el, las capacidades multimodales no estan disponibles.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Ling-3.2-air-QWP-Mixed
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Motor Qwegn: https://github.com/qwegnai/qwegn
