# Waheed786dar/dahars-1.0

## Resumen
dahars 1.0 es un adaptador LoRA multimodal y multilingüe fine-tuneado sobre Gemma 4 31B Instruct de Google DeepMind (publicado en formato 4 bits por Unsloth) por el usuario Waheed786dar. Añade capas LoRA en visión y lenguaje (r=16, alpha=16, rsLoRA, 133,6 M de parámetros entrenables) con el objetivo de reforzar identidad de marca, multilingüismo (con énfasis en urdu y roman urdu), razonamiento con control de esfuerzo, tool calling y OCR de LaTeX.

El modelo hereda la ventana nativa de 256K tokens de Gemma 4 y propone una extensión hasta 1M tokens mediante configuración YaRN (factor 4.0). Es relevante ahora porque demuestra un patrón reproducible de adaptación ligera sobre un modelo base grande, con benchmarks comparativos frente a la base publicados en la propia model card.

Es un modelo de investigación temprana: 0 descargas y 0 likes en el momento de la consulta, un único autor y evaluaciones limitadas a splits de test propios, lo que debe tenerse en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Gemma 4 31B; rsLoRA r=16, alpha=16 |
| Parametros totales | ~31B (modelo base) + 133,6M parámetros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens nativos (262.144); extendible a 1M (1.048.576) con YaRN factor=4.0 |
| Tipos de cuantizacion | Base entrenada en 4 bits (bnb-4bit); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ur, ar, es, fr, de, zh, ja, hi, tr, pt, ru (y 140+ heredados del modelo base); roman urdu mencionado en tags |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT/safetensors) |
| Pipeline | image-text-to-text |
| Libreria | peft |
| Tamano del repo | 7,4 GB |
| Modelo base | unsloth/gemma-4-31B-it-unsloth-bnb-4bit |

## Arquitectura y entrenamiento
dahars 1.0 no es un modelo entrenado desde cero, sino un adaptador LoRA/QLoRA entrenado con Unsloth sobre Gemma 4 31B Instruct. Las capas LoRA se aplican tanto a módulos de visión como de lenguaje (vision layers, language layers, attention y MLP), con r=16, alpha=16 y rsLoRA activado, lo que reduce el impacto de ajustar un modelo de 31B manteniendo solo 133,6 M de parámetros entrenables. El pipeline es image-text-to-text, por lo que el modelo conserva la entrada multimodal de texto e imagen del base y acepta instrucciones con etiquetas think estilo Gemma 4 para razonamiento con control de esfuerzo (none, low, medium, high, xhigh).

El entrenamiento combina varios datasets orientados a tareas concretas: `CohereLabs/aya_dataset` para multilingüismo equilibrado en 12 idiomas, `nvidia/OpenCodeReasoning` para Python, `TBOGamer22/RUBIC-58K` para roman urdu/inglés, `open-thoughts/OpenThoughts-114k` para chain-of-thought, `beyoru/xlam-instruct-grpo` para tool calling JSON estructurado, `trl-lib/ultrafeedback_binarized` para DPO de alineamiento y `unsloth/LaTeX_OCR` para visión/OCR. Adicionalmente se menciona una fase posterior de pasada "polish" (`polish_sft_v1` y `polish_vision_v1`) destinada a corregir escalado de esfuerzo e identidad en distintos idiomas, cuyos pesos no aparecen integrados en el adaptador subido.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat de Gemma 4.
- Razonamiento con etiquetas think y niveles de esfuerzo controlables (`none`, `low`, `medium`, `high`, `xhigh`).
- Soporte multimodal de visión: entrada imagen + texto, orientado a OCR y OCR de fórmulas LaTeX.
- Tool calling / function calling con salidas JSON dentro de etiquetas tool_call.
- Multilingüismo equilibrado en 12 idiomas declarados (inglés, urdu, árabe, español, francés, alemán, chino, japonés, hindi, turco, portugués, ruso) y roman urdu, más 140 idiomas heredados del base.
- Sistema de personas: `concise`, `coder`, `teacher`, `storyteller`, `urdu_buddy` y `analyst`.
- Razonamiento multi-paso en código Python (OpenCodeReasoning) y matemáticas (GSM8K).
- Contexto largo hasta 256K nativos y hasta 1M con configuración YaRN factor 4.0.
- Ajuste fino sobre identidad de marca ("dahars 1.0") mediante entrenamiento específico.

