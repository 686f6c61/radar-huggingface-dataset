# smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF

## Resumen

Gemma-4-13B-A4B Plato v2 8GB-VRAM UD-IQ2_XXS es un checkpoint GGUF cuantizado de forma agresiva y "podado" (pruned) derivado de `google/gemma-4-26B-A4B-it`, publicado por el usuario `smoothovalrock`. Se trata de una arquitectura MoE (mixture of experts) en la que se han eliminado 72 de los 128 expertos originales ("128 → 56 zero-requantization MoE carving"), manteniendo 3.800 millones de parametros activos por token con `top_k = 8`. El resultado son dos variantes ultra-ligeras: `Coding` (4,90 GiB) y `Heretic-F16` (5,45 GiB), pensadas para caber integramente en GPU de 8 GB y 12 GB con 8.192 tokens de contexto, KV cache en F16 y el draft model MTP cargado.

El modelo resuelve un problema concreto: ejecutar un MoE multimodal (imagen+texto) con calidad de tool calling y codigo en hardware de consumo, a costa de sacrificar cobertura de idiomas y conocimiento general frente al modelo base de 26B. Es relevante ahora porque combina una tecnica de pruning sin recuantizacion, un proyector multimodal (`mmproj-F16.gguf`, 1,11 GiB) y decodificacion especulativa con un drafter MTP nativo de 0,43 GiB que reporta hasta 323 tok/s en H100 (1,44x de aceleracion). El ID de Hugging Face indica 12.380.690.606 parametros totales de pesos, con repo de 12,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Gemma-4, podada de 128 a 56 expertos), multimodal (image-text-to-text) |
| Parametros totales | 12.380.690.606 (metadatos del Hub) |
| Parametros activos | ~3,8B por token (`top_k = 8`) |
| Longitud de contexto | 8.192 tokens verificados en la configuracion de 8 GB de VRAM |
| Tipos de cuantizacion | `UD-IQ2_XXS` (Unsloth Dynamic); variantes `UD-IQ4_XS`, `UD-Q4_K_M`, `Q8_0` en repos hermanos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mitnc-1.0` (MIT + No Claude) para los deltas propios; pesos base `google/gemma-4-26B-A4B-it` bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con capas MoE y 4B de parametros activos, y le aplica una poda quirurgica de expertos ("128 → 56 zero-requantization MoE carving") sin recuantizar los pesos supervivientes. Adicionalmente, la variante `Heretic-F16` incorpora una "Pre-PostNorm 3-gate refusal projection" con 41 writers promovidos a F16, un mecanismo de redireccion de rechazos del modelo que el autor denomina "uncensored" o "heretic". El paquete se completa con un LoRA opcional de rango 2 (`1,91 MiB`) para conmutar el rechazo sobre el checkpoint `Coding`.

El proceso de cuantizacion emplea el layout `Unsloth Dynamic` (UD) con matriz de importancias (imatrix) y cuantizacion `IQ2_XXS`, la mas agresiva de la familia. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni si hubo fine-tuning adicional mas alla de las proyecciones de rehuso. La innovacion tecnica destacable es el uso de un modelo borrador MTP (`mtp-gemma-4-26B-A4B-it.gguf`, 0,43 GiB) para decodificacion especulativa, junto al soporte multimodal mediante `mmproj-F16.gguf` (1,11 GiB) que anade vision y audio sobre el modelo de texto.

## Capacidades

- Generacion de texto y capacidades conversacionales multi-turno.
- Tool calling / function calling, con soporte para agentes multi-paso (93,75% en evaluacion propia de 32 turnos).
- Generacion y completado de codigo (variante `Coding`).
- Razonamiento en tareas STEM y matematicas, con limitaciones importantes por la cuantizacion a 2 bits.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`); el `mmproj-F16.gguf` incluye proyector de vision y audio.
- Decodificacion especulativa nativa via drafter MTP.
- Modo sin censura en la variante `Heretic-F16` (redireccion de rechazos) y toggle opcional por LoRA.
- Integracion con llama.cpp, Ollama, LM Studio y endpoints compatibles.
- Sin soporte multilingue: solo ingles.

## Casos de uso

- Asistentes de codigo en local sobre GPU de 8 GB: la variante `Coding` (4,90 GiB) permite ejecutar un modelo MoE con tool calling en ordenadores de consumo, integrarlo en extensiones de IDE o agentes que generan y aplican parches sin salir del equipo.
- Agentes de automatizacion de tareas con tool calling: el modelo alcanza 93,75% (30/32) en evaluaciones multi-turno de herramientas, adecuado para orquestar APIs y flujos con varios pasos dentro de un contexto de 8K tokens.
- Chat local sobre documentos cortos en ingles: con 8.192 tokens de ventana y 7,45 GiB de VRAM (sin MTP), se puede desplegar un asistente de consulta sobre ficheros tecnicos en portatiles con RTX 4060/4070 de 8 GB.
- Procesamiento de capturas o imagenes con texto (OCR asistido, resumenes de pantallazos): el proyector `mmproj-F16.gguf` (1,11 GiB) anade vision sobre la arquitectura base, util en herramientas de escritorio.
- Generacion de codigo en pipelines de CI/CD: el modelo puede ejecutarse como servidor llama.cpp (`--jinja`) e integrarse en flujos que generen tests o revisiones sobre repos, con latencias muy bajas gracias al drafter MTP (~325 tok/s en H100).
- Laboratorio de investigacion sobre pruning y cuantizacion extrema: los checkpoints documentan una comparativa experimental (26B stock vs 13B en UD-IQ4_XS vs UD-IQ2_XXS), siendo un material de referencia para estudiar el impacto de la poda MoE y la cuantizacion a 2 bits.
- Evaluacion de modelos sin censura en entornos controlados: la variante `Heretic-F16` y el LoRA de conmutacion permiten comparar respuestas con y sin redireccion de rechazos en el mismo entorno.
- Prototipado multimodal offline: vision+audio con el `mmproj` sin dependencia de API externas, util para entornos sin conectividad.

