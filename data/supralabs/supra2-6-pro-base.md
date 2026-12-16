# SupraLabs/Supra2.6-Pro-Base

## Resumen

Supra2.6-Pro-Base es un modelo de lenguaje de 85.135.291 parámetros desarrollado por SupraLabs y publicado bajo licencia Apache 2.0. Se trata de una "architecture preview" (vista previa de arquitectura) que combina bloques Gated DeltaNet-2 con bloques de atención con compuerta, intercalados en proporción 3 a 1, lo que da un total de 32 bloques. El modelo está entrenado sobre 22,5B tokens de un corpus de 24,13B tokens repartidos en once fuentes, con una longitud de contexto de 8192 tokens (extendida desde 2048) y un vocabulario BPE de 4100 entradas.

Su relevancia radica en que explora una arquitectura híbrida (atención lineal/DeltaNet más atención clásica) en un tamaño muy reducido, entrenado íntegramente en una única GPU NVIDIA RTX Pro 6000 de 96 GB. Esto lo convierte en un caso de estudio útil para investigadores interesados en arquitecturas alternativas a la atención cuadrática, en técnicas de extensión de contexto con RoPE y en el uso de objetivos de entrenamiento poco convencionales (superposición de tokens con cross-entropy multi-hot durante el warm-up).

