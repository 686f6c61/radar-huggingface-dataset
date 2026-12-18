# Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-5.83bpw

## Resumen

Swift-Qwen4-35B-A3B-Strata-GGUF-5.83bpw es una cuantización GGUF mixta de precisión 5,83 bits por peso (bpw) del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de Qwen/Qwen4-35B-A3B. La publica el usuario Zenifica bajo licencia Apache 2.0 y está pensada específicamente para servir ventanas de contexto de hasta 512k tokens en una única GPU de consumo (RTX 3090 de 24 GB) apoyándose en el motor Strata.

El modelo base es un transformer MoE con 35.896.231.808 parámetros totales, capa MTP (multi-token prediction) para decodificación especulativa y mecanismos híbridos de atención y SSM. La cuantización se realizó directamente desde BF16 con una matriz de importancia (imatrix) calibrada en español e inglés, y se distribuye junto con los ficheros que Strata necesita: trunk, pack, draft MTP nativo y perfil de configuración para 512k.

Su relevancia radica en que demuestra que un MoE de ~36B puede servirse con contexto extremo en hardware de gama alta para consumidor, a costa de un throughput reducido (aproximadamente 110 t/s en prompts cortos y 70 t/s con ventana completa de 512k). Está orientado a lecturas largas y procesamiento por lotes más que a uso interactivo intensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención + SSM) con capa MTP y hyper-connections |
| Parametros totales | 35.896.231.808 |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, sin confirmación en la ficha) |
| Longitud de contexto | Hasta 524.288 tokens (512k) con perfil Strata; aviso de degradación de recall por encima de 262.144 tokens sin RoPE scaling |
| Tipos de cuantizacion | GGUF mixto 5,83 bpw (Q5_K, Q6_K, Q8_0, BF16, F16, F32 según tensor); también existe una variante 4,58 bpw del mismo autor |
| Idiomas soportados | Inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y formato Strata (trunk, pack, MTP draft) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas más una capa MTP (capa 40) destinada a decodificación especulativa. Combina bloques de atención con bloques SSM (state space model) y hyper-connections (`hc_*`), además de expertos compartidos (`ffn_*_shexp`) y un router por capa. El ajuste fino Swift de ukisai no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización de esta ficha se generó con llama.cpp b12977: conversión a BF16 con `--no-ple` y posterior `llama-quantize --imatrix` con overrides por tensor. Los expertos `ffn_gate_exps` y `ffn_up_exps` quedan en Q5_K; `ffn_down_exps` en Q5_K, salvo en las 8 capas con routing más concentrado (19, 24, 27, 30, 31, 32, 33 y 34) que suben a Q6_K. Atención, expertos compartidos, SSM, hyper-connections, embeddings y proyecciones `nextn.*` se mantienen en Q8_0; el indexer y las claves/valores PLE en BF16; normas, router y parámetros SSM críticos en F32. La matriz de importancia se calibró con 4 fragmentos de 2.048 tokens (8.192 tokens en total) mezclando pasajes de *Don Quijote* y *Pride and Prejudice* con prompts sintéticos de JSON, aritmética y HTML.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento y matemáticas (el autor menciona prompts sintéticos de aritmética en la calibración, sin benchmarks publicados).
- Generación de código y salidas estructuradas (JSON, HTML) según los prompts de calibración.
- Capacidad de visión mediante el proyector `mmproj-BF16.0.gguf` de unsloth/Qwen4-35B-A3B-GGUF (no redistribuido, requerido aparte).
- Contexto largo extremo: hasta 512k tokens con el perfil Strata; el autor reporta 3/3 aciertos en pruebas de recall a 523.712 tokens.
- Decodificación especulativa nativa mediante la capa MTP (capa 40) con `--spec 4`.
- Soporte de conversación multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede ingerir hasta 512k tokens en una sola pasada, lo que permite resumir, extraer entidades o responder preguntas sobre libros completos, contratos o expedientes sin trocear el contexto. Es adecuado porque el perfil Strata está calibrado para esa ventana y el autor validó recall a 523k tokens.
- Procesamiento nocturno por lotes: con 70 t/s en ventana completa y 110 t/s en prompts cortos, encaja en pipelines batch que se ejecutan fuera de horario sobre una RTX 3090, priorizando cobertura de contexto sobre latencia interactiva.
- Atención al cliente con historial largo: la ventana de 512k permite mantener conversaciones multi-turno con memoria extensa de interacciones previas, útil en soporte técnico o legal donde el historial completo es relevante.
- Generación de código con contexto de repositorio: aunque no se documenta tool calling, la ventana larga permite pasar ficheros completos y documentación de proyecto como contexto para tareas de refactorización o generación de tests.
- Análisis multimodal de documentos: con el proyector de visión externo, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo, útil en digitalización de archivos.
- Investigación en lenguas ibéricas: al estar calibrada la imatrix en español e inglés, es una opción para experimentos de evaluación de modelos MoE en español con contexto largo.
- Evaluación comparativa de cuantizaciones: el paquete incluye imatrix y checksums SHA-256, lo que facilita reproducir experimentos de cuantización y comparar 5,83 bpw frente a 4,58 bpw o frente a las variantes IQ4_XS/Q5_K/Q6_K de ukisai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta métricas propias de perplejidad y velocidad: +0,8 % de perplejidad respecto a BF16 en una prueba corta, aproximadamente 110 t/s en prompts cortos y 70 t/s con ventana completa de 512k en una RTX 3090 con 21 GiB de RAM de sistema. También indica que la variante 4,58 bpw es entre 2 y 3 veces más rápida para contextos de 128k–256k.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF completo ocupa 24.933,84 MiB (unos 24,35 GiB); el perfil Strata para 512k se sirve con `--resident-budget-gib 11` y `--vram-reserve-mib 3820` sobre una RTX 3090 de 24 GB.
- RAM de sistema: el autor ejecuta con `MemoryMax=21G` y recomienda al menos 31 GiB de RAM libre antes de cambiar a este perfil; el repo completo pesa 53,5 GB.
- GPU recomendadas: RTX 3090 (24 GB) es el hardware de referencia validado. No hay datos publicados para A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con el perfil Strata; no se documenta comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: Strata 0.2.34 (engine q4-lite 0.1.84, Linux CUDA 13) es el motor validado; el GGUF completo es para builds de llama.cpp con soporte `qwen4exp`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ~110 t/s en prompts cortos y ~70 t/s con 512k tokens en RTX 3090. KV en INT8; KV Q4_0 fue descartado por dejar solo 360 MiB de VRAM libre.
- Ficheros externos requeridos: tabla PLE Q8_0 de ukisai/Swift-Qwen4-35B-A3B-GGUF, proyector de visión de unsloth/Qwen4-35B-A3B-GGUF y `expert-profile-40x256.bin` (perfil de routing de Strata, no redistribuido y sin licencia verificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-5.83bpw | 35,9B (MoE) | 512k (perfil Strata) | ~110 t/s corto, ~70 t/s a 512k; +0,8 % perplejidad vs BF16 | Apache 2.0 | GGUF + Strata en HF |
| Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-4.58bpw | 35,9B (MoE) | 128k–256k (uso diario) | 2–3× más rápido que 5,83 bpw | Apache 2.0 | GGUF + Strata en HF |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35,9B (MoE) | No disponible | Referencia de precisión; requiere más VRAM | Apache 2.0 | Safetensors en HF |
| Qwen/Qwen4-35B-A3B | 35,9B (MoE) | No disponible | No disponible | Apache 2.0 | Modelo base en HF |

No hay datos de benchmarks comparativos publicados en la información disponible; la comparación se limita a tamaño, contexto, licencia y velocidad reportada por el autor.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta evaluación específica; la perplejidad +0,8 % respecto a BF16 sugiere degradación mínima, pero no hay benchmarks de fidelidad factual.
- Contexto: por encima de 262.144 tokens sin RoPE scaling, Strata advierte de posible degradación del recall; el autor validó 3/3 a 523.712 tokens, pero es una muestra pequeña.
- Idiomas: solo inglés y español; el rendimiento en otras lenguas no está evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero el perfil `expert-profile-40x256.bin` necesario para las mediciones del autor no se redistribuye y su origen y licencia no están verificados, lo que puede complicar el despliegue en producción.
- Dependencias externas: requiere ficheros adicionales (tabla PLE, proyector de visión, perfil de routing) que deben descargarse por separado; el GGUF completo no incluye la tabla PLE (`--no-ple`).
- Rendimiento: el propio autor lo describe como lento y lo reserva para lecturas nocturnas; no es adecuado para interacción en tiempo real con ventana completa.
- Hardware: el perfil 512k está validado únicamente en RTX 3090 con 21 GiB de RAM; el consumo de VRAM con KV INT8 deja un margen mínimo (3.438 MiB libres como mínimo reportado).
- Calibración de la imatrix: solo 8.192 tokens, lo que puede no representar dominios muy alejados de literatura y prompts sintéticos.
- Sin datos de tool calling, agentes ni evaluación de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-5.83bpw
- Modelo base (ajuste fino): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Revisión del modelo base usada en la cuantización: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4,58 bpw del mismo autor: https://huggingface.co/Zenifica/Swift-Qwen4-35B-A3B-Strata-GGUF-4.58bpw
- GGUF de ukisai (origen de la tabla PLE): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GGUF de unsloth (origen del proyector de visión): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de Strata: https://github.com/Niko1221/Strata
- llama.cpp (build b12977): https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
- Don Quijote (Gutenberg #2000): https://www.gutenberg.org/ebooks/2000
- Pride and Prejudice (Gutenberg #1342): https://www.gutenberg.org/ebooks/1342
