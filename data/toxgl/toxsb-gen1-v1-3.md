# ToxGl/ToxSB-Gen1-v1.3

## Resumen

ToxSB Gen 1 v1.3 es un modelo de generacion de texto de 5.343.503.440 parametros desarrollado por ToxGl, construido como un fine-tune modular sobre el tronco congelado de Qwen/Qwen3.5-4B. Su proposito principal es la generacion de codigo de sistemas en C estricto (ISO C17/C23), con especial enfasis en tareas de programacion de bajo nivel, y se presenta como parte de una familia de modelos open-weights (ToxSB v1.0) que abarca desde 5,34B hasta 9,08B parametros.

El modelo emplea una arquitectura MoE (mixture of experts) modular con modulos de enrutamiento personalizados, manteniendo el tronco de texto de Qwen3.5-4B congelado de forma bit-exacta (426/426 tensores preservados por SHA-256), lo que el autor denomina "zero-forgetting". Esto significa que las capacidades generales de conocimiento e instrucciones del modelo base se conservan, mientras que las capacidades de codigo en C se mejoran mediante los modulos adicionales.

Es relevante ahora porque propone un enfoque de especializacion sin degradacion del modelo base, con licencia Apache 2.0 y soporte para despliegue local con cuantizacion automatica segun la VRAM disponible, orientado a desarrolladores que necesitan asistencia en programacion de sistemas en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE modular (custom_code) sobre tronco congelado Qwen/Qwen3.5-4B |
| Parametros totales | 5.343.503.440 |
| Parametros activos | ~4,2B–5,3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 (W8A16), INT4 g64, INT4 g32, INT4 mixed (tronco INT8 + routed INT4), NF4 (GPUs legacy) |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el tronco de texto de Qwen/Qwen3.5-4B, que permanece congelado de forma bit-exacta: los 426 tensores del tronco se preservan con verificacion SHA-256, lo que garantiza un 0% de olvido en las capacidades generales del modelo base. Sobre ese tronco se anaden modulos MoE con enrutamiento personalizado (custom_code), lo que eleva el total a 5,34B parametros con un rango de parametros activos estimado entre ~4,2B y ~5,3B segun la model card.

El entrenamiento se orienta a programacion de sistemas en C estricto (ISO C17/C23), con soporte de modo de razonamiento (etiquetas think) y modo no-think. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacada es el enfoque de "zero-forgetting" mediante congelacion criptografica del tronco, junto con un sistema de cuantizacion automatica por VRAM (`--quant auto`) que selecciona el nivel optimo segun la GPU detectada.

## Capacidades

- Generacion de codigo en C estricto (ISO C17/C23), incluyendo estructuras de bajo nivel como ring buffers lock-free.
- Generacion de codigo en C++ (evaluado en MultiPL-E C++).
- Razonamiento con modo thinking activable mediante `enable_thinking=True` en la plantilla de chat.
- Conversacion multi-turno con plantilla de chat.
- Seguimiento de instrucciones (evaluado en IFEval).
- Conocimiento general preservado del modelo base Qwen3.5-4B (evaluado en MMLU-Pro).
- Soporte multilingue limitado a ingles y ruso.
- Integracion con harnesses de agentes: hermes, opencode, cline, roo, continue, aider.
- Servidor local compatible con API de OpenAI mediante `toxsb serve gen1`.
- No se menciona soporte de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia en programacion de sistemas en C: el modelo genera codigo C17/C23 estricto, adecuado para tareas de bajo nivel como ring buffers lock-free, gestion de memoria y estructuras de datos concurrentes, donde su entrenamiento especifico supera al del modelo base.
- Integracion en harnesses de agentes de codigo: mediante `toxsb config` se configura el modelo en herramientas como aider, cline, roo, continue u opencode, aprovechando el servidor local compatible con OpenAI para flujos de edicion asistida.
- Despliegue local en GPUs de consumo: con cuantizacion INT4 (~3,9 GB) cabe en GPUs de 6 GB como RTX 3060 o 4050 Laptop, con velocidades de 86,5–97,8+ tok/s en RTX 3080 10GB, lo que permite uso interactivo en estaciones de trabajo modestas.
- Generacion de codigo C++ en pipelines de desarrollo: el rendimiento de 75,8% en MultiPL-E C++ lo hace util para autocompletado y generacion de funciones en proyectos C++.
- Evaluacion y verificacion de integridad de pesos: el script `verify_integrity.py` permite a investigadores verificar la preservacion bit-exacta del tronco congelado, util en estudios sobre olvido catastrófico y especializacion modular.
- Servidor de inferencia local para prototipado: `toxsb serve gen1` expone una API compatible con OpenAI con deteccion automatica de VRAM, adecuada para prototipos de aplicaciones que requieran generacion de codigo en C sin depender de servicios en la nube.
- Investigacion en arquitecturas MoE modulares: el enfoque de tronco congelado con modulos de enrutamiento personalizados sirve como referencia para experimentos de especializacion sin olvido.

