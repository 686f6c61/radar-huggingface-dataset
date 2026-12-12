# pinkmeme/gemma-4-26b-a4b-decision

## Resumen

`gemma-4-26b-a4b-decision` es un ajuste fino completo (full fine-tune) del modelo `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario `pinkmeme`. No es un modelo generativo de propósito general, sino un modelo de decisión: su cabeza de salida se ha sustituido por un readout lineal de 255 vías que emite probabilidades calibradas sobre un conjunto cerrado de 255 opciones codificadas en un único token. El modelo está pensado para tareas de clasificación y selección entre alternativas con incertidumbre cuantificada.

El modelo parte de una arquitectura MoE con 25.805.936.206 parámetros totales y 4B activos (128 expertos, `hidden_size=2816`), e introduce una innovación destacable: atención bidireccional híbrida, manteniendo las capas locales de ventana deslizante en modo causal y elevando las capas de atención global completa a atención bidireccional. El entrenamiento se realizó en dos etapas sobre 2 GPU NVIDIA B300, con congelación únicamente de la torre de visión.

Es relevante ahora porque propone un patrón poco habitual: reutilizar un backbone MoE grande como extractor de representaciones para un cabezal de decisión calibrado, con métricas de calibración (ECE, Brier, NLL) reportadas de forma explícita. Su licencia Gemma y su naturaleza experimental (0 descargas, 0 likes en el momento de la consulta) lo sitúan como una pieza de investigación más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención bidireccional híbrida (capas locales causales + capas globales bidireccionales); 128 expertos |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (aproximado, según nomenclatura A4B del modelo base) |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (repo de 51,6 GB) |
| Cabeza de salida | Readout lineal `[255, 2816]`, `bias=false`, inicializado desde `lm_head` |
| Temperatura de calibración | 1.0 (nativa) |
| Biblioteca | halo |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del backbone Gemma-4 26B-A4B (MoE con 128 expertos, `hidden_size=2816`). La modificación arquitectónica clave es la atención bidireccional híbrida: las capas de atención local de ventana deslizante permanecen causales, mientras que las capas de atención global completa pasan a ser bidireccionales (`bidirectional_attention: true`). Esto permite que el modelo vea el contexto completo en ambas direcciones en las capas globales, algo coherente con una tarea de decisión sobre una entrada completa en lugar de generación autoregresiva.

El entrenamiento se dividió en dos etapas. La Stage 5A-v1 usó 307.756 filas (314.096 slots) con un 90,41% de objetivos soft, 2.451 pasos, LR del backbone de `3.5e-6` con decaimiento a `3.5e-7` y LR del readout de `2.0e-5`, con pérdida híbrida CE y pesos Brier/EMD/LS de 0,50/0,50/0,03. La Stage 5B-v1 (este modelo) usó 49.966 filas al 100% soft, una época, LR de backbone `1.2e-6` → `1.2e-7` y LR de readout `6.0e-6`, con pesos Brier/EMD/LS de 0,75/0,50/0,02. Se entrenaron todos los expertos, el router, la atención y los embeddings bajo `expert_parallel_size=2`, con `padding_free`, `balance_rank_loads`, optimizador bf16 y `fsdp_defer_grad_sync`; solo se congelaron `*vision_tower*` y `*embed_vision*`. La destilación de objetivos de probabilidad provino exclusivamente de `google/gemma-4-31B-it` (T=1.25) y de datasets humanos permisivos, sin destilación de modelos de decisión. El entrenamiento de alto K (K = 32..180) se usó para evitar el infraentrenamiento de slots de la cola del readout.

## Capacidades

- Clasificación y decisión sobre un conjunto cerrado de 255 opciones codificadas en un único token, con distribución de probabilidad calibrada.
- Emisión de probabilidades calibradas (temperatura nativa 1.0), aptas para umbrales y estimación de incertidumbre.
- Razonamiento de selección sobre contexto de hasta 4096 tokens.
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, visión operativa ni audio (la torre de visión se congela y no se entrena).
- El backbone conserva las representaciones del modelo base, pero la cabeza generativa original se sustituye por el readout de decisión.

## Casos de uso

- Enrutamiento de consultas: dado un texto de entrada, seleccionar entre un conjunto fijo de 255 intenciones o categorías con probabilidad calibrada, útil para derivar a un pipeline posterior según el umbral de confianza.
- Moderación y etiquetado: clasificar contenido en categorías discretas predefinidas aprovechando la calibración para decidir cuándo escalar a revisión humana (ECE reportado en torno a 0,06 en el panel DI-15).
- Decisión con abstención: usar la distribución de 255 vías y la cobertura a un 5% de error (59,35% en OpenDecisions) para construir sistemas que declinen responder cuando la masa de probabilidad no se concentra.
- Evaluación de opciones en pipelines de datos: seleccionar la mejor alternativa entre un conjunto cerrado (por ejemplo, variantes de una respuesta) usando la lectura de alta K (K = 32..180) entrenada para evitar el sesgo hacia los primeros slots.
- Investigación en calibración: servir como referencia para estudiar ECE, Brier y NLL en cabezales de decisión sobre backbones MoE, dado que el autor publica estas métricas de forma desagregada.
- Clasificación de texto en inglés con contexto medio: tareas de etiquetado multietiqueta o single-label donde el conjunto de etiquetas sea estable y quepa en las 255 opciones, con ventana de 4096 tokens.

## Benchmarks y rendimiento

Resultados reportados por el autor en el panel local OOD de 3 semillas (42, 43, 44), estrictamente decontaminado y a T = 1.0 nativa:

| Metrica | Stage 5B-v1 (este modelo) | Stage 5A-v1 | Stage 5B-v2 |
|---|---:|---:|---:|
| OpenDecisions accuracy | 82,99% | 82,91% | 82,44% |
| OpenDecisions NLL | 0,4934 | 0,4689 | 0,4908 |
| OpenDecisions ECE | 0,0593 | 0,0243 | 0,0409 |
| OpenDecisions cobertura @5% | 59,35% | 59,61% | 54,08% |
| JevBench accuracy | 90,61% | 90,61% | 91,12% |
| JevBench NLL | 0,2782 | 0,2506 | 0,2411 |
| JevBench flip rate | 1,76% | 1,28% | 1,64% |
| DI-15 matched skill | 70,32% | 69,64% | 69,92% |
| Strict-12 | 65,04% | 64,42% | 64,69% |
| RAGTruth | 49,97% | 45,67% | 50,66% |
| When2Call | 63,11% | 63,11% | 64,00% |
| Deriva del router | 1,45% | 1,39% | 1,24% |
| Compuesto | 78,18 | 77,82 | 77,92 |

Índice de decisión oficial (Edition 0.3, `complete=True`, 43 benchmarks, 140.178 filas): 54,36 en `balanced_skill`, 65,50 en Balanced Raw y 53,48 en Breadth Skill, con latencia batch-1 de 86,96 ms y paridad argmax del 99,47%. El autor reporta que supera a su hermano Stage 5B-v2 (54,05 público / 65,37 raw) y un cara a cara de 20-14 con 3 empates sobre los 37 benchmarks del índice. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 50,36 GiB durante la sonda de inferencia offline con K=150; el repo completo pesa 51,6 GB en safetensors, por lo que en bf16 se necesita al menos un nodo con ~52 GB de memoria.
- GPU recomendadas: el entrenamiento se hizo en 2× NVIDIA B300; para inferencia en bf16 se requiere una GPU con 80 GB (A100 80GB, H100 80GB) o repartir entre varias.
- No cabe en GPU de consumo en bf16; una cuantización a 4 bits podría situarlo en torno a 13-14 GB teóricos, pero no se documentan cuantizaciones ni pesos GGUF en el repo.
- Opciones de despliegue: la model card cita la biblioteca `halo` (repositorio del autor) para inferencia; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 86,96 ms de latencia batch-1 (p50) reportada por el autor; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pinkmeme/gemma-4-26b-a4b-decision` | 25,8B totales / 4B activos | 4096 | Cabezal de decisión de 255 vías sobre Gemma-4 | gemma | HF, 0 descargas |
| `pinkmeme` Stage 5B-v2 (hermano) | 25,8B totales / 4B activos | 4096 | Igual, con receta distinta | gemma | HF |
| `google/gemma-4-26B-A4B-it` (base) | 25,8B totales / 4B activos | no disponible | Modelo generativo de propósito general | gemma | HF |

No se dispone de información sobre modelos de decisión comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un cabezal de decisión cerrado: no genera texto libre ni responde a instrucciones generales; solo emite una distribución sobre 255 opciones.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está evaluado.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos sin troceado.
- Riesgo de alucinación estructural: si la entrada no encaja en ninguna de las 255 opciones, el modelo forzará una distribución sobre ellas; la calibración reportada ayuda a detectarlo pero no lo elimina.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de integrarlo en un producto.
- El autor reporta 0 descargas y 0 likes, y el modelo se publicó el 11 de diciembre de 2026; no hay validación independiente de las métricas.
- Los benchmarks reportados son de panel local OOD y del índice propio del autor, no de suites estándar de terceros.
- La biblioteca `halo` es específica del autor; la portabilidad a otros runtimes no está documentada.
- El modelo congela la torre de visión, por lo que no debe esperarse capacidad multimodal operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinkmeme/gemma-4-26b-a4b-decision
- Dataset de entrenamiento: https://huggingface.co/datasets/pinkmeme/gemma-4-26b-a4b-decision-data
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo destilador: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de la biblioteca Halo: https://github.com/whitecircle/halo
