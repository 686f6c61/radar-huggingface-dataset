# xv0y5ncu/Gemma-4-E4B-it-GLQ-3.5bpw-mix3-8

## Resumen

Gemma-4-E4B-it-GLQ-3.5bpw-mix3-8 es una cuantización de precisión mixta del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario xv0y5ncu. Se trata de un derivado que reduce el peso del modelo original (3.376 millones de parámetros en safetensors) a una media ponderada de 3,5 bits por peso (bpw), con asignación variable entre 3 y 8 bpw según la sensibilidad de cada capa. El resultado ocupa 6,8 GB en el repositorio, lo que lo hace apto para GPUs de consumo.

La innovación principal es el método GLQ (Golay–Leech Quantization), que combina un codebook basado en el retículo E8 de 65.536 entradas, una transformada de Hadamard aleatoria (RHT) y redondeo óptimo LDLQ, con un codebook residual de segunda etapa (RVQ). Las capas más sensibles (k_proj, o_proj, per_layer_input_gate) reciben más bits, mientras que las capas MLP mayoritarias (gate_proj, up_proj, down_proj) se comprimen a 3 bpw.

El modelo conserva la naturaleza multimodal image-text-to-text del base y su licencia Apache 2.0, pero está pensado para despliegue eficiente en entornos con VRAM limitada. Es relevante ahora porque demuestra que una cuantización bien diseñada a 3,5 bpw supera a las cuantizaciones GGUF de 3 bits en aproximadamente 9 puntos porcentuales de precisión en mmlu_pro, con un coste de calidad de solo el 15% respecto al bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 |
| Parámetros totales | 3.376.040.522 |
| Parámetros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GLQ mixta 3–8 bpw (media ponderada 3,5 bpw); PLE embedding a 4 bpw; embed_tokens, lm_head y norms en bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (integración transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 de Google, orientado a tareas image-text-to-text. Esta ficha corresponde exclusivamente al proceso de cuantización, no al entrenamiento del modelo original. La cuantización GLQ se aplica sobre los pesos del base sin reentrenamiento: se calibra con 128 muestras de 2.048 tokens procedentes de C4 y se asigna precisión por capa mediante un asignador greedy de ganancia marginal sobre pérdidas proxy perfiladas entre 3 y 8 bpw.

El método técnico combina un codebook E8 de 65.536 entradas con RHT y redondeo LDLQ, más un codebook residual de 256 entradas para cuantización vectorial residual (RVQ). El resultado es un SQNR medio de 21,77 dB. De los 3.945.267.200 pesos cuantizados, el 74,6% queda a 3 bpw (113 subcapas, principalmente MLP), el 13,3% a 4 bpw, el 5,1% a 5 bpw, el 2,8% a 6 bpw, el 3,1% a 7 bpw y el 1,1% a 8 bpw (las capas más sensibles: k_proj y per_layer_*). El proceso completo de perfilado, asignación y cuantización tardó aproximadamente 8 minutos en una NVIDIA RTX PRO 6000 Blackwell de 96 GB.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento extendido, activable mediante el parámetro enable_thinking en la generación.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.
- Capacidades de código y matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con 6,8 GB de pesos, el modelo cabe en tarjetas de 12–16 GB de VRAM, lo que permite ejecutar un modelo multimodal de 3.376 millones de parámetros en estaciones de trabajo locales sin GPU de datacenter.
- Prototipado de aplicaciones visión-lenguaje: útil para construir demos de descripción de imágenes, respuesta a preguntas sobre documentos escaneados o interfaces conversacionales con entrada visual, aprovechando el pipeline image-text-to-text.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia práctica para investigadores que quieran medir la degradación de un modelo multimodal a 3,5 bpw frente a bf16 y frente a GGUF Q3.
- Servicio de inferencia con vLLM: el autor documenta el comando `vllm serve ... --quantization glq`, lo que permite montar un endpoint compatible con la API de OpenAI para pruebas de latencia y throughput en producción.
- Razonamiento con modo thinking en entornos con recursos limitados: permite activar generación con cadena de razonamiento sin necesidad de GPU de 80 GB, a costa de una caída de precisión de en torno al 15% respecto al bf16 en mmlu_pro.
- Investigación sobre asignación de bits por capa: el resumen de asignación (3 bpw para MLP, 8 bpw para k_proj y per_layer_*) es un caso de estudio reproducible para quienes diseñen esquemas de precisión mixta.

## Benchmarks y rendimiento

Resultados en mmlu_pro con muestreo del 2% (n = 247), generación con enable_thinking=true:

| Variante | bpw (ponderado) | Precisión | Error estándar | Motor | Respecto a bf16 |
|---|---|---|---|---|---|
| bf16 | 16,0 | 0,6640 | 0,0289 | vLLM | 100% |
| GLQ 3.5 mix 3–8 (este modelo) | 3,50 | 0,5628 | 0,0310 | vLLM | 84,8% |
| GGUF Q3_K_S | 3,89 | 0,4696 | 0,0300 | llama.cpp | 70,7% |
| GGUF UD-IQ3_XXS (calibrado) | 3,75 | 0,4818 | 0,0295 | llama.cpp | 72,6% |
| GLQ uniforme 3.0 | 3,00 | 0,4413 | 0,0311 | vLLM | 66,5% |

No se han publicado otros resultados de benchmarks (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,8 GB solo de pesos; con overhead de activaciones y caché KV, se recomienda un mínimo de 10–12 GB de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización), A100, H100 para producción; RTX 4090 y RTX 4080 para uso local.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: vLLM con `--quantization glq` (requiere `pip install glq`), transformers con `glq.hf_integration` y `transformers>=5.13.1,<5.15`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Advertencia de versión: transformers 5.15.0 rompe la carga de gemma-4 (config por capa); se debe fijar la versión por debajo de 5.15. Verificado con 5.14.1 y vLLM 0.27.1.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | bpw | mmlu_pro (2%) | Licencia | Formato |
|---|---|---|---|---|---|
| GLQ 3.5 mix 3–8 (este) | 3.376 M | 3,50 | 0,5628 | Apache 2.0 | safetensors |
| GGUF Q3_K_S del mismo base | 3.376 M | 3,89 | 0,4696 | Apache 2.0 | GGUF |
| GGUF UD-IQ3_XXS del mismo base | 3.376 M | 3,75 | 0,4818 | Apache 2.0 | GGUF |
| GLQ uniforme 3.0 del mismo base | 3.376 M | 3,00 | 0,4413 | Apache 2.0 | safetensors |
| google/gemma-4-E4B-it (bf16) | 3.376 M | 16,0 | 0,6640 | Apache 2.0 | safetensors |

No se dispone de comparación con modelos de otros fabricantes de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: 0,5628 frente a 0,6640 en mmlu_pro (aproximadamente 15% de degradación respecto al bf16).
- Solo inglés: la etiqueta de idioma del repositorio es únicamente en; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Dependencia de versiones concretas: transformers 5.15.0 rompe la carga del modelo; es obligatorio fijar la versión por debajo de 5.15.
- Ecosistema limitado: no hay soporte documentado en llama.cpp, Ollama ni TGI; el despliegue requiere el paquete glq y vLLM o transformers.
- Riesgo de alucinación: no cuantificado en la información disponible; se hereda el del modelo base, sin evaluación específica tras la cuantización.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia: Apache 2.0, permite uso comercial, pero conviene revisar la licencia de Gemma 4 enlazada por el autor para confirmar condiciones adicionales del modelo base.
- Contexto máximo: no especificado, lo que impide planificar aplicaciones con ventanas largas sin verificación previa.
- Repositorio con pocas descargas (23) y sin likes: no hay validación comunitaria amplia de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-E4B-it-GLQ-3.5bpw-mix3-8
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
