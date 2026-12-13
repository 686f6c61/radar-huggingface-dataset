# SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani

## Resumen
Gemma-4-E2B-Kurdish-Sorani es un ajuste fino del modelo multimodal google/gemma-4-E2B-it desarrollado por SoftMax Research & Development Division, orientado a dotar de competencia real en kurdo central (sorani, código `ckb`) a un modelo originalmente centrado en inglés. La version v3 corrige las carencias de la v2 mediante un pipeline de tres etapas: preentrenamiento continuado (CPT) en kurdo sorani, ajuste supervisado (SFT) equilibrado y optimizacion por preferencias (DPO) conservadora, con fusion sin perdida en pesos nativos bf16 que preserva la arquitectura multimodal de Gemma 4 (vision, audio y proyecciones PLE).

El modelo parte de un backbone Gemma 4 de aproximadamente 5.104 millones de parametros totales, con ventana de contexto no especificada en la informacion disponible, y se distribuye tambien en GGUF cuantizados (Q4_K_M y Q8_0) calibrados con una imatrix especifica de sorani. Su relevancia radica en que el kurdo sorani es un idioma de bajos recursos con escasa cobertura en modelos fundacionales, y este ajuste demuestra mejoras medibles y verificadas en comprension, matematicas y generacion en dicho idioma sin degradar el rendimiento en codigo.

