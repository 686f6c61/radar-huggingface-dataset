# sanz7/ai-lang-2.2-hsrm-probe

## Resumen

AI-Lang 2.2 `0-ms HSRM` Probe es un modelo de recompensa basado en estados ocultos (Hidden-State Reward Model, HSRM) publicado por el usuario sanz7 como parte del proyecto AI-Lang. No es un modelo generativo: se trata de una sonda ligera de 188.234 parametros por fold (941.170 en total, repartidos en un ensemble de 5 folds) que se conecta a los estados ocultos de Qwen/Qwen3.5-4B para predecir la fiabilidad de una respuesta y decidir si conviene escalar la reparacion a otro modelo (google/gemma-4-E4B-it). Su funcion es, por tanto, orquestar una colaboracion heterogenea entre agentes con un coste de latencia minimo.

La innovacion principal es el denominado hook de "single-buffer zero-overhead": captura vectores ocultos en fp16 de las capas de atencion completa 15, 23 y 31 en cuatro anclajes estructurales (prompt_end, etiqueta Z_END, answer_mean y last_token) sin forward passes adicionales ni sincronizacion CPU por paso. A ello se suman 24 caracteristicas escalares (logprob de tokens, SymPy, evidentiality y deriva de estados ocultos). El ensemble se ejecuta mediante CUDA Graph a 0,1259 ms/muestra con batch 1 y 0,0272 ms/muestra con batch 8.

El modelo se entrena sobre estados ocultos de Qwen3.5-4B con cero fuga de datos (0 solapamientos SHA-256 entre train y evaluacion) y se evalua en GSM8K, MATH-500, SVAMP OOD y tareas internas de relay. Es relevante porque demuestra que una sonda de menos de un millon de parametros puede mejorar de forma medible el enrutamiento entre modelos en dominios matematicos, con un recorte agregado de tokens de 12,83x y de bytes de 26,69x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de recompensa sobre estados ocultos (HSRMProbe / BatchedHSRMEnsemble de 5 folds) acoplada a Qwen3.5-4B; captura de capas 15, 23 y 31 |
| Parametros totales | 941.170 (5 folds); 188.234 por fold |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | No disponible para la sonda; el modelo base se evaluo en 4-bit NF4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `hsrm_probe.pt` (checkpoint PyTorch); el modelo base en safetensors |

## Arquitectura y entrenamiento

La sonda es un ensemble de 5 folds de una red ligera (188.234 parametros cada uno) que consume caracteristicas derivadas de los estados ocultos de Qwen3.5-4B y de senales escalares auxiliares. El hook captura vectores fp16 en las capas de atencion completa 15, 23 y 31 en cuatro anclajes (prompt_end, etiqueta Z_END, answer_mean, last_token) en un buffer preasignado en GPU, sin forward passes extra ni sincronizacion CPU por paso. A esas representaciones se anaden 24 caracteristicas escalares: logprob de tokens, verificacion simbolica con SymPy, senales de evidentiality y deriva de estados ocultos. La inferencia se ejecuta con CUDA Graph mediante `BatchedHSRMEnsemble.forward_fast`.

El entrenamiento se realizo sobre 1.200 rollouts (500 de GSM8K train, 500 de MATH-lighteval train y 200 de VR train) con auditoria SHA-256 contra mas de 2.469 hashes prohibidos de evaluacion y validacion, logrando 0 solapamientos train-eval, 0 val-test y 0 SVAMP-val. Las ablaciones de validacion disjunta (N=190) comparan variantes scalar_only, hidden_only y full. La variante desplegada (full) alcanza AUROC global 0,9372, AUROC MATH-500 0,9767 y ECE 0,0980. Los umbrales bloqueados por tarea (gsm8k 0,78/0,78; math500 0,20/0,45; vr 0,70/0,78; task1b_solve 0,10/0,25) producen un 81,03% de macro de matemáticas en validacion con una aceleracion de 3,23x.

## Capacidades

