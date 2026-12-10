# WellDunDun/wakesym-4b-v1

## Resumen

WakeSym-4B v1 es un adaptador PEFT LoRA de rango 32 (123,8 MiB, 248 pares de tensores LoRA) entrenado sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla WellDunDun y resuelve un problema muy concreto dentro de sistemas multiagente: decidir si un agente especialista "silencioso" debe activarse (wake) o permanecer callado ante un mensaje entrante de Slack o correo electrónico. En lugar de generar texto libre, el modelo puntúa cada candidato del roster en una ranura focal canónica y lee una probabilidad calibrada de dos tokens sobre `choice#A` (wake) frente a `choice#B` (stay silent).

La innovación principal es la invariancia exacta a permutaciones: al ordenar canónicamente las descripciones de los pares y evaluar cada candidato en su ranura focal, el modelo garantiza que reordenar el roster no altera la decisión (0/616 flips, max |Δp| = 0,0000 bit a bit según el autor). Esto lo hace adecuado como componente de enrutamiento determinista en pipelines multiagente, donde la estabilidad de la decisión importa más que la fluidez generativa.

Es relevante ahora porque ofrece una alternativa de bajo coste (inferencia local en Apple Silicon con MLX 4-bit, 0 $/1k de coste de API) a baselines mucho mayores como Qwen3.5-397B-A17B o Inkling-2-Small (594B), con un recall declarado de 35–36/48 a cero falsos wakes en el conjunto de pares mínimos de 4 vías. El repositorio es pequeño y la licencia Apache-2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 32) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador de 123,8 MiB (248 pares de tensores LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (3,064 GiB fusionado); Q4_K_M GGUF (2,523 GiB); BF16 en hosted |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (Q4_K_M); MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 (248 pares de tensores) aplicado sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros. No se trata de un modelo generativo de propósito general, sino de un clasificador de decisión binaria: recibe un candidato en una ranura focal canónica junto con las descripciones de sus pares ordenadas canónicamente y emite una probabilidad calibrada de dos tokens (`choice#A` vs `choice#B`). Esta formulación de dos tokens sustituye la generación abierta por una lectura de logits, lo que permite invariancia exacta a permutaciones.

Los detalles de composición del dataset de entrenamiento (número de tokens, proporción de correos frente a Slack, uso de RLHF/DPO) no están disponibles en la información proporcionada. El autor sí documenta que el entrenamiento se realizó con K = 2 y que el modelo generaliza a tamaños de roster K no vistos, incluyendo K = 3 en correos archivados reales. La verificación reportada incluye 616 turnos permutados en 4 suites con 0 flips de decisión y max |Δp| = 0,0000 bit a bit.

## Capacidades

- Decisión binaria wake/stay-silent para agentes especialistas en mensajes de Slack y correo electrónico.
- Puntuación de candidatos en una ranura focal contra descripciones de pares ordenadas canónicamente.
- Invariancia exacta a permutaciones del roster (0/616 flips, max |Δp| = 0,0000).
- Generalización a tamaños de roster K no vistos en entrenamiento (entrenado con K = 2, evaluado en K = 3).
- Probabilidad calibrada de dos tokens (`choice#A`/`choice#B`) en lugar de generación de texto libre.
- Inferencia local en Apple Silicon mediante MLX 4-bit con paridad del 94,93% binary@0.5 frente a BF16 hosted.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento de agentes en Slack: el modelo decide si un especialista silencioso debe activarse ante un mensaje entrante, usando la probabilidad calibrada de dos tokens para umbralizar la decisión sin generar texto.
- Triaje de correo electrónico entrante: con K = 3 y correos archivados reales, el modelo captura 16/32 positivos reales con 3/76 falsos wakes en MLX 4-bit, adecuado para bandejas compartidas de equipos.
- Orquestación multiagente determinista: la invariancia exacta a permutaciones permite reordenar el roster sin alterar decisiones, lo que simplifica el versionado y la auditoría de pipelines.
- Despliegue en portátiles Apple Silicon: el adaptador fusionado 4-bit MLX ocupa 3,064 GiB y alcanza 401,6 ms/candidato (805,7 ms/turno con K = 2), con 3,83–4,78 GiB de VRAM Metal pico.
- Sustitución de baselines gigantes por coste: con 35–36/48 de recall a cero falsos wakes, el autor reporta 2,5× más recall que Qwen3.5-397B-A17B zero-shot a 3,3× menos coste.
- Despliegue con Ollama en CPU/GPU consumer: el GGUF Q4_K_M de 2,523 GiB con Modelfile permite ejecutar el modelo en hardware modesto para prototipos y entornos de desarrollo.
- Filtrado previo a LLM grandes: usar WakeSym como primera etapa para decidir si merece la pena invocar un modelo mayor, reduciendo coste de API en flujos de atención al cliente o soporte interno.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Invariancia de orden (616 turnos, 4 suites) | 0/616 flips, max \|Δp\| = 0,0000 | bit a bit |
| Correos reales K = 3 (120 held-out, 32 positivos) | 16/32 capturados en 3 ranuras; 3/76 falsos wakes (MLX 4-bit); 4/76 falsos wakes (BF16 hosted); 88/108 exactos en MLX 4-bit | zero-shot desde K = 2 |
| Baselines flat-prompt en Slot 2 | 0/14 | todos los baselines |
| Pares mínimos 4 vías (96 turnos, 50/50 email/Slack) | 35–36/48 recall a 0 falsos wakes | 2,5× vs Qwen3.5-397B-A17B zero-shot; 594B Inkling-2-Small a 3,3× coste |
| Paridad MLX 4-bit (216 turnos, 552 evaluaciones) | 94,93% binary@0.5 vs BF16 hosted; 3,05 pp deriva mediana | 401,6 ms/cand; 805,7 ms/turno (K = 2); 3,83–4,78 GiB VRAM Metal pico; 0 $/1k API |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptador PEFT LoRA: 123,8 MiB, requiere cargar el modelo base Qwen3.5-4B (BF16 en hosted).
- MLX 4-bit fusionado: 3,064 GiB; pico de VRAM Metal 3,83–4,78 GiB en Apple Silicon.
- GGUF Q4_K_M: 2,523 GiB, apto para CPU y GPU consumer modestas vía llama.cpp/Ollama.
- GPU recomendadas: Apple Silicon (MLX) para la variante 4-bit; para BF16 se necesita hardware capaz de mover un modelo de 4B (RTX 4090, A100, H100 según throughput deseado).
- Cabe en GPU consumer: sí, en configuraciones 4-bit (MLX o GGUF), con aproximadamente 4–5 GiB de VRAM.
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp/Ollama (GGUF Q4_K_M con Modelfile), PEFT sobre transformers para BF16, y hosted BF16 como referencia.
- Latencia y throughput: 401,6 ms/candidato y 805,7 ms/turno con K = 2 en MLX 4-bit; no se dispone de cifras para BF16 hosted ni para GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pares 4 vías) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WakeSym-4B v1 | 4B (adaptador 123,8 MiB) | no disponible | 35–36/48 recall a 0 falsos wakes | Apache-2.0 | HF (PEFT, MLX, GGUF) |
| Qwen3.5-397B-A17B (zero-shot) | 397B totales / 17B activos | no disponible | ~14–14,4/48 (2,5× menor) | no disponible | hosted |
| Inkling-2-Small (zero-shot) | 594B | no disponible | ~10,9–11/48 a 3,3× coste | no disponible | hosted |
| Baselines flat-prompt | no disponible | no disponible | 0/14 en Slot 2 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: solo decide wake/stay-silent sobre un roster de candidatos; no es un LLM de propósito general ni genera texto útil.
- Entrenado con K = 2; el rendimiento en K > 3 no está verificado más allá del caso K = 3 reportado.
- El recall en correos reales es de 16/32 (50%) con 3–4 falsos wakes por 76, lo que puede ser insuficiente en dominios de alta precisión.
- Sesgos conocidos: no documentados; al entrenarse sobre correos y Slack de un autor concreto, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero la probabilidad calibrada puede estar mal calibrada fuera de la distribución de entrenamiento.
- Idiomas soportados no disponibles; la model card está en inglés y no se documenta cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.
- La paridad MLX 4-bit es del 94,93% binary@0.5 con 3,05 pp de deriva mediana; en producción conviene validar el umbral por hardware.
- Los benchmarks reportados son del autor y no han sido replicados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/WellDunDun/wakesym-4b-v1
- Hugging Face (MLX 4-bit fusionado): https://huggingface.co/WellDunDun/wakesym-4b-v1-4bit-mlx
- Hugging Face (GGUF Q4_K_M + Ollama Modelfile): https://huggingface.co/WellDunDun/wakesym-4b-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub y CLI: https://github.com/WellDunDun/wakesym
- Blog del autor: https://danielpetro.dev/blog/wakesym-order-invariant-wake-routing/
- Preprint PDF: https://danielpetro.dev/assets/blog/wakesym/wakesym_paper.pdf
