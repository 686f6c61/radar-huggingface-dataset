# ReintAI/cotype-nano-1.5b-ternary

## Resumen

Cotype Nano 1.5B Ternary Q2_0 es una versión experimental de cuantización ternaria del modelo Cotype Nano 1.5B de MTS AI, publicada por ReintAI. El modelo base tiene 1.543.714.304 parámetros y arquitectura Qwen2 con 28 capas. La versión ternaria convierte las 196 matrices del transformer a tres estados (−1, 0, +1), empaquetadas en formato Q2_0 (2,25 bits por peso, grupo 64), mientras que los embeddings permanecen en Q4_0 y las normas y sesgos en FP32, resultando en aproximadamente 2,6 bits por peso para el archivo completo.

El modelo se distribuye como un único archivo GGUF de 506.295.616 bytes (483 MiB), lo que representa una reducción de 6,1 veces respecto al original en FP16 (3.093.669.184 bytes). Está pensado para ejecutarse en llama.cpp con soporte CUDA y se presenta explícitamente como un experimento de investigación preliminar, no como un modelo listo para producción.

La relevancia de esta publicación radica en demostrar la viabilidad de la cuantización ternaria agresiva con quantization-aware training: según las mediciones del autor, la perplejidad se mantiene cercana al FP16 en varios dominios y la velocidad de generación aumenta 1,69 veces, aunque la retención de conocimiento cae a aproximadamente dos tercios del nivel FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2, 28 capas |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria Q2_0 (2,25 bits/peso en matrices, grupo 64); embeddings en Q4_0; normas y sesgos en FP32; ~2,6 bits/peso total |
| Idiomas soportados | No disponibles (la model card muestra evaluaciones en ruso e inglés) |
| Licencia | No disponible (se indica que debe respetarse también la licencia del modelo base Cotype Nano 1.5B de MTS AI) |
| Formato de pesos | GGUF (archivo único `cotype-nano-1.5b-ternary-Q2_0.gguf`, 506.295.616 bytes, SHA-256 `641802febc2e6231d201be490d942bc61dca8be23dc0db2a8d448f3eeff66e21`) |

## Arquitectura y entrenamiento

El modelo parte de Cotype Nano 1.5B de MTS AI, un transformer denso de arquitectura Qwen2 con 1,54 mil millones de parámetros y 28 capas. Sobre esa base, ReintAI aplica una cuantización ternaria: las 196 matrices del transformer (196 de 196) se llevan a tres estados discretos (−1, 0, +1), empaquetadas en el formato Q2_0 de llama.cpp con 2,25 bits por peso y grupos de 64. Los embeddings se conservan en Q4_0 y las normas y sesgos en FP32.

Tras la ternarización, se aplica quantization-aware training sobre un flujo de datos propio del autor para recuperar calidad. El método, los datos y el pipeline no se hacen públicos. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" en el Hub y la model card incluye un ejemplo de inferencia con `llama-cli` sobre un prompt en ruso.
- Evaluación en ruso e inglés: las mediciones de perplejidad cubren dominios `ru`, `en` (enciclopedia, web y chat).
- Conocimiento factual limitado: el autor indica que la versión ternaria retiene aproximadamente dos tercios del nivel de conocimiento de FP16 en su conjunto interno de preguntas de opción múltiple (ARC, MMLU, ruMMLU, ruOBQA, cloze).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta explícitamente el soporte multilingüe más allá de las evaluaciones en ruso e inglés.

## Casos de uso

- Experimentación en investigación sobre cuantización ternaria: el modelo sirve como banco de pruebas para estudiar la degradación de conocimiento y perplejidad al bajar a 2,25 bits por peso, con métricas publicadas frente a FP16.
- Despliegue en hardware con VRAM muy limitada: el archivo de 483 MiB permite ejecutar un modelo de 1,54 mil millones de parámetros en GPUs de gama baja o incluso en CPU mediante llama.cpp, útil para prototipos locales.
- Generación de texto en tiempo real con latencia reducida: según las mediciones del autor en una NVIDIA CMP 170HX, la generación alcanza 351,8 ± 1,5 tokens/s frente a 208,6 ± 0,6 del FP16, lo que lo hace adecuado para pruebas de throughput en entornos de un solo usuario.
- Evaluación comparativa de formatos GGUF: útil para validar el comportamiento de Q2_0 en `llama-cli`, `llama-server` y `llama-bench` antes de adoptar cuantizaciones ternarias en otros modelos.
- Chat conversacional en ruso e inglés para demostraciones internas: la perplejidad en chat en inglés (4,08 frente a 4,02 en FP16) y en ruso (11,70 frente a 11,87) sugiere que el modelo mantiene calidad razonable en diálogo, aunque el autor advierte de que no es apto para producción.
- Docencia y formación técnica: sirve para ilustrar el compromiso entre tamaño, velocidad y conocimiento en cuantizaciones extremas, con datos reproducibles de perplejidad y benchmarks de llama.cpp.

## Benchmarks y rendimiento

Perplejidad (32 ventanas × 512 tokens, bf16, torch):

