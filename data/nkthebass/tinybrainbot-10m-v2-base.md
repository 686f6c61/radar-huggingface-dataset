# nkthebass/tinybrainbot-10m-v2-base

## Resumen

TinyBrainBot-10M-v2-Base es un modelo de lenguaje de tipo base, entrenado desde cero por el usuario nkthebass, con 9,9 millones de parámetros totales. Se trata de una implementación estándar de `LlamaForCausalLM` sin código personalizado, pensada como modelo de propósito general para texto en inglés y publicada bajo licencia Apache 2.0. Sucede a TinyBrainBot-10M-Base y sigue la estela de TinyBrainBot-3M-v2-Base en cuanto a filosofía de entrenamiento: priorizar texto web, preguntas y respuestas, datos factuales y sentido común, dejando la aritmética como una porción menor de la mezcla.

El modelo se entrenó sobre 10.160 millones de tokens, divididos en 8.570 millones de preentrenamiento a tasa de aprendizaje constante y 1.590 millones de decaimiento final. La mezcla combina corpus como DCLM-Ultra, Cosmopedia, FineWeb-Edu, TinyStories, Wikipedia, datos de aritmética (Orca-Math, UltraData-Math) y conjuntos destilados propios de preguntas y respuestas. Los pesos actuales se reemplazaron el 29 de noviembre de 2026 para reforzar la parte de ciencia escolar y texto de libros de texto, reduciendo la aritmética sintética respecto a la primera subida.

