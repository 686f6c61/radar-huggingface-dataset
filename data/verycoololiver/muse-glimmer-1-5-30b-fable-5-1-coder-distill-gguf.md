# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF

## Resumen

Muse Glimmer 1.5 30B · Fable 5.1 Coder Distill es un ajuste fino del modelo base `meta-models/Muse-Glimmer-1.5-30B` publicado por el usuario verycoololiver, distribuido como GGUFs independientes ya fusionados (sin necesidad de cargar un adaptador LoRA con `--lora`). El ajuste se realizó sobre trazas de razonamiento y codificación agéntica atribuidas a "Claude Fable 5.1 Max" (datasets `MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x` y `DSFFGFG456/fable-5-coding-and-debugging-traces`), con el objetivo de mejorar la escritura de código, el razonamiento multi-paso y el comportamiento como agente local.

El paquete destaca por incluir cuantizaciones calibradas con imatrix para VRAM consumer (hasta una build específica "True 8 GB" de 7,496 GiB en GPTQ/GPTQ-GGML) y por conservar intacta la torre de visión del modelo base mediante ficheros `mmproj`. El repositorio ocupa 131,2 GB y acumula 29.246 descargas, lo que indica un uso extendido en entornos de inferencia local con llama.cpp, Ollama y LM Studio.

Con cerca de 27,85 mil millones de parámetros y licencia Apache-2.0 sobre pesos y código, se posiciona como una alternativa práctica para coding agentic en hardware doméstico, a costa de una ventana de contexto efectiva limitada por la VRAM disponible y de un soporte de idiomas declarado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base `Muse-Glimmer-1.5-30B`; familia transformer multimodal con torre de visión `mmproj`; el ajuste LoRA se aplicó sobre 416 proyecciones lineales en 52 capas) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens segun los ejemplos de la model card (uso recomendado con KV en `q4_1`; 32K con KV `q8_0` en la build de 8 GB) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_XS (14,17 GiB), IQ3_M (11,94 GiB) y "true8gb" GPTQ-GGML (7,496 GiB); imatrix; GPTQ (Hessiano completo, bloque 256) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) + mmproj BF16/Q8_0 para visión |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un modelo multimodal (pipeline `image-text-to-text`) con torre de visión nativa que esta versión conserva: los ficheros `mmproj` en BF16 y Q8_0 se incluyen en el repositorio. El ajuste fine-tune se materializó como un LoRA que se fusionó en precisión FP32 sobre las 416 proyecciones lineales de las 52 capas del backbone de texto con pesos BF16 oficiales, antes de cuantizar. La model card reporta `mean |ΔW| = 6,45e-06`, `max |ΔW| = 0,0002` y ausencia de NaN/Inf en la fusión.

Los datos de entrenamiento proceden de dos datasets de trazas: `MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x` y `DSFFGFG456/fable-5-coding-and-debugging-traces`, orientados a razonamiento y depuración de código. La model card indica una reducción de la pérdida en trazas de coding held-out de 0,6053 a 0,3619 (−40,2%), un incremento de `pass@1` en EvalPlus combinado de 87,5% a 89,6% (43/48) y trazas de razonamiento un 13,1% más cortas, con cierre de razonamiento `to=self` limpio en el 100% de los casos. Se menciona control de la profundidad de razonamiento mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`) y soporte de decodificación especulativa emparejando con el drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, que la card cifra en 2–3x más velocidad de decodificación.

## Capacidades

- Generación de texto y razonamiento multi-paso con profundidad ajustable (`reasoning_effort`).
- Generación, revisión y depuración de código (la card reporta 91,7 en Code Review y 100/100 en comprobaciones de herramientas JSON, frontend, memoria, matemáticas y SVG con Q6_K).
- Visión y vídeo: entrada `image-text-to-text` mediante `mmproj` BF16 o Q8_0.
- Soporte de tool calling / function calling con plantilla Jinja (`--jinja`) y compatibilidad con endpoints OpenAI.
- Comportamiento agéntico en codificación: compatible con OpenCode, Cline y Roo Code, con ejecución multi-paso.
- Conversacional multirretorno en inglés.
- Decodificación especulativa compatible con el drafter DFlash.
- Control de etiquetas think mediante `reasoning_effort`.

## Casos de uso

- Agente de codificación local en IDE: ejecutando `llama-server` con `--jinja`, `-fa on` y KV en `q4_1`, se puede apuntar Cline o Roo Code a `http://127.0.0.1:8080/v1` para tareas de edición, refactorización y depuración multi-archivo; la ventana de 65K–131K permite cargar repositorios medianos en un solo turno.
- Revisión de código automatizada en CI: usar la cuantización Q6_K o Q8_0 para revisiones con criterios de formato y seguridad, aprovechando la puntuación de 91,7 en Code Review reportada en el benchmark independiente.
- Asistente de depuración interactivo: la reducción del 13,1% en longitud de trazas de razonamiento acorta los tiempos de respuesta en bucles de depuración iterativa.
- Análisis de capturas de pantalla o diagramas: la torre de visión permite describir errores de UI, leer logs capturados o interpretar diagramas de arquitectura.
- Despliegue en estaciones con GPU de 8 GB: la build "true8gb" (7,496 GiB) permite inferencia local en una Tesla T4 o GPU consumer de 8 GB con contexto de 16K en `f16` o 32K en `q8_0`.
- Generación de prototipos de juegos 2D/3D y scripts de animación: el benchmark independiente reporta 85,0 en Game Logic y 78,0 en Visual con Q8_0.
- Servidor de inferencia multiusuario ligero: servir por Ollama o llama.cpp con un solo endpoint OpenAI-compatible para equipos pequeños.

