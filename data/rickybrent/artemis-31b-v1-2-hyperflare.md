# rickybrent/Artemis-31B-v1.2-HYPERFLARE

## Resumen

Artemis-31B-v1.2-HYPERFLARE es un paquete de inferencia firmado y multi-arquitectura para el modelo de vision-lenguaje TheDrummer/Artemis-31B-v1.2, un finetune de Gemma 4 de 60 capas en BF16, emparejado con un cabezal de borrador MTP (multi-token prediction) de 4 capas tambien en BF16. Lo publica el usuario rickybrent como proyecto personal y no como producto oficial de Google, y esta empaquetado especificamente para el runtime Hyperflare v0.7.7 de NVIDIA, con ramas separadas para GPU Blackwell de escritorio (gb202, sm_120) y para el nodo DGX Spark (gb10, sm_121).

El paquete resuelve el problema de desplegar un modelo de 31B parametros con cache KV en BF16 sin cuantizar, vision integrada y decodificacion especulativa sobre hardware Blackwell con memoria limitada. Para ello exporta un nucleo unificado TP1+TP2 de 117,25 GiB con 432 vistas divergentes enrutadas por tensor-parallel, de modo que el mismo repositorio sirve tanto para una sola GPU como para dos en paralelo. Incluye cache KV circular con ventana deslizante, vision con mecanismo AreaBudget y soporte de tool calling.

