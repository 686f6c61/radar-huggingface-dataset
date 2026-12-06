# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1

## Resumen

El modelo identificado como `wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador, se trata de un derivado de Gemma 3 27B en su variante instruction-tuned (`gemma-3-27b-it`), probablemente adaptado mediante técnicas de ajuste supervisado sobre conjuntos de datos de dominio legal (`legal`), con posible uso de mecanismos de weighting o filtrado (`lwf`, `kw1`) y del corpus OASST1 (`oasst1`) para preservar capacidades conversacionales. El autor no ha documentado la receta de entrenamiento ni los hiperparámetros.

La relevancia de esta ficha es limitada por la escasez de información publicada: la model card es la plantilla automática de Hugging Face, sin datos sobre licencia, idiomas, composición del dataset ni resultados de evaluación. El repositorio pesa 0,9 GB, un tamaño incompatible con un modelo de 27 000 millones de parámetros en precisión completa o bf16 (que rondaría los 54 GB), lo que sugiere que contiene únicamente adaptadores LoRA, pesos parciales o una cuantización agresiva, o bien que la subida quedó incompleta.

Por tanto, esta ficha describe el modelo a partir de la información estructural disponible (identificador, etiquetas, tamaño del repositorio y herencia presumible de Gemma 3) y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier uso en producción requiere verificar primero la integridad de los pesos y la licencia aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 27B; no confirmada en la model card) |
| Parametros totales | 27 000 millones (por el identificador `gemma-3-27b-it`; no confirmado) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (Gemma 3 27B base soporta hasta 128 000 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (el repositorio de 0,9 GB sugiere pesos parciales, adaptadores o cuantización extrema; sin confirmar) |
| Idiomas soportados | no disponible (Gemma 3 base es multilingüe con más de 140 idiomas; no confirmado para este ajuste) |
| Licencia | no disponible (la model card no la declara; la licencia de Gemma 3 base es Gemma Terms of Use) |
| Formato de pesos | safetensors (según las etiquetas del repositorio) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura concreta de este ajuste. El identificador remite a Gemma 3 27B instruction-tuned, un transformer decoder-only de Google DeepMind con atención por ventanas deslizantes y atención global intercalada, aunque el autor no confirma esta base ni documenta modificaciones estructurales.

Respecto al entrenamiento, la model card no incluye número de tokens, composición del dataset, uso de RLHF/DPO ni hiperparámetros. Los sufijos del identificador (`katcher-legal`, `lwf`, `oasst1`, `kw1`) sugieren un ajuste supervisado con mezcla de datos legales y del corpus OASST1, posiblemente con alguna estrategia de ponderación de pérdidas, pero se trata de una inferencia a partir del nombre y no de un dato documentado. No hay información sobre precisión de entrenamiento, hardware ni duración.

## Capacidades

- Generación de texto y razonamiento general: capacidades presumiblemente heredadas de Gemma 3 27B IT, no verificadas en este ajuste.
- Dominio legal: el identificador sugiere especialización en texto jurídico, sin documentación sobre qué jurisdicción, idioma o tipo de documento.
- Conversación multi-turno: la inclusión de `oasst1` apunta a preservar comportamiento conversacional, no confirmado.
- Tool calling / function calling: no disponible para este ajuste (Gemma 3 IT base lo soporta).
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible para este ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia en redacción jurídica: borradores de contratos, cláusulas y escritos, aprovechando la presumible especialización legal del ajuste. Requiere validación humana obligatoria por la ausencia de evaluación publicada.
- Resumen de documentación legal: condensar contratos o expedientes largos, siempre que se confirme la ventana de contexto efectiva del ajuste.
- Clasificación y extracción de entidades en textos jurídicos: identificar partes, fechas, obligaciones y cláusulas en un pipeline de procesamiento documental.
- Generación de preguntas y respuestas sobre normativa: construcción de bases de conocimiento o asistentes internos para despachos, con revisión por expertos.
- Ajuste adicional sobre corpus propietario: al ser un derivado de un modelo abierto, puede servir como punto de partida para un segundo fine-tuning con datos internos de una organización.
- Investigación sobre especialización de dominio: comparar el comportamiento del ajuste frente a Gemma 3 27B IT original para estudiar el efecto del fine-tuning legal sobre retención de capacidades generales.
- Prototipado de asistentes conversacionales en el ámbito legal: si se confirma que conserva la calidad conversacional de OASST1, podría emplearse en demos internas con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este ajuste concreto. Como referencia, un modelo de 27 000 millones de parámetros en bf16 requiere aproximadamente 54 GB de VRAM; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB.
- GPU recomendadas (para la base de 27B): A100 80 GB, H100 80 GB o 2× A100 40 GB para precisión completa; una RTX 4090 de 24 GB solo es viable con cuantización de 4 u 8 bits.
- Cabe en GPU de consumo: probablemente sí con cuantización de 4 bits en GPUs de 24 GB (RTX 3090, 4090) o de 16 GB con cuantización más agresiva, siempre que los pesos del repositorio estén completos.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para la base Gemma 3; para este ajuste habría que verificar primero el formato real de los pesos (0,9 GB sugiere que no son pesos completos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1 | 27 000 M (presumible) | no disponible | no disponible | Hugging Face, repo de 0,9 GB |
| google/gemma-3-27b-it | 27 000 M | 128 000 tokens | Gemma Terms of Use | Hugging Face, pesos completos |
| Qwen2.5-32B-Instruct | 32 500 M | 32 768 tokens (128 000 con RoPE scaling) | Apache 2.0 | Hugging Face, pesos completos |
| Mistral-Small-24B-Instruct | 24 000 M | 32 768 tokens (128 000 en variantes posteriores) | Apache 2.0 | Hugging Face, pesos completos |

La comparación de rendimiento con estos modelos no es posible porque el ajuste no publica evaluaciones. Frente a ellos, la principal diferencia es la falta de documentación y la incertidumbre sobre la integridad de los pesos.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre sesgos, datos de entrenamiento, evaluación ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial sin verificar la licencia aplicable, que probablemente herede las Gemma Terms of Use.
- Riesgo de alucinación elevado en dominio legal: sin evaluación publicada, no hay garantía de precisión en citas normativas o jurisprudencia.
- Tamaño del repositorio anómalo: 0,9 GB es incompatible con pesos completos de 27B, lo que sugiere adaptadores, pesos parciales o una subida incompleta; verificar antes de usar.
- Sin datos de evaluación: imposible comparar con la base Gemma 3 27B IT ni con alternativas.
- Idiomas y contexto no confirmados: no se puede asumir el multilingüismo ni la ventana de 128 000 tokens de la base.
- Sin soporte documentado del autor: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de mantenimiento o corrección de errores.
- Uso en producción desaconsejado sin una evaluación interna previa sobre el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw1
- Paper de Gemma 3 (base presumible): https://arxiv.org/abs/2503.19786
- Modelo base Gemma 3 27B IT: https://huggingface.co/google/gemma-3-27b-it
- Documentación de Gemma 3 en Google AI: https://ai.google.dev/gemma/docs/core
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
