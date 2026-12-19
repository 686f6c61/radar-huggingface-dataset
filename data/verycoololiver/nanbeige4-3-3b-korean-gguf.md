# verycoololiver/Nanbeige4.3-3B-Korean-GGUF

## Resumen

Nanbeige4.3-3B-Korean-GGUF es una adaptación al coreano del modelo Nanbeige/Nanbeige4.3-3B, un transformer de 3B parámetros con arquitectura "looped" (num_loops=2) desarrollado originalmente por Nanbeige y distribuido bajo licencia Apache-2.0. El modelo base solo cubría inglés y chino; esta versión, creada por el usuario verycoololiver (obstudio.org), añade soporte de coreano mediante un ajuste fino supervisado sobre 2.000 ejemplos limpios de instrucciones, razonamiento y estilo de escritura en coreano, con datasets todos bajo licencias MIT o Apache-2.0.

El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS), pensado para ejecutarse en LM Studio, Ollama, PocketPal y llama.cpp, incluyendo equipos de consumo con 4-8 GB de VRAM. Mantiene el modo "thinking" del modelo base (etiquetas think) y reduce la fuga de caracteres chinos en respuestas en coreano.

Su relevancia radica en ser la primera adaptación verificada al coreano de este modelo de 3B, con mejoras medibles en KMMLU (+10 puntos porcentuales en exact match sobre 60 preguntas) y en GSM8K en coreano (+12 puntos), manteniendo la licencia permisiva Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas, num_loops=2) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ejemplos de uso con -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer "looped" en la que 22 capas se ejecutan dos veces (num_loops=2), lo que implica 44 slots de KV-cache por token. Esta característica obliga a configurar correctamente los parámetros de atención (por ejemplo, `-fa on -ctk q8_0 -ctv q8_0`) para reducir el consumo de memoria KV en GPUs de 4-8 GB.

El ajuste fino coreano se realizó con LoRA (r=16, alpha=32, lr=5e-05) sobre 2.000 ejemplos limpios en coreano, durante 169,8 minutos en una Tesla T4. Los datasets utilizados son MarkrAI/KoCommercial-Dataset (MIT), heegyu/open-korean-instructions (MIT), coastral/korean-writing-style-instruct (Apache-2.0), HAERAE-HUB/KMMLU y kuotient/gsm8k-ko. Tras el entrenamiento, el adaptador se fusionó en FP16 y se cuantizó con llama.cpp (commit 196ccf48fc73), preservando el comportamiento num_loops=2. También se publica un adaptador LoRA independiente de 45,74 MiB en F16 para quienes ya dispongan del GGUF base.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Modo "thinking" con etiquetas think, heredado del modelo base, con cierre limpio de la etiqueta en el 56% de los casos en GSM8K-ko.
- Razonamiento matemático en coreano (evaluado en kuotient/gsm8k-ko).
- Conocimiento de dominio en coreano evaluado en KMMLU en seis materias: historia coreana, derecho, economía, informática, psicología y bienestar social.
- Escritura natural en coreano con estilos variados (dataset coastral/korean-writing-style-instruct).
- Respuestas en coreano con baja fuga de caracteres CJK chinos (0% de tasa de fuga medida).
- Compatible con llama.cpp, Ollama, LM Studio y PocketPal.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en coreano en dispositivos locales: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8192 tokens (configuración de ejemplo) en portátiles de 4-8 GB de VRAM o incluso móviles mediante la cuantización IQ4_XS de 2,24 GB.
- Educación y tutoría en coreano: el modelo responde preguntas de historia coreana, derecho, economía, informática, psicología y bienestar social, materias en las que se ha evaluado con KMMLU, lo que lo hace adecuado para prototipos de asistencia educativa en coreano.
- Resolución de problemas matemáticos en coreano: con una tasa de acierto exacto del 40% en GSM8K-ko (25 problemas), puede usarse como base para experimentación en razonamiento matemático en coreano, especialmente en modo thinking.
- Generación de texto con estilo de escritura coreano: entrenado con el dataset coastral/korean-writing-style-instruct, puede emplearse para redacción de correos, artículos o contenido editorial en coreano con distintos registros.
- Integración en pipelines de llama.cpp u Ollama: el formato GGUF y las instrucciones de despliegue directo (`ollama run hf.co/...`) permiten incorporarlo a aplicaciones locales sin infraestructura de GPU dedicada.
- Evaluación y benchmarking de modelos coreanos: el repositorio incluye `eval_results.json` con predicciones por problema, lo que facilita reproducir y comparar resultados en KMMLU y GSM8K-ko.
- Adaptación de bajo coste mediante LoRA: el adaptador LoRA de 45,74 MiB permite añadir el comportamiento coreano al GGUF base sin descargar de nuevo los 2,4 GB del modelo cuantizado.

## Benchmarks y rendimiento

Evaluación determinista (`do_sample=False`) sobre 60 preguntas de test oficiales de KMMLU (6 materias), 25 problemas de kuotient/gsm8k-ko y 100 filas de validación coreana:

