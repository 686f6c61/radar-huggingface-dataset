# sheptai/Qwen3-TTS-1.7B-belarus-adapter

## Resumen

`sheptai/Qwen3-TTS-1.7B-belarus-adapter` es un adaptador LoRA experimental para el modelo de síntesis de voz `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, desarrollado por el usuario sheptai. Su objetivo es acercar la salida de voz del modelo base al bielorruso, partiendo de una base entrenada principalmente en ruso y otras lenguas. El adaptador se aplica únicamente sobre el módulo talker del modelo, con un rango LoRA de 32 y un escalado de entrenamiento `alpha / rank = 2`.

El repositorio se encuentra en un estado muy temprano y experimental: el propio autor indica que el acento mejora respecto al modelo base, pero que el habla todavía no es bielorrusa. El checkpoint publicado corresponde a la época 10, con una pérdida de validación de `3.2125` y una pérdida de entrenamiento de `3.1472`. El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos del adaptador no están publicados o que el tamaño es inferior a la precisión de la plataforma.

La relevancia de esta ficha es limitada para producción: se trata de un experimento reproducible con instrucciones de carga detalladas, pero sin licencia declarada, sin benchmarks y con un rendimiento cualitativo insuficiente según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el módulo talker de Qwen3-TTS-12Hz-1.7B-Base (modelo de síntesis de voz) |
| Parametros totales | 1.7B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bielorruso (`be`, id de idioma `2072`) como objetivo experimental; el modelo base soporta otros idiomas no detallados |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA) y `language_embedding.pt` en fp32 |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado exclusivamente al talker del modelo `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, con tokenizador `Qwen/Qwen3-TTS-Tokenizer-12Hz`. Se entrenó con rango 32, alpha 64, tasa de aprendizaje `5e-6`, micro-batch 6 y 10 épocas, con un pico de memoria de aproximadamente 15 GB. La fila `2072` de la tabla de embeddings de idioma se mantuvo en fp32 y se congeló el resto de la tabla; el autor señala que guardar esa fila en fp16 provoca un error.

Los datos de entrenamiento provienen de Common Voice en bielorruso (`train[:100000]` antes de filtrar por duración, validación `dev`) y de Fleurs `be_by`. Los clips tienen entre 2 y 15 segundos a 24 kHz. Para la clonación de voz se usa un clip de referencia del mismo idioma y se extrae únicamente el vector de hablante mediante `x_vector_only_mode`. El autor documenta tres ejecuciones: la primera con rango 16 y alpha 32, la segunda con rango 32 y alpha 64 sin fila `2072` en Adam, y la tercera, el checkpoint actual, con la fila `2072` en un vector fp32 separado. En la ejecución actual, el desplazamiento máximo de la componente `2072` entre la época 0 y la época 9 fue de `0.0025`, con un coseno de `0.9998` y una norma que pasó de `1.152` a `1.149`, lo que indica que la dirección del vector apenas cambió.

## Capacidades

- Síntesis de voz con clonación de hablante a partir de un clip de referencia en bielorruso.
- Generación de audio a 24 kHz mediante el tokenizador de 12 Hz del modelo base.
- Soporte experimental del idioma bielorruso (`be`) con id de códec `2072`.
- Modo de generación no streaming (`non_streaming_mode=True`) y límite de `max_new_tokens=400` en el ejemplo de uso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.
- No se documenta soporte multilingüe más allá del bielorruso objetivo y los idiomas del modelo base.

## Casos de uso

- Evaluación de investigación en adaptación LoRA para TTS: el repositorio sirve como punto de partida reproducible para estudiar cómo adaptar un modelo TTS multilingüe a una lengua de bajos recursos como el bielorruso, con datos de Common Voice y Fleurs.
- Prototipado de clonación de voz en bielorruso: permite generar audio a partir de un clip de referencia de 24 kHz y comprobar cualitativamente el acento y la inteligibilidad antes de invertir en un entrenamiento completo.
- Comparación de hiperparámetros LoRA: el autor documenta tres ejecuciones con distintos rangos, tasas de aprendizaje y tratamiento de la fila de embeddings, lo que facilita reproducir y comparar configuraciones.
- Generación de datos sintéticos para aumentar corpus de voz: si el acento mejorase en futuras épocas, el adaptador podría usarse para generar muestras etiquetadas en bielorruso y ampliar datasets de entrenamiento.
- Integración en pipelines de evaluación de TTS: el código de carga con `PeftModel` y `Qwen3TTSModel` permite incorporar el adaptador a un banco de pruebas automatizado que mida pérdida, duración y calidad percibida.
- Docencia y divulgación sobre fine-tuning de modelos de voz: el repositorio incluye un script completo de carga, ajuste de escala de LoRA e inyección de la fila de idioma, útil como ejemplo práctico de adaptación con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Epoca del checkpoint | 10 |
| Validation loss | 3.2125 |
| Train loss | 3.1472 |
| Pico de memoria en GPU de 20 GB | 14.5–15.5 GB |
| Escala de inferencia recomendada | 0.5 |
| Desplazamiento maximo de la fila 2072 (epocas 0-9) | 0.0025 |
| Coseno de vectores de la fila 2072 | 0.9998 |
| Norma de la fila 2072 | 1.152 → 1.149 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento alcanzó un pico de 14.5–15.5 GB en una GPU de 20 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona CUDA 12.4 y `torch 2.6.0+cu124` en la máquina de entrenamiento.
- Cabe en GPU de consumo: no disponible; el pico de entrenamiento de ~15 GB sugiere que la inferencia podría caber en GPUs de 16 GB o superiores, pero no se confirma.
- Opciones de despliegue: el código de ejemplo usa `qwen-tts`, `peft>=0.22`, `soundfile` y `torch` con CUDA; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona que con escala 2.0 el modelo llegó al límite de 8192 frames y generó 10 minutos y 55 segundos de audio incoherente, pero no aporta cifras de latencia normal.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas de la misma categoría. El modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` es la referencia directa, pero no se han proporcionado métricas comparativas de benchmarks ni de calidad de voz frente a otros sistemas TTS. Comparativa no disponible.

## Limitaciones y advertencias

- El propio autor indica que el habla generada todavía no es bielorrusa: el acento se acerca a un europeo incierto, con una "g" fricativa solo esbozada y algo de ruido de fondo.
- La escala de adaptador superior a 0.5 rompe la generación; con 1.0 y 2.0 el modelo no termina las frases y produce alucinaciones.
- La fila de embeddings `2072` debe guardarse en fp32; en fp16 provoca un error.
- El repositorio no declara licencia, lo que impide determinar si el uso comercial está permitido.
- No hay benchmarks publicados ni evaluación objetiva de calidad (MOS, WER, etc.).
- El tamaño del repositorio es de 0.0 GB, por lo que no está claro que los pesos del adaptador estén efectivamente disponibles para descarga.
- El adaptador se aplica solo al talker; no se documenta comportamiento en otros módulos del modelo base.
- El modelo base está entrenado principalmente en ruso y otras lenguas; el autor señala que la cirílica y el modo ruso congelado del base predominan sobre el adaptador pequeño.
- No se documentan sesgos, pero al tratarse de un experimento con datos de Common Voice y Fleurs, la representatividad de acentos y hablantes es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sheptai/Qwen3-TTS-1.7B-belarus-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