## Benchmarks y rendimiento

Resultados medidos en Pure BF16 bajo harnesses identicos, comparados con el modelo base congelado Qwen/Qwen3.5-4B:

| Benchmark | Qwen3.5-4B congelado | ToxSB Gen 1 v1.3 | Delta / notas |
|---|---:|---:|---|
| McEval-C (50), 2304t | 22/50 (44,0%) | 29/50 (58,0%) | +7 vs base |
| xCodeEval-C (120), 2304t | 2/120 think / 35/120 no-think | 45/120 (37,5%) | +10 vs no-think, 22,5x vs think |
| MultiPL-E C++ (161), 1024t | no disponible | 122/161 (75,8%) | Verificado por tarea en JSONL |
| MMLU-Pro (anti-olvido) | baseline stock | -0,15 pp | 0% de olvido de conocimiento general |
| IFEval (anti-olvido) | baseline stock | +0,0..+0,6 pp | Seguimiento de instrucciones preservado |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos del modelo Gen 1):
  - INT4 g64 + INT8 lm_head: ~3,9 GB (GPUs de 6 GB).
  - INT4 g32 + INT8 lm_head: ~4,2 GB (GPUs de 8 GB).
  - INT4 mixed (tronco INT8 + routed INT4): ~5,1 GB (GPUs de 10–12 GB).
  - INT8 W8A16 + BF16 lm_head: ~6,4 GB (GPUs de 16 GB).
  - BF16 puro: ~10,7 GB (GPUs de 24+ GB).
  - NF4 (GPUs legacy sm < 8.0): ~3,9 GB.
- GPUs recomendadas: RTX 3060 / 4050 Laptop (6 GB, INT4), RTX 3070 / 4060 8G (INT4 g32), RTX 3080 10G / 3060 12G / 4070 12G (INT4 mixed), RTX 4060 Ti 16G / 4080 / 5080 (INT8), RTX 3090 / 4090 / 5090 / A100 (BF16).
- Cabe en GPU de consumo: si, desde 6 GB con cuantizacion INT4.
- Opciones de despliegue: `toxsb serve gen1` (servidor local compatible con OpenAI), `transformers` con `trust_remote_code=True`. Los modulos de enrutamiento personalizados no son compatibles con GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: 86,5–97,8+ tok/s en RTX 3080 10GB con INT4; 70,3–75,2+ tok/s con INT4 mixed; ~55–75+ tok/s con INT8. Mediciones de referencia realizadas sobre el modelo Gen 4 (mayor); Gen 1 corre igual o mas rapido con 2,4–7,5 GB menos de VRAM.
- Plataformas verificadas: NVIDIA CUDA (Windows nativo sin WSL y Linux). AMD ROCm y Apple Silicon MPS son experimentales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo C/C++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen 1 v1.3 | 5,34B (MoE modular) | no disponible | McEval-C 58,0%, MultiPL-E C++ 75,8% | Apache 2.0 | Hugging Face, repo toxsb |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | McEval-C 44,0%, xCodeEval-C 35/120 no-think | no disponible | Hugging Face |
| ToxSB Gen 4 (misma familia) | ~9,08B | no disponible | McEval-C 64,0% a 4096t | Apache 2.0 | Hugging Face (ToxGl) |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Techo de conocimiento general: al estar el tronco congelado criptograficamente, el conocimiento general no relacionado con codigo iguala al de Qwen/Qwen3.5-4B; no hay mejora en conocimiento general.
- Formato de ejecucion: los modulos de enrutamiento personalizados no son compatibles con GGUF, llama.cpp ni Ollama; es necesario usar `toxsb serve` o `transformers` con `trust_remote_code=True`.
- Alcance de plataformas: verificado fisicamente en NVIDIA CUDA (Windows nativo y Linux); AMD ROCm y Apple Silicon MPS son experimentales.
- Idiomas: solo ingles y ruso; no hay soporte declarado de castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la model card menciona politicas de nombre y uso responsable en ficheros LICENSE y NOTICE.
- Uso en produccion: la madurez del ecosistema (94 descargas, 0 likes, creado en diciembre de 2026) y las dependencias de codigo personalizado (`trust_remote_code=True`) exigen validacion adicional antes de desplegar en produccion.
- Contexto: la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen1-v1.3
- Repositorio GitHub (motor de inferencia, benchmarks y scripts de verificacion): https://github.com/ToxGL/toxsb
- Logs de benchmarks por tarea: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos ToxSB (Gen 1 – Gen 4): https://huggingface.co/ToxGl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
