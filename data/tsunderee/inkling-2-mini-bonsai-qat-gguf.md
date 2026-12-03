# Tsunderee/Inkling-2-Mini-Bonsai-QAT-GGUF

## Resumen

Inkling-2-Mini Bonsai QAT es una distribución cuantizada en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mezcla de expertos (MoE) con 26.070 millones de parámetros totales y unos 3.400 millones activos, identificado internamente con la arquitectura `inkling2_loop`. La publica el usuario Tsunderee bajo licencia Apache 2.0 y combina entrenamiento consciente de cuantización (QAT) con destilación por divergencia KL desde el profesor original en BF16, lo que permite comprimir el modelo hasta unos 7 GB manteniendo buena parte de su calidad.

El interés de esta ficha reside en que el resultado corre de forma nativa en `llama.cpp` sin forks personalizados, con variantes pensadas para GPUs de 8 GB de VRAM y para móviles con 12 GB de RAM. Según la model card, la variante v2 Mobile alcanza 53 de 60 tareas en un banco de pruebas propio (88,3 %) frente a 56 de 60 del profesor BF16 (93,3 %), con una divergencia KL geomean de 0,1319 frente al modelo sin cuantizar.

Es relevante ahora porque demuestra que un MoE de 26B puede desplegarse en hardware de consumo con pérdida de calidad acotada y cuantificada, algo que interesa tanto a desarrolladores que quieren inferencia local como a investigadores que estudian técnicas de compresión extrema (bits de 1 a 2 bits por peso en partes del modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`inkling2_loop`), 24 bloques con núcleo repetido (looped core) y coda |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (v2 Mobile), Q2_0 (v2 Desktop), mezcla híbrida: IQ1_S, IQ2_XXS, Q2_0, Q8_0, Q6_K, BF16, F32; v1 legacy con Q2_0 + Q1_0 |
| Idiomas soportados | no disponible (los benchmarks propios incluyen ruso y alemán, además de inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nativo en llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,07B parámetros totales y 3,4B activos, organizado en 24 bloques (`blk.0` a `blk.23`) con una estructura de núcleo repetido que da nombre a la arquitectura `inkling2_loop`: los bloques iniciales (`blk.0..12`) y los bloques finales del núcleo repetido más la coda (`blk.13..23`) reciben tratamientos de cuantización distintos. La model card no detalla la composición del dataset de preentrenamiento del modelo original ni el número de tokens vistos, por lo que esos datos no están disponibles.

La innovación de esta distribución es el proceso de QAT híbrido con destilación KL sobre 5,24 millones de tokens ejecutado en 2× H200. Se congeló una imatrix para `ffn_gate_up_exps` (capas tempranas en IQ1_S, capas tardías en IQ2_XXS) y se entrenaron 8,96B de parámetros (34,2 % del total): las 24 matrices `ffn_down_exps` en Q2_0 con STE y escalas FP16 aprendidas, las 24 proyecciones de atención en Q8_0, las convoluciones y proyecciones de atención en BF16, los routers y controladores de bucle en Q8_0, y normas y convoluciones cortas en F32. La destilación usó el profesor BF16 congelado, FSDP2, `torch._grouped_mm` y pesos de 8 bits residentes en GPU con escalas por bloques.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el repo).
- Razonamiento matemático multi-paso: 20/20 en la suite propia de problemas estilo GSM8K, igualando al profesor BF16.
- Generación de código en Python verificada con tests unitarios automatizados: 11/15 en la suite propia.
- Comprensión multilingüe parcial: 12/15 en ruso y 10/10 en alemán en el banco de pruebas del autor.
- Soporte de modo razonamiento (`--reasoning off` y `--reasoning auto` en llama-server), es decir, modo thinking activable.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con `llama.cpp` upstream, incluida atención con `-fa on`.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: la variante v2 Mobile (7,14 GiB) está dimensionada para GPUs de 8 GB de VRAM, lo que permite ejecutar un MoE de 26B en equipos domésticos con pérdida de calidad medida (KLD 0,1319 frente a BF16).
- Asistentes conversacionales en móvil: la misma variante se recomienda para teléfonos con 12 GB de RAM, útil para chatbots offline sin conexión ni coste de API.
- Razonamiento matemático asistido: dado su 20/20 en problemas multi-paso, encaja en herramientas de resolución de ejercicios o verificación de cálculos donde la latencia no es crítica.
- Generación de código en entornos con recursos limitados: 11/15 en tareas Python con tests unitarios lo hace viable para autocompletado o generación de scripts en portátiles, no para sustituir modelos frontier en producción crítica.
- Procesamiento multilingüe ligero (ruso y alemán): útil para clasificación, resumen o respuesta a preguntas en esos idiomas en despliegues edge.
- Investigación en compresión de modelos: el repo documenta la trayectoria de QAT paso a paso (step=0 a step=160), lo que sirve como referencia reproducible para estudiar cuantización extrema de MoEs.
- Despliegue en pipelines con llama.cpp: al ser GGUF nativo sin forks, se integra en servidores `llama-server` existentes con `--jinja` y plantillas de chat.

## Benchmarks y rendimiento

