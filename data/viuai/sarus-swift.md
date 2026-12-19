# ViuAI/Sarus-Swift

## Resumen

Sarus-Swift es un modelo de lenguaje decoder-only de 230,2 millones de parámetros desarrollado por ViuAI y entrenado desde cero (from-scratch) para hindi (en escritura devanagari), inglés y hinglish. Su diseño combina una arquitectura híbrida de 28 capas: 14 capas con un mezclador local multi-lag y 14 capas con atención global GQA, lo que busca equilibrar el coste computacional de la atención con la capacidad de modelar dependencias de largo alcance.

El modelo se encuentra en una fase muy temprana de desarrollo: según la model card, el diseño de la arquitectura y las pruebas unitarias están completos, pero el entrenamiento del tokenizador (fase 3) y el preentrenamiento desde cero en la nube (fase 6) están pendientes. Por tanto, no existen pesos entrenados publicados ni resultados de evaluación.

A pesar de su estado embrionario, la ficha es relevante para desarrolladores e investigadores interesados en modelos multilingües pequeños orientados a hindi e hinglish, un nicho poco cubierto por los modelos open source convencionales, y en arquitecturas híbridas eficientes para contextos de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only híbrida: 14 capas con mezclador local multi-lag + 14 capas con atención global GQA |
| Parametros totales | 230.182.528 (~230,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (devanagari), inglés y hinglish |
| Licencia | No disponible |
| Formato de pesos | No disponible (sin pesos publicados) |

Otros detalles técnicos declarados en la model card: vocabulario de 49.152 tokens con BPE a nivel de byte, normalización NFC y embeddings atados; anchura `d_model` de 768; atención con 12 cabezas de consulta y 4 cabezas KV, QK RMSNorm, RoPE y SDPA; FFN SwiGLU de 2.304 sin sesgo; normalización Pre-RMSNorm con `eps=1e-5`.

## Arquitectura y entrenamiento

Sarus-Swift emplea una arquitectura decoder-only híbrida de 28 capas y anchura 768. La mitad de las capas (14) usan un mezclador local multi-lag, mientras que la otra mitad (14) emplean atención global con GQA (12 cabezas de consulta y 4 cabezas KV). La atención incorpora QK RMSNorm, codificación posicional rotatoria (RoPE) y SDPA. El bloque feed-forward es SwiGLU con dimensión intermedia de 2.304 y sin sesgo, y la normalización es Pre-RMSNorm con epsilon 1e-5. El tokenizador es BPE a nivel de byte con 49.152 entradas, normalización NFC y embeddings atados.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens procesados, la composición del corpus ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. De hecho, la model card indica explícitamente que el entrenamiento del tokenizador y el preentrenamiento desde cero están pendientes, por lo que no hay innovaciones de entrenamiento verificables más allá del diseño arquitectónico descrito.

## Capacidades

- Generación de texto en hindi (devanagari), inglés y hinglish, según el diseño declarado.
- Arquitectura decoder-only con ventana de contexto de 2.048 tokens.
- Capacidad de modelado de dependencias locales y globales gracias a la combinación de mezclador local y atención GQA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a los tres idiomas declarados (hi, en, hinglish).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

Advertencia: al no existir pesos entrenados publicados, estas capacidades son las previstas por el diseño, no capacidades verificadas empíricamente.

## Casos de uso

- Asistentes conversacionales en hinglish: el modelo está diseñado para alternar entre hindi y inglés en una misma conversación, un patrón habitual en usuarios de India, con una ventana de 2.048 tokens suficiente para diálogos multi-turno breves.
- Traducción y transliteración hindi-inglés: el vocabulario BPE a nivel de byte con normalización NFC y 49.152 entradas está pensado para cubrir devanagari y caracteres latinos, lo que facilita tareas de traducción y transliteración en aplicaciones de mensajería.
- Clasificación y etiquetado de texto en hindi: un modelo de 230 M de parámetros puede ajustarse (fine-tuning) para tareas de moderación de contenido, análisis de sentimiento o enrutamiento de consultas en hindi e hinglish con requisitos de cómputo modestos.
- Generación de respuestas en atención al cliente para mercados indios: su tamaño reducido permite desplegarlo en infraestructura económica y responder en el idioma del usuario, aunque la ausencia de pesos entrenados impide su uso inmediato.
- Prototipado de investigación en arquitecturas híbridas: el diseño de mezclador local multi-lag combinado con atención global GQA sirve como banco de pruebas para estudiar el equilibrio entre coste de atención y calidad en modelos pequeños.
- Educación y experimentación: al ser un modelo from-scratch con especificaciones completas de arquitectura, es adecuado para reproducir el pipeline de entrenamiento en entornos académicos y estudiar el comportamiento de modelos multilingües de escala reducida.
- Despliegue en dispositivos con recursos limitados: con 230 M de parámetros, una vez entrenado y cuantizado, podría ejecutarse en GPU de consumo o incluso en CPU para tareas de generación de texto en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y el preentrenamiento aún está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia teórica, un modelo de 230 M de parámetros en FP16 requiere aproximadamente 0,46 GB solo para pesos, más memoria para el estado KV y activaciones.
- GPU recomendadas: no disponible. Por tamaño, cabría en cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna, aunque no hay pesos publicados para verificarlo.
- Opciones de despliegue: no disponible; al no existir pesos, no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Sarus-Swift (ViuAI) | 230,2 M | 2.048 | hi, en, hinglish | No disponible | Sin pesos publicados |
| SmolLM2-135M (Hugging Face) | 135 M | 8.192 | en (principalmente) | Apache 2.0 | Pesos publicados |
| Qwen2.5-0.5B | 0,5 B | 32.768 | multilingüe (incluye hindi) | Apache 2.0 | Pesos publicados |
| Gemma 2 2B | 2,6 B | 8.192 | multilingüe | Gemma Terms | Pesos publicados |

Los modelos comparables se incluyen como referencia de categoría (modelos pequeños decoder-only). Sarus-Swift se diferencia por su enfoque específico en hindi e hinglish y por su arquitectura híbrida, pero a diferencia de las alternativas carece de pesos entrenados y de licencia declarada, lo que impide una comparación de rendimiento real.

## Limitaciones y advertencias

- El modelo no tiene pesos entrenados publicados: el tokenizador y el preentrenamiento están pendientes según la propia model card, por lo que no es utilizable en producción.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Sesgos conocidos: no disponible, al no existir evaluación empírica.
- Riesgo de alucinación: no evaluado; en modelos de 230 M de parámetros el riesgo suele ser alto, pero no hay datos para este modelo concreto.
- Limitaciones de contexto: ventana de 2.048 tokens, inferior a la de muchos modelos pequeños actuales (8.192 o más).
- Limitaciones de idioma: solo se declaran hindi, inglés y hinglish; no hay soporte documentado para castellano ni otros idiomas.
- Caveat para producción: no debe considerarse un modelo listo para uso real hasta que se publiquen pesos, tokenizador y evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ViuAI/Sarus-Swift
