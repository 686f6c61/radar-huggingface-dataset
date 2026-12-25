# Sidhu2690/Who_Are_You

## Resumen
Who Are You es un modelo de clasificación de texto basado en ModernBERT-large, desarrollado por Sidhu2690, diseñado para identificar qué modelo de lenguaje de IA generó un texto determinado. Cubre 41 clases de modelos procedentes de 20 laboratorios distintos y ofrece además un veredicto separado de tipo "frontera / no frontera" (frontier / not-frontier). El modelo tiene 396 millones de parámetros y un tamaño de repositorio de 0,8 GB en formato safetensors.

El problema que resuelve es la atribución de autoría en textos generados por IA: dada una pasada de texto, devuelve el modelo concreto que probablemente la produjo, el laboratorio al que pertenece y si se trata de un modelo de frontera. Según la model card, alcanza un 72 % de precisión top-1 y un 90 % top-3 sobre 30.903 textos retenidos, y un 49,6 % top-1 en el benchmark público `name-that-llm` (frente al 24-26 % de clasificadores comunitarios).

Es relevante ahora porque la proliferación de modelos de lenguaje de distintos laboratorios hace difícil auditar el origen de contenidos sintéticos, detectar uso no autorizado de modelos o verificar afirmaciones sobre qué sistema generó un texto. La licencia MIT facilita su integración en pipelines de análisis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 396.012.719 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | answerdotai/ModernBERT-large |
| Tarea (pipeline) | text-classification |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (fine-tuning) de `answerdotai/ModernBERT-large`, un encoder transformer de la familia ModernBERT orientado a tareas de comprensión y clasificación de texto. Con 396 millones de parámetros, se emplea como clasificador de secuencias para producir etiquetas sobre 41 clases de modelos de IA y 20 clases de laboratorio, además de una salida binaria de frontera / no frontera.

La model card indica que la evaluación se realizó sobre 30.903 textos retenidos cuyos prompts nunca aparecieron en el entrenamiento, lo que sugiere un conjunto de entrenamiento construido a partir de generaciones controladas por prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un encoder de clasificación). Tampoco se especifican innovaciones técnicas adicionales más allá del uso de ModernBERT como backbone.

## Capacidades
- Clasificación de autoría: identifica el modelo de IA concreto (41 clases) que generó un texto.
- Identificación de laboratorio: asigna el texto a uno de 20 laboratorios (Anthropic, OpenAI, Google, DeepSeek, Alibaba, Zhipu, Meta, Moonshot, xAI, MiniMax, Xiaomi, Mistral, NVIDIA, Thinking Machines, entre otros).
- Veredicto de frontera: clasificación binaria frontier / not-frontier con un 85 % de precisión y un 80 % de recall según la model card.
- Detección de texto generado por IA (ai-text-detection) como etiqueta del modelo.
- Agregación por muestras: al agrupar 10 muestras de un mismo autor alcanza un 93 % de precisión.
- Calibración de confianza: 98 % de acierto cuando la confianza es ≥ 90 %.
- Soporte de inferencia mediante `text-embeddings-inference` y endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito (es un clasificador, no un generador).

## Casos de uso
- Auditoría de contenido sintético: dado un texto sospechoso, el modelo devuelve el modelo y laboratorio probables, útil para verificar afirmaciones sobre el origen de un contenido en plataformas o medios.
- Detección de uso no autorizado de modelos: integrado en un pipeline de revisión, permite marcar textos que provienen de modelos concretos y detectar incumplimientos de términos de servicio.
- Moderación y trazabilidad en foros: clasificar automáticamente publicaciones para etiquetar su origen y aplicar políticas de contenido según el modelo de procedencia.
- Verificación de autoría en entornos académicos: analizar entregas o publicaciones para estimar si el texto procede de un modelo de frontera, con la advertencia de que es una señal probabilística.
- Enriquecimiento de datasets: etiquetar grandes corpus con el modelo de origen para construir metadatos de procedencia y facilitar estudios comparativos entre modelos.
- Investigación sobre huellas de modelos: analizar diferencias estilísticas entre modelos y laboratorios, usando las salidas de 41 clases y 20 laboratorios como variables de estudio.
- Sistemas de confianza y seguridad: combinar la salida de frontera / no frontera con umbrales de confianza para priorizar revisiones humanas en contenidos de alto riesgo.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Top-1 (30.903 textos retenidos) | 72 % |
| Top-3 (30.903 textos retenidos) | 90 % |
| Top-1 con 10 muestras agrupadas | 93 % |
| Precisión con confianza ≥ 90 % | 98 % |
| Precisión frontier | 85 % |
| Recall frontier | 80 % |
| Top-1 en benchmark `name-that-llm` (540 pasajes) | 49,6 % |
| Top-3 en benchmark `name-that-llm` | 80,2 % |
| Top-1 de clasificadores comunitarios en `name-that-llm` | 24-26 % |

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 0,8-1,2 GB para los pesos (396 M de parámetros) más memoria para activaciones y batch.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras, con amplio margen.
- GPU de datacenter (A100, H100) solo necesarias para procesar grandes volúmenes en batch.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (soportado según los tags del Hub), y exportación a ONNX u otros formatos compatibles con el backbone ModernBERT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Who Are You (Sidhu2690) | 396 M | no disponible | Clasificación de autoría (41 modelos, 20 labs) | MIT | Hugging Face |
| Clasificadores comunitarios `name-that-llm` | no disponible | no disponible | Clasificación de autoría | no disponible | Benchmark público |
| ModernBERT-large (base) | ~395 M | hasta 8K tokens (según documentación del backbone) | Encoder general | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros clasificadores de autoría comparables más allá del benchmark `name-that-llm` citado en la model card.

## Limitaciones y advertencias
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- Es un clasificador probabilístico: un 72 % top-1 implica que aproximadamente uno de cada cuatro textos se clasifica incorrectamente en primera opción.
- Riesgo de falsos positivos y negativos en la detección de frontera (precisión 85 %, recall 80 %).
- La atribución puede degradarse en textos muy cortos, editados, traducidos o mezclados con contenido humano.
- No se documentan sesgos específicos, pero al entrenarse sobre generaciones de modelos concretos puede reflejar sesgos de esos modelos y de los prompts usados.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar la licencia del modelo base (ModernBERT-large, también MIT).
- No apta como prueba concluyente de autoría; debe usarse como señal complementaria.
- El modelo no genera texto ni razona; es exclusivamente un clasificador.

## Enlaces
- Hugging Face: https://huggingface.co/Sidhu2690/Who_Are_You
- Demo en navegador: https://sid2690.github.io/who-are-you/
- Repositorio GitHub (referenciado en la model card): https://github.com/Sid2690/who-are-you
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
