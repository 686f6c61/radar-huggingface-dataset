# ZurichNLP/sensidiff-xlm-r-base

## Resumen

SensiDiff XLM-R Base es un modelo encoder basado en XLM-RoBERTa que predice una puntuación de diferencia (difference score) para cada token de un par de textos. Lo desarrolla el grupo ZurichNLP (Jannis Vamvas, Michelle Wastl y Rico Sennrich) y se presenta en el artículo "SensiDiff: Distilling Structured Text Comparison into Encoder Models" (arXiv 2612.05725). El modelo resuelve el problema de comparar dos textos de forma granular: en lugar de generar una paráfrasis o una explicación, asigna a cada token del segundo texto un valor entre 0 y 1 que indica cuánta "diferencia semántica" aporta ese token respecto al primero.

La relevancia práctica está en tareas de evaluación y control de calidad de traducciones, post-edición, detección de cambios entre versiones de documentos y alineación semántica multilingüe, donde se necesita una señal token a token barata y rápida en lugar de una generación completa con un LLM. Al ser un encoder de 277 millones de parámetros, la inferencia es muy económica comparada con modelos generativos.

El modelo se entrena destilando anotaciones producidas por un LLM grande (GPT 5.6 Terra) sobre pares del corpus Wikimatrix, y se publica con licencia MIT. Es un modelo de clasificación de tokens (token classification), no un modelo generativo: no produce texto, sino logits por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para token classification |
| Parámetros totales | 277.453.825 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de XLM-R base, 512 tokens por convención, no confirmado en la información) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16; cuantización no documentada) |
| Idiomas soportados | no disponible (XLM-R base es multilingüe, pero la model card no detalla idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer multilingüe, y se ajusta como modelo de clasificación de tokens con una única etiqueta de salida por token (puntuación de diferencia). La entrada es un par de textos concatenados con el separador de XLM-R; la salida son logits que, tras aplicar sigmoid, dan una puntuación entre 0 y 1 por token del segundo texto. El modelo solo etiqueta el segundo texto del par; para obtener puntuaciones del primero hay que hacer una segunda pasada intercambiando los textos.

El entrenamiento se basa en destilación: se anotaron pares de Wikimatrix (dataset ZurichNLP/sensidiff-wikimatrix) con GPT 5.6 Terra, y el encoder aprende a reproducir esas anotaciones token a token. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un encoder de clasificación). La innovación principal es precisamente el enfoque SensiDiff: destilar una comparación estructurada de textos en un encoder pequeño y rápido, en lugar de depender de un LLM generativo en tiempo de inferencia.

## Capacidades

- Predicción de puntuaciones de diferencia token a token para el segundo texto de un par.
- Comparación semántica multilingüe (heredada de XLM-R base, aunque los idiomas no se detallan).
- Detección de divergencias léxicas y semánticas entre dos textos alineados.
- Útil como señal auxiliar para evaluación de traducciones y post-edición.
- No soporta tool calling ni function calling (es un encoder de clasificación).
- No soporta agentes ni razonamiento multi-paso.
- No genera texto, no tiene modo thinking, visión ni audio.
- Requiere dos pasadas para obtener puntuaciones de ambos textos de un par.

## Casos de uso

- Evaluación de traducciones automáticas: comparar la hipótesis con la referencia y obtener qué tokens de la hipótesis se desvían semánticamente, como señal de calidad a nivel de token.
- Post-edición asistida: resaltar en la traducción los tokens con mayor puntuación de diferencia para que el revisor humano se centre en ellos.
- Detección de cambios entre versiones de documentos: comparar dos revisiones de un texto y localizar los tokens que introducen diferencias semánticas.
- Control de calidad en localización: verificar que una traducción mantiene el contenido de origen token a token antes de publicar.
- Alineación semántica multilingüe: usar las puntuaciones para estudiar correspondencias entre pares de lenguas en corpus paralelos.
- Filtrado de datos paralelos: descartar o marcar pares de Wikimatrix con diferencias semánticas altas antes de usarlos para entrenar modelos de traducción.
- Investigación en evaluación de métricas: usar SensiDiff como componente de métricas de evaluación más finas que BLEU o chrF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1 GB en fp32 (277 M de parámetros) y aproximadamente 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas son suficientes.
- Cabe en cualquier GPU consumer y en CPU para lotes pequeños.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), ONNX Runtime, TGI (con soporte de token classification), vLLM no aplica de forma nativa a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SensiDiff XLM-R Base | 277 M | no disponible | Diferencia token a token | MIT | Hugging Face |
| sensidiff-base | no disponible | no disponible | Diferencia token a token | no disponible | Hugging Face |
| sensidiff-small | no disponible | no disponible | Diferencia token a token | no disponible | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 | Encoder multilingüe general | MIT | Hugging Face |

Los modelos sensidiff-small y sensidiff-base son las alternativas directas del mismo autor; no se dispone de sus especificaciones en la información proporcionada. XLM-R base es el punto de partida y sirve como referencia de tamaño y arquitectura, pero no realiza la tarea de comparación.

## Limitaciones y advertencias

- Solo etiqueta el segundo texto del par; para el primero se necesita una segunda pasada con los textos intercambiados.
- Es un encoder de clasificación: no genera explicaciones ni texto, solo puntuaciones numéricas.
- Riesgo de sesgo heredado de XLM-R base y de las anotaciones del LLM utilizado (GPT 5.6 Terra), que pueden reflejar sesgos del anotador.
- Riesgo de alucinación no aplica en el sentido generativo, pero las puntuaciones pueden ser poco fiables en dominios o idiomas poco representados en Wikimatrix.
- La longitud de contexto no está documentada; se asume la de XLM-R base, pero no se confirma.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento y del modelo base.
- Para producción, validar las puntuaciones en el dominio objetivo antes de usarlas como señal automática de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ZurichNLP/sensidiff-xlm-r-base
- Dataset: https://huggingface.co/datasets/ZurichNLP/sensidiff-wikimatrix
- Modelo relacionado sensidiff-small: https://huggingface.co/ZurichNLP/sensidiff-small
- Modelo relacionado sensidiff-base: https://huggingface.co/ZurichNLP/sensidiff-base
- Artículo: https://arxiv.org/abs/2612.05725
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
