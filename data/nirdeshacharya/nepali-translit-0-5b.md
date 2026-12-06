# nirdeshacharya/nepali-translit-0.5b

## Resumen

nepali-translit-0.5b es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct desarrollado por el usuario nirdeshacharya, especializado en una única tarea: convertir texto en nepalí romanizado informal (lo que el autor llama "Nepalish") a escritura devanagari. A diferencia de los transliteradores clásicos basados en reglas o en correspondencias carácter a carácter, este modelo procesa la frase completa como contexto, lo que le permite resolver ambigüedades que dependen del significado, como la distinción entre "ma" (म, pronombre) y el sufijo locativo "-मा".

El modelo resuelve un problema muy concreto y frecuente en comunidades nepalófonas digitales: la gente escribe en chat con caracteres latinos, sin reglas ortográficas consistentes, y la conversión automática a devanagari falla cuando se aplica sin contexto. Al ser un ajuste fino sobre un transformer decoder-only de 494 millones de parámetros, hereda la arquitectura y el tokenizador de Qwen2.5, y se distribuye en pesos bf16 estándar (988 MB) bajo licencia Apache 2.0, lo que permite uso comercial y despliegue en hardware modesto.

Su relevancia actual es doble: por un lado, demuestra que un modelo de menos de 500 millones de parámetros puede superar a enfoques basados en reglas en una tarea lingüística específica cuando se le da contexto suficiente; por otro, su tamaño reducido lo hace viable en CPU, en GPUs de consumo e incluso en Apple Silicon (existe una variante MLX de 4 bits). El autor reporta un CER del 5,9% sobre 198 mensajes de chat reservados, con 92 coincidencias exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | pesos bf16 nativos; convertible a GGUF y a 4 bits MLX (variante separada) |
| Idiomas soportados | ne (nepalí); entrada en nepalí romanizado, salida en devanagari |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 988 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parámetros con atención causal estándar. No se introducen cambios arquitectónicos: el ajuste se realiza sobre los pesos completos en bf16, y la model card indica explícitamente que, al no redondear los cambios aprendidos a 4 bits, esta versión es ligeramente más precisa que la variante MLX cuantizada.

El entrenamiento se apoya en dos conjuntos de datos: ai4bharat/Aksharantar (corpus de transliteración) y wikimedia/wikipedia, según las etiquetas del repositorio. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifica la innovación de decodificación más allá de la mención a una verificación de borradores desde `draft_lexicon.json` en el repositorio de GitHub, que acelera la generación unas 3 veces manteniendo una salida idéntica a la decodificación greedy. El modelo se entrenó con una plantilla de chat que inserta automáticamente el system prompt "Romanized Nepali to Devanagari.".

## Capacidades

- Transliteración de nepalí romanizado informal a devanagari, usando el contexto de la frase completa para desambiguar palabras homógrafas.
- Resolución de ambigüedades dependientes del contexto, como "ma" (म / -मा) y "ho" (हो / हौ), aunque el autor advierte que no siempre acierta.
- Procesamiento de mensajes de chat de hasta aproximadamente 12 palabras; para textos más largos se recomienda dividir en frases por puntuación.
- Generación determinista recomendada (decodificación greedy) para reproducir los resultados reportados.
- No es un modelo conversacional: cualquier entrada, incluido el inglés, se translitera, por lo que no debe usarse como chatbot.
- Capacidad de aceleración mediante verificación de borradores léxicos (draft lexicon) con salida idéntica a la decodificación greedy.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Normalización de mensajes de chat en plataformas nepalófonas: el modelo convierte mensajes escritos en romanizado a devanagari para su indexación, búsqueda o moderación, aprovechando que procesa la frase completa y no solo caracteres aislados.
- Preprocesamiento para pipelines de PLN en nepalí: antes de aplicar análisis morfológico, etiquetado o traducción automática, se translitera la entrada romanizada a devanagari para que las herramientas estándar de nepalí funcionen correctamente.
- Moderación de contenido en comunidades digitales: al transliterar el slang informal (incluido el vulgar, presente en los datos de entrenamiento), los sistemas de moderación pueden aplicar filtros sobre texto devanagari normalizado en lugar de sobre variantes romanizadas inconsistentes.
- Digitalización de conversaciones y archivos: transcripción de historiales de chat o foros escritos en "Nepalish" a escritura devanagari para archivo, publicación o conservación documental.
- Asistencia a usuarios en interfaces de entrada: integración en teclados o editores que permiten escribir en romanizado y muestran la conversión a devanagari en tiempo real, con latencia baja gracias al tamaño de 0,5B y a la posible verificación de borradores.
- Generación de datos sintéticos para entrenar otros modelos: uso del transliterador para crear pares romanizado-devanagari a partir de corpus romanizados existentes, ampliando datasets de entrenamiento para tareas de nepalí.
- Búsqueda y recuperación de información: normalización de consultas de usuarios escritas en romanizado para que coincidan con documentos indexados en devanagari, mejorando la recuperación en motores de búsqueda locales.

## Benchmarks y rendimiento

| Version | CER en 198 mensajes de chat reservados (↓) | Coincidencias exactas (↑) |
|---|---|---|
| Este modelo (bf16) | 5,9% | 92/198 |
| MLX 4-bit | 7,0% | 88/198 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La métrica reportada es específica de la tarea de transliteración y se midió sobre mensajes generados por un LLM (Gemini), según advierte el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1 GB para los pesos (988 MB) más overhead de activaciones y caché KV; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-generation-inference (el repositorio incluye el tag), conversión a GGUF para llama.cpp/Ollama, y variante MLX 4-bit para Apple Silicon.
- Latencia y throughput: no se publican cifras concretas; el autor menciona una aceleración de aproximadamente 3 veces mediante verificación de borradores desde `draft_lexicon.json`, con salida idéntica a la decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nepali-translit-0.5b | 494 M | no disponible | Transliteracion nepalí romanizado → devanagari | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en esta ficha | Generacion de texto general | Apache 2.0 | Hugging Face |
| nepali-translit-0.5b-mlx | 494 M (4 bits) | no disponible | Misma tarea, optimizado para Apple Silicon | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros transliteradores neuronales comparables en la documentación proporcionada; los sistemas basados en reglas o en modelos estadísticos de transliteración no se detallan en la model card.

## Limitaciones y advertencias

- Entrenado para nepalí informal de chat; el texto formal, los nombres propios y las palabras poco frecuentes obtienen peores resultados.
- Las palabras dependientes del contexto ("ma" = म / -मा, "ho" = हो / हौ) suelen resolverse bien, pero no siempre.
- No es un modelo de chat: cualquier entrada, incluido el inglés, se translitera, lo que puede producir salidas no deseadas si se usa fuera de su tarea.
- Los datos de entrenamiento incluyen slang informal y vulgar; el modelo transliterará esas palabras cuando aparezcan en la entrada, lo que puede ser problemático en entornos sensibles.
- La precisión se midió sobre mensajes escritos por un LLM (Gemini), no por hablantes humanos, por lo que el CER real en tráfico de producción puede diferir.
- Los mensajes de más de aproximadamente 12 palabras deben dividirse por puntuación para obtener buenos resultados.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento; se recomienda evaluar en el dominio objetivo antes de desplegar en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos de la licencia del modelo base Qwen2.5-0.5B-Instruct enlazada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b
- Variante MLX 4-bit: https://huggingface.co/nirdeshacharya/nepali-translit-0.5b-mlx
- Repositorio GitHub con código, datos de entrenamiento y resultados: https://github.com/nirdeshacharya/nepali-translit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
