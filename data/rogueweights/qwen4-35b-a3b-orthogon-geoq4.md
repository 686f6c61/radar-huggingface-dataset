# RogueWeights/Qwen4-35B-A3B-Orthogon-GeoQ4

## Resumen

Qwen4-35B-A3B-Orthogon-GeoQ4 es un checkpoint derivado de Qwen/Qwen4-35B-A3B publicado por RogueWeights, distribuido en formato nativo MLX para Apple Silicon (etiqueta `omlx`) y orientado a investigacion local, demostracion formal de teoremas en Lean 4 / Mathlib y programacion de sistemas y algoritmos. Se construye mediante una fusion ortogonal guiada por geometria de pesos (`CF64`, proyeccion ortogonal sin conflictos en FP64) de cinco checkpoints: Qwen4-35B-A3B, Riemann-8K, AtArray-3, omp-v3-lora y oQ6e-mtp.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B con atencion lineal (DeltaNet SSM), hiper-conexiones, un indexador QSA de 10 capas, torre de vision de 27 bloques intacta y decodificacion especulativa nativa (MTP, "Lightning MTP lookahead"), con 131K tokens de contexto. Todos los expertos enrutados (10.240, repartidos en 40 capas x 256 expertos) se empaquetan tras un reequilibrado de calibracion SwiGLU (`Bal+Sort`) en `GeoQ4 g64` (18,12 GB), mientras las 592 proyecciones lineales del nucleo de razonamiento quedan en `Q8 g64` (1,91 GB).

