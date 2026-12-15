# shankuriakose/llama31-8b_gptq_w8a16_en

## Resumen

`shankuriakose/llama31-8b_gptq_w8a16_en` es una cuantización weight-only GPTQ W8A16 de `meta-llama/Llama-3.1-8B-Instruct`, generada con `llm-compressor` (modificador `GPTQModifier`) y calibrada sobre texto general en inglés exclusivamente. Forma parte de una rejilla de investigación que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. El autor la describe explícitamente como un artefacto de investigación, no ajustado ni evaluado para uso en producción.

El modelo hereda la arquitectura y las capacidades del Llama 3.1 8B Instruct original, pero con los pesos de las capas lineales cuantizados a 8 bits (excluyendo `lm_head`) y las activaciones mantenidas en 16 bits. El repositorio ocupa 9,2 GB en formato safetensors y se distribuye bajo la licencia Llama 3.1 Community License.

Su relevancia es metodológica más que práctica: sirve como punto de control en inglés para comparar el impacto de la cuantización W8A16 en tareas multilingües y de code-switching, y como ejemplo reproducible de un pipeline de cuantización con `llm-compressor` y `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantización weight-only GPTQ W8A16 |
| Parametros totales | No disponible (el modelo base es Llama 3.1 8B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | GPTQ W8A16 (pesos 8 bits, activaciones 16 bits); calibración con 512 muestras de hasta 2048 tokens en inglés |
| Idiomas soportados | No disponible (calibrado en inglés; el modelo base es multilingüe) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint `meta-llama/Llama-3.1-8B-Instruct`, que es un transformer decoder-only con atención causal estándar. La cuantización se realizó con `llm-compressor` 0.14.0.1 mediante el modificador `GPTQModifier` con esquema W8A16: los pesos de las capas `Linear` se comprimen a 8 bits y las activaciones permanecen en 16 bits, ignorando `lm_head`. La calibración empleó 512 muestras de hasta 2048 tokens de texto general en inglés, cargando el modelo en `torch.bfloat16`.

No hay entrenamiento adicional ni ajuste fino: se trata de una compresión del modelo base. Las versiones de librerías documentadas son Python 3.10.22, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se documentan innovaciones técnicas propias más allá del propio pipeline de cuantización.

## Capacidades

- Generación de texto y conversación multi-turno heredadas de Llama 3.1 8B Instruct.
- Razonamiento, código y matemáticas en el nivel del modelo base (no se han medido tras la cuantización).
- Soporte de tool calling y function calling heredado del modelo instruct.
- Capacidades multilingües del modelo base, aunque la calibración en inglés puede degradar el rendimiento en otros idiomas.
- Uso como artefacto de investigación para evaluar efectos de la cuantización en code-switching hindi-inglés.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Evaluación de cuantización en code-switching: usar este checkpoint como referencia calibrada en inglés y comparar su salida frente a variantes calibradas en hindi o en datos mixtos sobre entradas hindi-inglés.
- Reproducción de pipelines de cuantización: servir de ejemplo reproducible de `llm-compressor` con `GPTQModifier` W8A16 para validar recetas propias.
- Despliegue experimental con vLLM: el autor proporciona un snippet mínimo (`LLM(model="<this repo id>")`) para levantar el modelo en inferencia.
- Investigación sobre degradación por idioma: medir diferencias de perplejidad o exactitud entre el modelo base y esta versión cuantizada en distintos idiomas.
- Prototipado de asistentes conversacionales en inglés: aprovechar las capacidades instruct del modelo base con un footprint de pesos reducido respecto al checkpoint original.
- Integración en pipelines de evaluación con `transformers` y `compressed-tensors`: cargar el modelo para benchmarks controlados de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 9,2 GB en safetensors. Como referencia orientativa, un modelo de 8B en W8A16 suele requerir del orden de 8-10 GB de VRAM para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos, cabría previsiblemente en GPUs de 12-16 GB, pero no hay dato verificado.
- Opciones de despliegue: vLLM (documentado por el autor), `transformers` con `compressed-tensors`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_gptq_w8a16_en` | No verificado (base 8B) | No disponible | GPTQ W8A16 | Llama 3.1 Community | Hugging Face |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128K | Sin cuantizar | Llama 3.1 Community | Hugging Face |
| Otras cuantizaciones de Llama 3.1 8B (AWQ, GPTQ 4-bit) | 8B | 128K | AWQ / GPTQ 4-bit | Llama 3.1 Community | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está ajustado ni evaluado para producción.
- Calibración solo en inglés: el rendimiento en hindi, code-switching u otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinación heredado de Llama 3.1 8B Instruct, no medido tras la cuantización.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la pérdida de calidad introducida por la cuantización.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribución según los términos de Meta.
- Recuento de parámetros no verificado en el repositorio; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_gptq_w8a16_en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
