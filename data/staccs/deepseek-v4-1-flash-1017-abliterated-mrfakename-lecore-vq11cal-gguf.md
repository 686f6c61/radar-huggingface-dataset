# staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF es una cuantizacion GGUF de un solo archivo del modelo abliterado `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated`, que a su vez deriva del `deepseek-ai/DeepSeek-V4.1-Flash-1017` original de DeepSeek. El trabajo de cuantizacion lo firma el usuario `staccs` y emplea una tecnica propia de cuantizacion vectorial de 11 bits calibrada por activaciones sobre los expertos enrutados, complementada con una mezcla de tipos q4_K y fp8 para el esqueleto denso. El resultado es un unico fichero de 103,43 GB que empaqueta un modelo MoE de aproximadamente 557 000 millones de parametros en los expertos enrutados, frente a los 106 804 millones declarados en safetensors para el modelo base.

La relevancia de esta ficha es doble. Por un lado, demuestra hasta donde llega hoy la compresion agresiva de un MoE de gran tamano: 1,39 bits por peso en los expertos enrutados con una similitud coseno ponderada de 0,909 respecto al profesor, y una perplejidad de 2,799 en contexto de 2k sobre WikiText-2. Por otro, incorpora un aparato conceptual poco habitual en el ecosistema (los circuitos Qwencoin, el warrant Leanify/1 y las tablas Engram) que conviene leer con cautela porque el propio autor mezcla afirmaciones tecnicas verificables con lenguaje promocional.

El modelo no funciona de forma autonoma: requiere un tower de vision, un drafter especulativo DSpark y las tablas Engram originales de DeepSeek (estas ultimas, unos 203 GB adicionales) para reproducir el comportamiento del modelo fuente. La licencia declarada es MIT, lo que facilita el uso comercial, pero el caracter abliterado y las afirmaciones no estandar de la model card exigen una evaluacion propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con esqueleto denso, tower de vision y tablas Engram n-gram |
| Parametros totales | 106 804 403 562 (declarados en safetensors del modelo base); 557 000 millones en expertos enrutados segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado hasta 16k en la model card) |
| Tipos de cuantizacion | VQ 11 bits (2048 entradas) en expertos enrutados y compartidos; q4_K en esqueleto denso, atencion, FFN de expertos compartidos, embeddings y cabeza de salida; fp8 en engram_wkv |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico de 103,43 GB) |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer con mezcla de expertos (MoE) de DeepSeek, en la variante V4.1-Flash-1017. El modelo base pesa 106 804 millones de parametros declarados en safetensors, aunque la model card habla de 557 000 millones en expertos enrutados, lo que sugiere que el recuento de safetensors corresponde a una parte del modelo o a un subconjunto de tensores. Esta discrepancia no se resuelve en la informacion disponible y conviene tratarla como una incertidumbre abierta.

El proceso de cuantizacion es el elemento diferenciador. Los expertos enrutados se comprimen con cuantizacion vectorial de 11 bits y codebooks de 2048 entradas, calibrada por activaciones con k-means ponderado sobre 65 536 tokens de calibracion, lo que arroja 1,39 bits por peso y una similitud coseno ponderada de 0,909 respecto al profesor. Los expertos compartidos usan la misma VQ de 11 bits con coseno 0,910. El esqueleto denso (atencion q_a, q_b, kv, output_a, output_b, FFN de expertos compartidos, indexer.attn_q_b en capas con gating, MTP main_proj y cabeza de salida) se emite en q4_K, y el token embedding tambien. El engram_wkv va en fp8. Las tablas Engram n-gram se usan sin modificar desde los shards originales de DeepSeek.

No hay informacion sobre el entrenamiento original del modelo DeepSeek (numero de tokens, composicion del dataset, RLHF o DPO). La model card menciona tambien un drafter especulativo DSpark (5,05 MiB) y un esqueleto denso en layout llama.cpp (605,8 MiB) como sidecars necesarios para servirlo. El autor afirma que el proceso paso un escaneo de tipos de fichero y una comprobacion de paridad de decodificacion contra los pesos fuente.

## Capacidades

