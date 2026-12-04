# SummarizationGenAI/balisum-qwen2.5-1.5b-qlora

## Resumen

balisum-qwen2.5-1.5b-qlora es un adaptador QLoRA desarrollado por SummarizationGenAI para la summarización abstractiva de textos en balinés. Se construye sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, un transformer causal decoder-only de 1.500 millones de parámetros, y se entrena mediante PEFT con cuantización 4-bit NF4 sobre un corpus específico de documentos en lengua balinesa. El repositorio contiene únicamente los pesos del adaptador (unos 18,5 millones de parámetros entrenables, el 1,18 % del total), no el modelo completo.

El modelo resuelve un nicho concreto y poco cubierto: la generación de resúmenes abstractivos en balinés, una lengua de bajos recursos con escasa presencia en los grandes corpus multilingües. Forma parte de un estudio comparativo más amplio que evalúa varios modelos (IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B y Llama-3.2-1B) sobre el mismo conjunto de datos, el BaliSummarization Dataset, compuesto por textos de folklore, noticias y discursos.

Su relevancia actual radica en que demuestra que un adaptador ligero sobre un modelo instruct de 1,5B puede obtener resultados razonables en una tarea generativa de bajos recursos con un coste de entrenamiento mínimo (unos 20 minutos en una Tesla T4). El contexto máximo de entrenamiento es de 1.024 tokens, con resúmenes de hasta 256 tokens, y la licencia Apache-2.0 heredada del modelo base facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5), adaptador LoRA sobre base cuantizada 4-bit NF4 |
| Parametros totales | 1,56 mil millones (modelo base); 18.464.768 parámetros entrenables en el adaptador (1,18 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento); contexto nativo del base Qwen2.5-1.5B-Instruct: 32.768 tokens |
| Tipos de cuantizacion | 4-bit NF4 con double quantization y compute dtype float16 (bitsandbytes); el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | balinés (ban), indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base model por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar. El fine-tuning emplea QLoRA: el modelo base se cuantiza a 4-bit NF4 con double quantization y dtype de cómputo float16, y sobre él se entrenan matrices LoRA de rango r=16 y alpha=32 con dropout 0,05 sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El optimizador es paged_adamw_8bit con learning rate 2e-4, scheduler cosine, warmup del 5 % y weight decay 0,01. Se entrenan 3 épocas con early stopping (patience 2), batch efectivo de 16 (batch 1 con acumulación de gradiente 16) y gradient checkpointing. La pérdida se calcula únicamente sobre los tokens del resumen.

El conjunto de entrenamiento consta de 339 documentos del BaliSummarization Dataset (176 de folklore, 155 de noticias y 8 de discursos), con 49 documentos de validación (3 referencias cada uno) y 29 de test (3 referencias cada uno), sin solapamiento entre particiones. Las secuencias se truncan a 1.024 tokens con una estrategia head+tail (70 % del inicio y el resto del final del documento). El mejor checkpoint fue el 66, con una eval loss de 2,6992, y el entrenamiento completo duró unos 1.376 segundos en una Tesla T4 de Kaggle. El prompt de inferencia debe replicar el formato de chat de Qwen con la instrucción en indonesio empleada durante el entrenamiento.

## Capacidades

- Generación de resúmenes abstractivos en balinés a partir de documentos de entrada, preservando el contenido semántico del original.
- Procesamiento de textos en balinés y en indonesio, dado el corpus bilingüe de entrenamiento.
- Manejo de tres géneros textuales: folklore, noticias y discursos.
- Generación determinista mediante decodificación greedy (do_sample=False, num_beams=1, max_new_tokens=200), que es la configuración usada en la evaluación.
- Capacidad de instrucción heredada del base Qwen2.5-1.5B-Instruct, aunque el adaptador está especializado en la tarea de summarización.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Resumen automático de noticias en balinés: el adaptador puede condensar artículos periodísticos en resúmenes de hasta 256 tokens, un género presente en el corpus de entrenamiento (155 documentos de noticias) y adecuado para portales de información regional.
- Digitalización y síntesis de patrimonio oral: permite generar resúmenes de relatos de folklore balinés, facilitando la catalogación y difusión de textos tradicionales en archivos digitales.
- Síntesis de discursos y actas: útil para condensar transcripciones de discursos o intervenciones públicas en balinés, un género minoritario pero presente en el dataset (8 documentos).
- Asistencia editorial para medios locales: integración en flujos de redacción para producir borradores de sumarios que un editor humano revisa después, reduciendo el tiempo de procesamiento de textos largos.
- Investigación en PLN de bajos recursos: sirve como línea base reproducible para experimentos de summarización en lenguas minoritarias, con protocolo de evaluación ROUGE documentado y comparación con otros modelos del mismo estudio.
- Prototipado rápido en entornos con hardware limitado: al ser un adaptador sobre un modelo de 1,5B cuantizable a 4-bit, puede desplegarse en una única GPU de consumo para demos y pruebas de concepto de summarización en balinés.
- Educación y preservación lingüística: generación de resúmenes de materiales didácticos o textos culturales para plataformas de aprendizaje del balinés.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test del BaliSummarization Dataset (29 documentos, 3 referencias por documento; ROUGE F1 con máximo sobre las 3 referencias y promedio por documento):

