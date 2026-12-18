# Sentovara/Frankenstein

## Resumen

Frankenstein es un modelo de lenguaje experimental creado por Sentovara (liderado por Jonathan Harriss, con documentación asistida por Claude de Anthropic) que ensambla bloques de capas procedentes de diez familias distintas de modelos abiertos de aproximadamente 6-8 mil millones de parámetros. La técnica empleada es una forma extendida de model stitching: diez donantes y nueve uniones (joints), donde cada unión es una matriz más un offset calculados en un único paso en forma cerrada, sin ningún paso de entrenamiento y sin modificar los pesos originales de los donantes.

El modelo resultante combina unos 7.600 millones de parámetros de donantes más las nueve uniones, ocupando 15,8 GB en disco. La primera capa lee el texto con el tokenizador de granite-3.0-8b-base y la última escribe la respuesta con el vocabulario de Qwen2.5-7B. Su relevancia es fundamentalmente metodológica: demuestra que es posible encadenar representaciones de modelos con tokenizadores, dimensiones y vocabularios distintos mediante transformaciones lineales cerradas, aunque el rendimiento queda por debajo de cualquiera de sus donantes por separado.

No es un modelo pensado para producción: carece de instrucción tuning, es débil en aritmética, repite texto y su generación es lenta porque reprocesa el contexto por los diez bloques en cada token nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only ensamblado por stitching de bloques de 10 modelos donantes |
| Parámetros totales | ~7,6 mil millones de parámetros de donantes más 9 uniones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las uniones se calcularon con frases de hasta 64 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; el cargador propio requiere ~20 GB de VRAM) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (cada bloque donante conserva su licencia Apache 2.0 original) |
| Formato de pesos | safetensors (15,8 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only construido por concatenación de rangos de capas de diez modelos: granite-3.0-8b-base (capas 0-9 de 40, lectura del texto), falcon-7b (8-9 de 32), pythia-6.9b (10-11 de 32), OLMo-2-1124-7B (12-13 de 32), Mistral-7B-v0.3 (14-15 de 32), RedPajama-INCITE-7B-Base (16-17 de 32), Amber (18-19 de 32), open_llama_7b (20-21 de 32), Yi-6B (22-23 de 32) y Qwen2.5-7B (21-27 de 28, escritura de la respuesta). Entre bloques consecutivos hay nueve uniones, cada una compuesta por una matriz y un offset calculados en un único paso en forma cerrada.

No se ejecutó ningún paso de entrenamiento ni se modificó ningún peso donante. El texto entra por el tokenizador del primer donante y sale en el vocabulario del último. Las uniones se calcularon sobre frases de hasta 64 tokens, lo que limita la fidelidad de la composición a contextos cortos. El método completo está documentado en el archivo WRITEUP.md del repositorio.

## Capacidades

- Generación de texto en inglés con fluidez básica.
- Retención de hechos simples (por ejemplo, "The capital of France is" produce "Paris").
- Capacidad de composición extremo a extremo entre tokenizadores y vocabularios distintos mediante las uniones lineales.
- No dispone de instrucción tuning ni de modo de razonamiento.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades de visión, audio ni multimodalidad.
- No dispone de capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación sobre model stitching: el modelo sirve como referencia reproducible para estudiar cómo se alinean representaciones entre arquitecturas y tokenizadores distintos mediante transformaciones lineales cerradas, y para validar variantes del método con nuevos donantes.
- Experimentos académicos de composición de modelos: permite analizar qué información sobrevive al cruzar fronteras entre familias (por ejemplo, comparar la contribución de cada bloque en tareas de ARC-Easy o PIQA usando el control sin información como línea base).
- Docencia sobre arquitecturas transformer: el cargador propio del repositorio expone de forma explícita el flujo de capas y uniones, lo que resulta útil para ilustrar cómo se propaga una representación a través de bloques heterogéneos.
- Validación de infraestructura de carga de modelos no estándar: el repositorio incluye un loader que no usa AutoModel, útil para probar pipelines de snapshot_download, safetensors y ejecución en GPU de ~20 GB.
- Pruebas de control metodológico: el modelo incorpora un control "sin información" (el último donante recibe su propia señal media) que puede reutilizarse como referencia en experimentos de atribución de capacidades.
- Generación de texto exploratoria en entornos de investigación: para completar frases cortas en inglés y observar el comportamiento de un modelo sin instrucción tuning, siempre con expectativas de calidad limitadas.

## Benchmarks y rendimiento

| Test | Frankenstein | Control sin información | Azar | Donantes solos |
|---|---|---|---|---|
| ARC-Easy (500 preguntas) | 47,8% | 24,4% | 25% | 65,4% a 80,8% |
| PIQA (500 preguntas) | 63,2% | 52,0% | 50% | 73,6% a 80,0% |
| Project check (600 preguntas) | 75,7% | 60,7% | 50% | 77,5% a 94,7% |

El modelo puntúa por debajo de cada uno de sus donantes por separado. El autor lo presenta explícitamente como una demostración de que el método funciona, no como un modelo más potente. En el control, el último donante recibe su propia señal media, de modo que nada de los nueve donantes anteriores llega a la salida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB según el autor (pesos en safetensors de 15,8 GB más overhead).
- GPU recomendadas: A100 40 GB, H100, A6000 48 GB o similares con al menos 20 GB de VRAM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con holgura; podría intentarse con cuantización, pero no hay datos publicados al respecto y el cargador propio no documenta soporte de cuantización.
- Opciones de despliegue: no es compatible con AutoModel; requiere el loader propio del repositorio (`frankenstein.load(folder)`) con torch, transformers y safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte de que la generación es lenta porque el texto se relee por los diez bloques para cada token nuevo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frankenstein | ~7,6B (10 donantes + 9 uniones) | No disponible (uniones calculadas a 64 tokens) | ARC-Easy 47,8%; PIQA 63,2% | Apache 2.0 | Hugging Face, loader propio |
| Qwen2.5-7B (donante) | 7B | 32K tokens (según el modelo original) | Superior a Frankenstein en ARC-Easy y PIQA (rango 65,4%-80,8% y 73,6%-80,0% para el conjunto de donantes) | Apache 2.0 | Hugging Face, transformers estándar |
| Mistral-7B-v0.3 (donante) | 7B | 32K tokens (según el modelo original) | Incluido en el rango de donantes citado | Apache 2.0 | Hugging Face, transformers estándar |
| granite-3.0-8b-base (donante) | 8B | No disponible en esta ficha | Incluido en el rango de donantes citado | Apache 2.0 | Hugging Face, transformers estándar |

La comparativa relevante no es de rendimiento sino de propósito: Frankenstein es un artefacto de investigación, mientras que sus donantes son modelos base utilizables directamente con el stack estándar de transformers.

## Limitaciones y advertencias

- Rendimiento inferior a todos sus donantes en los benchmarks publicados; no debe usarse como sustituto de un modelo base convencional.
- Sin instrucción tuning: no sigue instrucciones ni mantiene formatos de conversación.
- Débil en aritmética y propenso a repetirse, según el propio autor.
- Las uniones se calcularon con frases de hasta 64 tokens, por lo que la calidad fuera de ese rango no está garantizada.
- Generación lenta: reprocesa el texto por los diez bloques en cada token nuevo.
- No compatible con AutoModel ni con los runners estándar (vLLM, llama.cpp, Ollama, TGI); requiere el loader del repositorio.
- Solo inglés; sin soporte multilingüe documentado.
- Sin soporte de tool calling, agentes ni multimodalidad.
- Licencia Apache 2.0, pero cada bloque donante conserva su licencia original; conviene revisar LICENSE y NOTICE antes de cualquier uso.
- Riesgo de alucinación no evaluado formalmente; los benchmarks publicados son de opción múltiple y no miden fidelidad factual en generación abierta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Frankenstein
- Writeup del método: https://huggingface.co/Sentovara/Frankenstein/blob/main/WRITEUP.md
- Donantes citados: https://huggingface.co/ibm-granite/granite-3.0-8b-base, https://huggingface.co/tiiuae/falcon-7b, https://huggingface.co/EleutherAI/pythia-6.9b, https://huggingface.co/allenai/OLMo-2-1124-7B, https://huggingface.co/mistralai/Mistral-7B-v0.3, https://huggingface.co/togethercomputer/RedPajama-INCITE-7B-Base, https://huggingface.co/LLM360/Amber, https://huggingface.co/openlm-research/open_llama_7b, https://huggingface.co/01-ai/Yi-6B, https://huggingface.co/Qwen/Qwen2.5-7B
