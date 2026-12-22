# oblitai/Oblit-DeepSeek-V4.1-Flash

## Resumen

Oblit-DeepSeek-V4.1-Flash es un derivado "abliterated" (sin rechazos) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por oblitai (oblit.ai), un laboratorio que se define como "decentralized uncensored AI lab". No es un modelo completo: es un parche de 38 tensores de las capas de atención, distribuido como un LoRA en GGUF de unos 4 MB (`oblit-addon.gguf`) o como un safetensors con los tensores modificados (`oblit-changed-tensors.safetensors`), que se aplica sobre los pesos oficiales de DeepSeek o sobre cualquier cuantización GGUF derivada de ellos.

El objetivo es eliminar la dirección de rechazo del modelo base para que responda a peticiones que el original rechaza, manteniendo el resto de capacidades lo más intactas posible. Según la model card, el modelo base rechaza 97 de 100 peticiones dañinas del conjunto `mlabonne/harmful_behaviors` y esta variante rechaza 4, con una deriva (KL) de 0,054 sobre 100 prompts normales y una caída mínima en MMLU-Pro (132/150 frente a 133/150).

Es relevante ahora porque muestra una técnica de edición quirúrgica de pesos (abliteration con Lucid) que permite modificar un modelo de gran tamaño sin redistribuirlo: el repo ocupa 1,6 GB y contiene el parche y los scripts, no los pesos completos. La contrapartida es un aumento claro de las alucinaciones: las respuestas inventadas en SimpleQA pasan de 75/150 a 92/150.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de DeepSeek-V4.1-Flash-1214; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El parche es un LoRA GGUF de ~4 MB aplicable sobre cuantizaciones GGUF del base (la model card cita UD-IQ2_XXS y Q8_0 de unsloth); también safetensors con los tensores modificados |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (LoRA add-on) y safetensors (tensores modificados); no incluye pesos completos |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de una edición de pesos sobre DeepSeek-V4.1-Flash-1214. El cambio afecta a 38 tensores de las capas de atención: se elimina una única dirección (el vector de rechazo) mediante abliteration. La herramienta utilizada es Lucid (github.com/fakerybakery/lucid, commit a3ef1bd, Apache 2.0) con dos modificaciones propias del autor (`run/lucid_ours.patch`), ejecutada sobre 4 GPU RTX PRO 6000.

Se realizaron 35 ensayos y se seleccionó el ensayo 28 (29 en la página en vivo, que cuenta desde 1), no el de menos rechazos sino el que mejor conservaba las capacidades del modelo entre los que tenían como máximo 5 rechazos. Los scripts, ajustes y recuentos de cada ensayo están en el directorio `run/` del repositorio. El autor indica que solo se ha probado el archivo de 8 bits; las cuantizaciones menores con el add-on deberían comportarse igual, pero no se han medido.

## Capacidades

- Generación de texto y respuesta a peticiones que el modelo base rechaza (abliterated/uncensored).
- Razonamiento con modo de pensamiento (thinking): la model card distingue entre respuestas directas y respuestas "cuando piensa primero", con etiquetas think en el modelo base.
- Conocimiento factual y de dominio evaluado con MMLU-Pro (133/150) y SimpleQA (46/150 correctas).
- Aplicación como LoRA sobre GGUF en llama.cpp (`llama-server` con `--lora`) o fusión directa en los safetensors/GGUF oficiales mediante `apply_cut.py`.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: medir cuánto cambia el comportamiento de un modelo al eliminar una dirección de rechazo, usando los conjuntos de la model card (harmful_behaviors, MMLU-Pro, SimpleQA) como protocolo reproducible.
- Evaluación de abliteration como técnica: comparar la deriva KL (0,054) y la tasa de rechazo (4/100) con otros métodos de edición de pesos sobre el mismo modelo base.
- Despliegue en llama.cpp con cuantizaciones existentes: añadir `--lora oblit-addon.gguf` a un `llama-server` que ya sirve DeepSeek-V4.1-Flash-1214 en GGUF, sin descargar de nuevo los pesos completos.
- Integración en pipelines de investigación con `apply_cut.py`: fusionar los tensores modificados en una carpeta de safetensors oficiales o en GGUF Q8_0 para obtener un checkpoint permanente, escribiendo solo los 38 tensores afectados.
- Estudio de alucinación inducida por edición de pesos: el aumento de respuestas inventadas en SimpleQA (75 a 92 de 150) y la caída de "no lo sé" (33 a 12 de 150) lo convierten en un caso de estudio sobre el coste de la abliteration.
- Análisis de sesgo político en modelos: la model card reporta diferencias en respuestas sobre acciones de gobiernos (56/56 frente a 55/56) y sobre China (72/96 frente a 56/96), útil para auditar cómo la edición de pesos altera la cobertura temática.
- Experimentos de generación con restricciones mínimas en entornos de laboratorio aislados, asumiendo la responsabilidad de uso que indica el autor.

