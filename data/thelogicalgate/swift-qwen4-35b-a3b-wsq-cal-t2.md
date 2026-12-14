# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T2

## Resumen

Swift-Qwen4-35B-A3B-WSQ-Cal-T2 es una cuantizacion calibrada del modelo ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con razonamiento abreviado, publicada por el usuario thelogicalgate. El modelo emplea una arquitectura MoE (mezcla de expertos) con capacidades multimodales de imagen a texto y esta empaquetado especificamente para Apple Silicon mediante la libreria MLX y el servidor MLX-Serve. Su proposito es ofrecer una version de alta eficiencia de memoria que mantenga la calidad del modelo original en equipos Mac con memoria unificada limitada.

La innovacion principal es el esquema WSQ-Cal (Weight-Sparsity Quantization con calibracion), que aplica calibracion de activaciones especifica del modelo base para reducir la divergencia KL en capas retenidas. Segun la model card, esta calibracion reduce la KL media de 40 capas en un 16,9 % (de 0,081 a 0,067) respecto a la version sin calibrar, manteniendo compatibilidad total con el plugin wsq.dylib de MLX-Serve sin sobrecarga en tiempo de ejecucion.

El modelo comprime las 120 bancadas de expertos MoE enrutados a 3,15 bits, mientras mantiene en 8 bits (g64) el tronco denso, la atencion, los expertos compartidos, el lm_head y la cabeza MTP de decodificacion especulativa. El codificador de vision se conserva integro en BF16. El resultado es un tamano en disco de 31,5 GB con un consumo de RAM activa de aproximadamente 19,5 GiB a contexto de 64K. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con vision encoder Qwen3-VL ViT y cabeza MTP nativa; disenada para MLX |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (modelo A3B, pero el dato exacto no figura en la informacion) |
| Longitud de contexto | 64K (referenciado en las metricas de RAM activa) |
| Tipos de cuantizacion | WSQ-Cal-T2: MoE enrutado a 3,15 bits; tronco denso/atencion/MTP en 8 bits g64; vision en BF16; tabla n-gram en 4 bits g32; 4,05 bpw efectivos en el tronco |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx); requiere plugin wsq.dylib para decodificar las bancadas MoE |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con "razonamiento mas rapido y mas corto" segun la model card. La arquitectura es MoE con 120 bancadas de expertos enrutados, atencion densa, expertos compartidos, capas GDN (probablemente gated delta net o similar), routers y normas. Incluye un codificador de vision Qwen3-VL ViT en BF16 y una cabeza MTP (multi-token prediction) nativa para decodificacion especulativa exacta.

El proceso de cuantizacion WSQ-Cal aplica calibracion de activaciones especifica del modelo base sobre datos held-out (prosa, codigo y STEM) para minimizar la divergencia KL. Las capas sensibles se mantienen en alta precision: atencion densa, GDN, expertos compartidos, lm_head y MTP en 8 bits g64; embeddings, routers y normas en BF16; vision en BF16. Solo las bancadas de expertos MoE se comprimen a 3,15 bits. La tabla n-gram de 4 bits (12,8 GB) se mapea en CPU bajo demanda. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento abreviado (variante "Swift" del modelo base).
- Generacion de codigo verificada end-to-end (218,5 tok/s en Python segun la model card).
- Capacidades multimodales de imagen a texto mediante el codificador Qwen3-VL ViT en BF16 (OCR de imagenes verificado con 0 errores).
- Recuperacion en contexto largo (needle retrieval verificado a 64K).
- Salida JSON estricta verificada.
- Decodificacion especulativa mediante cabeza MTP nativa de 8 bits.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en local para desarrolladores con Mac: el modelo alcanza 218,5 tok/s en generacion de codigo Python sobre MLX-Serve, lo que permite usarlo como asistente de codigo interactivo sin conexion a la nube.
- Procesamiento de documentos con OCR multimodal: el codificador de vision BF16 permite extraer texto de imagenes y capturas con 0 errores verificados, adecuado para digitalizacion de facturas o formularios en flujos locales.
- Recuperacion en contexto largo: con 64K de contexto y needle retrieval verificado, sirve para analisis de documentos extensos, resumenes de contratos o busqueda semantica sobre corpus grandes en un solo paso.
- Generacion de JSON estructurado para pipelines: la salida JSON estricta verificada lo hace apto para extraccion de datos y alimentacion de APIs en entornos de produccion locales.
- Razonamiento STEM y analisis tecnico: con PPL de 3,273 en STEM y KL de 0,061, mantiene calidad aceptable para tareas de matematicas y ciencia en equipos con memoria unificada limitada.
- Despliegue en Apple Silicon con memoria restringida: con ~19,5 GiB de RAM activa a 64K, cabe en Macs de 32 GB o superiores, permitiendo inferencia privada sin GPU dedicada.
- Prototipado de agentes multimodales: la combinacion de vision, contexto largo y salida estructurada permite construir prototipos de agentes que procesan imagenes y texto en local.