## Casos de uso
- Asistente multilingüe para usuarios de urdu y roman urdu: el adaptador incorpora `urdu_buddy` como persona y datasets específicos de roman urdu (`RUBIC-58K`), útil para atención al cliente en mercados donde predominan estos idiomas.
- OCR de documentos científicos y matemáticos: la fina capa de visión sobre `LaTeX_OCR` permite extraer fórmulas en LaTeX desde imágenes de papers o cuadernos, una tarea que el base resuelve con menor similitud media (73,41% frente a 81,74% declarado).
- Agentes con tool calling: el adaptador reporta 100% de JSON válido y 100% de coincidencia exacta de nombre de función en xLAM, lo que permite construir agentes que invocan APIs estructuradas con fiabilidad comprobada en test.
- Generación y revisión de código Python en pipelines de CI/CD: entrenado con `OpenCodeReasoning`, mantiene 100% de pass@1 en unit tests del conjunto evaluado, por lo que puede servir de asistente de revisión de código o de generación de scripts auxiliares.
- Tareas de razonamiento matemático con control de esfuerzo: con el nivel `high` o `xhigh` activado, resulta adecuado para problemas tipo GSM8K donde el usuario requiere cadenas de razonamiento explícitas y auditables vía etiquetas think.
- Análisis sobre documentos largos (hasta 256K) con soporte de 1M vía YaRN: procesamiento de contratos, informes o repositorios completos en una sola pasada, manteniendo conversación multilingüe dentro del mismo contexto.
- Sistemas con múltiples personas de interacción: seleccionando la persona en la instrucción de sistema se puede reutilizar el mismo adaptador para roles de profesor, analista o narrador sin cargar pesos distintos.

## Benchmarks y rendimiento
Resultados declarados por el autor comparando `dahars 1.0` frente al modelo base `gemma-4-31b-it`, en decodificación determinista (`do_sample=False`) y bases de test retenidas:

| Categoria | Metrica | Base | dahars 1.0 | Delta |
| --- | --- | --- | --- | --- |
| Identidad | Brand Recall (10 idiomas) | 0,00% | 80,00% | +80,00% |
| Multilingue | Clean Completion Rate (Aya test) | 71,43% | 90,48% | +19,05% |
| Vision OCR | Avg Similarity (LaTeX_OCR test) | 73,41% | 81,74% | +8,33% |
| GSM8K | Exact Match (test) | 73,33% | 76,67% | +3,33% |
| Tool Calling | Valid JSON Rate (xLAM) | 100,00% | 100,00% | 0,00% |
| Tool Calling | Exact Fn Name Match (xLAM) | 100,00% | 100,00% | 0,00% |
| Python Coding | Unit-Test Pass@1 | 100,00% | 100,00% | 0,00% |
| GSM8K | Formato `Answer:` | 73,33% | 70,00% | -3,33% |
| Effort Control | `high` > `none` scaling | 100,00% | 33,33% | -66,67% |
| Eficiencia | Velocidad de decodificación media | 3,71 tok/s | 3,21 tok/s | -0,50 tok/s |

El autor señala que la caída en "effort control" se corrige con la pasada `polish_sft_v1` + `polish_vision_v1` no integrada en el adaptador subido; la pérdida de ~0,50 tok/s se atribuye al coste del LoRA sin fusionar.