| Metrica | Valor |
|---|---|
| ROUGE-1 (F1) | 0,4102 |
| ROUGE-2 (F1) | 0,2143 |
| ROUGE-L (F1) | 0,3314 |

No se han publicado en la información disponible resultados comparativos de BLEU, chrF++, METEOR o BERTScore para este adaptador, ni cifras de los modelos alternativos del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con cuantización 4-bit NF4 del modelo base más el adaptador; en float16 completo, en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la configuración 4-bit; una Tesla T4 (16 GB) fue suficiente para el entrenamiento completo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para pruebas básicas.
- Opciones de despliegue: transformers + peft + bitsandbytes (configuración documentada), con posibilidad de exportar a GGUF mediante llama.cpp u Ollama si se fusiona el adaptador sobre el base en precisión completa; vLLM y TGI son viables con el adaptador cargado, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 3 épocas sobre 339 documentos requirió unos 1.376 segundos en una T4.
- Nota importante: no se debe fusionar el adaptador sobre un base cuantizado a 4-bit; para obtener una versión combinada hay que hacer el merge sobre el modelo en precisión completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-qwen2.5-1.5b-qlora | 1,5B (base) + 18,5M (adaptador) | 1.024 tokens (entrenamiento) | Summarización en balinés | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Instrucción general | Apache-2.0 | Hugging Face |
| IndoBART | no disponible en la información | no disponible | Summarización en indonesio | no disponible | mencionado en el estudio |
| mT5-Small | no disponible en la información | no disponible | Multilingüe (incluye summarización) | no disponible | mencionado en el estudio |
| Gemma-2-9B-it | 9B | no disponible | Instrucción general | no disponible | mencionado en el estudio |

El estudio compara este adaptador con IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it y Llama-3.2-1B sobre el mismo dataset, pero no se incluyen en la información disponible los resultados numéricos de esos modelos para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en summarización abstractiva en balinés; su uso para otras tareas degradará la calidad respecto al modelo base.
- El contexto de entrenamiento es de 1.024 tokens; para documentos más largos es necesario aplicar el mismo truncamiento head+tail (70 % inicio, 30 % final) para mantener la coherencia con el entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos de 1,5B, especialmente en la reproducción de entidades, nombres o cifras del texto original.
- El corpus de entrenamiento es reducido (339 documentos), lo que limita la generalización a dominios o estilos no representados (por ejemplo, textos técnicos o legales).
- El género de discursos está infrarrepresentado (8 documentos), por lo que el rendimiento en ese tipo de texto puede ser inferior.
- La licencia del BaliSummarization Dataset no está especificada en la model card (aparece un campo vacío), lo que debe verificarse antes de un uso comercial de los datos subyacentes.
- No se debe fusionar el adaptador sobre un modelo base cuantizado a 4-bit; hacerlo produce pesos inválidos.
- El prompt de inferencia debe replicar el formato exacto del entrenamiento (instrucción en indonesio y plantilla de chat de Qwen); desviarse de él puede degradar los resultados.
- No hay información sobre sesgos específicos del adaptador ni sobre su comportamiento fuera de los idiomas balinés e indonesio.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-qwen2.5-1.5b-qlora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de Qwen2.5 (referencia arXiv:2412.15115): https://arxiv.org/abs/2412.15115
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de bitsandbytes: https://huggingface.co/docs/bitsandbytes
- No se han encontrado en la información disponible enlaces a demo, blog o repositorio de código del proyecto.