Su relevancia es fundamentalmente experimental y educativa: demuestra qué se puede conseguir con menos de 10 millones de parámetros y una ventana de contexto de 1.024 tokens. No es un modelo para producción seria, sino una pieza de investigación sobre modelos de lenguaje extremadamente pequeños (SLM), con pesos disponibles en safetensors y GGUF para su ejecución en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`), con GQA, SwiGLU, RMSNorm y RoPE |
| Parametros totales | 9.902.336 (8,85 M no-embedding + 1,05 M de embedding atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF F16 y Q8_0 publicados; cuantizaciones adicionales posibles vía llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp, LM Studio, Jan) |

Detalles de forma: hidden size 256, 12 capas, 4 cabezas de consulta de 64 dimensiones con 2 cabezas KV (GQA), SwiGLU de 704, vocabulario de 4.096 tokens con BPE byte-level (dígitos separados uno por token, espacios preservados exactamente).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de tipo Llama, sin modificaciones de código: 12 capas, dimensión oculta 256, atención con grouped-query attention (4 cabezas de consulta, 2 de clave-valor), activación SwiGLU con dimensión intermedia 704, normalización RMSNorm y embeddings rotatorios (RoPE). El vocabulario es un BPE byte-level de 4.096 tokens que separa cada dígito en un token y conserva los espacios exactamente, una decisión que facilita el trabajo aritmético y el formateo. El embedding está atado a la capa de salida, lo que explica que solo 8,85 M de parámetros sean no-embedding.

El entrenamiento consumió 10.160 millones de tokens. La fase de preentrenamiento (8.570 M) se repartió en DCLM-Ultra filtrado y deduplicado (25 %), Cosmopedia (24,6 %), conjuntos propios destilados de preguntas, respuestas y datos factuales (15 %), FineWeb-Edu (10 %), aritmética con drills propios, Orca-Math y UltraData-Math (9 %), TinyStories (8 %), textos de sentido común y escritura explicativa destilados (4,4 %) y entradillas de Wikipedia (4 %). La fase de decaimiento (1.590 M) reforzó Cosmopedia con subconjuntos escolares y de audiencia joven (27,9 %) y preguntas y respuestas con GooAQ incluido (21,6 % del total, según el fragmento disponible). No se menciona RLHF ni DPO: es un modelo base, no ajustado por preferencias.

## Capacidades

- Generación de texto en inglés: continuación de texto coherente a corto plazo, con frases simples y vocabulario limitado.
- Razonamiento elemental y sentido común: responde a preguntas de conocimiento general y de cultura básica dentro de su ventana.
- Aritmética básica: sumas, restas y operaciones sencillas, con especial atención a formatos numéricos (números grandes, comas, dinero) y ecuaciones desnudas.
- Preguntas y respuestas factuales: entrenado explícitamente con conjuntos destilados de Q&A y datos.
- Escritura explicativa breve: textos de tipo how-to y explicaciones sencillas provenientes de Cosmopedia y Wikipedia.
- Capacidades multilingües: únicamente inglés; no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- Chat: no es un modelo conversacional; es un modelo base que continúa texto.

## Casos de uso

- Investigación sobre modelos de lenguaje extremadamente pequeños: sirve como punto de partida reproducible para estudiar curvas de escalado, mezclas de datos y efectos del decaimiento de la tasa de aprendizaje en regímenes de menos de 10 M de parámetros, con pesos y receta documentados.
- Docencia y divulgación: permite mostrar en un portátil o incluso en una Raspberry Pi cómo funciona un transformer generativo completo, desde la tokenización hasta la generación, sin depender de infraestructura en la nube.
- Prototipado rápido de pipelines de inferencia: al caber en 11 MB en Q8_0, se puede integrar en tests automatizados de integración con llama.cpp, LM Studio o Jan para validar flujos de despliegue antes de pasar a modelos mayores.
- Generación de texto corto y plantillas: continuaciones de frases, pies de foto o textos de relleno en inglés donde la calidad literaria no es crítica y prima el coste casi nulo de cómputo.
- Prácticas de aritmética elemental: dado su entrenamiento específico en formatos numéricos y ecuaciones simples, puede usarse en demos educativas de resolución de operaciones básicas en inglés, siempre con verificación humana.
- Benchmarking de herramientas de cuantización: su reducido tamaño permite comparar F16 frente a Q8_0 y otras cuantizaciones en términos de perplejidad y calidad de salida con coste despreciable, como banco de pruebas para metodologías de evaluación.
- Filtrado y clasificación ligera de texto: con ajuste fino adicional podría emplearse como clasificador de secuencias cortas, aunque no es su uso nativo y requeriría entrenamiento posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, conjuntos de test completos, acc_norm; no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| ARC-Easy | acc_norm (0-shot) | 42,34 |
| ARC-Challenge | acc_norm (0-shot) | 26,71 |
| HellaSwag | acc_norm (0-shot) | 28,46 |
| PIQA | acc_norm (0-shot) | 59,09 |
| ArithMark-3.0 | acc_norm (0-shot) | 42,50 |

Comparativa del autor frente a otros modelos de 10 M de parámetros o menos (índice de inteligencia del Open SLM Leaderboard y mismas métricas):

| Modelo | Params | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|--:|--:|--:|--:|--:|--:|--:|
| TinyBrainBot-10M-v2-Base | 9,90 M | 13,88 | 28,46 | 42,34 | 26,71 | 59,09 | 42,50 |
| Ethoric-10M | 9,97 M | 12,94 | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 |
| min-spark-1.7 | 9,98 M | 12,71 | 29,65 | 39,90 | 24,15 | 60,39 | 36,60 |
| ForgePlex-M2.2-10M | 9,99 M | 12,12 | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 |
| heron1i-flash-lite-v2 | 9,92 M | 11,11 | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 |

Resultados adicionales de aritmética en conjuntos no vistos durante el entrenamiento (todos acc_norm): historias aritméticas escritas por Gemma (544) 34,0; por Llama (1.093) 42,3; 23 temas aritméticos ausentes de ArithMark-3 con redacciones nuevas (1.380) 38,3; formatos numéricos retenidos (números grandes / comas / dinero) 50,9 / 61,3 / 61,3; ecuaciones desnudas de ArithMark-3 50,7; ArithMark-2 34,3.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en F16 (pesos de ~20 MB más activaciones y caché KV de 1.024 tokens), y alrededor de 50 MB en Q8_0 (pesos de ~11 MB).
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona sobradamente en RTX 4090, RTX 3060, GTX 1650 e incluso en iGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo de los últimos diez años, y también en CPU.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), llama.cpp, LM Studio, Jan, y text-generation-inference por compatibilidad de pipeline. Ollama y vLLM no están confirmados explícitamente en la información disponible.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, la generación en CPU es del orden de decenas a cientos de tokens por segundo y en GPU prácticamente instantánea para secuencias cortas, aunque no se han publicado cifras medidas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Int Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-10M-v2-Base | 9,90 M | 1.024 | 13,88 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Ethoric-10M | 9,97 M | no disponible | 12,94 | no disponible | Hugging Face |
| min-spark-1.7 | 9,98 M | no disponible | 12,71 | no disponible | Hugging Face |
| ForgePlex-M2.2-10M | 9,99 M | no disponible | 12,12 | no disponible | Hugging Face |
| heron1i-flash-lite-v2 | 9,92 M | no disponible | 11,11 | no disponible | Hugging Face |

Los datos de los competidores provienen del Open SLM Leaderboard citado por el autor. TinyBrainBot-10M-v2-Base lidera el índice de inteligencia de ese grupo y destaca en ARC-Easy y ArithMark-3, mientras que queda por detrás en HellaSwag y PIQA frente a min-spark-1.7 y Ethoric-10M. No se dispone de información sobre contexto, licencia ni formatos de pesos de los modelos comparados.

## Limitaciones y advertencias

- Modelo base, no conversacional: no está ajustado para chat ni para seguir instrucciones; responde continuando texto y puede desviarse del formato esperado.
- Tamaño extremadamente reducido: la calidad del texto es limitada, con coherencia a corto plazo y vocabulario restringido; no es apto para tareas de producción que exijan precisión.
- Ventana de contexto de solo 1.024 tokens: insuficiente para documentos largos, conversaciones multi-turno o razonamiento con muchas etapas.
- Solo inglés: no soporta castellano ni otros idiomas; su uso en español produciría resultados deficientes.
- Riesgo de alucinación elevado: al ser un modelo pequeño entrenado con datos web y sintéticos, puede generar afirmaciones factuales incorrectas con aparente fluidez.
- Sesgos: los corpus de origen (DCLM, FineWeb-Edu, Cosmopedia, Wikipedia) arrastran sesgos de representación y de género que el modelo reproduce; no se documenta ningún proceso de mitigación.
- Aritmética fiable solo en rangos y formatos vistos: el propio autor reconoce que se redujo la aritmética sintética respecto a la primera versión, y los resultados en conjuntos fuera de distribución caen (por ejemplo, 34,0 en historias escritas por Gemma).
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantías, cualquier despliegue comercial requiere evaluación y ajuste propios.
- Sin verificación independiente: los benchmarks son declarados por el autor y marcados como no verificados; no deben tomarse como resultados auditados.
- Sin soporte de tool calling, agentes ni modalidades adicionales: no es adecuado para pipelines que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Modelo predecesor: https://huggingface.co/nkthebass/tinybrainbot-10m-base
- Modelo hermano de 3M: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset DCLM-Ultra: https://huggingface.co/datasets/ArrowLabs/DCLM-Ultra
- Dataset DCLM-Ultra-1.1: https://huggingface.co/datasets/ArrowLabs/DCLM-Ultra-1.1
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset GooAQ: https://huggingface.co/datasets/sentence-transformers/gooaq
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