| Métrica | Base (Nanbeige4.3-3B) | Fine-tune coreano | Delta |
|---|---:|---:|---:|
| KMMLU 6 materias (exact match) | 36,7% (22/60) | 46,7% (28/60) | +10,0% |
| GSM8K coreano (exact match) | 28,0% (7/25) | 40,0% (10/25) | +12,0% |
| Tasa de respuesta pura en coreano (>=55% Hangul) | 48,0% | 52,0% | +4,0% |
| Fuga de caracteres CJK chinos | 0,0% | 0,0% | +0,0% |
| Cierre limpio de etiqueta think (GSM8K-ko) | 48,0% | 56,0% | +8,0% |
| Pérdida de evaluación coreana (100 filas) | 2,2483 | 1,6225 | -0,6258 |

Desglose por materia de KMMLU:

| Materia KMMLU | Base | Fine-tune coreano | Delta |
|---|---:|---:|---:|
| Korean-History | 30,0% (3/10) | 40,0% (4/10) | +10,0% |
| Law | 40,0% (4/10) | 50,0% (5/10) | +10,0% |
| Economics | 40,0% (4/10) | 70,0% (7/10) | +30,0% |
| Computer-Science | 40,0% (4/10) | 50,0% (5/10) | +10,0% |
| Psychology | 40,0% (4/10) | 40,0% (4/10) | +0,0% |
| Social-Welfare | 30,0% (3/10) | 30,0% (3/10) | +0,0% |

Benchmark de hardware con `llama-bench` en 1× NVIDIA Tesla T4 (16 GB VRAM, CUDA 12.8, `-ngl 99 -fa 1 -r 3`):

| Cuantización | Tamaño | Prefill pp512 | Decode tg128 |
|---|---:|---:|---:|
| Q4_K_M | 2,40 GiB | 1.109,9 ± 4,8 tok/s | 27,11 ± 0,13 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ4_XS ~2,24 GB, Q4_K_M ~2,40 GB, Q5_K_M ~2,78 GB, Q6_K ~3,19 GB, Q8_0 ~4,13 GB (tamaños de archivo; la VRAM real incluye la KV-cache).
- GPU recomendadas: Tesla T4 (16 GB) es la referencia medida; también funciona en GPUs de consumo tipo RTX 3060, RTX 4060/4070 o superiores con 4-8 GB de VRAM.
- Cabe en GPU de consumo y en portátiles de 4 GB con la cuantización IQ4_XS (2,24 GB), pensada para móviles y PocketPal.
- Opciones de despliegue: llama.cpp (incluido `llama-cli` con descarga directa desde Hugging Face), Ollama (`ollama run hf.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF:Q4_K_M`), LM Studio y PocketPal.
- Latencia y throughput estimados: en Tesla T4 con Q4_K_M, 1.109,9 tok/s en prefill (pp512) y 27,11 tok/s en decodificación (tg128).
- Recomendación de VRAM: al usar num_loops=2 (44 slots de KV por token), pasar `-fa on -ctk q8_0 -ctv q8_0` para reducir aproximadamente a la mitad la memoria de KV-cache en GPUs de 4-8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-Korean-GGUF | 4.169.800.704 | No disponible | ko, en, zh | Apache-2.0 | GGUF | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | No disponible en la información | No disponible | en, zh | Apache-2.0 | No disponible | Hugging Face |
| Adaptador Nanbeige4.3-3B-Korean-LoRA | No aplica (adaptador de 45,74 MiB) | No disponible | ko, en, zh | Apache-2.0 | LoRA F16 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Evaluación con muestras pequeñas: KMMLU se midió sobre 60 preguntas y GSM8K-ko sobre 25 problemas, por lo que las cifras tienen alta varianza y no deben extrapolarse sin validación adicional.
- Tasa de respuesta pura en coreano del 52%: casi la mitad de las respuestas no alcanzan el umbral de >=55% de Hangul, lo que indica que la calidad lingüística en coreano aún es irregular.
- Cierre limpio de la etiqueta think del 56% en GSM8K-ko: un 44% de las respuestas no cierran correctamente la etiqueta, lo que puede romper parsers en producción.
- Fuga de caracteres chinos medida en 0%, pero el modelo base fue entrenado en inglés y chino, por lo que existe riesgo de contaminación lingüística en dominios no evaluados.
- No se documentan capacidades de tool calling, function calling ni uso en agentes; no asumir su disponibilidad.
- La longitud de contexto no está especificada en la información disponible; los ejemplos usan 8192 tokens, pero no hay confirmación oficial del máximo.
- El ajuste fino se realizó sobre 2.000 ejemplos, lo que limita la cobertura de dominios y estilos en coreano.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento (MIT y Apache-2.0) y del modelo base.
- El modelo base es un transformer "looped" con num_loops=2; configuraciones incorrectas de llama.cpp pueden degradar el rendimiento o aumentar el consumo de VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF
- Adaptador LoRA: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset MarkrAI/KoCommercial-Dataset: https://huggingface.co/datasets/MarkrAI/KoCommercial-Dataset
- Dataset heegyu/open-korean-instructions: https://huggingface.co/datasets/heegyu/open-korean-instructions
- Dataset coastral/korean-writing-style-instruct: https://huggingface.co/datasets/coastral/korean-writing-style-instruct
- Dataset HAERAE-HUB/KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- Dataset kuotient/gsm8k-ko: https://huggingface.co/datasets/kuotient/gsm8k-ko
- Sitio del autor: https://obstudio.org