El checkpoint publicado corresponde a un estado intermedio: el entrenamiento se detuvo en 22,5B tokens de los 24,1B configurados porque el checkpoint final puntuaba peor en el conjunto de benchmarks. Además, la extensión de contexto se publica a 150M tokens de los 250M previstos. Solo soporta inglés y está orientado a generación de texto conversacional, aunque no incluye un fine-tune de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 bloques Gated DeltaNet-2 y 8 bloques de atención con compuerta, intercalados 3:1; 32 bloques en total |
| Parametros totales | 85.135.291 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (extendida desde 2048) |
| Tipos de cuantizacion | No disponible (no se especifican en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |

Datos adicionales de arquitectura: anchura 384, feed-forward SwiGLU de 1376, bloques de atención con 3 cabezas de consulta y 1 cabeza KV de dimensión 128, RoPE aplicado sobre 64 de los 128 canales, embeddings de entrada y salida compartidos (tied), normalización RMSNorm. Vocabulario de 4100 ids: 4096 entradas BPE más cuatro tokens añadidos (`<|im_start|>`, `<|im_end|>`, etiquetas think de apertura y cierre).

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que sustituye la mayoría de bloques de atención por Gated DeltaNet-2 (un mecanismo de atención lineal con estado recurrente), manteniendo ocho bloques de atención con compuerta para preservar capacidad de atención exacta. Los bloques se intercalan en proporción 3 a 1 (tres DeltaNet por cada bloque de atención). El modelo usa SwiGLU en el feed-forward, RMSNorm, embeddings atados y RoPE sobre la mitad de los canales de atención.

El preentrenamiento se realizó en dos fases sobre un corpus de 24,13B tokens procedente de once fuentes (climbmix-400b-shuffle, Ultra-FineWeb, smollm-corpus/Cosmopedia v2, TxT360-v2, OpenMathInstruct-2, open-web-math, NuminaMath-CoT, TinyStories, openstax-text, orca-math-word-problems-200k y gsm8k). La fase de warm-up (2,00B tokens, secuencia 2048) emplea un objetivo de superposición de tokens con cross-entropy multi-hot sobre k = 7 objetivos por posición; la fase principal (20,50B tokens, secuencia 2048) usa cross-entropy estándar de siguiente token. Las secuencias provienen de documentos completos delimitados por `<|endoftext|>` (id 0), con empaquetado bajo máscara de segmento para evitar que la atención y la convolución de DeltaNet crucen fronteras de documento.

El optimizador combina Muon (lr 0.01) para las matrices de bloque y AdamW (lr 3e-3) para embeddings, normas y sesgos, con gradient clipping 1.0, warm-up lineal del 2 % inicial y decaimiento lineal del 50 % final. Durante el preentrenamiento se mantuvo un módulo de memoria de n-gramas de 8,78M parámetros que se eliminó antes de la extensión de contexto; los pesos publicados no lo incluyen. La extensión de 2048 a 8192 tokens se hizo en una sola etapa (150M tokens de los 250M previstos), subiendo la base de RoPE de 10000 a 100000, con lr 1e-4, warm-up de 100 pasos, decaimiento coseno, fine-tune completo sin LoRA, batch de 8 secuencias de 8192 tokens, enmascaramiento de atención entre documentos y una mezcla de 60 % documentos largos naturales (dolma3_longmino_mix-50B-1025, excluyendo PDF sintéticos) y 40 % de la mezcla original. Todo el entrenamiento corrió en una única NVIDIA RTX Pro 6000 de 96 GB.

## Capacidades

- Generación de texto en inglés con contexto de hasta 8192 tokens.
- Razonamiento de siguiente token entrenado con corpus que incluyen matemáticas (OpenMathInstruct-2, NuminaMath-CoT, orca-math, gsm8k) y código/texto web.
- Soporte de etiquetas think en el vocabulario (tokens 4098 y 4099), aunque sin señal preentrenada en esas filas: están reservadas para un futuro fine-tune de ChatML.
- Compatibilidad con el formato ChatML gracias a los tokens `<|im_start|>` y `<|im_end|>` añadidos al vocabulario (también sin señal preentrenada).
- Capacidad de atención de largo alcance gracias a la combinación de DeltaNet (estado recurrente) y bloques de atención con RoPE extendido.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas reproducible para comparar Gated DeltaNet-2 frente a atención clásica en un tamaño manejable (85M parámetros) y con receta de entrenamiento documentada al detalle.
- Estudio de extensión de contexto: permite analizar el efecto de subir la base de RoPE de 10000 a 100000 y del fine-tune con documentos largos naturales sobre la perplejidad en secuencias de 8192 tokens.
- Experimentos de objetivos de entrenamiento: la fase de warm-up con superposición de tokens (multi-hot cross-entropy, k = 7) es un caso práctico para replicar y comparar frente a cross-entropy estándar.
- Base para fine-tune conversacional: los tokens ChatML y think ya están en el vocabulario, de modo que un fine-tune de chat no necesita redimensionar el embedding; es adecuado para prototipos de asistentes en inglés de bajo coste.
- Evaluación de técnicas de cuantización en modelos pequeños: con 85M parámetros y 0,2 GB de repo, se puede cuantizar a 4 u 8 bits y medir degradación en tareas como HellaSwag o PIQA en GPUs de consumo.
- Enseñanza y divulgación: el tamaño reducido y la documentación exhaustiva del pipeline (datos, fases, optimizadores, extensión de contexto) lo hacen útil para explicar cómo se entrena un LLM de principio a fin.
- Generación de texto en inglés para tareas de continuación y completado en entornos con recursos muy limitados (CPU o GPUs de gama baja).

## Benchmarks y rendimiento

Evaluación zero-shot con `acc_norm`, modelo configurado para contexto de 8192 tokens:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 37.23 |
| ARC-Easy | 45.41 |
| ARC-Challenge | 25.43 |
| PIQA | 65.56 |
| ArithMark-3 | 39.00 |

El índice compuesto antiguo con ponderación de ArithMark-3 es 20.124, frente a 19.993 del checkpoint previo a la extensión de contexto. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 340 MB solo de pesos (85M × 4 bytes), más overhead de activaciones y KV cache; en fp16/bf16, unos 170 MB de pesos. En cuantización de 8 bits, ~85 MB; en 4 bits, ~43 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en placas integradas con suficiente memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado de la arquitectura). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se realizó en una única NVIDIA RTX Pro 6000 de 96 GB, lo que da una idea del hardware usado en desarrollo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para enfrentar Supra2.6-Pro-Base con alternativas concretas de la misma categoría (modelos de ~85M parámetros con arquitectura híbrida o de contexto largo). Como referencia estructural, los modelos de tamaño similar suelen ser transformers densos con atención completa, mientras que este modelo apuesta por una mezcla 3:1 de DeltaNet y atención, pero no hay cifras de rendimiento de esos modelos en la información disponible para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra2.6-Pro-Base | 85,1M | 8192 | Apache 2.0 | Hugging Face (gated) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de "architecture preview": no es un checkpoint final. El entrenamiento se detuvo en 22,5B de 24,1B tokens porque el checkpoint final puntuaba peor, y la extensión de contexto está al 60 % (150M de 250M tokens).
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Los tokens añadidos al vocabulario (`<|im_start|>`, `<|im_end|>`, etiquetas think) no tienen señal preentrenada: usarlos en inferencia sin un fine-tune previo produce comportamiento no entrenado.
- No incluye fine-tune de chat ni de instrucciones; es un modelo base, por lo que no sigue instrucciones de forma fiable.
- Riesgo de alucinación propio de un modelo de 85M parámetros entrenado con 22,5B tokens: la capacidad de razonamiento y conocimiento factual es limitada, como reflejan los benchmarks (ARC-Challenge 25.43, HellaSwag 37.23).
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de usarlo en producción.
- El repositorio está marcado como gated en Hugging Face (según los tags de la ficha), por lo que puede requerir aceptar condiciones de acceso.
- El módulo de memoria de n-gramas usado durante el preentrenamiento (8,78M parámetros) no está incluido en los pesos publicados; no se debe esperar su comportamiento.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el estado intermedio del checkpoint y la ausencia de fine-tune de instrucciones limitan su uso directo en producción sin trabajo adicional.
- No se documentan sesgos específicos, pero al entrenarse principalmente con corpus web en inglés es esperable heredar los sesgos habituales de dichas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/SupraLabs/Supra2.6-Pro-Base
- Dataset karpathy/climbmix-400b-shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset openbmb/Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset open-web-math/open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset AI-MO/NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset roneneldan/TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset crumb/openstax-text: https://huggingface.co/datasets/crumb/openstax-text
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset allenai/dolma3_longmino_mix-50B-1025: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
