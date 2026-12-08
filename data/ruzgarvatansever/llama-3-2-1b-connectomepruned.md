# RuzgarVatansever/Llama-3.2-1B-ConnectomePruned

## Resumen

Llama-3.2-1B-ConnectomePruned es una variante dispersa (pruned) del modelo LLaMA-3.2-1B-Instruct de Meta, desarrollada por Rüzgar Vatansever (Şehit Öğretmen Necmeddin Kuyucu Anadolu Lisesi, Turquía). El modelo aplica reglas de cableado estructural derivadas del conectoma completo del cerebro adulto de la mosca de la fruta (*Drosophila melanogaster*, publicado en *Nature* en 2024) para eliminar pesos de las capas lineales del transformer. Concretamente, se aplican dos mecanismos: "Drosophila Central Complex Hub Protection" y "Biological Homeostatic Synaptic Scaling", que dan como resultado la eliminación de 263.672.581 pesos (un 27,10 % de reducción lineal de parámetros).

El modelo conserva la arquitectura original de LLaMA-3.2-1B-Instruct, cargada mediante Unsloth, y mantiene el tokenizador y la plantilla de chat de Meta. La propuesta es relevante como experimento de intersección entre neurobiología comparada y compresión de modelos: sugiere que las reglas de conectividad biológica pueden servir como criterio de poda post-entrenamiento sin degradación aparente en tareas conversacionales, de código Python o de precisión factual según las pruebas reportadas por el autor.

El modelo tiene 1.235.814.400 parámetros totales según los safetensors del repositorio, de los cuales 709.405.947 corresponden a capas lineales tras la poda. El repositorio ocupa 2,5 GB y se distribuye con licencia llama3.2. El autor declara soporte para inglés y turco, aunque no se detalla la composición del corpus de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLaMA-3.2-1B-Instruct con poda estructural post-entrenamiento) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Parametros en capas lineales (tras poda) | 709.405.947 (frente a 973.078.528 del baseline) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de LLaMA-3.2-1B-Instruct: 128.000 tokens segun la model card de Meta, no confirmado para esta variante) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | en, tr (segun la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Esparsidad lineal | 27,10 % |
| Duracion de la poda | 29,08 segundos |

## Arquitectura y entrenamiento

El modelo parte de LLaMA-3.2-1B-Instruct, un transformer decoder-only con normalización RMSNorm, atención con RoPE y activación SwiGLU, cargado a través de Unsloth. Sobre esa base se aplica un proceso de poda post-entrenamiento guiado por el conectoma del cerebro adulto de *Drosophila melanogaster*. El método, denominado ConnectomePrune, combina dos reglas: la protección de nodos tipo "hub" inspirada en el complejo central de la mosca (que preserva las conexiones de mayor centralidad) y un escalado sináptico homeostático biológico que reajusta los pesos supervivientes para compensar la pérdida de capacidad.

La poda elimina 263.672.581 pesos de las capas lineales en 29,08 segundos, lo que sugiere un procedimiento puramente post-entrenamiento, sin fine-tuning posterior ni destilación. No se especifica en la información disponible el número de tokens de entrenamiento original, la composición del dataset de Meta ni si hubo fases de RLHF o DPO adicionales sobre esta variante. Tampoco se documenta si la poda se aplicó a todas las capas lineales por igual o con ratios variables por capa. La innovación técnica principal es, por tanto, el criterio biológico de selección de conexiones a eliminar, en lugar de criterios clásicos como magnitud del peso, movimiento o relevancia por gradiente.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de LLaMA-3.2-1B-Instruct.
- Razonamiento de sentido común y respuesta a preguntas factuales (el autor reporta paridad en preguntas de física, como dispersión de Rayleigh).
- Generación de código Python: la model card reporta sintaxis intacta al 100 % en la prueba de números primos.
- Aritmética básica: el autor reporta latencia reducida en la operación 15x14 (194,3 ms/token frente a 1698,4 ms/token del baseline, es decir, 8,7 veces más rápido).
- Soporte de plantilla de chat con roles system/user/assistant (aplicable mediante `apply_chat_template`).
- Capacidades multilingües limitadas a inglés y turco según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue en entornos con memoria limitada: la reducción del 27,10 % en parámetros lineales permite cargar el modelo en GPUs consumer con menos VRAM que el baseline de 1B, manteniendo el tokenizador y la plantilla de chat originales.
- Experimentación académica en compresión de modelos: sirve como caso de estudio reproducible (poda en 29,08 s) para investigar criterios biológicos de esparsificación frente a métodos clásicos como SparseGPT o Wanda.
- Generación de código Python en prototipos: adecuado para tareas de autocompletado o generación de scripts donde la sintaxis correcta es crítica y el volumen de contexto es moderado.
- Asistentes conversacionales ligeros en turco e inglés: útil para demos o aplicaciones de chat de bajo coste donde no se requiere tool calling ni razonamiento multi-paso.
- Educación e investigación en neurociencia computacional: el modelo ejemplifica cómo reglas del conectoma de *Drosophila* pueden transferirse a arquitecturas artificiales, útil en docencia o divulgación.
- Pruebas de robustez y evaluación de alucinación: al ser una variante podada de un modelo pequeño, sirve para medir cómo afecta la esparsidad a la fidelidad factual en dominios científicos concretos.
- Benchmarking de latencia en hardware modesto: la mejora reportada de latencia en aritmética (8,7x) lo hace candidato para tareas de respuesta rápida en CPU o GPUs de gama baja, siempre que se valide de forma independiente.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente. Se presentan tal cual:

| Metrica | Baseline Meta (100%) | ConnectomePrune (72,9%) | Diferencia |
|---|---|---|---|
| Parametros lineales | 973.078.528 | 709.405.947 | -263.672.581 |
| Esparsidad lineal | 0,00 % | 27,10 % | +27,10 pp |
| Duracion de poda | no aplica | 29,08 s | post-entrenamiento |
| Codigo Python (test de primos) | sintaxis intacta | sintaxis intacta al 100 % | sin degradacion |
| Fisica (dispersion de Rayleigh) | 100 % correcto | 100 % correcto | paridad |
| Latencia aritmetica (15x14) | 1698,4 ms/token | 194,3 ms/token | 8,7x mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ARC, etc.) en la información disponible. Las cifras anteriores corresponden a pruebas cualitativas o de latencia puntuales descritas por el autor, no a suites reproducibles.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB de pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3-1,5 GB de pesos (no se publican GGUF oficiales; habría que convertir manualmente).
- VRAM estimada en cuantización de 4 bits: en torno a 0,7-0,9 GB de pesos, viable en GPUs consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 (RTX 3050, RTX 4060, T4); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y superiores; también en Apple Silicon con memoria unificada.
- Opciones de despliegue: transformers (quickstart oficial), vLLM y TGI previa conversión, llama.cpp/Ollama requieren generar un GGUF a partir de los safetensors (no publicado por el autor).
- Latencia y throughput: el autor reporta 194,3 ms/token en aritmética simple frente a 1698,4 ms/token del baseline, aunque no se especifica el hardware empleado; no hay datos de throughput agregado (tokens/s) ni de latencia en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-ConnectomePruned | 1,24 B totales (709 M en lineales) | no disponible | llama3.2 | Hugging Face | Poda biologica del 27,10 %; sin benchmarks estandar publicados |
| LLaMA-3.2-1B-Instruct (Meta) | 1,24 B | 128.000 tokens | llama3.2 | Hugging Face oficial | Baseline del que deriva; soporte amplio y benchmarks publicos |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face oficial | Alternativa de tamano similar con licencia permisiva y benchmarks publicos |
| Gemma-2-2B-it | 2,61 B | 8.192 tokens | Gemma Terms | Hugging Face oficial | Algo mayor, con licencia mas restrictiva y buen rendimiento en razonamiento |