Datos de la model card, evaluados en 2× H200 con llama.cpp upstream, `-ngl 99 -fa on`, `--reasoning off`, `temperature=0`, `max_tokens=768`.

| Modelo | Tamano | 60 tareas | Matematicas (20) | Codigo (15) | Ruso (15) | Aleman (10) | KLD geomean | Top-1 medio | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (techo) | 48,64 GiB | 56/60 (93,3 %) | 20/20 | 13/15 | 14/15 | 9/10 | 0,0000 | 100,00 % | 6,68 ± 0,53 |
| Bonsai QAT v2 Mobile (step160) | 7,14 GiB | 53/60 (88,3 %) | 20/20 | 11/15 | 12/15 | 10/10 | 0,1319 | 86,48 % | 7,60 ± 0,62 |
| Bonsai QAT v2 Desktop (BF16 embd) | 7,54 GiB | 53/60 (88,3 %) | 20/20 | 11/15 | 12/15 | 10/10 | no disponible | no disponible | no disponible |
| Referencia drofn/Inkling-2-Mini-8GB-48K | 6,49 GiB | 50/60 (83,3 %) | 20/20 | 8/15 | 12/15 | 10/10 | 0,1491 | 85,39 % | 7,93 ± 0,62 |
| Base pre-QAT step=0 (OptimalPack v2) | 7,14 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | 0,1541 | 85,11 % | 7,96 ± 0,63 |

Desglose por corpus de la divergencia KL (512×40, frente a BF16): prosa Wikitext-2 test 0,1765 (v2 Mobile) frente a 0,2238 (pre-QAT); prosa Wikitext-2 validación 0,1439 frente a 0,1805; código C++ de llama.cpp 0,0927 frente a 0,0978; código Python (gguf-py y huggingface_hub) 0,1284 frente a 0,1425. El QAT redujo el KLD geomean un 14,4 % a igual tamaño (0,1541 a 0,1319).

## Requisitos de hardware

- VRAM estimada: 7,14 GiB para v2 Mobile (IQ2_XXS), 7,54 GiB para v2 Desktop (Q2_0 con embeddings BF16), 6,19 GiB para v1 legacy.
- GPU recomendadas: según el autor, GPUs de 8 GB de VRAM para v2 Mobile; el benchmark se ejecutó en 2× H200 con `-ngl 99`, pero el modelo no requiere ese hardware.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB; también en móviles con 12 GB de RAM en la variante Mobile.
- Opciones de despliegue: llama.cpp upstream (llama-server, llama-cli), sin forks personalizados; compatible con endpoints. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El repo no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (banco 60 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai QAT v2 Mobile | 26,07B totales / 3,4B activos | no disponible | 53/60 (88,3 %) | Apache 2.0 | GGUF en HF |
| drofn/Inkling-2-Mini-8GB-48K | mismo base (26,07B) | no disponible | 50/60 (83,3 %) | no disponible | GGUF en HF |
| Base pre-QAT step=0 (OptimalPack v2) | 26,07B totales | no disponible | no disponible (KLD 0,1541) | Apache 2.0 (hereda) | GGUF en HF |
| BF16 Teacher (Inkling-2-Mini original) | 26,07B totales | no disponible | 56/60 (93,3 %) | Apache 2.0 | safetensors en HF |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (MoE de ~26B con cuantización extrema) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1-2 bits en partes del modelo introduce degradación medible: el KLD geomean de 0,1319 y la caída de 3 tareas en el banco propio (56 a 53) indican pérdida de fidelidad frente al BF16.
- El banco de 60 tareas es propio del autor, con problemas de matemáticas, código, ruso y alemán; no equivale a benchmarks estándar como MMLU o HumanEval, por lo que la comparación con terceros no es directa.
- El rendimiento en código cae más que en otras áreas: 11/15 frente a 13/15 del profesor BF16; no es recomendable para generación de código en producción crítica.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; inherente a modelos de este tamaño y a la compresión agresiva.
- Idiomas: la model card no declara la lista oficial de idiomas soportados; el multilingüismo solo está verificado empíricamente en ruso y alemán.
- Longitud de contexto: no disponible; conviene verificarla antes de desplegar en casos que requieran ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de `thinkingmachines/Inkling-2-Mini` conviene revisar también las condiciones del modelo base.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en diseños de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsunderee/Inkling-2-Mini-Bonsai-QAT-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Descarga v2 Mobile: https://huggingface.co/Tsunderee/Inkling-2-Mini-Bonsai-QAT-GGUF/resolve/main/Inkling-2-Mini-Bonsai-QAT-v2-Mobile-IQ2_XXS.gguf
- Descarga v2 Desktop: https://huggingface.co/Tsunderee/Inkling-2-Mini-Bonsai-QAT-GGUF/resolve/main/Inkling-2-Mini-Bonsai-QAT-v2-Desktop-Q2_0.gguf
- Descarga v1 legacy: https://huggingface.co/Tsunderee/Inkling-2-Mini-Bonsai-QAT-GGUF/resolve/main/Inkling-2-Mini-Bonsai-QAT-bonsai_6g1-step75.gguf
- Modelo de referencia comparado: https://huggingface.co/drofn/Inkling-2-Mini-8GB-48K
- llama.cpp: https://github.com/ggml-org/llama.cpp