El checkpoint es relevante porque propone una metodologia reproducible de fusion sin datos (herramienta `scry`, auditoria geometrica previa a la forja) y porque reduce el peso activo en ~8,3 GB frente al base de 6 bits, lo que da margen en Mac de 64 GB. Su licencia Apache 2.0 y su pipeline `image-text-to-text` lo hacen evaluable para investigacion, aunque solo declara ingles como idioma y su creador ha publicado apenas una vez (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet SSM + QSA indexer), hiper-conexiones, MTP y torre de vision (40 capas, 256 expertos enrutados por capa) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del checkpoint sugiere 35B-A3B, sin cifra verificada) |
| Parametros activos | No disponible |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | GeoQ4 g64 (`affine`) en 10.240 expertos enrutados; Q8 g64 en 592 proyecciones lineales; BF16 en 261 parametros (routers, norms, SSM); pesos congelados heredados de `oQ6e-mtp`; etiqueta global `6-bit` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria `mlx` (nativo MLX; sin GGUF ni adaptadores externos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (rev `c93e56b887`, pesos BF16 sin perdida) y aplica una fusion sin datos en tres bloques: (1) 310 proyecciones lineales del "nucleo de razonamiento" (`self_attn`, `linear_attn`, `mlp.shared_expert`), combinadas como `W_0 + 0.25·(W_Riemann − W_0)` y refinadas con proyeccion ortogonal conflict-free en FP64 (`CF64`) de los donantes `AtArray-3` y `omp-v3` con peso 0,125 cada uno, excluyendo los dos puntos de fusion de vision de `AtArray-3`; (2) 282 proyecciones de hiper-conexion y gate compartido, con la misma combinacion sin proyeccion ortogonal; (3) 261 parametros (40 routers MoE `mlp.gate`, `hc_norm`, `q_norm`, `k_norm`, `conv1d`, `A_log`, `dt_bias`), mantenidos en BF16. Los 10.240 expertos enrutados (`switch_mlp.{gate,up,down}_proj`) reciben la misma mezcla y despues un reequilibrado monomial exacto (`s_i = √(||d_i||/||u_i||)`) y una permutacion de neuronas por escala descendente de `||g_i||·||u_i||·||d_i||` antes de la cuantizacion a GeoQ4.

El autor declara una paridad FP64 de `2,16e-15` para la transformacion `Bal+Sort` en el forward, ortogonalidad entre donantes del orden de `cos = +0,000235` a `+0,000889` en 310 matrices, retencion del 99,996 % de la energia de `AtArray-3` y del 99,998 % de `omp-v3`, y una deriva del 0,36-0,62 % sobre el bus MTP `s1`. Se congela `lm_head` (deriva 0,000 %) tras detectar una desviacion del 7,16 % en `lm_head` de `Riemann-8K` con 18 % de deriva en puntuacion china de ancho completo; el autor reporta 0/51 de fuga CJK/puntuacion (`zh_leak = 0`). No se describe entrenamiento adicional, RLHF ni DPO: el proceso es una fusion de pesos y una recuantizacion, no un entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think (MTP lookahead nativo) en contexto de 131K tokens.
- Demostracion formal de teoremas en Lean 4 y Mathlib (version objetivo 4.24.0), segun la evaluacion interna del autor.
- Razonamiento matematico y modelado cientifico cuantitativo (donantes `Riemann-8K` y `AtArray-3`).
- Programacion asistida de sistemas y algoritmos (donante `omp-v3`).
- Entrada de imagen y texto (`image-text-to-text`): torre de vision de 27 bloques conservada sin modificaciones respecto de `oQ6e-mtp`.
- Capacidad de agente y tool calling: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado (`language: en`); el autor reporta audicion especifica contra fuga de caracteres chinos.
- Busqueda especulativa nativa MTP ("Lightning MTP") integrada en el checkpoint.
- Despliegue en Apple Silicon via `oMLX` con PLE (parameter lookup embedding) descargado a SSD.

## Casos de uso

- Demostracion formal de teoremas en Lean 4 / Mathlib: generar y reparar pruebas formales en un bucle de compilacion con `lake`; es el caso de uso principal segun el autor, con mejora declarada de 8 a 15 sobre 20 tareas no vistas de Mathlib 4.24.0.
- Investigacion matematica asistida: explorar conjeturas y formalizar pasos intermedios aprovechando los donantes especializados en `Riemann-8K` y el contexto de 131K tokens para mantener varios teoremas y lemas en ventana a la vez.
- Programacion de sistemas en estaciones compactas: generacion de codigo C, Rust o Assembly y analisis de algoritmos sobre un Mac de 64 GB con ~178 tok/s medios, suficiente para iteracion interactiva con un asistente de codigo.
- Razonamiento visual con imagen y texto: describir diagramas, extractar texto de figuras o revisar capturas de errores de compilacion gracias a la torre de vision de 27 bloques.
- Auditoria de fusiones de modelos: usar `scry` (herramienta del autor) para medir angulos entre deltas de pesos de checkpoints candidatos antes de fusionarlos, como paso previo en pipelines de investigacion reproducibles.
- Evaluacion comparativa local de MoE: usar el checkpoint como referencia en pruebas locales de agentes multi-paso con decodificacion especulativa MTP, dado que se distribuye con ese mecanismo ya integrado.
- Prototipado offline con privacidad total: ejecutar un modelo 35B-A3B cuantizado en un portatil Apple Silicon sin peticiones a la nube, util en entornos con datos sensibles o sin conectividad.

## Benchmarks y rendimiento

Los datos de benchmark proporcionados por el autor se refieren a una bateria propia ("3-suite local AI research gauntlet") de 51 puntos, no a benchmarks estandar publicos.

| Modelo | Blind PhD Finals (de 21) | 3-Axis Shootout (de 10) | Lean 4 / Mathlib v4.24.0 (de 20) | Total |
|---|---|---|---|---|
| Qwen4-35B-A3B-Orthogon-GeoQ4 | 19 | 6 | 8 -> 15 | 40 / 51 |
| Qwen4-35B-A3B-oQ6e-mtp (stock 6-bit) | No disponible | No disponible | No disponible | 37 / 51 |
| Noema-Riemann-27B | No disponible | No disponible | No disponible | 38 / 51 |
| Clean-5 | No disponible | No disponible | No disponible | 36 / 51 |

Rendimiento declarado en Apple Silicon (`oMLX` + MTP nativo): ~178 tok/s de media, 196 tok/s de pico, frente a 30-34 tok/s en modelos densos de 27B (5,5x) y 107-111 tok/s en el stock 6-bit `Qwen4-35B-oQ6e-mtp` (1,6x).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GPQA, etc.) en la informacion disponible.

