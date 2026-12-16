# rahulsharmavishwakarma/vesper-quill-0.8b

## Resumen

Vesper Quill 0.8B es un modelo de lenguaje de 0,8 mil millones de parámetros desarrollado por rahulsharmavishwakarma, afinado a partir de Qwen3.5-0.8B y orientado a una tarea muy concreta: la posprocesado de transcripciones de voz (ASR). Su función es añadir puntuación y mayúsculas correctas a texto dictado sin puntuar, en 21 idiomas, además de Hinglish y Tanglish escritos en alfabeto latino.

El modelo está diseñado explícitamente para no generar contenido nuevo: no responde preguntas, no traduce, no resume ni añade palabras. Según la model card, entre el 0,3 % y el 1,8 % de las salidas de prueba fallan la comprobación estricta de significado. Ofrece dos modos de operación: Minimal (solo puntuación y mayúsculas, conservando todas las palabras) y Balanced (además elimina muletillas, repeticiones accidentales y falsos arranques claramente sustituidos).

Forma parte de la aplicación de dictado Vesper y es el primer modelo de la serie Quill. Su relevancia radica en que resuelve un problema de producción habitual en pipelines de voz a texto —la falta de puntuación y capitalización en las transcripciones— con un modelo pequeño, multilingüe, con licencia Apache-2.0 y disponible en múltiples formatos cuantizados para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-0.8B; incluye torre de visión heredada pero sin uso) |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF BF16, Q8_0, Q6_K, Q4_K_M, Q4_0, MLX 8-bit, MLX 4-bit |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, kannada, malayalam, maratí, guyaratí, panyabí, odia, urdu, alemán, español, francés, italiano, japonés, neerlandés, polaco, portugués, ruso; Hinglish y Tanglish (romanizados, con cambio de código) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. La torre de visión del modelo base se conserva en los pesos pero no se utiliza, ya que Vesper Quill es un modelo exclusivamente de texto. El pipeline declarado es `text-generation`, aunque la tarea real es el posprocesado de transcripciones ASR (puntuación, capitalización y limpieza de dictado).

Los datos de entrenamiento provienen de cuatro fuentes: el propio conjunto `rahulsharmavishwakarma/vesper-quill-data`, `ai4bharat/sangraha` (corpus indic), `HuggingFaceFW/fineweb-2` (texto web multilingüe) y `espnet/yodas` (corpus de voz). No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo está entrenado para no generar contenido, lo que sugiere un ajuste supervisado orientado a la fidelidad de la transcripción más que a la generación libre. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Puntuación y capitalización automática de transcripciones ASR en 21 idiomas.
- Modo Minimal: añade puntuación y mayúsculas conservando todas las palabras del dictado.
- Modo Balanced: además elimina muletillas ("um"), repeticiones accidentales y falsos arranques claramente sustituidos.
- Soporte de Hinglish y Tanglish romanizados con cambio de código entre idiomas.
- Capacidad multilingüe: 21 idiomas, con especial cobertura de lenguas índicas (hindi, bengalí, tamil, telugu, kannada, malayalam, maratí, guyaratí, panyabí, odia, urdu).
- Diseñado para no generar contenido: no responde preguntas, no traduce, no resume ni añade palabras.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se menciona modo de razonamiento ni etiquetas think.
- La torre de visión del modelo base está presente pero no se utiliza.

## Casos de uso

- Posprocesado de pipelines ASR en producción: integrar Vesper Quill como etapa final tras un sistema de reconocimiento de voz para añadir puntuación y mayúsculas antes de entregar la transcripción al usuario, con una tasa de fallo de significado inferior al 2 %.
- Aplicaciones de dictado por voz: el modelo forma parte de la app Vesper y puede usarse en cualquier aplicación de toma de notas por voz que necesite limpiar texto dictado sin alterar su contenido.
- Transcripción de reuniones y llamadas: aplicar el modo Balanced para eliminar muletillas y repeticiones accidentales en transcripciones largas multilingües, manteniendo la fidelidad semántica.
- Subtitulado y accesibilidad: generar subtítulos puntuados y capitalizados a partir de audio transcrito en 21 idiomas, incluidas lenguas índicas con baja cobertura en otros modelos.
- Atención al cliente con voz: limpiar transcripciones de llamadas o mensajes de voz antes de almacenarlas o analizarlas, con soporte para code-switching Hinglish y Tanglish.
- Despliegue local en dispositivos: gracias a las versiones GGUF Q4 (502–535 MB) y MLX 4-bit (472 MB), puede ejecutarse en portátiles y equipos de consumo para dictado offline.
- Normalización de corpus de voz para entrenamiento: usar el modelo para puntuar y capitalizar grandes volúmenes de transcripciones ASR antes de reutilizarlas como datos de entrenamiento.

## Benchmarks y rendimiento