- Generacion de texto en ingles con contexto largo (evaluado hasta 16k tokens en la model card).
- Razonamiento y matematicas heredados del modelo DeepSeek original, aunque sin benchmarks publicados en esta ficha.
- Vision por imagen: requiere el tower de vision `DeepSeek-V4.1-Flash.vision.gguf` (0,90 GiB) como sidecar.
- Decodificacion especulativa mediante el drafter DSpark, que acelera la generacion si se sirve junto al modelo.
- Tablas Engram n-gram para recuperacion de patrones de contexto largo, cargadas desde los shards originales de DeepSeek.
- Modo abliterado: el modelo ha sido modificado para eliminar la capa de rechazo, lo que cambia el comportamiento en temas sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre cuantizacion extrema de MoE: este modelo sirve como banco de pruebas para medir hasta donde llega la VQ de 11 bits en expertos enrutados, comparando perplejidad y acuerdo top-1 contra el profesor en distintos contextos.
- Despliegue de un modelo grande en hardware con VRAM limitada: al ocupar 103,43 GB en un unico GGUF, permite servir un MoE de gran tamano en nodos con 128 GB de VRAM o en configuraciones multi-GPU, algo inviable con los pesos en fp16.
- Generacion de texto en ingles con contexto largo: con ventana evaluada de 16k tokens y tablas Engram, es adecuado para resumir documentos extensos o mantener conversaciones multi-turno largas.
- Analisis de imagenes combinado con texto: el tower de vision permite procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas textuales.
- Experimentacion con decodificacion especulativa: el drafter DSpark permite medir la tasa de aceptacion y el ahorro de latencia en un MoE cuantizado, util para investigar tecnicas de aceleracion.
- Escenarios de generacion sin filtros de rechazo: al ser abliterado, puede emplearse en investigacion sobre sesgos, seguridad y comportamiento de modelos sin capa de rechazo, siempre con las salvaguardas adecuadas.
- Inferencia local en estaciones de trabajo con varias GPU consumer: con q4_K en el esqueleto y VQ en los expertos, es posible ejecutarlo en configuraciones de 4 a 8 GPU de 24 GB, aunque con latencia alta.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al profesor (modelo sin cuantizar), sobre WikiText-2 y con metricas de cola sobre los 1233 token ids reservados del tokenizer.

| Metrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad | 2,799 | 2,917 |
| KL media vs fuente | 0,600 | 0,597 |
| KL mediana vs fuente | 0,044 | 0,091 |
| Acuerdo top-1 con fuente | 80,3% | 78,5% |
| Masa basura en ids reservados (media) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF pesa 103,43 GB; se necesita al menos esa cantidad de VRAM sumada entre GPU y RAM del sistema para cargarlo, mas overhead de contexto y buffers.
- GPU recomendadas: configuraciones multi-GPU con 128 GB o mas de VRAM total, por ejemplo 8x RTX 4090 (192 GB), 4x A100 40 GB (160 GB) o 2x H100 80 GB (160 GB).
- GPU consumer: no cabe en una sola GPU de 24 GB; requiere al menos 4 a 5 GPU de 24 GB si se reparte el modelo, con latencia alta por los accesos a memoria.
- Opciones de despliegue: llama.cpp, Ollama (con limitaciones por tamano), vLLM y SGLang segun el autor, aunque la compatibilidad estricta con vLLM y SGLang para este GGUF concreto no esta verificada en la informacion disponible.
- Sidecars necesarios: tower de vision (0,90 GiB), drafter DSpark (5,05 MiB), esqueleto denso llama.cpp (605,8 MiB) y tablas Engram de DeepSeek (dos shards de 101,5 GB cada uno, unos 203 GB adicionales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (staccs VQ11) | 106,8B declarados / 557B en expertos | no disponible (evaluado a 16k) | MIT | GGUF 103,43 GB | Cuantizacion VQ 11 bits, abliterado, requiere sidecars |
| mrfakename/DeepSeek-V4.1-Flash-1017-abliterated | 106,8B | no disponible | no disponible | safetensors | Modelo fuente abliterado, sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 106,8B | no disponible | no disponible | safetensors | Modelo original de DeepSeek |

No hay datos de benchmarks comparativos publicados en la informacion disponible para establecer una comparacion de rendimiento con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card, lo que limita su uso en castellano u otros idiomas.
- El proceso de abliteracion elimina la capa de rechazo del modelo, lo que puede producir respuestas inapropiadas o daninas en temas sensibles; requiere filtros externos en produccion.
- Riesgo de alucinacion: la cuantizacion agresiva (1,39 bits por peso en expertos) introduce divergencia respecto al profesor, con un acuerdo top-1 del 80,3% en 2k y del 78,5% en 16k; la KL mediana sube de 0,044 a 0,091 al pasar de 2k a 16k.
- La model card mezcla afirmaciones tecnicas con lenguaje promocional sobre circuitos Qwencoin, warrants Leanify/1 y consenso QWork/1; estas afirmaciones no estan verificadas de forma independiente y no deben tomarse como capacidades estandar del modelo.
- Discrepancia entre los 106,8B declarados en safetensors y los 557B en expertos enrutados de la model card: conviene verificar el recuento real antes de planificar el despliegue.
- El modelo no es autonomo: sin el tower de vision, el drafter DSpark y las tablas Engram (estas ultimas de 203 GB), el comportamiento difiere del modelo fuente.
- La compatibilidad estricta con vLLM, SGLang y Transformers no esta verificada en la informacion disponible; el autor la afirma pero no aporta pruebas.
- Licencia MIT declarada, lo que permite uso comercial, pero el caracter abliterado puede incumplir politicas de proveedores cloud o de plataformas de despliegue.
- El repositorio tiene 8917 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-mrfakename-lecore-vq11cal-GGUF
- Modelo base abliterado: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (vision, drafter, esqueleto denso): https://huggingface.co/staccs/ds41-sidecars
- Perfil del autor de la abliteracion: https://huggingface.co/mrfakename
