# SummarizationGenAI/balisum-Llama-3.2-1B-qlora

## Resumen

balisum-Llama-3.2-1B-qlora es un adaptador QLoRA (PEFT) construido sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, desarrollado por SummarizationGenAI como parte de una investigación sobre resumen abstractivo de texto en lengua balinesa. El adaptador no es un modelo completo: contiene únicamente los pesos LoRA entrenados (11.272.192 parámetros, un 0,90% del total del modelo base) y requiere cargar el modelo base Llama 3.2 1B Instruct para funcionar.

El modelo resuelve una tarea muy específica y de nicho: generar resúmenes abstractivos de documentos en balinés (`ban`) e indonesio (`id`), abarcando tres géneros textuales (folclore, artículos de noticias y discursos). Forma parte de un estudio comparativo más amplio que evalúa varios modelos (IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B y Llama-3.2-1B) sobre el BaliSummarization Dataset.

La relevancia del modelo es fundamentalmente académica: demuestra que es posible adaptar un modelo causal decoder-only de tan solo 1B parámetros a una tarea de resumen en una lengua de bajos recursos mediante QLoRA con un coste computacional mínimo (entrenamiento de aproximadamente 16,6 minutos en una única GPU Tesla T4). Su licencia Llama 3.2 Community License y el hecho de que el modelo base sea gated condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM decoder-only (Llama 3.2), adaptador LoRA sobre base cuantizada 4-bit NF4 |
| Parametros totales | 1,25 mil millones (modelo base); 11.272.192 parámetros entrenables en el adaptador (0,90%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima durante entrenamiento (resumen máximo 256 tokens); contexto nativo del base Llama 3.2 1B: no disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit NF4 con double quantization y compute dtype float16 (bitsandbytes) |
| Idiomas soportados | Balinés (`ban`), indonesio (`id`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-1B-Instruct, un transformer causal decoder-only de 1,25 mil millones de parámetros en su variante instruct. El fine-tuning emplea QLoRA: el modelo base se carga cuantizado en 4-bit NF4 con double quantization y dtype de cómputo float16, y sobre él se entrenan adaptadores LoRA con rango r=16, alpha=32, dropout 0,05 y sin bias. Los módulos objetivo cubren las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y de la MLP (gate_proj, up_proj, down_proj), es decir, todas las capas lineales principales del bloque transformer.

El entrenamiento se realizó durante 3 épocas con early stopping (patience 2), batch size 1 y acumulación de gradiente 16 (efectivo 16), learning rate 2e-4 con scheduler cosine y warmup del 5%, weight decay 0,01, optimizador paged_adamw_8bit y gradient checkpointing activado. La pérdida se calcula únicamente sobre los tokens del resumen. Se usó truncación head+tail para secuencias que exceden los 1024 tokens (70% del inicio y el resto del final del documento). El mejor checkpoint fue checkpoint-66, con eval loss de 2,6296, y el entrenamiento completo duró aproximadamente 1168 segundos (16,6 minutos) en una Tesla T4 de 15,6 GB en Kaggle, sin bf16 nativo. El conjunto de entrenamiento consta de 339 documentos (176 de folclore, 155 de noticias y 8 de discursos); validación con 49 documentos y 3 referencias cada uno, y test con 29 documentos y 3 referencias humanas por documento.

## Capacidades

- Generación de resúmenes abstractivos de documentos en balinés e indonesio.
- Procesamiento de tres géneros textuales: folclore, artículos de noticias y discursos.
- Generación de texto causal estándar heredada del modelo base Llama 3.2 1B Instruct (aunque el adaptador está especializado en resumen).
- Seguimiento de instrucciones mediante plantilla de chat (apply_chat_template) con prompt específico de resumen.
- Generación determinista configurable (greedy decoding en la evaluación, max_new_tokens=200).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio (el modelo base 1B Instruct tampoco las ofrece de forma nativa relevante).
- Capacidades multilingües limitadas al par balinés-indonesio para la tarea entrenada; el resto de idiomas depende del modelo base.

## Casos de uso

- Resumen automático de noticias en balinés: el adaptador puede condensar artículos de noticias (`Article_News`) en resúmenes abstractivos, aprovechando que el 45,7% del corpus de entrenamiento pertenece a este género.
- Digitalización y síntesis de patrimonio oral: resumen de textos de folclore balinés (`Folklore`, 51,9% del corpus) para catálogos, archivos etnográficos o materiales educativos.
- Síntesis de discursos oficiales: generación de resúmenes de discursos (`Speech`) para actas, boletines o resúmenes administrativos en balinés e indonesio.
- Investigación en PLN de bajos recursos: reproducción de experimentos comparativos de resumen abstractivo sobre el BaliSummarization Dataset con un coste de entrenamiento inferior a 20 minutos en una T4.
- Prototipado de asistentes de resumen en aplicaciones locales: dado su reducido tamaño (1B parámetros en 4-bit), puede desplegarse en hardware modesto para resumir documentos cortos (hasta 1024 tokens de entrada).
- Pipeline educativo de generación de resúmenes para materiales didácticos en lengua balinesa, con revisión humana posterior por las limitaciones de fidelidad del modelo.
- Evaluación comparativa de técnicas QLoRA frente a modelos encoder-decoder (IndoBART, mT5) en tareas de resumen de lenguas austronesias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset BaliSummarization, test de 29 documentos × 3 referencias, ROUGE F1 con máximo sobre las 3 referencias y promedio por documento, sin stemmer):

| Metrica | Valor |
|---|---|
| ROUGE-1 (F1) | 0,3744 |
| ROUGE-2 (F1) | 0,1899 |
| ROUGE-L (F1) | 0,2991 |

No se han publicado en la información disponible resultados comparativos con los otros modelos del estudio (IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B) ni métricas adicionales (BLEU, METEOR, BERTScore).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB con el modelo base en 4-bit NF4 (el adaptador añade unos 45 MB en fp16, dado que son 11,27M parámetros). En fp16 sin cuantizar, el modelo base de 1,25B requiere aproximadamente 2,5 GB de pesos más overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Para entrenamiento, una Tesla T4 de 15,6 GB fue suficiente (16,6 minutos).
- Cabe holgadamente en GPU consumer: sí, en todas las GPU modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers + peft + bitsandbytes + accelerate (ruta oficial documentada); el adaptador no incluye pesos en GGUF, por lo que llama.cpp u Ollama requerirían fusionar el adaptador con el base en precisión completa y convertir posteriormente. vLLM y TGI son compatibles con adaptadores LoRA, aunque la cuantización 4-bit NF4 de bitsandbytes limita algunas rutas de despliegue.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Advertencia del autor: no fusionar (merge) el adaptador sobre el modelo base cuantizado en 4-bit; para obtener una versión fusionada, hacerlo sobre el base en precisión completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-Llama-3.2-1B-qlora | 1,25B (base) + 11,27M (adaptador) | 1024 tokens (entrenamiento) | Resumen abstractivo balinés/indonesio | Llama 3.2 Community | Hugging Face (adaptador, base gated) |
| IndoBART | no disponible en la información | no disponible | Resumen/generación indonesio | no disponible | Mencionado en el estudio comparativo |
| mT5-Small | no disponible en la información | no disponible | Multilingüe (incluye resumen) | no disponible | Mencionado en el estudio comparativo |
| Qwen2.5-1.5B | 1,5B | no disponible | LM generalista | no disponible | Mencionado en el estudio comparativo |

Los resultados comparativos entre estos modelos dentro del estudio no se han publicado en la información disponible.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es imprescindible cargar el modelo base meta-llama/Llama-3.2-1B-Instruct, que está gated y requiere aceptar la Llama 3.2 Community License en Hugging Face.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Ventana de contexto efectiva de 1024 tokens durante el entrenamiento: documentos más largos deben truncarse con el mismo esquema head+tail (70% inicio, 30% final) para mantener la coherencia con el entrenamiento.
- Riesgo de alucinación inherente a un modelo causal de 1B parámetros; los resúmenes pueden contener información no presente en el documento fuente, especialmente en textos largos o dominios distintos a los del corpus.
- Sesgos: no se han documentado análisis de sesgo en la información disponible; al entrenarse sobre un corpus pequeño (339 documentos) de folclore, noticias y discursos balineses, puede reflejar sesgos de esas fuentes.
- Cobertura idiomática limitada al balinés e indonesio para la tarea entrenada; el rendimiento en otros idiomas no está evaluado.
- Corpus de entrenamiento reducido (339 documentos), lo que limita la generalización a estilos y géneros no representados.
- La evaluación se basa en ROUGE sobre solo 29 documentos de test con 3 referencias, una muestra pequeña que limita la significación estadística de los resultados.
- No fusionar el adaptador sobre el base cuantizado en 4-bit; hacerlo sobre precisión completa si se desea una versión combinada.
- La licencia del BaliSummarization Dataset aparece sin especificar en la model card (marcador pendiente), lo que debe aclararse antes de reutilizar los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-Llama-3.2-1B-qlora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/blob/main/LICENSE.txt
- Paper de Llama 3 (referencia arXiv en las tags): https://arxiv.org/abs/2407.21783