Es relevante ahora porque demuestra un flujo de exportacion reproducible (recetas publicas, firma Ed25519, verificacion en vivo con metricas Prometheus) para modelos abiertos de gran tamano en las nuevas arquitecturas sm_120 y sm_121, y porque documenta rendimiento real medido en cuatro configuraciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 finetune, 60 capas) con cabezal MTP de 4 capas para decodificacion especulativa |
| Parametros totales | 31B (segun nomenclatura del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (limite de contexto configurado en todas las ramas) |
| Tipos de cuantizacion | BF16 sin cuantizar (pesos y cache KV en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache License 2.0 (campo `license: other` con `license_name: apache-license-2.0` y enlace a ai.google.dev/gemma/apache_2) |
| Formato de pesos | Formato propietario de Hyperflare v0.7.7 (nucleo TP1+TP2 unificado de 117,25 GiB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un finetune de Gemma 4 de 60 capas en BF16 (commit 6f8871c5) realizado por TheDrummer, al que se anade un cabezal de borrador MTP de 4 capas en BF16 (commit 66a75947) para decodificacion especulativa con anchos de especulacion 1, 2, 4 y 6. El paquete Hyperflare exporta un nucleo unificado TP1+TP2 con 432 vistas divergentes enrutadas por tensor-parallel, de forma que el runtime selecciona automaticamente la rama gb202 o gb10 segun la GPU detectada y ejecuta TP1 o TP2 desde la misma descarga.

La innovacion tecnica principal es la combinacion de cache KV en BF16 sin cuantizar con cache KV circular de ventana deslizante, vision mediante AreaBudget y decodificacion especulativa MTP. El export se genero con Hyperflare v0.7.7 (commit 7af47681) y las recetas de local-inference-lab/hyperflare-recipes (commit fcdc6a5c), con los flags `--tp 1,2 --max-concurrency 1:2,2:4 --prefill-chunk-size 4096 --mtp-draft-tokens 5 --speculative-token-capacity 6 --kv-cache-dtype bf16 --autotune-effort default` y `--ranks 2 --roce-ring` en gb10. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 31B parametros con contexto de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con vision AreaBudget; verificado con una prueba de PNG solido de 64x64.
- Tool calling / function calling; verificado en vivo con una llamada a la herramienta `get_weather`.
- Decodificacion especulativa mediante cabezal MTP con anchos de 1, 2, 4 y 6 tokens.
- Cache KV circular de ventana deslizante con pool de hasta 1.534.976 tokens en TP2.
- Soporte de concurrencia configurable: 2 peticiones de texto y 2 de imagen en TP1; 4 y 4 en TP2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncar, con 2 o 4 peticiones concurrentes segun la configuracion.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en una misma sesion.
- Agentes con tool calling: la verificacion en vivo con `get_weather` confirma que el modelo puede invocar funciones externas, habilitando flujos de agente multi-paso en entornos controlados.
- Generacion de codigo asistida: un modelo de 31B con contexto de 262K tokens es adecuado para completar y revisar codigo en repositorios grandes, siempre que se despliegue en hardware Blackwell compatible.
- Servicio de inferencia local en estacion de trabajo: con una RTX PRO 6000 de 96 GB en TP1 se obtienen 45,1 tok/s y 21,8 ms de TPOT, suficiente para uso interactivo individual.
- Despliegue en cluster de dos nodos DGX Spark: con TP2 sobre RoCE-ring se alcanzan 13,0 tok/s y 75,6 ms de TPOT, util para prototipos en infraestructura de bajo consumo.
- Decodificacion especulativa para reducir latencia: el cabezal MTP con aceptacion del 27-32% permite acelerar la generacion en escenarios de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de rendimiento en vivo con `flare v0.7.7`:

| Plataforma / despliegue | Pool KV (tokens) | Memoria | Wall tok/s | GPU decode tok/s | TPOT | Aceptacion MTP | Tools | Vision |
|---|---:|---|---:|---:|---:|---:|---|---|
| gb202-tp1 (1x RTX PRO 6000) | 421.888 | 97.210 MiB VRAM | 45,1 | 45,9 | 21,8 ms | 130/480 (27,1%) | PASS | PASS |
| gb202-tp2 (2x RTX PRO 6000) | 1.534.976 | 97.225 / 97.205 MiB VRAM | 78,2 | 80,5 | 12,4 ms | 130/411 (31,6%) | PASS | PASS |
| gb10-tp1 (1x DGX Spark) | 524.288 | 113Gi / 123Gi RAM (9,7Gi libres) | 7,2 | 7,28 | 137,3 ms | 133/446 (29,8%) | PASS | PASS |
| gb10-tp2-cluster (2x DGX Spark) | 1.048.576 | 85Gi / 123Gi RAM en rank 0 (37Gi libres) | 13,0 | 13,23 | 75,6 ms | 125/461 (27,1%) | PASS | PASS |

## Requisitos de hardware

- VRAM estimada: 97.210 MiB en gb202-tp1 (una RTX PRO 6000 de 96 GB) y 97.225 / 97.205 MiB por GPU en gb202-tp2 (dos RTX PRO 6000). En DGX Spark, 113 GiB de 123 GiB de RAM unificada en TP1 y 85 GiB en rank 0 en TP2.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120) en configuracion TP1 o TP2 por PCIe; NVIDIA DGX Spark (sm_121) en TP1 o TP2 por RoCE-ring.
- GPU de consumo: no cabe en GPU consumer; el nucleo unificado ocupa 117,25 GiB y requiere sm_120 o sm_121.
- Opciones de despliegue: exclusivamente el runtime `flare` v0.7.7 de NVIDIA (repositorio NVIDIA/hyperflare-inference). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,1 tok/s y 21,8 ms de TPOT en gb202-tp1; 78,2 tok/s y 12,4 ms en gb202-tp2; 7,2 tok/s y 137,3 ms en gb10-tp1; 13,0 tok/s y 75,6 ms en gb10-tp2-cluster.
- Asignacion fija por rank: 59,97 GiB en gb202-tp1, 33,52 GiB en gb202-tp2, 59,94 GiB en gb10-tp1 y 33,36 GiB en gb10-tp2-cluster; grafos por rank: 30 en TP1 y 35 en TP2.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Artemis-31B-v1.2-HYPERFLARE | 31B | 262.144 | Apache 2.0 | Hyperflare v0.7.7 (sm_120 / sm_121) |
| TheDrummer/Artemis-31B-v1.2 | 31B | No disponible | No disponible | Formato original del modelo base |
| TheDrummer/Artemis-31B-v1.2-MTP | No disponible (cabezal MTP de 4 capas) | No disponible | No disponible | Cabezal de borrador para especulacion |

## Limitaciones y advertencias

- El propio autor advierte de que los cabezales de borrador MTP pueden afectar a las respuestas del modelo.
- El nucleo exporta `temperature = 1` fijo en los metadatos de muestreo, lo que impide ajustar la temperatura y hace que la aceptacion de MTP fluctue entre muestras.
- Es un proyecto personal de rickybrent, no un producto oficial de Google; el soporte y las garantias son limitados.
- La licencia declarada es Apache 2.0, pero el campo de la model card indica `license: other` con enlace a los terminos de Gemma de Google; conviene revisar LICENSE, NOTICE y THIRD_PARTY_NOTICES.md antes de uso comercial.
- El despliegue esta restringido a Hyperflare v0.7.7 y a GPU sm_120 o sm_121; no hay soporte documentado para otros runtimes ni para GPU consumer.
- El repositorio ocupa 125,9 GB y el nucleo unificado 117,25 GiB, lo que exige hardware de gama alta.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico del finetune.
- El modelo base es un finetune de terceros sobre Gemma 4; la calidad final depende de ese finetune y no se han publicado evaluaciones de calidad.
- La firma Ed25519 del publicador (huella 5deb049111540799f1bf1da1eb1b912f1015313d7a10b743318d70cd5e0ed45e) debe verificarse antes de ejecutar el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/rickybrent/Artemis-31B-v1.2-HYPERFLARE
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Cabezal MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Runtime Hyperflare v0.7.7: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.7
- Repositorio de recetas: local-inference-lab/hyperflare-recipes (commit fcdc6a5c)
- Licencia Gemma: https://ai.google.dev/gemma/apache_2