La ficha se basa exclusivamente en la model card y los metadatos publicados por el autor; los datos de benchmarks proceden de la suite interna de 200 preguntas del propio autor, no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con proyecciones PLE (per-layer embeddings) y soporte de vision y audio |
| Parametros totales | 5.104.297.539 (aprox. 5,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos nativos fusionados), GGUF Q4_K_M y Q8_0 (calibrados con imatrix de sorani); embeddings/output en Q6_K para el Q4_K_M |
| Idiomas soportados | kurdo central/sorani (`ckb`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura nativa de Gemma 4 E2B, un transformer multimodal con proyecciones de embedding por capa (PLE) y capacidad de procesar imagen, texto y audio. El ajuste se realizo con QLoRA (r=32, alpha=64) sobre las 10 proyecciones lineales de lenguaje de las 35 capas (q/k/v/o/gate/up/down, ademas de per_layer_input_gate, per_layer_projection y per_layer_model_projection), con las PLE descargadas a CPU durante el entrenamiento, y posterior fusion sin perdida en bf16.

El pipeline consta de tres etapas. La etapa 1 (CPT) uso 9,83 millones de tokens de kurdo sorani (Wikipedia limpia, STEM, historia y politica equilibrados, fineweb2_ckb literario y un 19% de replay en ingles y codigo), con empaquetado mediante attention sink `<bos>`, y redujo la perplejidad de validacion de 61,9 a 10,05. La etapa 2 (SFT v3.1) empleo 26.226 filas limpias multidominio con enmascaramiento exacto solo de la respuesta del asistente (`<|turn>model\n`) y `enable_thinking=False`. La etapa 3 (DPO conservador) uso 5.537 pares de preferencia en sorani con beta=0,15 y learning rate 1,5e-5 durante 120 pasos, alcanzando una precision de recompensa del 97,79%. La cuantizacion GGUF se calibro con una imatrix de sorani (PPL 9,54 +/- 0,23 sobre 40 fragmentos).

## Capacidades
- Generacion de texto conversacional en kurdo sorani e ingles.
- Razonamiento y respuesta a preguntas de opcion multiple en dominios de politica, quimica, fisica e historia.
- Matematicas de nivel diverso (90% de acierto en la suite interna de 10 preguntas).
- Generacion de codigo Python con explicacion en sorani (100% de acierto en la suite interna).
- Comprension lectora y QA con recuperacion aumentada (RAG), incluida abstencion ante preguntas sin respuesta (100% en la suite interna).
- Capacidades multimodales heredadas de Gemma 4: vision y audio (la model card indica que se preserva la arquitectura completa).
- Soporte de etiquetas think (modo de razonamiento) desactivado durante el entrenamiento (`enable_thinking=False`); no se detalla su comportamiento en inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente en kurdo sorani: el modelo mantiene conversaciones multi-turno en sorani y puede combinarse con RAG sobre documentacion interna; su buen rendimiento en QA fundamentada y abstencion (95% y 100% en la suite interna) lo hace adecuado para entornos donde no debe inventar respuestas.
- Asistente educativo en sorani: resuelve preguntas de fisica, quimica, historia y politica con precision verificada en la suite del autor (73,3% global en opcion multiple, 100% en politica), util para plataformas de estudio en idioma kurdo.
- Generacion de codigo con explicacion bilingue: produce codigo Python y lo explica en sorani, lo que facilita la formacion de desarrolladores kurdoparlantes y la documentacion tecnica localizada.
- Traduccion y localizacion de contenido: util para traducir material tecnico o divulgativo entre ingles y sorani, con la advertencia de que la suite de trampas de traduccion del autor solo cubre 2 preguntas.
- Procesamiento de documentos con RAG: responde preguntas fundamentadas sobre corpus recuperados en sorani y se abstiene cuando la respuesta no esta en el contexto, lo que reduce alucinaciones en pipelines de recuperacion.
- Despliegue en edge o entornos con recursos limitados: la version GGUF Q4_K_M permite ejecutar el modelo en hardware modesto y en navegador (el autor menciona WebAssembly para su variante de 0,8B, no para este modelo), adecuado para aplicaciones offline en regiones con conectividad limitada.
- Analisis multimodal de imagenes o audio con salida en sorani: al preservar la arquitectura de vision y audio de Gemma 4, puede describir o responder sobre contenido visual o sonoro en kurdo, aunque no se aportan metricas de estas capacidades.

## Benchmarks y rendimiento
Resultados de la suite interna de 200 preguntas del autor (`sorani_bench_200.jsonl`), en bf16, temperatura 0,2 y `max_new_tokens=512`, comparando v2 y v3:

| Metrica | v2 | v3 (actual) | Delta |
|---|---|---|---|
| Perplejidad de validacion CPT en sorani | 61,9 | 10,05 | 6,2x menor |
| Precision global en opcion multiple (60 preguntas) | 56,7% | 73,3% | +16,6% |
| Politica y civismo (15 preguntas) | 80,0% | 100,0% | +20,0% |
| Quimica (15 preguntas) | 53,3% | 73,3% | +20,0% |
| Fisica (15 preguntas) | 46,7% | 66,7% | +20,0% |
| Historia (15 preguntas) | 46,7% | 53,3% | +6,6% |
| Matematicas diversas (10 preguntas) | 60,0% | 90,0% | +30,0% |
| Codigo Python con explicacion en sorani (10 preguntas) | 100,0% | 100,0% | sin cambio |
| Comprension lectora y RAG combinados (20 preguntas) | 90,0% | 95,0% | +5,0% |
| QA fundamentada (15 preguntas) | 93,3% | 93,3% | sin cambio |
| Abstencion ante preguntas sin respuesta (5 preguntas) | 80,0% | 100,0% | +20,0% |
| Tasa de truncamiento a mitad de frase (200 preguntas) | 21,5% | 10,0% | 2,15x menor |
| Trampas de traduccion (2 preguntas) | 100,0% | 100,0% | sin cambio |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 10,2 GB solo para pesos (9.736 MB), mas overhead de activaciones y cache KV; se recomienda al menos 16 GB para comodidad.
- GGUF Q8_0: en torno a 5,4 GB de pesos; cabe en GPUs consumer de 8 GB o mas.
- GGUF Q4_K_M: en torno a 3,1 GB de pesos; cabe en GPUs consumer de 6-8 GB y en sistemas con memoria unificada.
- GPU recomendadas: RTX 3070 (usadas por el autor para el entrenamiento), RTX 4090, A100 o H100 para BF16 de alta concurrencia.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF, con imatrix de sorani); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sorani | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-Kurdish-Sorani v3 (este) | 5,1B | no disponible | 73,3% MCQ global; 100% codigo; 90% matematicas; 95% RAG | Apache 2.0 | Hugging Face, GGUF |
| SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani | no disponible | no disponible | 80,0% MCQ segun el autor; mejor recuerdo enciclopedico e historia/quimica | no disponible en esta ficha | Hugging Face |
| SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face, GGUF Q4_K_M de 535 MB |
| google/gemma-4-E2B-it (base) | 5,1B | no disponible | perplejidad 61,9 en prosa sorani (sin ajuste) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Los benchmarks proceden de una suite interna del propio autor (200 preguntas), no de evaluaciones independientes; deben interpretarse con cautela.
- La cobertura de evaluacion en traduccion es minima (2 preguntas), por lo que la calidad de traduccion no esta suficientemente validada.
- La tasa de truncamiento a mitad de frase sigue siendo del 10% en la suite interna; en produccion conviene monitorizar la longitud de las respuestas.
- El modelo solo declara soporte de kurdo sorani e ingles; el rendimiento en otros idiomas o dialectos kurdos (kurmanji, sorani con variantes ortograficas) no esta documentado.
- Riesgo de alucinacion inherente a modelos de este tamano, mitigado parcialmente por la capacidad de abstencion (100% en 5 preguntas), pero no eliminado.
- No hay informacion sobre sesgos conocidos ni sobre el filtrado del dataset de entrenamiento mas alla de la limpieza descrita.
- El modo de razonamiento (etiquetas think) se desactivo durante el entrenamiento; su comportamiento si se activa en inferencia no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base google/gemma-4-E2B-it y de los datasets empleados.
- El tamano del repositorio (56 GB) incluye multiples formatos y cuantizaciones; descargar solo los archivos necesarios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Gemma-4-E2B-Kurdish-Sorani
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento (rama v3): https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c/tree/v3
- Suite de benchmark: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c/blob/v3/benchmark/sorani_bench_200.jsonl
- Modelo hermano Qwen3.5-2B Kurdish Sorani: https://huggingface.co/SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani
- Modelo hermano Qwen3.5-0.8B Kurdish Sorani: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani
- Sitio del autor: https://soft-max.com/
