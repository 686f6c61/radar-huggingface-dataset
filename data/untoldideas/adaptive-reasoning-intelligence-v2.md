# untoldideas/Adaptive-Reasoning-Intelligence-v2

## Resumen

Adaptive Reasoning Intelligence v2 (ARI v2) es un ajuste fino del modelo Qwen3-4B-Base, desarrollado por Bharath M (bajo el usuario untoldideas) mediante la plataforma Adaption Labs y el framework AutoScientist. Se trata de un modelo de 4.022.468.096 parámetros orientado a la generación de texto con énfasis en razonamiento, seguimiento de instrucciones y resolución estructurada de problemas.

El modelo se publica como un checkpoint completo en formato Safetensors con arquitectura Qwen3ForCausalLM, no como un adaptador LoRA. Su relevancia radica en que explora el ajuste de un modelo compacto de 4B para tareas de razonamiento en inglés, un tamaño que permite inferencia en GPU de consumo con cuantización adecuada.

La documentación del autor es explícita sobre las limitaciones de su evaluación: el único resultado reportado es un win rate del 91,67 % en el procedimiento AutoScientist, que el propio autor advierte que no equivale a precisión general ni a un benchmark estandarizado independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en F32; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (tensor type F32) |

## Arquitectura y entrenamiento

ARI v2 parte de Qwen/Qwen3-4B-Base y conserva la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de aproximadamente 4.000 millones de parámetros. El checkpoint publicado es un modelo completo (no un LoRA) de unos 14,9 GB en F32, lo que explica el tamaño del repositorio (16,1 GB).

El entrenamiento se realizó sobre la plataforma Adaption Labs con el framework AutoScientist, en una ejecución registrada con Run ID `5482a75c-20d8-4c0f-ae52-121c8dd8b948` y Dataset ID `837fdbc7-476d-4668-a85e-689a102a7e83`, con estado de ejecución exitoso. La model card indica que los hiperparámetros exactos del checkpoint publicado (learning rate, batch size, épocas, método de optimización) no están completamente establecidos en el registro disponible, por lo que no se reclaman valores concretos. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con orientación a razonamiento.
- Seguimiento de instrucciones y generación de respuestas estructuradas.
- Resolución analítica de problemas y tareas de tipo educativo o de investigación.
- Formato conversacional mediante plantilla de chat del tokenizador (se recomienda `apply_chat_template`).
- Compatibilidad con la librería transformers y con text-generation-inference (según los tags del repositorio).
- No se documenta soporte de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Experimentación en investigación sobre razonamiento en modelos compactos: el modelo está declarado como destinado a experimentación e investigación en generación de texto orientada a razonamiento, por lo que encaja en estudios comparativos sobre ajuste fino de modelos de 4B.
- Prototipado de asistentes conversacionales en inglés: gracias a su formato de chat y a su tamaño de 4B, permite montar un asistente de pruebas en una GPU de consumo antes de escalar a modelos mayores.
- Generación de explicaciones educativas: el autor lo orienta a aplicaciones educativas y de resolución de problemas estructurados, de modo que puede usarse para producir explicaciones paso a paso en entornos de aprendizaje.
- Evaluación de pipelines de ajuste fino: al documentarse el run de AutoScientist con identificadores de ejecución y dataset, sirve como caso de estudio reproducible de un flujo de entrenamiento gestionado.
- Análisis de textos con respuestas estructuradas: su orientación a respuestas estructuradas lo hace adecuado para tareas de extracción y organización de información en inglés.
- Componente de workflows de generación de lenguaje: el autor indica que puede evaluarse como componente en aplicaciones de generación de lenguaje y razonamiento, con validación específica de la tarea antes de desplegar.
- Base para cuantización y despliegue ligero: al ser un checkpoint completo de 4B en Safetensors, puede convertirse a formatos GGUF o cuantizaciones de 4/8 bits para inferencia local, aunque el autor no documenta dichas conversiones.

## Benchmarks y rendimiento

El único dato de evaluación publicado por el autor es el siguiente:

| Evaluacion | Resultado | Notas |
|---|---|---|
| AutoScientist win rate | 91,67 % | Resultado reportado del experimento en Adaption Labs; no es precisión general ni benchmark estandarizado independiente |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El propio autor advierte que el 91,67 % depende del dataset de evaluación, el método de puntuación, los prompts y la distribución de tareas, y recomienda benchmarking independiente y evaluación humana antes de comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 16 GB solo para pesos (4B × 4 bytes), más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB para trabajar con comodidad en F32.
- VRAM estimada con cuantización: no documentada por el autor; en teoría, una cuantización de 8 bits rondaría los 4-5 GB y una de 4 bits los 2,5-3 GB, pero estas conversiones no están verificadas en la model card.
- GPU recomendadas: A100, H100 o L40S para F32 sin restricciones; en GPU de consumo, una RTX 4090 (24 GB) permite cargar el checkpoint en F32, mientras que GPUs de 12-16 GB requerirían cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en F32; en GPUs de 8-12 GB solo con cuantización no documentada.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM, llama.cpp u Ollama tras conversión a GGUF, aunque estas últimas no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARI v2 (untoldideas) | ~4B | no disponible | 91,67 % win rate AutoScientist (no verificado) | no disponible | Hugging Face |
| Qwen3-4B-Base (modelo base) | ~4B | no disponible en esta ficha | benchmarks oficiales de Qwen (no incluidos aquí) | licencia de Qwen3 (no verificada en esta ficha) | Hugging Face |
| Alternativas de 4B de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base Qwen3-4B-Base es la más directa, ya que ARI v2 es un ajuste fino de este. No se dispone de datos de benchmarks independientes que permitan comparar el rendimiento de ARI v2 frente a otros modelos de 4B.

## Limitaciones y advertencias

- Evaluación insuficiente: el único resultado reportado (91,67 % en AutoScientist) no es un benchmark estandarizado ni ha sido verificado de forma independiente; el propio autor lo advierte.
- Idiomas: solo se declara inglés; no hay evidencia de capacidades multilingües.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide confirmar si se permite uso comercial.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada.
- Hiperparámetros de entrenamiento no establecidos: el registro del run no detalla learning rate, batch size, épocas ni método de optimización.
- Riesgo de alucinación: como todo modelo de lenguaje de 4B sin evaluación factual publicada, no debe usarse en aplicaciones que requieran precisión factual garantizada.
- Usos fuera de alcance declarados por el autor: diagnóstico o tratamiento médico, decisiones legales o financieras, aplicaciones de seguridad crítica, decisiones de alto impacto no supervisadas y cualquier uso que exija exactitud factual garantizada.
- Tamaño del repositorio: 16,1 GB en F32, lo que complica el despliegue en entornos con almacenamiento o ancho de banda limitados sin cuantización previa.
- Advertencia de producción: el autor recomienda validación específica de la tarea antes de desplegar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence-v2
- GitHub: https://github.com/ItsBharath-01/Adaptive-Reasoning-Intelligence-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