## Requisitos de hardware

- RAM libre en Mac de 64 GB: el autor reporta 57 % libre (~36,5 GiB), ~8,3 GB menos de memoria activa que el base `oQ6e-mtp` (44 % libre).
- Tamano del repositorio: 40,7 GB; expertos enrutados en GeoQ4 g64 (18,12 GB) y proyecciones lineales en Q8 g64 (1,91 GB); `embed_tokens` y capa PLE (15,12 GB) quedan descargadas en SSD.
- Plataforma objetivo: Apple Silicon; libreria `mlx`; runtime recomendado `oMLX` con PLE offloaded a SSD.
- No se describen requisitos para GPU CUDA; opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas en la informacion disponible, al ser un checkpoint nativo MLX.
- Latencia y throughput: ~178 tok/s medios y 196 tok/s pico en Apple Silicon con `oMLX` + MTP; no se detalla el chip concreto usado.
- VRAM en GPU NVIDIA: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orthogon-GeoQ4 | 35B-A3B (nombre) | 131K | 40 / 51 (178 tok/s) | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-oQ6e-mtp | 35B-A3B (nombre) | No disponible | 37 / 51 (107-111 tok/s) | No disponible en la informacion proporcionada | MLX base del autor |
| Noema-Riemann-27B | 27B denso (nombre) | No disponible | 38 / 51 (30-34 tok/s) | No disponible | Denso |
| Clean-5 | No disponible | No disponible | 36 / 51 | No disponible | No disponible |

La comparativa se limita a la suite interna del autor; no hay datos de MMLU u otros benchmarks estandar para ninguno de los cuatro.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de calidad ni pruebas de terceros.
- Los benchmarks del autor son propios y no estandar (51 tareas internas); no deben interpretarse como rendimiento general.
- Solo ingles declarado; el autor realizo una auditoria especifica contra fuga de caracteres CJK y puntuacion china, pero no establece cobertura multilingue.
- Riesgo de alucinacion no cuantificado; en demostracion formal conviene validar cada prueba con el compilador Lean 4 / Mathlib.
- Restricciones de licencia: Apache 2.0 en este checkpoint, pero no se detallan las licencias de los donantes (Riemann-8K, AtArray-3, omp-v3-lora, oQ6e-mtp); conviene verificarlas antes de uso comercial.
- Unica plataforma soportada: MLX / Apple Silicon; no es portable directamente a CUDA o a formatos GGUF sin reconversion.
- Requiere RAM libre considerable (~36,5 GiB activos declarados) y descarga de la PLE a SSD; en Mac de 32 GB no hay informe de funcionamiento.
- El pipeline declarado es `image-text-to-text`, pero las capacidades de vision provienen del checkpoint congelado `oQ6e-mtp` y no fueron reevaluadas por el autor.
- No hay informacion sobre sesgos, filtros de seguridad, tool calling ni limitaciones de contexto mas alla de 131K.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Qwen4-35B-A3B-Orthogon-GeoQ4
- Repositorio de la herramienta `scry`: https://github.com/rogueweights/scry
- Perfil del autor en Hugging Face: https://huggingface.co/RogueWeights
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante xuntangmath/Qwen4-35B-A3B-Riemann-8K: https://huggingface.co/xuntangmath/Qwen4-35B-A3B-Riemann-8K
- Donante qpaig-mit/AtArray-3-Qwen4-35B-A3B: https://huggingface.co/qpaig-mit/AtArray-3-Qwen4-35B-A3B
- Donante wolfiesch/Qwen4-35B-A3B-omp-v3-lora: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Base cuantizada mlx-community/Qwen4-35B-A3B-oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