La comparación con alternativas está limitada porque el modelo podado no publica resultados en suites estándar, por lo que no es posible contrastar su calidad frente a Qwen2.5-1.5B-Instruct o Gemma-2-2B-it con datos objetivos. La ventaja declarada es la reducción de parámetros lineales y la latencia, no una mejora de capacidad.

## Limitaciones y advertencias

- Los datos de rendimiento provienen exclusivamente del autor y no han sido replicados de forma independiente; las pruebas descritas son cualitativas o puntuales, no suites estandarizadas.
- No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks de referencia, lo que impide evaluar la degradación real tras la poda.
- La poda estructural del 27,10 % puede degradar capacidades no evaluadas por el autor (razonamiento multi-paso, matemáticas complejas, contextos largos, instrucciones ambiguas).
- Riesgo de alucinación propio de un modelo de 1B, potencialmente agravado por la esparsificación; no hay evaluación específica de fidelidad factual más allá de la prueba de dispersión de Rayleigh.
- Idiomas soportados limitados a inglés y turco según la model card; el rendimiento en castellano no está documentado.
- No se documenta soporte de tool calling, function calling ni agentes, por lo que no es adecuado para pipelines que dependan de estas capacidades sin validación previa.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de Meta antes de integrarlo en productos.
- El modelo se distribuye solo en safetensors; no hay GGUF ni cuantizaciones oficiales, lo que obliga a convertir manualmente para llama.cpp u Ollama.
- El repositorio tiene muy poca tracción (43 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que carece de validación comunitaria.
- No se especifica el hardware utilizado para medir la latencia reportada, lo que impide reproducir la mejora de 8,7x.

## Enlaces

- Hugging Face: https://huggingface.co/RuzgarVatansever/Llama-3.2-1B-ConnectomePruned
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24375969
- Repositorio GitHub: https://github.com/ruzgar1923/connectome-prune-llm
- Perfil del autor en Google Scholar: https://scholar.google.com/citations?user=iqSiuPwAAAAJ
- Modelo base (Meta LLaMA-3.2-1B-Instruct): https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Referencia del conectoma de *Drosophila* (Nature, 2024): no disponible como enlace directo en la informacion proporcionada
