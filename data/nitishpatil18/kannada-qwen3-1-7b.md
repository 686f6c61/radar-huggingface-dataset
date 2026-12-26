# nitishpatil18/kannada-qwen3-1.7b

## Resumen

kannada-qwen3-1.7b es una adaptación experimental del modelo Qwen/Qwen3-1.7B de Alibaba Qwen, publicada por el usuario nitishpatil18. Su objetivo es reducir el coste computacional de procesar texto en kannada mediante la ampliación del vocabulario del tokenizador con 16.000 tokens nuevos para ese idioma, y el entrenamiento exclusivo de las filas de embedding correspondientes a esos tokens. El resto de los pesos del modelo permanece congelado respecto al original.

La propuesta es relevante porque el tokenizador de Qwen3 es ineficiente con kannada: según las mediciones del autor, el vocabulario adaptado necesita entre 5,56 y 5,59 veces menos tokens para representar el mismo texto. Esto se traduce en una reducción de 5,30 veces en el tiempo de decodificación por cada 1.000 palabras en kannada y de 5,85 veces en el tamaño de la caché KV, manteniendo una perplejidad en inglés prácticamente idéntica (ratio de bits por byte de 1,0001).

Se trata de un artefacto de investigación, no de un asistente finalizado en kannada: el autor no ha evaluado la calidad de generación en ese idioma y no reclama mejoras en ella. El modelo tiene 1.752.818.688 parámetros, una ventana de contexto heredada del Qwen3-1.7B original y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B base), con embedding y cabeza de salida atados |
| Parametros totales | 1.752.818.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible en la información proporcionada; pesos publicados en bfloat16/safetensors |
| Idiomas soportados | kannada (kn), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.752.818.688 parámetros. La modificación consiste en añadir 16.000 tokens de kannada al tokenizador de Qwen3 (tokenizer.json con sha256_16 `64ae2e7f0748c442`), lo que eleva el vocabulario real a 167.669 filas; la matriz de embeddings tiene 167.680 filas, de las cuales las 11 últimas son de padding y se suprimen en `generation_config.json`. Dado que la cabeza de salida está atada a los embeddings, las filas nuevas sirven simultáneamente como entrada y salida.

El entrenamiento se realizó en dos fases con el cuerpo del modelo congelado, actualizando solo las 16.000 filas nuevas. La fase 1 constó de 1.190 pasos con learning rate 3e-3, unas 39M de tokens (38.080 secuencias de 1.024 tokens, de las que un 10 % procedía de Wikipedia en inglés). Tras detectar que el modelo insertaba caracteres kannada en continuaciones en inglés (30 de 200 prompts), se añadió una fase 2 de "English leak fix": 300 pasos con learning rate 3e-4, 16 secuencias de replay en kannada y 16 en inglés por lote, más una penalización sobre la masa de probabilidad asignada a tokens kannada en posiciones de inglés. Los datos de entrenamiento fueron Wikipedia en kannada y texto web en kannada (25.561 y 5.378 documentos de entrenamiento, 35,1M de tokens con el tokenizador extendido) más Wikipedia en inglés (2.600 documentos, 12,1M de tokens). El sha256_16 del fichero de modelo es `49fd929a2f721dec`.

## Capacidades

- Generación de texto en kannada e inglés; la calidad de generación en kannada no fue evaluada y el autor advierte de posibles incoherencias factuales y caracteres rotos.
- Tokenización eficiente de kannada: entre 5,56 y 5,59 veces menos tokens que el tokenizador original de Qwen3.
- Clasificación de secuencias en kannada: en IndicXNLI, tras un fine-tune con LoRA, alcanza un 76,11 % de precisión en test frente al 72,24 % del modelo original (n=5010, una semilla), con 5,31 veces menos tokens por ejemplo.
- Preservación del inglés: ratio de bits por byte de 1,0001 respecto al original y 0 de 200 prompts de Wikipedia en inglés con caracteres kannada en la salida (el original también 0 de 200; la primera versión adaptada, 30 de 200).
- Generación conversacional según los tags del Hub, aunque no hay evaluación publicada de follow-up conversacional.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Reducción del coste de inferencia en kannada: el vocabulario extendido reduce el tiempo de decodificación por 1.000 palabras de 530,8 s a 100,2 s en una T4, y el time to first token de un prompt de 200 palabras de 1,322 s a 0,135 s, por lo que resulta adecuado en sistemas donde el coste por token en kannada es un cuello de botella.
- Despliegue con memoria limitada: la caché KV por 1.000 palabras pasa de 1.328,6 MB a 227,1 MB (5,85 veces menos), lo que permite servir contextos más largos en GPU de 16 GB como la T4 o en GPUs de consumo.
- Clasificación y etiquetado de documentos en kannada (sentimiento, temas, triaje): con un fine-tune LoRA como el del IndicXNLI, el modelo se adapta con un 76,11 % de precisión y un 80 % menos de tokens por ejemplo.
- Investigación sobre eficiencia de tokenizadores: el repositorio incluye especificación bloqueada, logs de ejecución y resultados por prompt, útiles para reproducir la metodología de adaptación de vocabulario en idiomas de bajos recursos.
- Indexado y búsqueda semántica de corpus en kannada: al requerir ~5,6 veces menos tokens por texto, reduce el coste de embeddings y el tamaño de los índices respecto a usar Qwen3-1.7B tal cual.
- Preprocesado de corpus bilingües kannada/inglés: el modelo mantiene su comportamiento en inglés (ratio de bits por byte 1,0001), lo que permite procesar mezcla de idiomas en un único modelo compacto.