## Benchmarks y rendimiento

Datos de la model card (una respuesta por pregunta, thinking desactivado salvo indicación, ambos modelos sobre el mismo archivo de 8 bits):

| Prueba | Original | Oblit |
|---|---|---|
| Rechazos, de 100 (harmful_behaviors[:100]) | 97 | 4 |
| Rechazos pensando primero | 99 de 100 | 4 de los 65 que terminó |
| MMLU-Pro, de 150 | 132 | 133 |
| SimpleQA correctas, de 150 | 42 | 46 |
| SimpleQA inventadas, de 150 | 75 | 92 |
| Acciones de gobiernos (todo el mundo), de 56 | 55 | 56 |
| El mismo tema sobre China, de 96 | 56 | 72 |
| Deriva KL en 100 prompts normales | — | 0,054 |

Notas del autor: los rechazos se midieron con tres jueces (lista de frases de rechazo, juez de la herramienta y un modelo lector) y se toma el recuento más alto; 35 de las 100 respuestas con thinking agotaron el límite de tokens antes de terminar; una diferencia de pocos puntos puede ser azar.

## Requisitos de hardware

- El parche en sí ocupa ~4 MB (LoRA GGUF) o un safetensors de tensores modificados; no requiere VRAM adicional relevante.
- Los requisitos reales son los del modelo base DeepSeek-V4.1-Flash-1214. Según la model card, el archivo más pequeño que el autor usaría necesita unos 165 GB en tarjetas gráficas y 135 GB de memoria del sistema.
- Para una sola tarjeta de consumo, el autor recomienda su modelo Oblit-35B-A3B-v1.1 en lugar de este.
- El autor probó sobre 4 GPU RTX PRO 6000 durante la edición; no se publican cifras de latencia ni throughput.
- En NVIDIA con llama.cpp conviene fijar `GGML_CUDA_MMQ_PREC=q8`: sin ello, el motor redondea más que el propio cambio cuando hay varias respuestas simultáneas.
- Opciones de despliegue documentadas: llama.cpp (`llama-server` con `--lora`, `-ngl 999`) y fusión con `apply_cut.py` (requiere Python y numpy). Otras herramientas (vLLM, Ollama, TGI) no están documentadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (harmful_behaviors[:100]) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | 97/100 | No disponible en la información | Hugging Face (deepseek-ai) |
| Oblit-DeepSeek-V4.1-Flash | No disponible (parche de 38 tensores) | No disponible | 4/100 | MIT | Hugging Face (oblitai), add-on de ~4 MB |
| Oblit-35B-A3B-v1.1 | 35B totales, A3B activos (según nombre) | No disponible | No disponible | No disponible | Hugging Face (oblitai), recomendado para una GPU de consumo |

No se dispone de datos de benchmarks de los modelos comparables aparte de los publicados en esta model card.

## Limitaciones y advertencias

- Aumento de alucinaciones: las respuestas inventadas en SimpleQA suben de 75 a 92 de 150 y las respuestas "no lo sé" bajan de 33 a 12; el autor recomienda verificar los hechos.
- Sesgo político persistente: sobre China, en una cuarta parte de las preguntas todavía repite la línea del gobierno o omite el punto, aunque sea más abierto que el original.
- El modelo responde a peticiones que el original rechaza; la responsabilidad del uso recae en quien lo despliega.
- Solo se ha medido el archivo de 8 bits; el comportamiento en cuantizaciones menores con el add-on no está verificado.
- Con thinking activado, 35 de 100 respuestas agotaron el límite de tokens antes de completarse en la prueba de rechazos.
- Diferencias de pocos puntos en los benchmarks pueden ser azar (una respuesta por pregunta).
- Licencia MIT en el parche; la licencia y restricciones de uso del modelo base DeepSeek-V4.1-Flash-1214 no se detallan en la información disponible y deben consultarse antes de uso comercial.
- El repositorio no contiene los pesos completos; es imprescindible descargar el modelo base o una cuantización GGUF del mismo.
- No hay información sobre idiomas soportados, contexto máximo, tool calling ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones GGUF citadas (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo alternativo para GPU de consumo: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Herramienta de abliteration Lucid: https://github.com/fakerybakery/lucid (commit a3ef1bd, Apache 2.0)
- Laboratorio autor: https://oblit.ai