## Benchmarks y rendimiento

| Metrica | WSQ-Cal-T2 | WSQ-T2 (sin calibrar) | Delta |
|---|---|---|---|
| KL media 40 capas (held-out) | 0,06722 | 0,08086 | -16,9 % |
| PPL prosa | 8,454 | no disponible | - |
| KL prosa | 0,1254 | no disponible | - |
| PPL codigo | 2,142 | no disponible | - |
| KL codigo | 0,0153 | no disponible | - |
| PPL STEM | 3,273 | no disponible | - |
| KL STEM | 0,0610 | no disponible | - |
| Throughput generacion codigo Python | 218,5 tok/s | no disponible | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM activa estimada: ~19,5 GiB para el tronco LM a contexto de 64K, mas 0,83 GiB adicionales si se activa el codificador de vision BF16.
- La tabla n-gram de 4 bits (11,9-12,8 GiB) se mapea en CPU bajo demanda y no consume VRAM de GPU salvo que se active --ple-gpu.
- Tamano en disco: 31,5 GB (17,8 GB tronco LM + 0,89 GB vision BF16 + 12,8 GB tabla n-gram).
- GPU recomendadas: Apple Silicon M1 a M5 (el plugin wsq.dylib v1.0.3 soporta MSL 3.0+ para M1-M5). No esta disenado para GPUs NVIDIA o AMD.
- Cabe en Macs con memoria unificada de 32 GB o superior; en Macs de 24 GB requeriria desactivar vision y posiblemente usar el tier T1 o T0.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin wsq.dylib v1.0.3 (binario precompilado cerrado). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 218,5 tok/s en generacion de codigo Python segun la model card; no se proporcionan datos de latencia de prefill.

## Comparativa con modelos similares

| Modelo | MoE precision | Tronco efectivo | Disco | RAM activa @64K | KL 40 capas | Licencia |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-Cal-T2 | 3,15 bits | 4,05 bpw | 31,5 GB | ~19,5 GiB | 0,067 | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-Cal-T1 | 2,65 bits | 3,59 bpw | 29,5 GB | ~17,4-18,7 GiB | 0,110 | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-Cal-T0 | 2,15 bits | 3,13 bpw | 27,4 GB | ~15,4-15,5 GiB | 0,179 | Apache-2.0 |
| Swift-Qwen4-35B-A3B-WSQ-T2 (sin calibrar) | 3,15 bits | no disponible | no disponible | no disponible | 0,081 | Apache-2.0 |

No se dispone de comparacion con modelos de otros ecosistemas (por ejemplo, variantes GGUF para llama.cpp) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un plugin nativo cerrado (wsq.dylib) distribuido como binario precompilado sin codigo fuente; el autor advierte explicitamente de instalarlo bajo responsabilidad del usuario y recomienda verificar SHA-256, librerias enlazadas y simbolos importados antes de usarlo.
- Sin el plugin wsq.dylib v1.0.3 activado, MLX-Serve no puede decodificar las bancadas de expertos MoE y el modelo no funciona.
- Solo es compatible con Apple Silicon y MLX-Serve en versiones concretas (v26.12.4 o v26.12.2); no hay soporte para CUDA, ROCm ni otros runtimes.
- La calibracion WSQ-Cal se realizo sobre datos held-out de prosa, codigo y STEM; el rendimiento puede degradarse en dominios fuera de esa distribucion.
- El tier T2 introduce una divergencia KL media de 0,067 frente al modelo de 8 bits, lo que implica perdida de calidad medible respecto al original.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no detalla cobertura linguistica.
- Uso comercial permitido por licencia Apache-2.0, pero el plugin binario cerrado puede tener sus propias restricciones no especificadas.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve 26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve 26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guia de instalacion para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve (servidor): https://github.com/ddalcu/mlx-serve
- Variante WSQ-T2 sin calibrar: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Variante WSQ-Cal-T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T1
- Variante WSQ-Cal-T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-Cal-T0
- Analisis VirusTotal del binario v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
