# shankuriakose/qwen25-7b_awq_w4a16_multi

## Resumen

`shankuriakose/qwen25-7b_awq_w4a16_multi` es una cuantización AWQ de solo pesos (W4A16) del modelo instructivo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario shankuriakose. Se trata de un artefacto de investigación creado con `llm-compressor` (oneshot) y calibrado sobre texto multilingüe general con partes iguales de inglés, hindi, bengalí y suajili. El objetivo declarado es estudiar si la cuantización afecta de forma distinta a entradas con alternancia de códigos hindi-inglés que al hindi monolingüe.

El modelo hereda la arquitectura Qwen2 y la licencia Apache 2.0 del modelo base, y se distribuye en formato `compressed-tensors`/safetensors con pesos de 4 bits y activaciones de 16 bits. El autor indica explícitamente que no está ajustado ni evaluado para uso en producción, por lo que su relevancia es principalmente metodológica: sirve como referencia para investigaciones sobre cuantización en contextos multilingües y de code-switching, no como un modelo listo para desplegar.

Al ser una cuantización derivada, sus capacidades funcionales son las del Qwen2.5-7B-Instruct original, pero con la incertidumbre añadida de posibles degradaciones introducidas por el proceso AWQ y por un conjunto de calibración limitado (512 muestras de hasta 2048 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 7B (derivados del modelo base Qwen/Qwen2.5-7B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | AWQ W4A16 (pesos 4 bits, activaciones 16 bits), solo pesos |
| Idiomas soportados | No disponibles oficialmente; calibración en inglés, hindi, bengalí y suajili |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantización de solo pesos W4A16 aplicada mediante `AWQModifier` de `llm-compressor` en modo `oneshot` sobre Qwen/Qwen2.5-7B-Instruct. Los objetivos de cuantización son las capas `Linear`, excluyendo `lm_head`, con 512 muestras de calibración de hasta 2048 tokens en dtype `torch.bfloat16`. La condición de calibración es `multilingual`, con partes iguales de inglés, hindi, bengalí y suajili en texto de dominio general.

No se realizó ningún entrenamiento adicional ni ajuste fino: el proceso es puramente post-entrenamiento (PTQ). Las versiones de librerías utilizadas son llmcompressor 0.14.0.1, compressed-tensors 0.19.0, transformers 5.17.0, torch 2.13.0, datasets 5.2.0, accelerate 1.15.0 y Python 3.10.22. No se documentan innovaciones técnicas propias más allá del uso estándar de AWQ; el interés del artefacto reside en la condición de calibración multilingüe y en su propósito experimental.

## Capacidades

- Generación de texto en el estilo instructivo heredado de Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas según las capacidades del modelo base (no reevaluadas tras la cuantización).
- Soporte multilingüe heredado del base, con calibración específica en inglés, hindi, bengalí y suajili.
- Manejo de entradas con alternancia de códigos (code-switching) hindi-inglés, que es el foco declarado del estudio.
- Compatibilidad con `transformers`, `text-generation-inference` y vLLM (según los tags y el ejemplo de uso).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre cuantización multilingüe: usar el modelo como una celda de una matriz experimental para comparar el efecto de AWQ sobre entradas hindi monolingüe frente a hindi-inglés code-switched, midiendo perplejidad o calidad de generación en ambos regímenes.
- Evaluación de degradación por calibración: comparar este checkpoint (calibrado en cuatro idiomas) con cuantizaciones calibradas solo en inglés para cuantificar el impacto de la composición del conjunto de calibración.
- Reproducibilidad de recetas: servir como referencia reproducible de una receta concreta de `llm-compressor` (versiones fijadas de librerías, 512 muestras, 2048 tokens) para validar pipelines de cuantización en entornos de investigación.
- Experimentos de eficiencia en memoria: desplegar en GPUs con VRAM limitada para estudiar el compromiso entre reducción de huella (pesos de 4 bits) y calidad en tareas multilingües, dado que el repo ocupa 5,6 GB.
- Generación de texto multilingüe de dominio general en prototipos: probar respuestas en inglés, hindi, bengalí y suajili en entornos de laboratorio, asumiendo que no hay evaluación de producción.
- Estudio de code-switching en asistentes conversacionales: analizar cómo responde el modelo a turnos que mezclan hindi e inglés, un escenario común en usuarios bilingües de la India, para informar el diseño de futuros modelos calibrados específicamente.
- Integración con vLLM en pipelines de investigación: usar el ejemplo de despliegue con vLLM para medir latencia y throughput en comparación con el modelo base en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,6 GB en disco; con pesos de 4 bits y activaciones de 16 bits, la inferencia requiere aproximadamente 5-6 GB de VRAM más overhead de KV cache, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer de gama alta y en GPUs de datacenter (A100, H100) sin problema, pero el autor no lo documenta.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 8 GB o más de VRAM, aunque no está verificado en la ficha.
- Opciones de despliegue: vLLM (ejemplo explícito en la model card), transformers, text-generation-inference (según tags). No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| shankuriakose/qwen25-7b_awq_w4a16_multi | 7B | No disponible | AWQ W4A16 | Apache 2.0 | Artefacto de investigación, calibrado multilingüe |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | bf16/fp16 | Apache 2.0 | Modelo base oficial, referencia de calidad |
| Otras cuantizaciones AWQ de Qwen2.5-7B-Instruct | 7B | No disponible | AWQ W4A16 | Apache 2.0 | No disponibles como referencias concretas en la información proporcionada |

La comparativa se limita al modelo base porque no se han proporcionado datos de benchmarks ni de otras cuantizaciones específicas. La diferencia clave frente al base es el formato comprimido (4 bits) y la calibración multilingüe; la diferencia frente a otras AWQ es la condición de calibración (inglés, hindi, bengalí y suajili a partes iguales).

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación, no ajustado ni evaluado para uso en producción.
- No hay benchmarks publicados; se desconoce la degradación real frente al modelo base en tareas estándar.
- La calibración con solo 512 muestras de hasta 2048 tokens puede no representar la distribución de uso real y puede introducir sesgos hacia los cuatro idiomas calibrados.
- La cuantización W4A16 puede degradar tareas sensibles a precisión (matemáticas, código, razonamiento) de forma no cuantificada en esta ficha.
- Los idiomas soportados no están documentados oficialmente; el soporte multilingüe se infiere del modelo base y de la calibración, no de una evaluación.
- Riesgo de alucinación heredado del modelo base, potencialmente amplificado por la cuantización; no hay evaluación específica.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del artefacto desaconseja su despliegue en producción sin validación propia.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido; no asumir estas capacidades sin verificación.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_awq_w4a16_multi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