## Benchmarks y rendimiento

| Modelo | Puesto (de 56) | Overall | Code Review | Game Logic | Knowledge | Visual |
|---|---:|---:|---:|---:|---:|---:|
| Fable 5.1 Coder Distill `Q8_0` | #9 | 78,9 (B) | 91,7 (S) | 85,0 (A) | 72,0 | 78,0 |
| Fable 5.1 Coder Distill `Q6_K` | #13 | 75,4 (B) | 91,7 (S) | 81,7 (A) | 84,2 (A) | 72,0 |
| Base `Muse-Glimmer-1.5 Q4_K` (referencia) | #30 | 63,3 | 91,7 | 56,7 | 42,9 | 71,0 |

Benchmark independiente de Sentinel AI Partners sobre una RTX 5090 en una suite pública de 56 modelos (codificación, revisión de código, GPQA, builds jugables 2D/3D, animación en Blender y C++, según la card). Además, la card reporta:

| Metrica | Valor |
|---|---|
| Pérdida held-out en trazas de coding | 0,6053 → 0,3619 (−40,2%) |
| EvalPlus combinado `pass@1` | 87,5% → 89,6% (43/48) |
| Cierre de razonamiento `to=self` | 100% limpio |
| Longitud de trazas de razonamiento | −13,1% |
| WikiText-2 PPL de la build true8gb GPTQ | 9,4096 |
| Throughput solo con DFlash (Q6_K) | 160 tok/s |

## Requisitos de hardware

- VRAM estimada: la card indica builds para 24 GB (Q4_K_M/Q5_K_M), 16 GB (IQ4_XS 14,17 GiB), ~12–16 GB (IQ3_M 11,94 GiB), y una build específica de 8 GB (7,496 GiB, verificada en una Tesla T4 en 7.603 MiB con 16K KV `f16` y 7.597 MiB con 32K KV `q8_0`). Para 6 GB y 4 GB existen etiquetas en el repositorio, pero no hay cifras verificadas en la información disponible.
- GPUs recomendadas: RTX 5090 (benchmark reportado), RTX 4090 o A100/H100 sin problema para Q4_K_M/Q6_K/Q8_0; Tesla T4 verificada para la build de 8 GB.
- Consumer GPU: sí, desde 8 GB con la build true8gb; 16 GB con IQ4_XS; 24 GB para contextos largos con KV `q4_1` (`-ctk q4_1 -ctv q4_1`).
- Opciones de despliegue: llama.cpp (`llama-server` / `llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio (con corrección de plantilla Jinja `sameas false`), endpoints OpenAI-compatibles para OpenCode/Cline/Roo Code. No se mencionan vLLM ni TGI.
- Throughput y latencia: 160 tok/s en prueba individual con decodificación especulativa DFlash; 2–3x de aceleración de decodificación con el drafter INT4 Q4_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Notas |
|---|---|---|---|---|---|
| Fable 5.1 Coder Distill GGUF (este) | 27,85B | 131K (práctico segun VRAM) | Este repositorio | Apache-2.0 | #9/#13 de 56 en suite Sentinel AI Partners |
| Base `Muse-Glimmer-1.5-30B` (Q4_K) | ~30B | no disponible | Disponible en HF | Apache-2.0 | #30 de 56; Knowledge 42,9 frente a 84,2 en Q6_K del fine-tune |
| Base `Muse-Glimmer-1.5-30B-8GB-GGUF` | ~27,85B (cuantizado) | no disponible | Repo del mismo autor | Apache-2.0 | Variante sin fine-tune para 8 GB |
| Fable 5.1 Coder Distill LoRA GGUF | ~30B + LoRA ~200 MB | no disponible | Repo del mismo autor | Apache-2.0 | Requiere `--lora` sobre el GGUF base |

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés (`en`); el rendimiento en español u otras lenguas no está documentado.
- Sesgos: no se publica ninguna evaluación de sesgos en la información disponible.
- Alucinación: los benchmarks incluidos no cubren tasas de alucinación en producción; recomendar verificación humana en tareas críticas.
- Licencia: Apache-2.0 sobre pesos y código, pero los resultados de benchmarks y las afirmaciones de calidad provienen en parte del autor y de una suite independiente externa; conviene replicar pruebas antes de uso en producción.
- Contexto: la ventana de 131K no es viable en 8–16 GB; el uso con KV en `f16` consume mucha VRAM y la card recomienda `q4_1` o `q8_0`.
- Dependencias: la build de 8 GB y el soporte de visión requieren versiones recientes de llama.cpp y el fichero `mmproj`; el ajuste de plantilla Jinja en LM Studio está documentado como necesario en ese entorno.
- El fine-tune puede degradar ligeramente otras habilidades no relacionadas con código; en la suite independiente, Q8_0 baja en Knowledge (72,0) respecto a Q6_K (84,2).
- La fusión y cuantización no garantizan compatibilidad con otros frameworks distintos de llama.cpp/Ollama/LM Studio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Guía y cuantizaciones: https://obstudio.org/models/muse-glimmer-1.5-30b/
- Todos los modelos OB Studio: https://obstudio.org/models/
- Suite de benchmarks independiente: https://sentinelaipartners.com/model-testing/
- Resultados Fable 5.1 Q8_0: https://sentinelaipartners.com/model-testing/fable51q8.html
- Resultados Fable 5.1 Q6_K: https://sentinelaipartners.com/model-testing/fable51q6k.html
- Base `Muse-Glimmer-1.5-30B`: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante LoRA GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Pesos PEFT LoRA: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Base 8 GB sin fine-tune: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
