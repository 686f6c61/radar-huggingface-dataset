# Tohirju/uz-punctuation-restore

## Resumen

uz-punctuation-restore es un modelo de clasificación de tokens (token-classification) especializado en la restauración de puntuación para texto en tayiko (código ISO `tg`). Lo desarrolla el usuario Tohirju y se distribuye bajo licencia Apache 2.0 a través de Hugging Face, con acceso restringido que requiere aceptar condiciones en la plataforma. Su función concreta es insertar signos de puntuación en transcripciones generadas por sistemas de reconocimiento automático de voz (ASR), que habitualmente producen texto sin mayúsculas ni puntuación.

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo RoBERTa multilingüe con 278 millones de parámetros y arquitectura de atención completa, sobre el que se ha realizado un ajuste fino para la tarea de etiquetado secuencial. La innovación práctica no está en la arquitectura, sino en el pipeline de despliegue: se distribuye en formato ONNX y se ejecuta con onnxruntime, lo que permite inferencia portable en CPU y GPU sin depender de frameworks de deep learning completos.

Es relevante para equipos que construyen pipelines de ASR en lenguas de Asia Central poco representadas en los modelos comerciales. El tayiko cuenta con recursos limitados y pocos modelos especializados, de modo que una herramienta dedicada de postprocesado de puntuación cubre un hueco concreto en la cadena de transcripción a texto legible. El repositorio ocupa 1,4 GB, coherente con pesos en precisión completa o media más las exportaciones ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), ajustado para token classification |
| Parametros totales | 278 millones (heredados de xlm-roberta-base; no confirmado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-RoBERTa; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el repo incluye exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Tayiko (`tg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería onnxruntime); pesos originales del modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa base: un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y 278 millones de parámetros, preentrenado de forma multilingüe sobre corpus en un centenar de idiomas. Sobre esta base se añade una cabeza de clasificación de tokens que asigna a cada token una etiqueta de puntuación (por ejemplo, coma, punto, signo de interrogación o ausencia de signo), resolviendo la tarea como etiquetado secuencial BIO o similar.

No se dispone de información publicada sobre el volumen de datos de entrenamiento, la composición del corpus tayiko utilizado en el ajuste fino, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO, algo poco habitual en tareas de etiquetado. Tampoco se documentan innovaciones técnicas más allá de la exportación a ONNX para inferencia con onnxruntime, que es el aspecto diferencial del artefacto distribuido.

## Capacidades

- Restauración de puntuación en texto tayiko: inserta comas, puntos, signos de interrogación y exclamación en secuencias sin puntuar.
- Postprocesado de salidas ASR: pensado explícitamente para transcripciones automáticas (tag `asr-postprocessing`).
- Clasificación de tokens a nivel de token, no generación de texto libre.
- Ejecución mediante onnxruntime, con compatibilidad con entornos CPU y GPU sin PyTorch.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino está orientado al tayiko.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión ni audio; el modelo opera únicamente sobre texto.

## Casos de uso

- Postprocesado de transcripciones ASR en tayiko: tras un sistema de reconocimiento de voz, el modelo recibe la secuencia de tokens sin puntuar y devuelve la misma secuencia con signos insertados, mejorando la legibilidad de subtítulos y actas.
- Generación de subtítulos para vídeo y audio: integrado al final de un pipeline ASR, permite producir ficheros de subtítulos con puntuación correcta para plataformas de difusión en tayiko.
- Archivo y digitalización de entrevistas orales: transcripciones de historia oral o entrevistas periodísticas en tayiko se vuelven más fáciles de revisar y citar cuando llevan puntuación restaurada.
- Preprocesado para traducción automática: un texto puntuado se segmenta mejor en frases, lo que mejora la calidad de sistemas de traducción tayiko a otras lenguas.
- Atención al cliente basada en voz: en centros de contacto que operan en tayiko, la transcripción puntuada facilita el análisis posterior y la búsqueda en registros de llamadas.
- Investigación lingüística de corpus: permite normalizar corpus orales transcritos y aplicarles análisis sintáctico o métricas de legibilidad que requieren límites de frase.
- Despliegue en entornos sin GPU: al distribuirse en ONNX y ejecutarse con onnxruntime, puede correr en servidores modestos o en el borde de la red dentro de un pipeline de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en fp32 para los 278 millones de parámetros; en torno a 550 MB si se aplica cuantización a int8, aunque el repositorio no documenta variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una NVIDIA T4, L4 o RTX 3060 es más que suficiente. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3050 en adelante).
- Opciones de despliegue: onnxruntime (vía principal, indicada por la librería del repo), y potencialmente servidores compatibles con ONNX como Triton Inference Server u ONNX Runtime Server. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un encoder de clasificación.
- Latencia y throughput estimados: no disponibles. Para un encoder de este tamaño en CPU moderna se espera un procesado de secuencias de 512 tokens en decenas de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/uz-punctuation-restore | 278 M (base XLM-R) | 512 tokens (estándar del base) | Restauración de puntuación en tayiko | Apache 2.0 | Hugging Face, acceso restringido |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Representaciones multilingües; requiere ajuste fino para puntuación | MIT | Hugging Face, abierto |
| Modelos de restauración de puntuación multilingües (familia oliverguhr/fullstop-punctuation-multilang-large) | ~560 M (XLM-R large) | 512 tokens | Restauración de puntuación multilingüe | MIT (según variante) | Hugging Face, abierto |

La comparación directa con alternativas específicas para tayiko no está disponible, dado que el ecosistema de modelos para esta lengua es muy reducido.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de la descarga, lo que complica la automatización en CI/CD.
- Ámbito lingüístico estrecho: aunque el modelo base es multilingüe, el ajuste está orientado al tayiko; su uso en otras lenguas de Asia Central (uzbeko, persa) no está validado y el identificador del modelo puede inducir a confusión.
- Riesgo de alucinación estructural: al ser un clasificador de tokens, puede insertar puntuación incorrecta en secuencias ambiguas o con ruido de ASR, alterando el sentido de una frase.
- Límite de contexto de 512 tokens: textos más largos deben dividirse en fragmentos, con posible pérdida de coherencia en los límites.
- Sin datos publicados de evaluación: no hay métricas de precisión, recall ni F1 que permitan estimar su calidad frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso restringido y las obligaciones de atribución del modelo base.
- Repositorio de 1,4 GB: el tamaño incluye varias exportaciones y puede ser excesivo para despliegues con almacenamiento limitado.
- Sin mantenimiento documentado ni comunidad: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/uz-punctuation-restore
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
