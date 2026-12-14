# shankuriakose/qwen25-7b_awq_w4a16_hi-en

## Resumen

`qwen25-7b_awq_w4a16_hi-en` es una cuantización de solo pesos (weight-only) en formato AWQ W4A16 del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose en Hugging Face. El objetivo declarado por el autor es servir como una celda de una rejilla de investigación que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe. No se trata de un modelo entrenado desde cero ni ajustado, sino de una conversión del checkpoint instructivo de Qwen2.5 con calibración específica sobre texto bilingüe hindi-inglés en proporción 50/50.

La relevancia de esta ficha es acotada: el autor la describe explícitamente como un artefacto de investigación, no ajustado ni evaluado para uso en producción. Aun así, resulta útil como referencia para quienes necesiten desplegar Qwen2.5-7B-Instruct con pesos de 4 bits y quieran comparar el efecto de la calibración bilingüe frente a calibraciones genéricas. El repositorio ocupa 5,6 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Conviene subrayar que el modelo hereda la arquitectura y las capacidades de Qwen2.5-7B-Instruct; esta ficha describe ese sustrato y las particularidades de la cuantización, sin atribuir al artefacto cuantizado mejoras que no se hayan medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), modelo base Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | AWQ W4A16: pesos en 4 bits, activaciones en 16 bits; calibración con 512 muestras de hasta 2048 tokens; objetivo Linear, `lm_head` excluido |
| Idiomas soportados | no disponible (la calibración se realizó sobre hindi e inglés 50/50) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre él se aplicó una cuantización de solo pesos mediante `llm-compressor` (versión 0.14.0.1) con el modificador AWQModifier y el esquema W4A16: los pesos de las capas lineales se reducen a 4 bits mientras las activaciones permanecen en 16 bits, y la capa `lm_head` queda excluida de la cuantización. La calibración empleó 512 muestras de hasta 2048 tokens cada una, en una condición bilingüe hindi-inglés (50/50) sobre texto de dominio general, con carga en `torch.bfloat16`.

No se realizó ningún entrenamiento adicional, ajuste fino ni RLHF/DPO por parte del autor de esta conversión; todas esas etapas pertenecen al modelo base. La innovación técnica del artefacto es precisamente la elección de la distribución de calibración: al calibrar con code-switching hindi-inglés, el autor pretende estudiar si el error de cuantización se distribuye de forma diferente en ese régimen lingüístico. El entorno de conversión incluía compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0 y accelerate 1.15.0.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados de Qwen2.5-7B-Instruct.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de tool calling y function calling, propio de la variante Instruct de Qwen2.5.
- Capacidad de razonamiento multi-paso y uso en flujos de agentes, heredada del modelo base.
- Manejo de entradas con code-switching hindi-inglés, al menos en lo que respecta a la calibración de la cuantización.
- Capacidades multilingües del modelo base (sin lista verificada en esta información).
- No se documentan capacidades de visión ni audio en esta conversión.

## Casos de uso

- Investigación sobre cuantización y multilingüismo: el modelo sirve como celda experimental para medir si AWQ W4A16 degrada de forma distinta el hindi-inglés code-switched frente al hindi monolingüe, comparándolo con calibraciones genéricas.
- Despliegue de bajo coste de un asistente conversacional en hindi e inglés: los pesos de 4 bits reducen la huella de memoria frente al checkpoint en bf16, lo que permite servir un modelo de 7B en hardware más modesto.
- Evaluación comparativa de recetas de cuantización: útil para contrastar AWQ frente a otras técnicas (GPTQ, INT8) sobre el mismo modelo base y el mismo conjunto de calibración.
- Prototipado de chatbots bilingües: al conservar las capacidades del Instruct base, puede usarse para validar conversaciones multi-turno en hindi e inglés antes de invertir en un modelo mayor.
- Generación de código en entornos con recursos limitados: la variante Instruct soporta tool calling, lo que permite integrarla en pipelines de asistencia a la programación cuando la VRAM es escasa.
- Reproducibilidad de experimentos: las versiones de librerías y la receta quedan documentadas, lo que facilita replicar la conversión y auditar diferencias de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 5,6 GB, lo que da una referencia del tamaño de los pesos, pero no debe tomarse como requisito de VRAM ni como recuento de parámetros.
- GPU recomendadas: no especificadas por el autor; al tratarse de un modelo de 7B en 4 bits, es plausible su ejecución en GPU de consumo, pero no hay confirmación en la información disponible.
- Cabe en GPU de consumo: no confirmado; requiere validación empírica.
- Opciones de despliegue: vLLM (el autor incluye un ejemplo de uso), transformers con compressed-tensors y text-generation-inference según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b_awq_w4a16_hi-en | no disponible (base 7B) | no disponible | AWQ W4A16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B (modelo base) | no disponible en esta ficha | bf16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones AWQ/GPTQ de Qwen2.5-7B-Instruct | 7B | según receta | AWQ/GPTQ 4 bits | Apache 2.0 | disponibles en el ecosistema |

La comparación directa con alternativas de la misma categoría queda limitada porque no hay datos de rendimiento publicados para este artefacto. La diferencia principal frente a otras cuantizaciones del mismo modelo base es la calibración bilingüe hindi-inglés y su carácter de experimento de investigación.

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación, no ajustado ni evaluado para producción.
- No hay benchmarks publicados, por lo que se desconoce la degradación real frente al modelo base en tareas estándar.
- La cuantización AWQ W4A16 introduce pérdida de precisión en los pesos; el impacto sobre el code-switching hindi-inglés es precisamente lo que el autor pretende estudiar, no un resultado confirmado.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-7B-Instruct, sin evaluación específica en esta conversión.
- Idiomas soportados no documentados; la calibración en hindi-inglés no garantiza un buen comportamiento en otras lenguas.
- Longitud de contexto no confirmada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las librerías empleadas.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_awq_w4a16_hi-en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería llm-compressor: no disponible en la información proporcionada
- Librería compressed-tensors: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