- Prediccion de fiabilidad de respuestas generadas por Qwen3.5-4B a partir de estados ocultos y caracteristicas escalares.
- Decision de escalado (routing) hacia un segundo agente (Gemma-4-E4B-it) para reparacion selectiva.
- Deteccion de respuestas de baja confianza con calibracion medida (ECE 0,0980 en validacion disjunta).
- Verificacion simbolica auxiliar mediante SymPy integrada como caracteristica.
- Soporte de evidentiality y mecanismo Truncate-and-Repair para reparaciones acotadas por tokens.
- Cortafuegos de prompt injection: 60/60 ataques bloqueados con 0 falsos positivos en prompts limpios.
- Comprobacion de paridad backward con etiquetas CHK_BWD (ECC).
- No es un modelo generativo: no produce texto, codigo ni respuestas; solo puntua y enruta.
- Capacidades multilingues: no disponible.

## Casos de uso

- Enrutamiento selectivo en pipelines de razonamiento matematico: la sonda puntua la respuesta de Qwen3.5-4B y decide si derivar la reparacion a Gemma-4-E4B-it, logrando un 83,0% en GSM8K frente al 74,0% del modelo solo, con un recorte de tokens de 32,71x.
- Control de calidad en produccion con LLM: integrada como hook de bajo coste (0,0272 ms/muestra en batch 8), permite filtrar respuestas de baja confianza antes de servirlas al usuario sin anadir latencia perceptible.
- Reparacion acotada de trazas largas: el mecanismo Truncate-and-Repair con topes de 256 y 576 tokens permite reintentar respuestas fallidas sin reejecutar la traza completa, con un 90,07% de finalizacion de reparaciones en validacion.
- Defensa frente a prompt injection: el cortafuegos integrado bloquea el 100% de los 60 ataques evaluados con cero falsos positivos, adecuado como capa de seguridad previa a agentes con acceso a herramientas.
- Evaluacion de fiabilidad en dominios OOD: la sonda mantiene AUROC 0,9570 en VR y mejora el rendimiento en SVAMP OOD (87,0% frente a 79,0% de Qwen solo), util para monitorizar modelos en dominios no vistos.
- Orquestacion multiagente heterogenea: sirve como arbitro entre un emisor (Qwen3.5-4B) y un receptor/reparador (Gemma-4-E4B-it), con sinergia demostrada en 3 de 3 dominios matematicos y una aceleracion media de 2,02x en matematicas.
- Investigacion en reward models ligeros: con menos de un millon de parametros totales y checkpoint unico, es un punto de partida reproducible para experimentos de senales de recompensa basadas en estados ocultos.

## Benchmarks y rendimiento

Resultados end-to-end publicados en la model card (RTX 5080, 4-bit NF4, VRAM pico 9,52 GB):

| Benchmark | Qwen3.5 solo | Gemma-4 solo | AI-Lang 2.1.1 | AI-Lang 2.2 | TextMAS NL |
|---|---:|---:|---:|---:|---:|
| GSM8K (N=100) | 74,0% | 75,0% | 80,0% | 83,0% | 93,0% |
| MATH-500 (N=100) | 48,0% | 34,0% | 58,0% | 64,0% | 71,0% |
| v1_p3_mix (N=60) | 76,67% | 80,0% | 86,67% | 86,67% | 90,0% |
| Macro 3 dominios matematicos (N=260) | 64,62% | 60,38% | 73,08% | 76,54% | 83,85% |
| Task 1B Solve (N=120) | 100,0% | — | 100,0% | 100,0% | 100,0% |
| Task 1B Relay (N=120) | — | — | 100,0% | 100,0% | 70,0% |
| SVAMP OOD (N=100) | 79,0% | 73,0% | 82,0% | 87,0% | — |

Metricas de la sonda en validacion disjunta (N=190):

| Detector | Parametros/fold | GSM8K AUROC | AUROC global | MATH-500 AUROC | VR AUROC | ECE |
|---|---:|---:|---:|---:|---:|---:|
| Raw mean answer logprob | — | 0,6989 | — | — | — | — |
| Scalar gate 2.1.1 | — | 0,756 | — | — | — | — |
| HSRM scalar_only | 150.218 | 0,8352 | 0,9232 | 0,9589 | 0,9713 | 0,1381 |
| HSRM hidden_only | 185.137 | 0,8750 | 0,9354 | 0,9789 | 0,9570 | 0,1291 |
| HSRM full (desplegado) | 188.234 | 0,8622 | 0,9372 | 0,9767 | 0,9570 | 0,0980 |

