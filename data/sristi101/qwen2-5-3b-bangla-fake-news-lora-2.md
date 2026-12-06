# Sristi101/qwen2.5-3b-bangla-fake-news-lora

## Resumen

El modelo `Sristi101/qwen2.5-3b-bangla-fake-news-lora` es un adaptador LoRA (QLoRA) entrenado sobre `Qwen/Qwen2.5-3B-Instruct` para la clasificación binaria de noticias en bengalí como reales o falsas. Lo desarrolla el autor identificado como `sristi101`, vinculado a la University of Science and Technology Chittagong (USTC), y resuelve una tarea acotada de verificación de contenido en un idioma con escasa cobertura de modelos especializados: el bengalí (`bn`), con instrucciones de prompt en inglés (`en`).

El adaptador no modifica la arquitectura del modelo base: se aplica sobre un transformer causal de 3.089 millones de parámetros y añade únicamente 3.686.400 parámetros entrenables (0,1193% del total), distribuidos en 144 tensores LoRA de aproximadamente 14,76 MB. El resultado es un clasificador que genera la etiqueta como texto (`Real News` o `Fake News`) tras un prompt estructurado con secciones `### Instruction:`, `### News:` y `### Answer:`.

Su relevancia es práctica y de nicho: ofrece un punto de partida reproducible para investigación y evaluación de detección de desinformación en bengalí, con métricas publicadas sobre un conjunto de prueba de 200 muestras (exactitud del 89,0%). No es un modelo de propósito general ni un sistema de moderación listo para producción, sino un adaptador de investigación con un ámbito de uso declarado explícitamente limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-3B-Instruct) con adaptador LoRA sobre proyecciones `q_proj` y `v_proj` |
| Parametros totales | 3.089.625.088 (modelo base); adaptador: 3.686.400 entrenables (0,1193%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` de entrenamiento); truncado efectivo de la noticia a 350 tokens |
| Tipos de cuantizacion | 4-bit NF4 con `bnb_4bit_compute_dtype=torch.float16` (bitsandbytes); el adaptador se distribuye en safetensors |
| Idiomas soportados | Bengalí (`bn`) para el contenido; inglés (`en`) para el prompt de instrucción |
| Licencia | `qwen-research` (heredada del modelo base Qwen2.5-3B-Instruct) |
| Formato de pesos | `adapter_model.safetensors` (PEFT/LoRA), compatible con `transformers` y `peft` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer causal decoder-only de 3.089 millones de parámetros. La intervención LoRA usa rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, sin sesgo (`bias=none`) y con `task_type=CAUSAL_LM`, aplicada exclusivamente a las proyecciones de query y value de la atención. El entrenamiento emplea `SFTTrainer` de la librería `trl` con cuantización 4-bit NF4 de bitsandbytes sobre una única GPU NVIDIA Tesla T4, en precisión fp16 y con gradient checkpointing activado.

Los datos provienen del conjunto BanglaFakeNews2025 (Mendeley Data, licencia CC BY 4.0), con 2.000 noticias reales y 2.000 falsas en bengalí, publicado como CSV en Kaggle. El autor aplica un split estratificado 90/10 con `random_state=42`, resultando en 3.600 muestras de entrenamiento y 400 de prueba. Cada artículo se trunca a sus primeros 350 tokens antes de formatearse en la plantilla de prompt, y el objetivo de entrenamiento es la etiqueta textual tras `### Answer:`. Los hiperparámetros incluyen 3 épocas, batch efectivo de 8 (batch 2 × acumulación de gradiente 4), tasa de aprendizaje 2e-4 y longitud máxima de 512 tokens. No se documenta RLHF, DPO ni decodificación especulativa; el ajuste es SFT supervisado puro.

## Capacidades

- Clasificación binaria de noticias en bengalí en dos categorías: `Real News` (etiqueta 0) y `Fake News` (etiqueta 1).
- Generación de texto restringida a la etiqueta de salida; el prompt de inferencia usa `max_new_tokens=4` y decodificación greedy (`do_sample=False`).
- Comprensión de instrucciones en inglés para enmarcar la tarea (`Classify the following Bangla news.`), con el contenido en bengalí.
- Procesamiento de artículos de hasta 350 tokens efectivos; el texto posterior se descarta.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par bengalí-inglés; no se declaran otras lenguas.
- Al ser un adaptador sobre un modelo instruct, conserva la arquitectura del base, pero su comportamiento afinado está orientado a la tarea de clasificación.

## Casos de uso

- Investigación académica en detección de desinformación en bengalí: sirve como línea base reproducible para comparar técnicas de clasificación sobre el corpus BanglaFakeNews2025, con métricas publicadas y split documentado.
- Prefiltrado de contenidos en redacciones digitales: el modelo puede etiquetar titulares o cuerpos de noticia breves (hasta 350 tokens) como candidatos a revisión humana, reduciendo el volumen que llega a un verificador.
- Anotación asistida de corpus: genera etiquetas preliminares sobre nuevos artículos en bengalí que después se corrigen manualmente, acelerando la construcción de datasets etiquetados.
- Evaluación comparativa de adaptadores LoRA: al ser un adaptador pequeño (14,76 MB) sobre un base de 3B, es útil como referencia en experimentos sobre eficiencia de ajuste fino con QLoRA en GPUs de gama media.
- Docencia y prototipado: permite demostrar un pipeline completo de clasificación con PEFT, bitsandbytes y transformers en una sola T4, con código de inferencia incluido en la model card.
- Análisis de sesgos y robustez lingüística: sirve para estudiar cómo se comporta un modelo entrenado con instrucciones en inglés sobre contenido en bengalí, y dónde falla el truncado a 350 tokens.
- Monitorización de medios locales: en un despliegue con revisión humana obligatoria, puede señalizar patrones de noticias falsas en flujos de publicación en bengalí antes de su difusión.

## Benchmarks y rendimiento

Evaluación sobre 200 muestras del split de prueba retenido, con decodificación greedy y `max_new_tokens=4`:

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| Real News (0) | 0,89 | 0,88 | 0,88 | 98 |
| Fake News (1) | 0,88 | 0,89 | 0,89 | 102 |
| Media macro | 0,89 | 0,88 | 0,88 | 200 |
| Media ponderada | 0,89 | 0,89 | 0,88 | 200 |

Exactitud global: 89,0% (0,89). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantización 4-bit NF4 del modelo base, más el adaptador (14,76 MB); en fp16 el base de 3B requiere del orden de 6-7 GB.
- GPU recomendadas: NVIDIA Tesla T4 (la usada en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en 4-bit; con 8 GB se puede ejecutar en fp16 con margen ajustado.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (ruta documentada por el autor); también es viable exportar a GGUF y usar llama.cpp u Ollama, aunque no está documentado por el autor. vLLM y TGI requieren fusión previa del adaptador con el base.
- Latencia y throughput: no disponibles; el autor no publica mediciones. La inferencia es de un solo paso con 4 tokens de salida, por lo que la latencia dominante es el prefill de hasta 350 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sristi101/qwen2.5-3b-bangla-fake-news-lora | 3,09B (base) + 3,69M (adaptador) | 512 (350 efectivos) | Clasificación binaria de noticias en bengalí | qwen-research | Hugging Face, 50 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (modelo base) | Generación de texto general e instrucciones | qwen-research | Hugging Face, ampliamente adoptado |
| Adaptadores LoRA de clasificación en bengalí sobre bases similares | Variable | Variable | Clasificación de texto en bengalí | Variable | No disponible comparación directa publicada |

No se dispone de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto efectiva de 350 tokens: cualquier indicio de falsedad situado después de ese punto en artículos largos no es visto por el modelo.
- Evaluación limitada a 200 muestras con decodificación greedy; las métricas pueden no generalizar a otros dominios, fuentes o distribuciones de noticias.
- Riesgo de alucinación en la etiqueta: al ser un modelo generativo, puede producir salidas distintas de `Real News` o `Fake News`, especialmente ante prompts fuera de la plantilla entrenada.
- Sesgos potenciales derivados del corpus fuente (BanglaFakeNews2025): 4.000 artículos de procedencia y temática acotadas, sin documentación de diversidad de fuentes, regiones o registros.
- Uso previsto declarado por el autor: investigación académica y benchmarking; no debe emplearse para moderación automática de contenido sin verificación humana.
- Licencia `qwen-research` heredada del base: restringe el uso comercial; es necesario revisar los términos de Qwen2.5-3B-Instruct antes de cualquier despliegue productivo.
- El prompt de instrucción está en inglés mientras el contenido es bengalí; no se documenta el comportamiento con instrucciones en bengalí.
- Repositorio con 0 me gusta y 50 descargas: ecosistema de validación muy reducido, sin informes independientes de terceros.
- El adaptador solo modifica `q_proj` y `v_proj`; no se ajustan capas MLP ni la cabeza de salida, lo que limita la capacidad de especialización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sristi101/qwen2.5-3b-bangla-fake-news-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset en Kaggle: https://www.kaggle.com/datasets/saidurahrarsristi/bangla-fake-news-final
- Dataset original BanglaFakeNews2025 (Mendeley Data): https://data.mendeley.com/datasets/c6hf7g5f3t/3
