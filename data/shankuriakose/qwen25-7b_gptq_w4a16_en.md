# shankuriakose/qwen25-7b_gptq_w4a16_en

## Resumen

`shankuriakose/qwen25-7b_gptq_w4a16_en` es una cuantización GPTQ de solo pesos (W4A16: pesos en 4 bits, activaciones en 16 bits) del modelo `Qwen/Qwen2.5-7B-Instruct`, publicada por el usuario shankuriakose. Se trata de un artefacto de investigación, no de un modelo afinado ni evaluado para uso en producción, según indica su propia model card. Forma parte de una rejilla experimental que estudia si la cuantización afecta de forma distinta a la entrada con cambio de código hindi-inglés frente al hindi monolingüe.

La cuantización se realizó con `llm-compressor` (modificador `GPTQModifier`, esquema W4A16) y se calibró exclusivamente con texto en inglés de dominio general: 512 muestras de hasta 2048 tokens cada una. El modelo base Qwen2.5-7B-Instruct es un transformer denso de aproximadamente 7.600 millones de parámetros con ventana de contexto de 32.768 tokens y licencia Apache 2.0.

Su relevancia es acotada: sirve como referencia técnica para reproducir experimentos de cuantización y para comparar el comportamiento de un modelo con cambio de código bajo compresión de pesos, pero no está pensado para despliegue productivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5), cuantizado con GPTQ |
| Parámetros totales | ~7.600 millones (heredados de Qwen2.5-7B-Instruct; no verificado en este repo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantización | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits); no se han publicado otras variantes |
| Idiomas soportados | No disponible en la información del repo; el modelo base Qwen2.5 soporta múltiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización de solo pesos del Qwen2.5-7B-Instruct original, un transformer denso con atención causal estándar y 32.768 tokens de contexto. La cuantización se aplicó con `llm-compressor` 0.14.0.1 mediante el modificador `GPTQModifier` con esquema W4A16, dirigido a las capas `Linear` y dejando `lm_head` sin cuantizar. El proceso usó 512 muestras de calibración de hasta 2048 tokens, todas en inglés y de dominio general, cargadas en `torch.bfloat16`.

No se ha realizado ningún ajuste fino posterior a la cuantización ni se documenta un proceso de alineación adicional más allá del que ya incorpora el modelo base. La innovación técnica del repositorio es metodológica: aislar la condición de calibración monolingüe en inglés dentro de una rejilla de experimentos sobre cambio de código hindi-inglés. El autor no proporciona detalles sobre el dataset de calibración ni sobre el resto de celdas de la rejilla.

## Capacidades

- Generación de texto en inglés y multilingüe heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código, en la medida en que el modelo base las conserva tras la cuantización.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta variante cuantizada).
- Capacidad de conversación multi-turno gracias a la ventana de 32.768 tokens.
- Uso como artefacto de evaluación para medir el impacto de W4A16 en entradas con cambio de código hindi-inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en este repositorio.

## Casos de uso

- Evaluación de cuantización en investigación: servir como celda de control con calibración en inglés para comparar la degradación de precisión frente a variantes calibradas en hindi o en texto con cambio de código.
- Estudio de cambio de código hindi-inglés: analizar si un modelo cuantizado con calibración monolingüe pierde más calidad en entradas mezcladas que en entradas puras, mediante benchmarks controlados.
- Reproducción de pipelines GPTQ: validar recetas de `llm-compressor` con `GPTQModifier` y `compressed-tensors` en entornos con las versiones documentadas (transformers 5.17.0, torch 2.13.0).
- Despliegue de bajo coste en entornos de prueba: ejecutar el modelo en vLLM o transformers para prototipos internos donde la reducción de memoria de W4A16 sea útil y no se exija calidad de producción.
- Comparación de formatos de cuantización: contrastar W4A16 con otras variantes (AWQ, FP8, GGUF) sobre el mismo modelo base en tareas de generación de texto.
- Docencia y formación técnica: ilustrar el efecto de la calibración en el proceso GPTQ con un caso reproducible y de tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,6 GB en disco; con pesos en 4 bits y activaciones en 16 bits, la inferencia requiere aproximadamente 5-6 GB de VRAM más el espacio de la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue con contexto largo y concurrencia; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090), siempre que la longitud de contexto se ajuste al presupuesto de memoria.
- Opciones de despliegue: vLLM (documentado en la model card), transformers con `compressed-tensors`; no se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shankuriakose/qwen25-7b_gptq_w4a16_en | ~7,6B | 32.768 | GPTQ W4A16 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | ~7,6B | 32.768 | FP16/BF16 | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4 | ~7,6B | 32.768 | GPTQ Int4 | Apache 2.0 | Hugging Face (oficial) |
| Otras variantes GPTQ W4A16 de Qwen2.5-7B | ~7,6B | 32.768 | GPTQ W4A16 | Apache 2.0 | Hugging Face (comunidad) |

La diferencia principal frente a las variantes oficiales es la condición de calibración (solo inglés) y el propósito de investigación; no hay datos de rendimiento publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está afinado ni evaluado para uso en producción.
- Calibración solo en inglés: el rendimiento en hindi, en cambio de código hindi-inglés u otros idiomas puede degradarse más que en variantes calibradas con datos multilingües; no hay métricas que lo cuantifiquen.
- Riesgo de alucinación: heredado del modelo base y potencialmente incrementado por la cuantización a 4 bits; no se han publicado evaluaciones.
- Sesgos conocidos: no documentados en el repositorio; deben asumirse los del modelo base Qwen2.5-7B-Instruct.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin evaluación, su uso en producción es responsabilidad del desplegador.
- Sin datos de benchmarks ni de idiomas soportados en el repositorio.
- Dependencias de versiones muy específicas (transformers 5.17.0, torch 2.13.0, llmcompressor 0.14.0.1) que pueden complicar la reproducción.
- No se documenta compatibilidad con motores de inferencia distintos de vLLM y transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_gptq_w4a16_en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Librería compressed-tensors: https://github.com/vllm-project/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