| Dominio | FP16 | Ternary Q2_0 |
|---|---:|---:|
| ru | 11,87 | 11,70 |
| en — enciclopedia | 31,99 | 30,82 |
| en — web | 14,78 | 16,76 |
| en — chat | 4,02 | 4,08 |

Conocimiento: en el conjunto interno de preguntas de opción múltiple (ARC, MMLU, ruMMLU, ruOBQA, cloze), la versión ternaria conserva aproximadamente dos tercios del nivel de FP16.

Velocidad de inferencia (llama.cpp con CUDA, 1× NVIDIA CMP 170HX de 64 GB, `llama-bench -p 128 -n 64 -r 3`):

| Metrica | FP16 | Ternary Q2_0 | Relacion |
|---|---:|---:|---:|
| Generacion (tg64), tok/s | 208,6 ± 0,6 | 351,8 ± 1,5 | 1,69× mas rapido |
| Procesamiento de prompt (pp128), tok/s | 13 417 ± 4 353 | 9 598 ± 1 508 | 0,72× (mas lento) |

Tamaño del archivo:

| Metrica | FP16 | Ternary Q2_0 | Relacion |
|---|---:|---:|---:|
| Tamano de archivo | 3 093 669 184 B (2,95 GiB) | 506 295 616 B (483 MiB) | 6,1× menor |
| Bits por peso (matrices) | 16 | 2,25 | 7,1× menos |

Los propios autores advierten de que estas cifras son mediciones propias sobre sus propios conjuntos y pueden no transferirse a otras tareas, idiomas o dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 483 MiB; con overhead de contexto y buffers de llama.cpp, cabe holgadamente en GPUs de 2 GB o superiores.
- GPU recomendadas: cualquier GPU con soporte CUDA para llama.cpp; el autor midió en una NVIDIA CMP 170HX de 64 GB, pero el tamaño del modelo permite GPUs consumer muy modestas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1050 Ti, RTX 3050, RTX 4060). También es viable en CPU con llama.cpp.
- Opciones de despliegue: `llama-cli`, `llama-server` y `llama-bench` de llama.cpp (con `-ngl 99` para descargar todas las capas en GPU).
- Latencia y throughput: en la CMP 170HX, 351,8 tok/s de generación y 9 598 tok/s de procesamiento de prompt; la generación es 1,69× más rápida que FP16, mientras que el prompt es 0,72× (más lento) por el coste de desempaquetado de Q2_0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits por peso | Contexto | Rendimiento frente a FP16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cotype Nano 1.5B Ternary Q2_0 (ReintAI) | 1,54 mil millones | GGUF Q2_0 (~2,6 bits/peso total) | No disponible | Retiene ~2/3 de conocimiento; 1,69× mas rapido en generacion | No disponible (respetar licencia del base) | Hugging Face, llama.cpp |
| Cotype Nano 1.5B FP16 (MTS AI, base) | 1,54 mil millones | FP16 (16 bits/peso) | No disponible | Referencia | No disponible | Hugging Face |
| Cuantizaciones Q4_0 / Q4_K_M de Qwen2 1.5B | 1,54 mil millones | GGUF Q4 (~4–4,5 bits/peso) | 32 768 tokens en Qwen2 base | Mayor retencion de conocimiento que Q2_0, menor velocidad | Apache 2.0 en Qwen2 base | Amplia en Hugging Face |

La comparativa se limita a los datos disponibles en la informacion proporcionada; no se han publicado resultados de benchmarks comparativos frente a otros modelos ternarios en la model card.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como un experimento temprano de investigación, no una versión de producción, y lo distribuye "tal cual" (AS IS) sin garantías.
- Degradación de conocimiento: la versión ternaria retiene aproximadamente dos tercios del conocimiento factual de FP16 en los conjuntos internos del autor; el propio autor advierte de que la calidad difiere del original en FP16.
- Perplejidad en web en inglés empeora (16,76 frente a 14,78), lo que sugiere mayor degradación en dominios web.
- Procesamiento de prompt más lento: 0,72× respecto a FP16 por el coste de desempaquetado de Q2_0.
- No apto para usos sensibles: el autor prohíbe explícitamente su uso en producción y en decisiones médicas, legales, financieras o de cualquier otro ámbito responsable.
- Licencia no disponible en el Hub: debe respetarse además la licencia y condiciones del modelo base Cotype Nano 1.5B de MTS AI, lo que introduce incertidumbre para uso comercial.
- Contexto no documentado: no se especifica la longitud de contexto soportada.
- Idiomas no documentados: solo hay evaluaciones en ruso e inglés; no se garantiza el comportamiento en otros idiomas.
- Riesgo de alucinación: no se documenta explícitamente, pero la caída de conocimiento factual respecto a FP16 es un indicador de mayor riesgo en tareas de recuperación de hechos.
- Metadatos del Hub incompletos: pipeline, licencia e idiomas figuran como no disponibles; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ReintAI/cotype-nano-1.5b-ternary
- Modelo base Cotype Nano 1.5B (MTS AI): no se proporciona enlace directo en la informacion disponible
- Repositorio llama.cpp (formato Q2_0): no se proporciona enlace directo en la informacion disponible
- Paper o blog técnico: no disponible