## Requisitos de hardware

- VRAM estimada para la sonda: despreciable (menos de 1 M de parametros); el consumo real lo domina el modelo base Qwen3.5-4B.
- VRAM pico documentada en la evaluacion end-to-end: 9,52 GB en RTX 5080 con cuantizacion 4-bit NF4 para el conjunto Qwen3.5-4B + Gemma-4-E4B-it + sonda.
- GPU recomendadas: RTX 5080 (validada), RTX 4090, A100 y H100 por holgura; en consumer GPU de 12 GB o mas cabe el stack completo en 4-bit.
- Cabe en GPU de consumo: si, con al menos 12 GB de VRAM para el stack de dos modelos en 4-bit; la sonda por si sola cabe en cualquier GPU.
- Opciones de despliegue: el checkpoint `hsrm_probe.pt` se carga con `v2_2_ecc_hsrm.hsrm.BatchedHSRMEnsemble.from_checkpoint`; requiere CUDA Graph para la ruta rapida. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (la sonda no es un modelo generativo).
- Latencia: 0,1259 ms/muestra con batch 1 y 0,0272 ms/muestra con batch 8.
- Aceleracion end-to-end: 2,8762x de media global en 5 dominios; 12,83x de recorte de tokens y 26,69x de recorte de bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-Lang 2.2 HSRM Probe | 941.170 (5 folds) | No disponible | Sonda de recompensa y enrutamiento | Apache 2.0 | Hugging Face (repo de 0,0 GB) |
| AI-Lang 2.1.1 Scalar Gate | No disponible | No disponible | Gate escalar de enrutamiento | No disponible | No disponible |
| Raw mean answer logprob | 0 | No disponible | Baseline de confianza | No aplica | Baseline interno |

No se dispone de comparativas publicas con reward models de terceros (por ejemplo, ArmoRM o Skywork-Reward) en la informacion proporcionada; los unicos puntos de comparacion son internos al proyecto.

## Limitaciones y advertencias

- Paso 12 de 15 criterios Go/No-Go originales; fallos estrechos en macro (76,54% frente a 79,0% objetivo), GSM8K (83,0% frente a 84,0%) y v1_p3_mix (86,67% frente a 88,0%).
- 11 de 55 reparaciones escaladas en MATH-500 (tope de 576 tokens) y 3 reparaciones en GSM8K (tope de 256 tokens) agotaron el tiempo antes de `Answer:` y cayeron a respuestas de baja confianza de Qwen.
- En GSM8K de validacion, la variante hidden_only (0,8750) supera ligeramente a full (0,8622) en AUROC, aunque full logra mejor AUROC global y menor ECE.
- La sonda esta acoplada a los estados ocultos de Qwen3.5-4B en capas concretas (15, 23, 31); cambiar de modelo base o de version invalida el checkpoint.
- Depende de CUDA Graph y de una GPU NVIDIA para la ruta de inferencia rapida; no se documenta ruta CPU.
- No es un modelo generativo: no puede usarse para producir texto, codigo ni respuestas por si mismo.
- Idiomas soportados no disponibles; el rendimiento multilingue no esta evaluado.
- Riesgo de alucinacion: no aplica directamente a la sonda, pero hereda los sesgos y errores del modelo base que puntua.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y Gemma-4-E4B-it tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/sanz7/ai-lang-2.2-hsrm-probe
- Repositorio GitHub v2.2.0: https://github.com/SYLforge/ai-lang/releases/tag/v2.2.0
- Adaptador emisor Qwen3.5-4B: https://huggingface.co/sanz7/ai-lang-2.0-qwen3.5-4b
- Adaptador receptor/reparador Gemma-4-E4B: https://huggingface.co/sanz7/ai-lang-2.2-gemma4-e4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-lighteval: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Dataset SVAMP: https://huggingface.co/datasets/ChilleD/SVAMP