## Requisitos de hardware
- VRAM estimada del modelo base en 4 bits (bnb-4bit): aproximadamente 20-24 GB, lo que permite cargarlo en una GPU de 24 GB junto al overhead del adaptador.
- Con cuantización de 8 bits o en fp16/bf16: se requiere hardware de 40-80 GB de VRAM; el tag del repo sugiere que el peso en bf16 ronda los 60 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia cómoda y entrenamiento/inferencia multimodal; también funciona en 2x L40S 48 GB, 2x RTX 4090 con sharding o RTX 4090 con bnb-4bit si se limita el contexto.
- Consumidor: cabe en RTX 4090 / RTX 5090 con cuantización 4 bits siempre que se controle la ventana de contexto, especialmente al activar YaRN a 1M (el coste de KV cache crece linealmente con la longitud).
- Opciones de despliegue: Unsloth + Transformers (código mostrado en la card), PEFT con `set_peft_model_state_dict`, y por herencia del base cualquier backend compatible con Gemma 4 (vLLM, TGI, llama.cpp si existe soporte de GGUF para Gemma 4, Ollama si ya publica la arquitectura). El adaptador, al ser LoRA, debe fusionarse o cargarse como PEFT en el servidor.
- Latencia/throughput: el autor reporta 3,21 tok/s en la configuración de evaluación (un solo stream, con LoRA sin fusionar); la versión base alcanza 3,71 tok/s. No hay mediciones adicionales de throughput batching publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
| --- | --- | --- | --- | --- |
| dahars 1.0 | ~31B + 133,6M LoRA | 256K / 1M con YaRN | Apache 2.0 | Adaptador sobre Gemma 4 31B; foco en multilingüe + OCR + tool calling + branding |
| gemma-4-31B-it (base) | ~31B | 256K | Apache 2.0 | Modelo oficial; mejor velocidad de decodificación y equilibrio general, sin branding ni afinado en urdu/roman urdu |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit | ~31B (4 bits) | 256K | Apache 2.0 | Empaquetado cuantizado del base para Unsloth; mismo comportamiento que el base, menor huella |
| Llama 3.3 70B Instruct | 70B | 128K | Llama 3.3 Community License | Más grande y potente, pero contexto menor, licencia más restrictiva y sin afinado específico multimodal-LoRA sobre la misma receta |

No hay modelos comparables directamente publicados con la misma receta de adaptador para Gemma 4; la comparación se hace frente al propio base y a alternativas de tamaño equivalente con contexto largo.

## Limitaciones y advertencias
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción.
- Los benchmarks publicados son de un único autor y sobre splits propios; deben interpretarse como orientativos y no como resultados reproducidos de forma independiente.
- El escalado de esfuerzo (high > none) falla en el adaptador subido (33,33% frente a 100% base); hay que esperar a la pasada de polish no integrada en el repo.
- La pérdida de velocidad de decodificación (~0,50 tok/s) se mitiga fusionando el LoRA en el base antes de servir.
- Las mejoras están concentradas en identidad de marca, multilingüismo y OCR; no se observan mejoras en tool calling o Python coding, donde solo iguala al base.
- Riesgo de alucinación típico de los modelos conversacionales grandes; el propio autor recomienda verificar afirmaciones factuales, código y salidas de alto riesgo.
- El ajuste de branding puede derivar en respuestas sesgadas hacia la identidad "dahars 1.0" o a la persona seleccionada; conviene revisar prompts antes de desplegar.
- El uso de YaRN a 1M está avalado solo por la configuración subida, no por benchmarks de calidad a esa longitud.
- La licencia Apache 2.0 se aplica al adaptador y debe respetarse también la del base Gemma 4 (también Apache 2.0 según la card), pero las condiciones finales deben contrastarse con los términos oficiales de Google Gemma.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Waheed786dar/dahars-1.0
- Space demo: https://huggingface.co/spaces/Waheed786dar/dahars-1.0-demo
- Modelo base cuantizado en Unsloth: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Configuración YaRN 1M: yarn_1m_config.json incluido en el repo
- Datasets referenciados: CohereLabs/aya_dataset, nvidia/OpenCodeReasoning, TBOGamer22/RUBIC-58K, open-thoughts/OpenThoughts-114k, beyoru/xlam-instruct-grpo, trl-lib/ultrafeedback_binarized y unsloth/LaTeX_OCR (todos en Hugging Face)
