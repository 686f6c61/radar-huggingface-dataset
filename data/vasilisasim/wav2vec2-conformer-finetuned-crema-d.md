# VasilisAsim/wav2vec2-conformer-finetuned-CREMA-D

## Resumen

`VasilisAsim/wav2vec2-conformer-finetuned-CREMA-D` es un modelo de clasificación de audio publicado en Hugging Face por el usuario VasilisAsim. Se basa en la arquitectura wav2vec2-conformer y, por el nombre del identificador, apunta a un ajuste fino sobre el corpus CREMA-D (Crowd-Sourced Emotional Multimodal Actors Dataset), un conjunto de audio etiquetado con emociones. El pipeline declarado en el Hub es `audio-classification` y la librería es `transformers`.

El repositorio contiene 618.872.198 parámetros según los metadatos del Hub y ocupa 5,0 GB, lo que sugiere pesos en precisión completa o mixta (aproximadamente 2,4 GB en fp16 para 619 M de parámetros, más ficheros adicionales). El modelo está etiquetado como compatible con endpoints de inferencia (`endpoints_compatible`) y almacena los pesos en formato safetensors.

La relevancia práctica es limitada pero concreta: se trata de un checkpoint pequeño, de uso investigador, con 21 descargas y 0 likes en el momento de la consulta. La model card está generada automáticamente y no aporta información sobre entrenamiento, licencia, idiomas ni resultados de evaluación, por lo que cualquier uso en producción exige verificación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-conformer (tag del Hub) |
| Parametros totales | 618.872.198 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana definida por la arquitectura conformer, no documentada en la ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | audio-classification |
| Libreria | transformers |
| Descargas / likes | 21 / 0 |

## Arquitectura y entrenamiento

La arquitectura declarada es wav2vec2-conformer, una variante que sustituye parte de los bloques de atención de wav2vec2 2.0 por módulos conformer (atención más convolución), lo que mejora la captura de dependencias locales en la señal de audio. El modelo base de esta familia proviene del trabajo de Baevski et al. (arXiv:1910.09700), citado en los tags del repositorio.

No hay información en la model card sobre datos de entrenamiento, número de tokens, composición del corpus, procedimiento de ajuste fino, hiperparámetros ni técnicas de regularización. Tampoco se documenta si el ajuste fino se realizó con el corpus completo de CREMA-D ni qué cabecera de clasificación se añadió. El recuento de 619 M de parámetros es coherente con la parte codificadora de un wav2vec2-conformer grande más una cabeza de clasificación, aunque no puede confirmarse la configuración exacta.

## Capacidades

- Clasificación de clips de audio en categorías, según el pipeline `audio-classification`.
- Extracción de representaciones acústicas propias de la familia wav2vec2-conformer.
- Integración con la librería `transformers` y con los endpoints de inferencia del Hub (`endpoints_compatible`).
- No se declara soporte de generación de texto, tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.
- No se declaran capacidades multilingües ni se especifican idiomas.
- No hay información sobre modos especiales (thinking, streaming, etc.).

## Casos de uso

- Clasificación de emociones en voz: si el ajuste fino se hizo sobre CREMA-D, el modelo puede asignar etiquetas emocionales a fragmentos cortos de audio de actores, útil para prototipos de análisis de locución.
- Investigación en reconocimiento de emociones: como punto de partida para comparar arquitecturas conformer frente a wav2vec2 estándar en tareas paralingüísticas.
- Análisis de calidad de locución o doblaje: clasificar segmentos de audio de estudio para detectar tomas con emoción concreta en flujos de revisión.
- Extracción de características acústicas para modelos posteriores: usar las representaciones del codificador como entrada a un clasificador ligero propio.
- Evaluación de datasets: comprobar de forma automática si un lote de clips cumple con la distribución de etiquetas esperada en un corpus de prueba.
- Demostraciones y prototipos con el pipeline de audio de `transformers`: validar la tubería de inferencia en un servidor con GPU antes de sustituir el modelo por uno más nuevo.

En todos los casos, el uso realista queda condicionado a que el usuario verifique el mapeo de etiquetas y la calidad del ajuste fino, datos que la model card no proporciona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,3-1,5 GB para 619 M de parámetros, más el overhead de activaciones (variable según la duración del clip). En fp32, aproximadamente 2,5-3 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM, como RTX 3060, RTX 4070 o RTX 4090; en datacenter, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de gama media con 6-8 GB de VRAM para clips de audio cortos.
- Opciones de despliegue: `transformers` con `pipeline("audio-classification")`, `torchserve`, o los endpoints de inferencia del Hub dado el tag `endpoints_compatible`. No hay confirmación de soporte en vLLM, Ollama, llama.cpp ni TGI, ya que no es un modelo de texto con pesos GGUF.
- Latencia y throughput estimados: no disponibles. No hay datos publicados sobre clips por segundo ni sobre duración máxima de audio admitida.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VasilisAsim/wav2vec2-conformer-finetuned-CREMA-D | 618,9 M | audio-classification | no disponible | no disponible | Hub (21 descargas) |
| wav2vec2-base finetuned en CREMA-D (checkpoints comunitarios) | ~95 M | audio-classification | no disponible | varía | Hub |
| HuBERT large finetuned en emociones | ~317 M | audio-classification | no disponible | varía | Hub |
| Whisper large-v3 (para referencia de tamaño en audio) | 1.550 M | transcripción | 30 s por ventana | MIT | Hub |

La comparación cuantitativa de rendimiento no es posible porque no hay métricas publicadas para este checkpoint ni enlaces a evaluaciones.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta entrenamiento, evaluación ni procedencia exacta del ajuste fino.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor o verificar si el corpus CREMA-D impone restricciones propias (CREMA-D se publicó con fines de investigación, aunque la licencia concreta debe verificarse).
- Sesgos desconocidos: no hay información sobre la demografía de los actores de CREMA-D incorporada en la ficha.
- Riesgo de alucinación no aplicable en sentido textual, pero sí riesgo de clasificaciones erróneas fuera de la distribución de emociones del corpus de entrenamiento.
- Sin datos sobre idiomas ni sobre robustez frente a ruido, acentos o audio telefónico.
- Sin información sobre el mapeo de etiquetas de salida ni el formato exacto de la cabecera de clasificación.
- Número reducido de descargas y likes; no hay evidencia de uso en producción ni de validación por terceros.
- No hay información sobre la duración máxima de audio aceptada por la arquitectura en este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/VasilisAsim/wav2vec2-conformer-finetuned-CREMA-D
- Paper citado en los tags (wav2vec 2.0): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML (enlazada en la plantilla de la model card): https://mlco2.github.io/impact
- Corpus CREMA-D (referencia del identificador del modelo): no se ha encontrado enlace en la informacion proporcionada
