# ukisai/Swift-Inkling-2-Mini-MLX-bf16

## Resumen

Swift Inkling 2 Mini es un modelo multimodal de tipo image-text-to-text derivado de Inkling 2 Mini (desarrollado originalmente por Thinking Machines y adaptado por UkisAI). Su propuesta central es la eficiencia en razonamiento: reduce el consumo de tokens de pensamiento en un 58,6% respecto al modelo base manteniendo una pérdida de rendimiento inferior al 1%, lo que se traduce en aceleraciones de hasta 2,4x en varias tareas. El modelo aborda el problema del "sobrepensamiento patológico" (bucles de razonamiento sin salida) penalizando los tokens asociados a ese comportamiento sin recompensar directamente la brevedad.

Esta ficha corresponde concretamente a la variante MLX en BF16 (pesos no-expertos en BF16), empaquetada para ejecución nativa en Apple Silicon mediante la librería MLX. Cuenta con 26.388.559.360 parámetros totales (aproximadamente 26,4 mil millones), lo que lo sitúa en la gama media-alta de modelos densos, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual del modelo reside en su enfoque de destilación on-policy contextual para comprimir trazas de razonamiento, un área de creciente interés para reducir costes de inferencia en modelos con modo de pensamiento. El repositorio ocupa 55 GB y está etiquetado como cuantización de 4 bits en los tags, aunque los pesos no-expertos se almacenan en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.388.559.360 (~26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos no-expertos); tag de 4 bits; variantes GGUF y GSQ-RCO disponibles en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), bf16 |

## Arquitectura y entrenamiento

El modelo es un derivado de Inkling 2 Mini con pipeline image-text-to-text, lo que implica capacidades multimodales de entrada (imagen y texto). La model card no detalla la arquitectura interna (número de capas, mecanismo de atención, si emplea atención lineal o híbrida), por lo que estos datos se consideran no disponibles. Esta variante concreta está empaquetada en formato MLX nativo con pesos no-expertos en BF16, optimizada para Apple Silicon.

El entrenamiento se basa en identificar los tokens vinculados al sobrepensamiento patológico y penalizarlos sin recompensar directamente la brevedad del razonamiento. Con esa premisa se entrenó un modelo que posteriormente se usó como profesor para una destilación on-policy contextual, logrando trazas de razonamiento comprimidas manteniendo la precisión. La evaluación reportada usa los mismos protocolos guardados para ambos modelos y promedia cinco semillas (0-4) por modelo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento comprimido (etiquetas think), con trazas más cortas que el modelo base.
- Procesamiento de imagen y texto (image-text-to-text), orientado a tareas multimodales de conversación.
- Razonamiento de múltiples pasos con menor incidencia de bucles de razonamiento sin salida.
- Capacidad conversacional multi-turno.
- Razonamiento sobre código (la demo usa un prompt de LiveCodeBench v6).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento sobre código en producción: el modelo puede resolver problemas de programación con trazas de pensamiento más cortas, reduciendo latencia y coste de tokens en pipelines de generación y revisión de código; la demo oficial emplea un problema de LiveCodeBench v6.
- Asistentes conversacionales multimodales: al aceptar imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas, diagramas o documentos escaneados junto con preguntas.
- Agentes con razonamiento de múltiples pasos: la reducción de bucles de sobrepensamiento disminuye el riesgo de que un agente quede atrapado en ciclos de razonamiento, algo crítico en flujos automatizados con límite de tokens.
- Despliegue local en Apple Silicon: al estar en formato MLX BF16, es adecuado para prototipado e inferencia en equipos Mac con memoria unificada amplia, sin depender de GPUs dedicadas.
- Evaluación comparativa de eficiencia de razonamiento: útil para investigadores que estudian compresión de trazas de pensamiento y destilación on-policy, comparando contra el modelo base con protocolos idénticos.
- Aplicaciones sensibles al coste por token: en escenarios de alto volumen donde el gasto en tokens de razonamiento domina el coste, la reducción del 58,6% en tokens de pensamiento y la aceleración de hasta 2,4x resultan directamente ventajosas.
- Tareas de razonamiento general: gracias a su rendimiento cercano al base (pérdida inferior al 1%), puede sustituir al modelo original en benchmarks de razonamiento general sin recalibrar los flujos existentes.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini (Base) y Swift Inkling 2 Mini (Swift) con columnas de score, tokens medios, reducción de tokens y mediana de tokens, organizada por categorías (la sección visible comienza con "General reasoning"). Los valores numéricos concretos de esa tabla no están disponibles en la información extraída.

Datos cualitativos reportados por el autor:

| Metrica | Base | Swift | Cambio |
|---|---|---|---|
| Tokens de pensamiento | referencia | -58,6% | reducción |
| Rendimiento | referencia | <1% de pérdida | mantenido |
| Velocidad en varias tareas | referencia | hasta 2,4x | aceleración |

No se han publicado en la información disponible los valores absolutos de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: con 26,4 mil millones de parámetros, en BF16 se requieren aproximadamente 53 GB solo para pesos, más overhead de activaciones y KV cache; el repositorio ocupa 55 GB.
- GPU recomendadas: no disponible en la información proporcionada; el formato MLX está orientado a Apple Silicon (memoria unificada), no a CUDA.
- Cabe en consumer GPU: en BF16 no cabe en GPUs de consumo convencionales (24 GB o menos). Para GPUs de consumo sería necesario recurrir a las variantes cuantizadas (GGUF de 4 bits, GSQ-RCO) en repositorios separados.
- Opciones de despliegue: MLX (librería nativa de este repositorio); para otras plataformas existen variantes GGUF (compatible con llama.cpp/Ollama) y GSQ-RCO.
- Latencia y throughput: no disponibles de forma numérica; el autor reporta aceleraciones de hasta 2,4x frente al modelo base en varias tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini (este) | ~26,4 mil M | no disponible | Razonamiento comprimido, multimodal | Apache 2.0 | MLX BF16, safetensors, GGUF, GSQ-RCO |
| Inkling 2 Mini (base) | no disponible | no disponible | Razonamiento estándar, multimodal | no disponible | Safetensors, GGUF |
| Otros modelos de ~26B densos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base Inkling 2 Mini, del que se diferencia por la reducción del 58,6% en tokens de pensamiento con pérdida inferior al 1%. No se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un derivado de otro modelo, hereda los sesgos del base, no documentados aquí.
- Riesgo de alucinación: no cuantificado; la compresión de trazas de razonamiento podría afectar a la robustez en tareas que requieren cadenas de pensamiento muy largas, aunque el autor reporta pérdida inferior al 1%.
- Idiomas soportados: no documentados, lo que impide garantizar calidad multilingüe.
- Longitud de contexto: no disponible, factor crítico para planificar despliegues con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar el archivo LICENSE del repositorio y las condiciones del modelo base original.
- Formato: esta variante es específica de MLX y Apple Silicon; en otras plataformas requiere las variantes GGUF o GSQ-RCO, con posible pérdida de calidad por cuantización.
- Madurez: repositorio con 61 descargas y 0 likes, actualizado en diciembre de 2026; ecosistema y validación comunitaria limitados.
- La model card no especifica tool calling ni soporte de agentes, por lo que no debe asumirse en producción sin verificación empírica.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Variante GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Variante GSQ-RCO: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Sitio web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-bf16/blob/main/LICENSE
