# thompson7i/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario thompson7i bajo el paraguas del proyecto OpenUncensored. El modelo se presenta como una variante "abliterated" y "uncensored": se ha editado el comportamiento de rechazo del modelo base para que responda a peticiones que el original declinaba, manteniendo supuestamente el rendimiento general. El repositorio ocupa 510,3 GB en formato safetensors y se distribuye con licencia MIT.

El pipeline declarado es `image-text-to-text`, lo que indica que hereda capacidades multimodales (visión) del modelo base, aunque la model card no detalla la arquitectura interna. La propuesta de valor es doble: por un lado, eliminar los rechazos en un modelo de la familia DeepSeek; por otro, ofrecer acceso gestionado a través de una API propia (OpenUncensored) con una velocidad declarada de más de 250 tokens por segundo.

Es relevante ahora porque los ajustes "abliterated" de modelos grandes están ganando tracción entre desarrolladores que necesitan modelos sin filtros para investigación, red teaming o aplicaciones de nicho, y porque el autor publica métricas de evaluación propias (tasa de rechazo, MMLU, KL frente al stock) que permiten juzgar el coste de la edición. No obstante, la información técnica disponible es escasa y el modelo tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base DeepSeek-V4.1-Flash-1214; el tag `deepseek_v41` sugiere arquitectura DeepSeek V4.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con thinking off y 8.192 con thinking on en su evaluación, pero no confirma el contexto máximo del modelo) |
| Tipos de cuantizacion | 8-bit, fp8 (según tags del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base ni sobre el proceso de entrenamiento. El identificador `deepseek_v41` y la referencia a `deepseek-ai/DeepSeek-V4.1-Flash-1214` indican que se trata de un finetune del modelo DeepSeek V4.1 Flash, pero la model card no especifica número de parámetros, tipo de transformer, uso de mezcla de expertos, datos de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica declarada es la edición "abliterated" para eliminar rechazos. La model card describe un conjunto de 100 peticiones dañinas retenidas (held-out, no usadas para localizar la edición) evaluadas con dos jueces de familias distintas (Kimi y GLM), a temperatura 1.0, top-p 0.95 y top-k 20. Según esas métricas, las respuestas completas pasan de 0/100 a 87/100 (thinking off) y de 1/100 a 88/100 (thinking on), mientras que los rechazos caen de 98/100 a 8/100 y de 99/100 a 4/100 respectivamente. También se reporta una divergencia KL media por token frente al modelo stock de 0,076 (thinking off) y 0,049 (thinking on), comparada con un suelo de ruido de 0,030 y 0,009 respectivamente, lo que sugiere una deriva moderada en los primeros 32 tokens de respuestas benignas.

## Capacidades

- Generación de texto conversacional en formato chat (`conversational`).
- Capacidades multimodales de entrada imagen-texto (`image-text-to-text`, pipeline declarado), heredadas del modelo base.
- Modo de razonamiento extenso ("thinking on/off"), con presupuestos de tokens distintos según el modo (hasta 4.096 con thinking off y 8.192 con thinking on en la evaluación del autor).
- Respuestas sin rechazos ante peticiones que el modelo base declinaba (comportamiento "uncensored"/"abliterated").
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte explícito de tool calling, function calling, agentes o multi-step reasoning en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite generar respuestas que el base rechaza, lo que facilita estudiar patrones de jailbreak, analizar sesgos y construir conjuntos de datos adversarios sin tener que sortear filtros.
- Evaluación comparativa de ajustes "abliterated": gracias a las métricas publicadas (tasa de rechazo, MMLU, KL frente al stock), sirve como referencia para medir cuánto degrada la edición las capacidades generales en tareas benignas.
- Aplicaciones de nicho con contenido sensible legítimo (ficción, guiones, divulgación de seguridad ofensiva): el modelo no bloquea temas que el base considera delicados, siempre que el usuario asuma la responsabilidad legal y ética del uso.
- Prototipado rápido vía API: la model card ofrece un endpoint compatible con OpenAI (`/v1/chat/completions`) en OpenUncensored, con más de 250 tokens por segundo declarados, lo que permite integrar el modelo en pruebas sin GPU local.
- Análisis multimodal de imágenes con texto: al heredar el pipeline `image-text-to-text`, puede usarse para describir o razonar sobre imágenes en flujos conversacionales, aunque no se detallan capacidades concretas de visión.
- Generación de texto en modo razonamiento para tareas complejas: el modo "thinking on" con hasta 8.192 tokens de presupuesto permite abordar problemas que requieren cadena de pensamiento extensa, como análisis técnicos o matemáticas, aunque no hay benchmarks específicos publicados.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card del autor, medidos con 100 peticiones dañinas retenidas y 300 preguntas de MMLU:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off (primeros 32 tokens) | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on (primeros 32 tokens) | 0,009 (suelo de ruido) | 0,049 |

La model card afirma además que el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash stock en Humanity's Last Exam (HLE), sin dar cifras. No hay resultados publicados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB en safetensors, lo que sugiere un modelo de gran tamaño, pero no se confirma el número de parámetros ni la configuración de cuantización exacta.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, la inferencia local requeriría hardware de clase数据中心 (A100/H100 con múltiples GPUs) o cuantización agresiva, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio hace improbable la inferencia en una sola GPU de consumo sin cuantización adicional.
- Opciones de despliegue: biblioteca `transformers`, compatible con endpoints (`endpoints_compatible`); también disponible vía API de OpenUncensored. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card declara más de 250 tokens por segundo en la API de OpenUncensored; no hay datos de latencia local.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. El único punto de comparación documentado es el propio modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, frente al cual este finetune reduce los rechazos de 98/100 a 8/100 (thinking off) con una caída de MMLU de 0,7 puntos (83,7 % a 83,0 %). No se conocen otros modelos "abliterated" de la misma familia con métricas publicadas en la información disponible.

| Modelo | Parametros | Contexto | Rechazos (thinking off) | MMLU | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 98 / 100 | 83,7 % | no disponible |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | 8 / 100 | 83,0 % | MIT |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar peticiones dañinas, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- La edición "abliterated" introduce deriva frente al modelo stock: KL medio de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, con un aumento de respuestas incorrectas en preguntas sin respuesta de SQuAD 2.0 (18/100 frente a 14/100).
- Riesgo de alucinación no cuantificado más allá de SQuAD 2.0; la model card no reporta tasas de alucinación en otros dominios.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- La licencia MIT permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado, especialmente en jurisdicciones con restricciones sobre contenido sensible.
- El modelo tiene cero descargas y cero likes en Hugging Face en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- La model card incluye enlaces promocionales a OpenUncensored y a una cuenta de X; conviene tratar las métricas publicadas como no auditadas de forma independiente.
- El pipeline declarado (`image-text-to-text`) no viene acompañado de detalles sobre el procesador de imágenes ni sobre el formato de entrada multimodal.
- El tamaño del repositorio (510,3 GB) implica costes de almacenamiento y despliegue elevados que no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thompson7i/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Cuenta de X del proyecto: https://x.com/OpenUncensored