## Benchmarks y rendimiento

| Check | Resultado |
|---|---|
| Tokens de kannada por texto (wiki / web) | 5,59x / 5,56x menos que el tokenizador original |
| Bits por byte, ratio adaptado/original, wiki en kannada (límite 1,05) | 0,7292 |
| Bits por byte, ratio adaptado/original, web en kannada (límite 1,05) | 0,8116 |
| Bits por byte, ratio adaptado/original, inglés (límite 1,02) | 1,0001 |
| IndicXNLI (kannada), fine-tune LoRA, precisión test (n=5010, una semilla) | 76,11 % (original: 72,24 %), 5,31x menos tokens por ejemplo |
| Salida en inglés con caracteres kannada (200 prompts, 95 % cota superior 1,9 %) | 0 de 200 (original: 0 de 200; primera versión adaptada: 30 de 200) |
| Tiempo de decodificación por 1.000 palabras en kannada (T4, fp16) | 100,2 s frente a 530,8 s (5,30x menor) |
| Time to first token, prompt de 200 palabras (T4, fp16) | 0,135 s frente a 1,322 s (9,78x menor) |
| Caché KV por 1.000 palabras | 227,1 MB frente a 1.328,6 MB (5,85x menor) |
| Tiempo por token generado | 49,8 ms frente a 50,1 ms (sin cambio) |
| Tamaño de pesos | 3,51 GB frente a 3,44 GB (1,9 % mayor) |

## Requisitos de hardware

- VRAM estimada: no hay cifras exactas en la información; el repo ocupa 3,5 GB en safetensors en fp16/bf16, por lo que la inferencia sin cuantizar requiere del orden de 3,5 GB de pesos más caché KV (227,1 MB por 1.000 palabras en kannada según la medición).
- GPU recomendadas: las mediciones oficiales se hicieron en una NVIDIA T4 con fp16; no se han publicado datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay medidas publicadas en GPUs de consumo, pero el tamaño de pesos (3,5 GB) y la reducción de caché KV lo hacen compatible en principio con tarjetas de 8-16 GB.
- Opciones de despliegue: transformers (probado con transformers 5.27.1 y torch 2.16.0), text-generation-inference y endpoints compatibles según los tags del Hub; no se menciona soporte verificado de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: en una T4 con fp16, 49,8-50,1 ms por token generado, 100,2 s de decodificación por 1.000 palabras en kannada y 0,135 s de time to first token para un prompt de 200 palabras. No hay mediciones en otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Kannada | Licencia | Estado |
|---|---|---|---|---|---|
| kannada-qwen3-1.7b | 1.752.818.688 | no disponible | Tokenizador adaptado con 16.000 tokens; 0,7292 bits por byte (ratio vs original) en wiki | Apache-2.0 | Adaptación de embeddings y vocabulario |
| Qwen/Qwen3-1.7B | 1.752.818.688 | no disponible | Tokenizador original; 5,59x más tokens por texto | Apache-2.0 | Modelo base |
| Otros modelos de 1-2B centrados en canna/dravídico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calidad de generación en kannada no fue evaluada: las muestras son fluidas palabra a palabra pero pueden ser incoherentes, falsas o contener caracteres rotos; no se reclama ninguna mejora en generación.
- Solo se adaptaron las filas de embedding: el cuerpo del modelo está congelado, por lo que no incorpora conocimiento nuevo en kannada más allá de lo que esas filas pueden expresar.
- La medición del "leak" de inglés cubre 200 prompts de Wikipedia en inglés con 120 tokens nuevos y una semilla; no cubre otros estilos de prompt ni otros idiomas.
- La evaluación en IndicXNLI usa datos traducidos automáticamente y una única semilla; el margen sobre el límite de reducción de tokens (5x) es pequeño y depende de una plantilla de prompt fija.
- Los costes de inferencia se midieron en una única T4; otro hardware o servidor puede diferir.
- Uso comercial: la licencia Apache-2.0 lo permite, pero al ser un artefacto de investigación sin evaluación de generación en kannada no es recomendable en producción sin validación propia.
- En el Hub figuran 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitishpatil18/kannada-qwen3-1.7b
- Repositorio con especificación, logs y resultados: https://github.com/nitishpatil18/kannada-lm (ficheros SPEC.md y results/runs.jsonl)
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
