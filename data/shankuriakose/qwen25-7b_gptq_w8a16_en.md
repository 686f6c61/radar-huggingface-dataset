# shankuriakose/qwen25-7b_gptq_w8a16_en

## Resumen

`qwen25-7b_gptq_w8a16_en` es una cuantización weight-only GPTQ en esquema W8A16 (pesos en 8 bits, activaciones en 16 bits) del modelo base Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose. Se trata de un artefacto de investigación creado con `llm-compressor` (oneshot) y calibrado exclusivamente con texto en inglés de dominio general, no de un modelo afinado ni evaluado para producción.

El interés del repositorio es metodológico: forma parte de una rejilla experimental que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. Hereda la arquitectura Qwen2 (transformer decoder-only denso de aproximadamente 7 600 millones de parámetros) y la licencia Apache 2.0 del modelo original, así como su ventana de contexto de 32 768 tokens.

Para desarrolladores, su utilidad práctica es reducida: sirve como referencia reproducible de un pipeline de cuantización W8A16 con `compressed-tensors` y como punto de comparación en estudios de robustez multilingüe, pero no está validado para despliegue. El tamaño del repositorio es de 8,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | ~7,6 mil millones (heredados de Qwen2.5-7B-Instruct; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (según Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | GPTQ weight-only W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible en la ficha; el modelo base soporta múltiples idiomas, la calibración se hizo solo en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint Qwen/Qwen2.5-7B-Instruct. La receta aplicada con `llm-compressor` 0.14.0.1 usa `GPTQModifier` en esquema W8A16, con todas las capas `Linear` como objetivo y `lm_head` excluido de la cuantización. La calibración empleó 512 muestras de hasta 2048 tokens cada una, procedentes de texto en inglés de dominio general, cargadas en `torch.bfloat16`.

No se realizó ningún entrenamiento adicional ni ajuste fino: únicamente la calibración del algoritmo GPTQ para estimar los factores de escala y redondeo de pesos. Las versiones de referencia del entorno son Python 3.10.22, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se documentan innovaciones técnicas propias más allá de la propia cuantización.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas tras la cuantización).
- Soporte de tool calling / function calling y modo agente multi-paso, según las capacidades del modelo base.
- Capacidad multilingüe del modelo base; el autor incluye etiquetas de code-switching hindi-inglés y hindi, pero no publica evaluación de estas capacidades en el checkpoint cuantizado.
- Integración con `transformers` y con vLLM mediante `LLM(model="<repo id>")`, según el ejemplo de la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de robustez de la cuantización: usar este checkpoint como celda de control (calibración en inglés) frente a variantes calibradas en hindi o en code-switching, midiendo la degradación en tareas de generación y comprensión.
- Evaluación comparativa de esquemas W8A16: servir de referencia reproducible para comparar GPTQ W8A16 con otros esquemas (W8A8, AWQ, FP8) sobre el mismo modelo base.
- Investigación en code-switching hindi-inglés: analizar si una calibración monolingüe en inglés penaliza las entradas mixtas frente a las monolingües, con el modelo base como línea base sin cuantizar.
- Despliegue de bajo coste en entornos de laboratorio: reducción de huella de memoria respecto al checkpoint en BF16 para experimentos con vLLM en GPUs de gama media, siempre que no se exija calidad de producción.
- Validación de pipelines de cuantización: comprobar la compatibilidad de `compressed-tensors` con `transformers` 5.x y vLLM en un flujo de publicación de checkpoints cuantizados.
- Generación de texto conversacional en inglés: uso básico como asistente de chat en inglés, aprovechando la ventana de 32 768 tokens del modelo base, con la advertencia de que no hay evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,8 GB en disco; con pesos W8A16 en GPU se espera una huella cercana a esos 8-9 GB más la caché KV, que crece con la longitud de contexto (no calculada en la información disponible).
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPUs con 12-16 GB de VRAM o más (por ejemplo, RTX 4090, L40S, A10G, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4080/4090 (16-24 GB) y en GPUs de 12 GB con contexto reducido; no se documentan pruebas.
- Opciones de despliegue: vLLM (ejemplo explícito en la model card), `transformers` con `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI, aunque la etiqueta `text-generation-inference` aparece en los metadatos del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b_gptq_w8a16_en | ~7,6 B | 32 768 | GPTQ W8A16 | Apache 2.0 | Hugging Face (repo de investigación) |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | 32 768 | BF16 (original) | Apache 2.0 | Hugging Face (oficial) |
| Qwen2.5-7B-Instruct GPTQ/AWQ oficiales | ~7,6 B | 32 768 | GPTQ / AWQ (W4) | Apache 2.0 | Hugging Face (oficial) |

El checkpoint cuantizado no aporta mejoras de rendimiento documentadas frente al modelo base ni frente a las cuantizaciones oficiales; su diferencia es la calibración en inglés y el propósito experimental. No hay datos de benchmarks para comparar numéricamente.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está afinado ni evaluado para uso en producción.
- Calibración solo en inglés: el comportamiento en hindi, code-switching hindi-inglés u otros idiomas no está medido y puede degradarse de forma no uniforme.
- Sin benchmarks publicados: no hay evidencia de la pérdida de calidad respecto al modelo BF16.
- Riesgo de alucinación heredado de Qwen2.5-7B-Instruct, sin mitigaciones adicionales.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de idoneidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El recuento de parámetros del repositorio está marcado como no verificado; no debe inferirse VRAM ni tamaño a partir de ese dato.
- Dependencias de versiones muy recientes (`transformers` 5.17.0, `torch` 2.13.0): puede haber incompatibilidades con entornos más antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_gptq_w8a16_en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
