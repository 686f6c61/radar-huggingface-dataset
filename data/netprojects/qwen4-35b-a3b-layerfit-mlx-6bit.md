# netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-6bit es una compilacion cuantizada a 6 bits del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Group), empaquetada especificamente para Apple Silicon mediante el framework MLX. El modelo original es un mixture-of-experts (MoE) de tipo vision-lenguaje con 35B parametros totales y 3B activos por token, al que se anade una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Esta version, publicada por NetProjects el 4 de diciembre de 2026, resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware de Apple con memoria unificada, mediante una cuantizacion selectiva por capas.

La innovacion principal de esta build es el esquema LayerFit, que asigna 8 bits a las rutas criticas (proyecciones de atencion y atencion lineal, expertos compartidos, mezcladores de hiper-conexion, proyecciones key/value del n-gram, tabla de embeddings y cabeza de salida) y 6 bits a los expertos enrutados, que concentran la mayor parte de los parametros pero solo activan 8 de 256 por token. El resultado son 48,7 GB de pesos en 10 shards, con una fidelidad medida del 92,9% de acuerdo top-1 en texto y codigo y del 94,5% en respuestas de chat respecto a los pesos BF16 originales.

Es relevante ahora porque permite desplegar localmente un modelo multimodal con soporte de tool calling y vision en Macs de gama alta, algo que hasta la fecha requeria GPUs de datacenter. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la dependencia de un runtime no estandar (oMLX 0.8.5) limita de momento su integracion en pipelines convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-lenguaje con atencion lineal hibrida, hiper-conexiones y cabeza MTP; runtime MLX |
| Parametros totales | 56.823.261.843 (incluye 20B de embeddings n-gram; el modelo base declara 35B) |
| Parametros activos | 3B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en expertos enrutados (grupo 64); 8 bits en rutas always-on; tabla n-gram affine 6 bits (grupo 32); redondeo con matriz de importancia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 48,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35B parametros totales y 3B activos, disenado para entrada de texto e imagen (pipeline image-text-to-text). Incorpora atencion lineal hibrida, mezcladores de hiper-conexion entre capas, una tabla de embeddings n-gram de 20B parametros con proyecciones key/value propias y una cabeza de prediccion multi-token (MTP) nativa. Los detalles de composicion del dataset de entrenamiento, numero de tokens y proceso de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta build concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con el esquema LayerFit sobre los pesos BF16 del revision upstream `849378c8db0d4537b7c6731738147378729d8920`. La calibracion se realizo con 1.024 muestras de 512 tokens, capa a capa, generando matrices de importancia que guian el redondeo. La herramienta empleada fue oMLX 0.8.5 en modo enhanced con calibracion en streaming. La tabla n-gram de 17,9 GB se cuantiza por separado en affine 6 bits con grupo 32 y admite memory-mapping, lo que permite mantenerla en SSD y liberar RAM en equipos con menos memoria.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (entrada image-text-to-text) y respuesta a preguntas visuales.
- Tool calling / function calling estructurado, verificado en el paquete publicado.
- Uso del resultado de herramientas en pasos posteriores (multi-step con tool output).
- Generacion de codigo (evaluada en el conjunto de fidelidad de texto y codigo).
- Prediccion multi-token mediante cabeza MTP (potencial decodificacion especulativa).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo multimodal de 35B en un Mac Studio o MacBook Pro de gama alta mediante oMLX, sin conexion a servicios en la nube, aprovechando la memoria unificada y el memory-mapping de la tabla n-gram.
- Analisis de documentos con imagenes: responder preguntas sobre capturas, diagramas o formularios combinando entrada de imagen y texto en una sola peticion.
- Agente con herramientas en escritorio: integrar tool calling para que el modelo invoque funciones locales (lectura de ficheros, consultas a APIs) y encadene varios pasos, adecuado por la fidelidad del 94,5% en respuestas de chat.
- Prototipado offline de pipelines RAG multimodales: usar el runner `run_qwen4.py` incluido para validar recuperacion aumentada con imagenes antes de migrar a produccion.
- Generacion de codigo asistida en IDE sobre Apple Silicon: el modelo mantiene un 92,9% de acuerdo top-1 en texto y codigo respecto a BF16, suficiente para autocompletado y explicacion de fragmentos.
- Evaluacion de cuantizacion en investigacion: servir como referencia para comparar la degradacion de LayerFit 6-bit frente a las variantes 2.5, 3, 4 y 5 bits del mismo autor en estudios de compresion.
- Despliegue en equipos con RAM limitada: con `qwen4_ple_ssd_offload` y `moe_expert_offload_resident_fraction` a 0,25, mantener parte de los expertos en disco y solo una fraccion residente, aceptando menor velocidad a cambio de menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de fidelidad frente a los pesos BF16 originales:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,9% | 0,022 |
| Respuestas de chat (12 prompts) | 451 | 94,5% | 0,043 |

## Requisitos de hardware

- VRAM/RAM estimada: 48,7 GB de pesos; con overhead de runtime se recomienda al menos 56-64 GB de memoria unificada para carga completa.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M-series Max/Ultra). No compatible de forma nativa con CUDA (A100, H100, RTX 4090) al ser una build MLX.
- Cabe en consumer GPU: no en GPUs discretas de consumo; si en Macs de gama alta con 64 GB o mas. En equipos menores, usar offload de la tabla n-gram a SSD y de expertos MoE (referencia del autor: 6,8 GB de pico con 25% de residencia en la variante 3-bit sobre M5 Max).
- Opciones de despliegue: oMLX 0.8.5 (Homebrew), runner offline `run_qwen4.py` incluido. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el runner incluido usa decodificacion greedy y una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-6bit (este) | 35B (3B activos) + 20B n-gram | no disponible | Apache 2.0 | MLX safetensors | Solo Apple Silicon, runtime oMLX |
| Qwen4-35B-A3B (BF16 upstream) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Referencia de fidelidad; requiere mucho mas memoria |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B (3B activos) | no disponible | Apache 2.0 | MLX safetensors | Menor huella, mayor perdida de fidelidad |
| Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B (3B activos) | no disponible | Apache 2.0 | MLX safetensors | Permite offload agresivo en Macs pequenos |

## Limitaciones y advertencias

- Dependencia de runtime no estandar: Qwen4 no esta soportado en `mlx-lm` / `mlx-vlm` de serie; requiere oMLX 0.8.5 y versiones fijas de transformers, torch y xgrammar.
- Solo Apple Silicon: no ejecutable en GPUs NVIDIA ni en entornos CUDA habituales de produccion.
- Perdida de fidelidad no nula: 92,9% de acuerdo top-1 en texto y codigo implica divergencias respecto al BF16, con riesgo de degradacion en tareas sensibles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos generativos; no cuantificado por el autor.
- Idiomas soportados y longitud de contexto: no disponibles, lo que dificulta planificar despliegues multilingues o de contexto largo.
- Rendimiento en equipos con offload: el autor advierte que mantener expertos o la tabla n-gram en disco reduce la velocidad; el throughput no esta medido para esta variante de 6 bits.
- Uso comercial: permitido por Apache 2.0, pero la responsabilidad sobre la calidad de la cuantizacion recae en el usuario; NetProjects no esta afiliado a Alibaba.
- Repositorio sin descargas ni likes en el momento de la consulta: escasa validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variante 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Variante 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Variante 2.5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