La model card publica resultados sobre el conjunto Vesper Quill Bench (12.824 prompts en cuatro conjuntos no usados en entrenamiento). La métrica "Fail" es el porcentaje de salidas rechazadas por una comprobación estricta de significado (menor es mejor); "Punct F1" compara la puntuación tras cada palabra con el texto de referencia (0–100, mayor es mejor). La línea base es el mismo Qwen3.5-0.8B con el prompt integrado de Vesper.

| Conjunto de prueba | Baseline fail % / punct F1 | Vesper Quill fail % / punct F1 |
|---|---:|---:|
| FLEURS dev + test reservados (8.749 frases, 21 idiomas) | 6,8 / 9,1 | 0,3 / 78,3 |
| Texto web reservado (1.127) | 6,6 / 5,9 | 0,8 / 78,1 |
| Pares de validación construidos por reglas (2.392) | 6,6 / 41,6 | 0,8 / 82,1 |
| Dictados de validación escritos por profesor (556) | 9,5 / 28,4 | 1,8 / 75,8 |

Punct F1 en FLEURS por idioma: ruso 91, alemán 91, polaco 88, neerlandés 87, portugués 85, japonés 84, español 84, italiano 81, francés 81, inglés 81, hindi 76, panyabí 74, guyaratí 73, maratí 71, urdu 71, bengalí 71, kannada 69, odia 67, tamil 67, malayalam 66, telugu 64.

Rendimiento de versiones cuantizadas sobre el mismo subconjunto de 3.138 prompts (hasta 40 por conjunto e idioma), medido en un Apple M5 Pro:

| Versión | Tamano | Punct F1 | Fail % |
|---|---:|---:|---:|
| Safetensors bf16 (referencia; incluye torre de visión sin uso) | 1,7 GB | 78,9 | 0,80 |
| GGUF BF16 | 1,5 GB | 78,8 | 0,86 |
| GGUF Q8_0 | 812 MB | 78,7 | 0,89 |
| GGUF Q6_K | 630 MB | 78,7 | 0,89 |
| GGUF Q4_K_M | 535 MB | 78,8 | 0,92 |
| GGUF Q4_0 | 502 MB | 78,1 | 1,05 |
| MLX 8-bit | 848 MB | 78,8 | 0,92 |
| MLX 4-bit | 472 MB | 78,2 | 1,21 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bf16 (1,7 GB de pesos), 0,8–1,5 GB en GGUF Q8/BF16 y 0,5–0,6 GB en GGUF Q4.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; también funciona en CPU. No se especifican GPU concretas como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090) y en Apple Silicon mediante MLX (medido en un Apple M5 Pro).
- Opciones de despliegue: transformers (safetensors), llama.cpp/Ollama (GGUF), MLX (formatos MLX 8-bit y 4-bit) y endpoints compatibles (`endpoints_compatible` en los metadatos del Hub). No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo indica que las mediciones cuantizadas se realizaron en un Apple M5 Pro sin publicar cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. La única comparación publicada es contra el modelo base Qwen3.5-0.8B con el prompt integrado de Vesper, cuyos resultados figuran en la sección de benchmarks. Como alternativas de la misma categoría (modelos pequeños para posprocesado de ASR) podrían considerarse modelos de puntuación dedicados o el propio Qwen3.5-0.8B, pero no hay datos comparativos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vesper Quill 0.8B | 0,8B | No disponible | Apache-2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible en la información | Hugging Face |
| Alternativas de posprocesado ASR | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación bajo pero no nulo: entre el 0,3 % y el 1,8 % de las salidas de prueba fallan la comprobación estricta de significado (palabra añadida, eliminada o cambiada, número o negación alterados, o cambio de sistema de escritura).
- El modelo está entrenado para no generar contenido; usarlo para tareas generativas (preguntas y respuestas, traducción, resumen) produce resultados fuera de su diseño.
- La torre de visión del modelo base está presente en los pesos pero no se utiliza; no debe esperarse capacidad de visión.
- No se dispone de información sobre sesgos conocidos, longitud de contexto máxima ni comportamiento fuera de los 21 idiomas y los dos idiomas romanizados soportados.
- El rendimiento en lenguas índicas del sur (telugu 64, malayalam 66, tamil 67, odia 67) es notablemente inferior al de las lenguas europeas (ruso y alemán 91), lo que debe tenerse en cuenta en despliegues multilingües.
- Las cuantizaciones Q4_0 y MLX 4-bit incrementan la tasa de fallo hasta el 1,05 % y el 1,21 % respectivamente; para producción con requisitos estrictos de fidelidad se recomienda Q6_K, Q8_0 o bf16.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales ni condiciones de atribución en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica un despliegue muy reciente y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b
- GGUF: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b-GGUF
- MLX 8-bit: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b-MLX-8bit
- MLX 4-bit: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b-MLX-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/rahulsharmavishwakarma/vesper-quill-data
- Dataset de benchmarks: https://huggingface.co/datasets/rahulsharmavishwakarma/vesper-quill-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de la app Vesper: https://github.com/rahulsharmavishwakarma/vesper
- Repositorio de la serie Quill: https://github.com/rahulsharmavishwakarma/quill
