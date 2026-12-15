# overlkd/HOTROD-CODER-v1-BCQ

## Resumen

HOTROD-CODER v1 (BCQ) es una cuantización de aproximadamente 3 bits del modelo MoE Qwen/Qwen4-35B-A3B, realizada por OVERLKD Studio (estudio independiente de videojuegos) en el formato propietario BCQ para ejecutarse en una placa AMD BC-250 (antigua placa de minería de criptomonedas) con 16 GB de memoria GDDR6 compartida. El objetivo del proyecto es disponer de un asistente de código local sin coste por token, orientado a la escritura y corrección de código de videojuegos (C++ de Unreal y Godot, GDScript, Python y JavaScript).

El modelo conserva la arquitectura MoE del original (35B parámetros totales, ~3B activos por token) y se distribuye en 12,0 GiB de pesos residentes, con una tabla n-gram de 10,9 GB leída desde disco. La calibración es code-first (196.608 tokens, mayoritariamente código y sesiones de tool calling) y asigna bits por experto y por profundidad de capa, con un promedio de 2,68 bits por peso de experto. Se ejecuta sobre el motor open source HOT ROD (fork Vulkan de PreonStar, licencia MIT) y también en PreonStar upstream.

Es relevante porque demuestra cuantización extrema (≈3 bits) de un MoE de 35B en hardware de consumo reciclado, con decodificación de 94–160 t/s en PreonStar y 124–149 t/s en el motor HOT ROD, además de una aceleración de copia de hasta 406 t/s cuando el texto generado ya aparece en el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), cuantizado en formato BCQ |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 32K en los benchmarks publicados (perfiles 32K/64K mencionados en el motor) |
| Tipos de cuantizacion | BCQ: expertos en GPTQ con rotación Walsh-Hadamard y codebooks 2D (`pv2` ≈2,1 bits, `pv25` ≈2,6 bits, `nf4b` 4 bits); tronco denso `q6r`/`q8r`; capa de salida FlashHead agrupada. Media de 2,68 bits por peso de experto |
| Idiomas soportados | en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (894 tensores, mismo layout que Trecto/Qwen4-35B-A3B-BCQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B parámetros totales y ~3B activos por token. La cuantización BCQ, creada por Trecto para PreonStar, aplica GPTQ con rotación Walsh-Hadamard a los expertos, almacenados en codebooks vectoriales 2D de baja precisión (`pv2`, `pv25`) o en 4 bits (`nf4b`), mientras que el tronco denso usa `q6r`/`q8r` y la capa de salida emplea una "FlashHead" agrupada. El repositorio mantiene exactamente los 894 tensores y el layout de Trecto/Qwen4-35B-A3B-BCQ, por lo que carga en el mismo motor.

La aportación de OVERLKD es la asignación de bits: calibración code-first con 196.608 tokens (C++ de Unreal y Godot, GDScript, Python, JavaScript y sesiones de tool calling en formato Qwen4, con poca presencia de chat, matemáticas y Wikipedia); cada uno de los 10.240 expertos recibe su propio códec según su masa de enrutamiento y estadísticas de activación; y se midió el daño por grupo de capas, dando más bits a las capas tempranas (3,05 bits/peso en la capa 0 frente a ~2,4 en las capas 30–39). Resultado: 9.378 expertos en `pv2`, 7.073 en `pv25` y 4.029 en `nf4b`. La divergencia KL frente al BF16 original es de 0,017–0,051 en código held-out y 0,168 global; como comparación, un GGUF de 2 bits del mismo base (GSQ-RCO Q2_K_XL) obtuvo 0,07–0,12 en código. No se detalla el proceso de entrenamiento del modelo base (datos, RLHF/DPO), solo la cuantización.

## Capacidades

- Generación de texto y código (C++, GDScript, Python, JavaScript) orientada a desarrollo de videojuegos.
- Razonamiento con modo thinking: 15 de 16 tareas de código resueltas con thinking activado, 12 de 16 sin él.
- Tool calling / function calling en el formato de Qwen4, incluido en el corpus de calibración.
- Sesiones de agente y razonamiento multi-paso (la calibración incluye sesiones de agente).
- Decodificación especulativa mediante MTP 5 en PreonStar y en el motor HOT ROD.
- Aceleración de copia en el motor HOT ROD: hasta 406 t/s cuando el texto generado ya está en el contexto.
- Multilingüe limitado a inglés y alemán según la model card.

## Casos de uso

- Asistente de código local para videojuegos: el modelo escribe y corrige C++ de Unreal/Godot y GDScript directamente en el puesto de trabajo, sin nube ni coste por token, gracias a su calibración code-first y a los 12 GiB de pesos residentes en 16 GB.
- Integración en un agente de programación con router local compatible con OpenAI: el modelo soporta tool calling en formato Qwen4 y sesiones de agente, por lo que puede encadenar lecturas de ficheros, ediciones y ejecuciones en un flujo multi-paso.
- Refactorización de ficheros completos: la aceleración de copia del motor HOT ROD (hasta 406 t/s) hace viable reescribir un fichero que ya está en el contexto, útil para aplicar cambios masivos sin regenerar token a token.
- Autocompletado y generación en editor con contexto largo: con ventana de hasta 32K y prefill de ~1.000 t/s en PreonStar, puede ingerir varios ficheros de un proyecto y generar código nuevo a 94–160 t/s.
- Prototipado en hardware de bajo coste: sobre una AMD BC-250 de 233 € con 8 GB VRAM / 8 GB RAM y Vulkan (Mesa RADV), sirve para equipos de desarrollo con presupuesto reducido o entornos sin conexión.
- Generación de scripts de herramientas y utilidades en Python/JavaScript: la calibración incluye estos lenguajes y el modelo mantiene tool calling, adecuado para generar scripts de build o automatización.
- Asistencia bilingüe inglés/alemán en documentación técnica de proyectos: el modelo declara soporte para en y de, aunque el foco es código.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en una AMD BC-250 con CachyOS (PreonStar `7ef48fb`, `p36-bench`, modelo en NVMe, 64 tokens de salida):

| Contexto relleno | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|
| Decode t/s, plano | 94,7 | 94,5 | 93,5 | 93,4 | 85,7 |
| Decode t/s, MTP 5 (especulativo) | 148,6 | 160,7 | 161,8 | 156,0 | 130,4 |
| Prefill t/s | 901 | 1.019 | 1.016 | 1.002 | 977 |

Rendimiento con el motor HOT ROD (builds internas Release 2 y 3, reloj GPU fijado a 2.000 MHz, MTP 5, 300 tokens de salida salvo indicación):

| Carga | Decode t/s | Prefill t/s | Condiciones |
|---|---:|---:|---|
| Código nuevo, prompt corto | 141 greedy / 136 muestreo | – | 3 prompts × 400 tokens; temperatura 0,6, top-k 20, top-p 0,95 |
| Código nuevo, perfil 32K | 149 con prompt de 0,9K; 124–128 con 8K–24K | 768–1.080 | Cada prompt nuevo, sin acierto de caché |
| Copia de fichero desde contexto | hasta 406 | – | Feature del motor HOT ROD, no de PreonStar upstream |

Calidad: 15 de 16 tareas de código resueltas con thinking activado y 12 de 16 sin él. Divergencia KL frente al BF16: 0,017–0,051 en código held-out y 0,168 global. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos residentes; la placa de referencia dispone de 16 GB GDDR6 compartidos (reparto probado 8 GB VRAM / 8 GB RAM, 6 GiB GTT, parámetro de kernel `ttm.pages_limit=1572864`).
- Almacenamiento: NVMe SSD, necesario porque la tabla n-gram de 10,9 GB se lee desde disco.
- GPU de referencia: AMD BC-250 (RDNA2 `gfx1013`, 40 CU desbloqueadas, Vulkan vía Mesa RADV, hasta 2.000 MHz). No se documentan pruebas en A100, H100 ni RTX 4090.
- Motor: HOT ROD engine (fork Vulkan de PreonStar, MIT, tag `v1.0.0-preview`) y PreonStar upstream (`7ef48fb`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 85,7–94,7 t/s plana y 130,4–161,8 t/s con MTP 5 en PreonStar; 124–149 t/s en HOT ROD; prefill de 768–1.080 t/s; copia hasta 406 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HOTROD-CODER v1-BCQ | 35B totales, ~3B activos | hasta 32K (perfiles 32K/64K) | BCQ ≈2,68 bits/peso de experto, 12,0 GiB | Apache 2.0 | Hugging Face (repo de 25,1 GB) |
| Trecto/Qwen4-35B-A3B-BCQ | 35B totales, ~3B activos | no disponible | BCQ, mismo layout de 894 tensores | no disponible | Hugging Face |
| GSQ-RCO Q2_K_XL (GGUF 2 bits del mismo base) | 35B totales, ~3B activos | no disponible | GGUF Q2_K_XL, solo expertos cuantizados | no disponible | no disponible |

La diferencia medible frente a Trecto/Qwen4-35B-A3B-BCQ es la asignación de bits por experto y por capa (calibración code-first); frente al GGUF de 2 bits, la KL en código es menor (0,017–0,051 frente a 0,07–0,12), a costa de peor rendimiento en prosa.

## Limitaciones y advertencias

- La cuantización a ≈3 bits degrada la prosa: la divergencia KL global (0,168) es muy superior a la de código (0,017–0,051), por lo que no es adecuado para redacción o chat general de calidad.
- Solo se declaran inglés y alemán; no hay soporte documentado de español.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo está calibrado para código y tool calling, no para conocimiento factual.
- Licencia Apache 2.0 heredada del base, sin restricciones comerciales adicionales documentadas, pero el formato BCQ y el motor HOT ROD son específicos del ecosistema PreonStar/BC-250; no hay soporte conocido en vLLM, llama.cpp u Ollama.
- Dependencia de hardware concreto: los benchmarks y el diseño asumen una AMD BC-250 con 16 GB compartidos y Vulkan; el rendimiento en otras GPU no está documentado.
- Requiere NVMe para la tabla n-gram de 10,9 GB; sin disco rápido el rendimiento puede degradarse.
- Los números del motor HOT ROD provienen de builds internas (Release 2 y 3); el tag público `v1.0.0-preview` se probó funcionalmente, no con reloj fijado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/overlkd/HOTROD-CODER-v1-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Motor HOT ROD: https://github.com/ronnyplayplace-bot/overlkd-hot-rod
- PreonStar: https://github.com/Trecto34/PreonStar
- Carcasa HOT ROD V5 (Printables): https://www.printables.com/model/1958450-overlkd-250-hot-rod-v5-amd-bc-250-case-for-tower-c
- OVERLKD Studio (Steam): https://store.steampowered.com/publisher/overlkd
