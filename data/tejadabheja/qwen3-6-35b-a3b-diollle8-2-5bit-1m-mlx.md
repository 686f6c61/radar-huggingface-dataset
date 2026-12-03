# tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX

## Resumen

Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX es una cuantizacion extrema del modelo Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario tejadabheja. Se trata de un checkpoint nativo para Apple Silicon (MLX + kernels Metal propios) que comprime el backbone de texto de 35,95 mil millones de parametros en BF16 (unos 64,6 GB) hasta 2,5764 bits por peso, ocupando 10,388 GiB en disco y 9,89 GiB de RAM unificada en reposo (10,22 GiB con la cabeza MTP). El modelo base es un transformer MoE con 35,95B parametros totales y 3,0B parametros activos por token.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de clase 36B con razonamiento y codigo en MacBooks de 16 GB de memoria unificada, y alojar el modelo completo mas una cache KV de 1.000.000 de tokens en solo 13,03-13,36 GiB en equipos de 32 GB. El autor reporta velocidades de decodificacion de 47,96-49,64 tok/s con decodificacion especulativa MTP, y preserva el 100% de acierto en las pruebas puntuales de GSM8K (8/8) y de codigo funcional (4/4) respecto al modelo sin cuantizar.

Tecnicamente combina tres innovaciones: una asignacion mixta de bits por experto basada en puntuaciones de apalancamiento espectral (Top-48 expertos a 3 bits, 208 expertos "ligeros" a 2 bits por capa), un esquema GPTQ-Gosset-v3 con escritor de residuos selectivo, y una cache KV PolarQJL-BLUE de 2,594 bits por parametro con sesgo corregido mediante Wiener-BLUE. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), cuantizado con MLX + kernels Metal propios |
| Parametros totales | 35,95B (modelo base); 3.072.125.568 en safetensors del checkpoint cuantizado |
| Parametros activos | 3,0B por token |
| Longitud de contexto | 1.000.000 tokens (con cache KV PolarQJL-BLUE) |
| Tipos de cuantizacion | Mixta 2,5764 bpw: Top-48 expertos a 3 bits Gosset (3,25 bpw) + 208 expertos a 2 bits Gosset (2,25 bpw); KV a 2,594 bpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35,95B parametros totales y 3,0B activos por token, organizado en 40 capas MoE. La cuantizacion parte de los pesos BF16 del backbone de texto (~64,6 GB) y aplica un esquema mixto guiado por analisis espectral: el autor midio puntuaciones de apalancamiento por norma de operador sobre activaciones de validacion y observo una concentracion de ley de potencias extrema, donde los 48 expertos principales (18,75%) capturan el 73,3% de la energia espectral enrutada (Top-64 = 80,8%, Top-96 = 90,2%). En consecuencia, mantiene esos 48 expertos por capa a 3 bits Gosset y comprime la cola de 208 expertos a 2 bits Gosset.

