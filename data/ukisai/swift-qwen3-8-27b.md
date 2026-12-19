# ukisai/Swift-Qwen3.8-27b

## Resumen

Swift-Qwen3.8-27B es un ajuste fino (derivado) de Qwen/Qwen3.8-27B desarrollado por UkisAI, orientado a reducir el gasto de tokens de razonamiento en modelos con modo de pensamiento. El modelo parte de la arquitectura y los pesos de Qwen3.8-27B (27B parámetros, pipeline image-text-to-text, familia qwen3_5/qwen3_8) y aplica un adaptador LoRA que penaliza los tokens marcadores de razonamiento que, según el análisis del autor, inducen sobrepensamiento durante los rollouts.

El resultado declarado por el autor es una reducción del 58,3 % en tokens de pensamiento (mediana) con una pérdida de rendimiento inferior al 1 % respecto al modelo base, lo que se traduce en una aceleración de hasta x1,95 en varias tareas. Incluye además un componente de transferencia derivado de ThinkingCap-Qwen3.6-27B de BottleCap AI.

Es relevante porque el coste dominante en inferencia de modelos con razonamiento explícito son los tokens de pensamiento; un derivado que recorta trazas de razonamiento sin degradar la precisión permite reducir latencia y coste por consulta sin cambiar de modelo base ni de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (familia qwen3_5/qwen3_8); detalles internos no disponibles |
| Parametros totales | 27B (según el nombre del modelo y el modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe un repositorio GGUF separado (ukisai/Swift-Qwen3.8-27B-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | swift-open-license-1.0 (etiqueta `license: other`, acceso con gating) |
| Formato de pesos | safetensors (librería transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.8-27B mediante LoRA, con `base_model_relation: finetune`. El enfoque de entrenamiento consiste en identificar tokens marcadores de razonamiento que, según el análisis del autor, disparan sobrepensamiento en los rollouts de razonamiento de Qwen, y penalizar su uso durante el razonamiento mediante fine-tuning. El objetivo es producir trazas de razonamiento más cortas y, según las pruebas del autor, reducir errores de sobrepensamiento.

Además del componente principal, el modelo incorpora un componente de transferencia derivado de ThinkingCap-Qwen3.6-27B de BottleCap AI. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva la capacidad multimodal del base, aunque la model card no detalla la arquitectura de visión.

## Capacidades

- Razonamiento general con modo de pensamiento eficiente en tokens (etiquetas think), con trazas de razonamiento más cortas que el modelo base.
- Generación de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento matemático y de conocimiento científico, evaluado en GPQA-Diamond, MMLU-Pro y C-Eval.
- Generación y resolución de problemas de código, evaluado en LiveCodeBench v6 (según el vídeo de demostración).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada; la evaluación en C-Eval sugiere competencia en chino.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento interno más breve que el base, lo que reduce latencia y coste por respuesta en despliegues con alto volumen de peticiones.
- Asistentes de programación en producción: al recortar las trazas de razonamiento en tareas de código (evaluadas en LiveCodeBench v6) manteniendo precisión, es adecuado para completado y revisión de código con presupuesto de tokens ajustado.
- Razonamiento científico y técnico con presupuesto limitado: en tareas tipo GPQA-Diamond el modelo mantiene puntuación (88,28 % frente a 88,38 % del base) con un 41 % menos de tokens de media, útil en pipelines de análisis documental técnico.
- Evaluación educativa y tutoría: la reducción de sobrepensamiento y de trazas redundantes produce explicaciones más directas, adecuadas para respuestas explicativas a usuarios finales.
- Procesamiento multimodal de documentos: al conservar el pipeline image-text-to-text del base, puede emplearse para extracción y razonamiento sobre imágenes y texto combinados.
- Despliegue en entornos con GPU limitada: la disponibilidad de una versión GGUF permite ejecutar el modelo cuantizado en hardware de menor capacidad que el requerido para BF16.
- Sistemas de razonamiento por lotes: la aceleración declarada de hasta x1,95 en varias tareas reduce el tiempo total de procesos batch con muchas consultas.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando Qwen3.8-27B BF16 base con el mismo base más el adaptador Swift:

| Benchmark | Base | Swift | Tokens medios base | Tokens medios Swift | Reducción media | Reducción mediana |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 88,38 % | 88,28 % | 15.014 | 8.855 | 41,0 % | 58,3 % |
| MMLU-Pro | 85,47 % | 84,95 % | 2.980 | 1.603 | 46,2 % | 28,3 % |
| C-Eval | 90,00 % | 90,62 % | 1.492 | no disponible | no disponible | no disponible |

La model card declara una pérdida de rendimiento inferior al 1 % y una aceleración de x1,95 en varias tareas. No se han publicado en la información disponible resultados de HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 55,6 GB, lo que es coherente con pesos de un modelo de 27B en precisión alta, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; existe una versión GGUF (ukisai/Swift-Qwen3.8-27B-GGUF) que permitiría cuantización para hardware de menor capacidad, sin cifras publicadas.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`) y llama.cpp/Ollama a través de la versión GGUF.
- Latencia y throughput: no disponibles; el autor declara una aceleración de x1,95 en varias tareas frente al base, sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B | 27B | No disponible | GPQA-Diamond 88,28 %; MMLU-Pro 84,95 %; C-Eval 90,62 % con menos tokens de razonamiento | swift-open-license-1.0 (gated) | Hugging Face, con versión GGUF |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | GPQA-Diamond 88,38 %; MMLU-Pro 85,47 %; C-Eval 90,00 % | No disponible en la información | Hugging Face |
| ThinkingCap-Qwen3.6-27B (BottleCap AI) | 27B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al modelo base y al modelo del que deriva el componente de transferencia; no hay datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia propietaria `swift-open-license-1.0` con acceso restringido (gated): es necesario revisar los términos antes de cualquier uso comercial; la model card remite a licencias enterprise.
- El modelo está ajustado específicamente para penalizar tokens de razonamiento; en tareas que requieran cadenas de pensamiento muy largas podría perder precisión frente al base, aunque el autor declara una pérdida inferior al 1 %.
- Riesgo de alucinación: no se publican datos específicos; al tratarse de un derivado de un modelo de razonamiento, persiste el riesgo habitual de afirmaciones incorrectas con alta confianza.
- Idiomas soportados no declarados explícitamente; la evaluación en C-Eval indica soporte de chino, pero no se detalla el resto.
- Longitud de contexto no disponible, lo que impide valorar su idoneidad para tareas de contexto largo.
- Los benchmarks publicados son del autor y se limitan a tres conjuntos (GPQA-Diamond, MMLU-Pro, C-Eval); no hay evaluación independiente ni resultados de seguridad.
- El recuento de parámetros no está verificado según la información de Hugging Face; el tamaño de 27B proviene del nombre del modelo y del base.
- No se especifican requisitos de hardware ni latencias absolutas, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Versión GGUF: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-27b/blob/main/LICENSE
- Web del autor: https://ukisai.com
- Página del producto Swift: https://ukisai.com/products/swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- ThinkingCap-Qwen3.6-27B (BottleCap AI): https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.6-27B
- Vídeo de demostración: https://huggingface.co/ukisai/Swift-Qwen3.8-27b/resolve/main/swift-speed-demo.mp4