## Benchmarks y rendimiento

Los datos provienen de la telemetria propia del autor en la model card; no son resultados independientes.

| Metrica | 26B stock (UD-IQ4_XS) | 13B Heretic-F16 (UD-IQ4_XS) | 13B Heretic-F16 (UD-IQ2_XXS) | 13B Coding (UD-IQ2_XXS) |
|---|---:|---:|---:|---:|
| Tamano GGUF | 12,66 GiB | 7,31 GiB | 5,45 GiB | 4,90 GiB |
| VRAM 8K, 1 usuario (sin MTP) | ~14,6 GiB | 9,31 GiB | 7,45 GiB | ~6,90 GiB |
| VRAM 8K, 1 usuario (con MTP) | ~15,0 GiB | 9,73 GiB | 7,88 GiB | ~7,33 GiB |
| Decode con MTP (H100) | 220,2 tok/s (sin MTP) | 285,41 tok/s (1,39x) | 323,24 tok/s (1,44x) | ~325 tok/s |
| Tool calling multi-turno (n=32) | 87,50% | 90,62% | 93,75% (30/32) | no disponible |
| Hard STEM y codigo (n=28) | 64,29% | 39,29% | 50,00% (14/28) | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 7,45 GiB para `Heretic-F16` UD-IQ2_XXS sin MTP y 7,88 GiB con MTP (8K de contexto, KV en F16); ~6,90 GiB y ~7,33 GiB respectivamente para `Coding` UD-IQ2_XXS.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM (RTX 3060 Ti, 4060, 4070, A4000) para las variantes IQ2_XXS; 12 GB si se prefiere `UD-IQ4_XS` (7,31 GiB). En H100 el modelo alcanza ~323 tok/s con decodificacion especulativa.
- Cabe en GPU de consumo: si, con 8 GB de VRAM y KV cache en F16 a 8K de contexto; con 12 GB se puede usar la variante `UD-IQ4_XS`.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 999 -fa on --jinja -c 8192 --spec-type draft-mtp`), Ollama, LM Studio y endpoints compatibles.
- Latencia y throughput: 323,24 tok/s en H100 para `Heretic-F16` UD-IQ2_XXS con MTP (1,44x respecto a sin MTP). No hay datos de rendimiento en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tool calling) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-13B-A4B Plato v2 (este) | 12,38B totales / 3,8B activos | 8K verificado | 93,75% (n=32, propio) | mitnc-1.0 + Apache-2.0 base | Hugging Face (GGUF) |
| google/gemma-4-26B-A4B-it stock | 26B totales / 4B activos | no disponible | 87,50% (n=32, propio) | Apache-2.0 | Hugging Face |
| Gemma-4-13B-A4B Plato v1 Heretic (UD-IQ4_XS) | 13B tier | no disponible | 90,62% (n=32, propio) | mitnc-1.0 + base | Hugging Face |
| Gemma-4-26B-A4B Plato v1 Heretic | 26B tier | no disponible | no disponible | mitnc-1.0 + base | Hugging Face |

El modelo gana en eficiencia de memoria y, segun datos propios, en tool calling frente al 26B stock, pero pierde mucho en STEM y codigo duro (50,00% frente a 64,29% del base). Frente a la variante UD-IQ4_XS del mismo 13B, ahorra ~1,86 GiB de VRAM a costa de algo mas de calidad en tareas duras. No hay comparacion con otros modelos de la misma categoria (p. ej. Qwen3 MoE cuantizados) en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: no hay soporte de castellano ni otros idiomas.
- Caida notable en STEM y codigo duro tras la cuantizacion a 2 bits: 50,00% frente a 64,29% del 26B stock y 39,29% de la variante UD-IQ4_XS.
- La variante `Heretic-F16` redirige rechazos (proyeccion de 3 puertas); puede generar contenido que el modelo base no produciria, con riesgo asociado de respuestas inadecuadas.
- Riesgo de alucinacion alto por cuantizacion agresiva y poda de expertos; no recomendado para tareas con requisitos de exactitud sin validacion.
- Licencia `mitnc-1.0` (MIT + No Claude) para los deltas propios; los pesos base son Apache-2.0. Verificar compatibilidad legal antes de uso comercial, ya que la clausula "No Claude" puede restringir usos.
- La evaluacion de tool calling y STEM es propia del autor, con muestras pequenas (n=32 y n=28) y sin replicacion independiente.
- Contexto de 8K tokens: insuficiente para documentos largos o conversaciones extensas.
- No se documentan sesgos ni datos de entrenamiento, lo que impide evaluar riesgos de sesgo con conocimiento de causa.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha: sin validacion de la comunidad.
- Requiere llama.cpp con soporte de decodificacion especulativa MTP (`--spec-type draft-mtp`), lo que limita los motores compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repo hermano 13B-A4B Plato v1 Heretic: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Repo hermano 26B-A4B Plato v1 Heretic: https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Licencia MITNC-1.0: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF/blob/main/LICENSE
- Cuantizacion base Unsloth Dynamic (referenciada en model card): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