El metodo de cuantizacion se denomina Residual-Writer Selective GPTQ-Gosset-v3 y se apoya en una retícula E8 (Gosset). Los kernels Metal personalizados (DioLLLE8MixedSwitchGLU) ejecutan el enrutamiento mixto 3/2 bits en un unico lanzamiento con inicializacion condicional de una LUT de 8 KB en SRAM por threadgroup, alcanzando ocupacion del 100% en Apple M5. La decodificacion especulativa combina MTP (multi-token prediction) con verificacion por sufijos autodeduplicante. La cache KV usa cuantizacion polar Householder de 2 bits con un boceto de signo residual PolarQJL de 1 bit en subespacio ortogonal y plegado de escalas Wiener-BLUE sin FLOPs. No se dispone de informacion sobre el entrenamiento original del modelo base (composicion del dataset, tokens, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Razonamiento matematico: el autor reporta 8/8 en una prueba puntual de GSM8K con temperatura 0.
- Generacion de codigo: 4/4 en pruebas de Python funcional, JSON y refactorizacion.
- Soporte de contexto largo: recuperacion exacta de aguja en 32K al 100% y ventana declarada de 1.000.000 de tokens.
- Decodificacion especulativa con MTP y verificacion por sufijos.
- Compatibilidad con API estilo OpenAI (tag openai-compatible).
- Capacidades multilingues: no disponible.
- Vision, audio y modo thinking: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en MacBook: el modelo cabe en 9,89 GiB de RAM sin MTP, por lo que puede ejecutarse en un MacBook de 16 GB y usarse como asistente de programacion local con buen rendimiento (48-49,6 tok/s) sin conexion a la nube.
- Analisis de repositorios completos: con una ventana de 1M tokens y una cache KV de solo 3,14 GiB, permite cargar bases de codigo enteras o documentacion extensa y hacer preguntas sobre ellas en un equipo de 32 GB.
- Procesamiento de documentos legales o academicos largos: la recuperacion exacta de aguja a 32K y el contexto de 1M permiten resumir y extraer informacion de contratos, papers o expedientes sin truncar.
- Prototipado de agentes locales: la compatibilidad con API estilo OpenAI facilita integrarlo en frameworks de agentes existentes y ejecutar bucles de razonamiento multi-paso en local.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas paso a paso, con la cautela de que las pruebas reportadas son puntuales (8/8) y no un benchmark exhaustivo.
- Inferencia en entornos con memoria limitada: al ocupar 13,03-13,36 GiB con contexto de 1M, es adecuado para portatiles Apple Silicon de 32 GB que no pueden alojar el modelo en 4 bits (18,17 GiB) ni en BF16.
- Despliegue de bajo consumo en flotas de Mac: el arranque en frio de 2,08 s y la carga en 2 shards reducen el tiempo de inicio en servicios que escalan instancias bajo demanda.

## Benchmarks y rendimiento

Datos medidos por el autor en un MacBook Pro con Apple M5 (32 GB de memoria unificada, 153,6 GB/s):

| Metrica | MLX-4bit oficial | DioLLLE8-3bit (v3) | DioLLLE8-2.5bit (este repo) |
|---|---:|---:|---:|
| Bits efectivos por peso | 4,50 bpw | 3,332 bpw | 2,5764 bpw |
| Disco del backbone | 19,001 GiB | 13,435 GiB | 10,388 GiB |
| RAM GPU en reposo | 18,169 GiB | 13,266 GiB | 10,220 GiB (9,89 sin MTP) |
| Carga en frio (SSD M5) | 5,46 s | 2,85 s | 2,08 s |
| Perplejidad WikiText-2 (16K @ 2K) | 5,8280 | 5,9193 | 6,3073 |
| Perplejidad Python 3.12 (8K @ 2K) | 1,6275 | 1,6924 | 1,8103 |
| GSM8K (temp=0) | no disponible | 8/8 (100%) | 8/8 (100%) |
| Codigo/JSON/refactor | 100% | 4/4 (100%) | 4/4 (100%) |
| Decodificacion de chat (MTP K=2 + sufijo) | 54,4 tok/s | 50,6-52,3 tok/s | 47,96-49,64 tok/s (41,6 base) |
| KV de 1M tokens | 19,07 GiB (FP16) | 3,7085 GiB | 3,1409 GiB (2,594 bpp) |
| Recuperacion de aguja a 32K | no disponible | 100% (28,34 tok/s) | 100% exacto (29,53 tok/s) |
| RAM total a 1M de contexto | 38,1 GiB (swap/OOM) | 16,97 GiB | 13,03-13,36 GiB (0 MB swap) |

## Requisitos de hardware

- RAM unificada: 9,89 GiB sin MTP y 10,22 GiB con MTP para los pesos; 13,03-13,36 GiB con contexto de 1.000.000 tokens.
- Cabe en MacBooks de 16 GB de memoria unificada segun el autor; en equipos de 32 GB deja 18+ GiB libres con contexto de 1M.
- GPU: exclusivamente Apple Silicon (Metal); los kernels estan optimizados para Apple M5 (ocupacion del 100% con 4 threadgroups por nucleo). No hay soporte para A100, H100 ni RTX 4090 en este checkpoint.
- Despliegue: libreria MLX con kernels Metal personalizados (diollle8_mlx); API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 47,96-49,64 tok/s de decodificacion de chat (pico 49,64), 41,6 tok/s sin decodificacion especulativa; prefill de WikiText-2 en 26,27 s y de Python en 13,26 s; recuperacion de aguja a 32K a 29,53 tok/s.
- Almacenamiento: 10,388 GiB en 3 shards de safetensors; carga en frio de 2,08 s en SSD de M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits/peso | RAM (reposo) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| DioLLLE8-2.5bit (este repo) | 35,95B (3,0B activos) | 1M | 2,5764 | 10,22 GiB | Apache 2.0 | Hugging Face (MLX) |
| DioLLLE8-3bit (v3, mismo autor) | 35,95B (3,0B activos) | 1M | 3,332 | 13,266 GiB | Apache 2.0 | Hugging Face (MLX) |
| MLX-4bit oficial (mlx-community) | 35,95B (3,0B activos) | no disponible | 4,50 | 18,169 GiB | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.6-35B-A3B (BF16) | 35,95B (3,0B activos) | no disponible | 16 | ~64,6 GB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La perplejidad se degrada respecto a 4 bits y 3 bits: 6,3073 frente a 5,8280 y 5,9193 en WikiText-2, y 1,8103 frente a 1,6275 y 1,6924 en Python. Las pruebas de GSM8K y codigo son puntuales (8 y 4 ejemplos) y no garantizan el mismo comportamiento en evaluaciones amplias.
- Exclusivo de Apple Silicon: requiere MLX y los kernels Metal propios; no es desplegable en GPU NVIDIA ni en CPU convencional sin reimplementacion.
- La cuantizacion sub-3-bit aumenta el riesgo de alucinacion y de errores en tareas de razonamiento largo o matematicas complejas; conviene validar en produccion.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingue del modelo base no se ha verificado tras la cuantizacion.
- No hay informacion sobre sesgos, tool calling, vision ni modo thinking en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion; los benchmarks son de un unico equipo (M5, 32 GB) y pueden no reproducirse en otros chips.
- El repositorio tiene 0 likes y 991 descargas, con actualizacion reciente; conviene verificar la integridad de los shards y la compatibilidad de versiones de MLX.

## Enlaces

- Hugging Face: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-2.5bit-1M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repo hermano 3-bit: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Repo Looped-Qwen3.8-27B: https://huggingface.co/tejadabheja/Looped-Qwen3.8-27B-DioLLLE8-1M-MLX
- Benchmark JSON: benchmark_v3_spectral_25bit_polar.json (referenciado en la model card, no enlazado)
- Script de benchmark: diollle8_mlx/benchmark_v3_dual_35b.py (referenciado en la model card, no enlazado)
