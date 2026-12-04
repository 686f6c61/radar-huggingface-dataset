# quacklater/ModernBookNLP-CoreML

## Resumen

ModernBookNLP-CoreML es una conversión a Core ML del modelo de atribución de citas (quotation attribution) incluido en ModernBookNLP, un encoder ModernBERT-large afinado para determinar qué personaje pronuncia cada cita en textos de ficción. Lo desarrolla el usuario quacklater a partir del trabajo de gasmichel sobre el checkpoint base de Answer.AI y LightOn, y su propósito es llevar la atribución de hablantes a inferencia local en iPhone y iPad aprovechando la Neural Engine.

El modelo resuelve un problema concreto del procesamiento de narrativa: identificar el hablante de cada diálogo en una novela, tarea que requiere resolver referencias a larga distancia entre la cita y las menciones de personajes. Para ello emplea una ventana fija de 2.560 tokens, suficiente para cubrir pasajes extensos de diálogo y narración circundante.

La relevancia actual reside en su formato: un paquete Core ML con pesos paletizados a 6 bits y float16 que se ejecuta casi por completo en la Neural Engine de dispositivos iOS 18 o superiores, con una fidelidad del 98,2% respecto al modelo original en PyTorch. El repositorio ocupa 0,3 GB y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT-large (conversión Core ML) |
| Parámetros totales | no disponible (ModernBERT-large como base; el repo ocupa 0,3 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.560 tokens (ventana fija) |
| Tipos de cuantización | Paletización a 6 bits (k-means, agrupada por 16 canales), float16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.mlpackage` (Core ML), `speaker-head.bin` (float16 little-endian), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large convertido a Core ML. La entrada son `input_ids` y `attention_mask` (int32, forma 1×2560, pad id 50283) y la salida es un tensor `hidden` de forma 1×2560×1024. El encoder se ejecuta casi por completo en la Neural Engine. Un detalle técnico relevante es que las máscaras de atención usan -1e4 en lugar del mínimo de float32, de modo que las filas de padding en float16 permanecen finitas.

La atribución de hablante se realiza con una cabeza de puntuación separada, `speaker-head.bin`, en float16 y little-endian. La puntuación de un par (cita, mención) se calcula como W3 · GELU(W0 · [h(q_start), h(q_end), h(m_start), h(m_end)] + b0) + b3, donde W0 es de 2048×4096 con batch norm plegada, b0 de 2048, W3 de 2048 y b3 de 1. El tokenizador es el de ModernBERT sin modificaciones. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Atribución de citas: identifica qué personaje pronuncia cada cita en textos de ficción.
- Atribución de hablantes (speaker attribution) dentro del pipeline de BookNLP.
- Procesamiento de ventanas de hasta 2.560 tokens, adecuado para pasajes largos de diálogo y narración.
- Inferencia en dispositivo (on-device) en iPhone y iPad con iOS 18 o superior.
- Ejecución acelerada por la Neural Engine mediante Core ML.
- Tokenización compatible con ModernBERT a través de `tokenizer.json`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis literario automatizado: procesar novelas de dominio público y extraer qué personaje habla en cada diálogo, usando la ventana de 2.560 tokens para cubrir pasajes extensos de conversación.
- Aplicaciones de lectura en iOS: integrar el `.mlpackage` en una app de iPhone o iPad que resalte automáticamente al hablante de cada cita mientras el usuario lee, con inferencia local sin conexión.
- Investigación en narratología: alimentar corpus de ficción y obtener estadísticas de distribución de diálogo por personaje, apoyándose en la fidelidad del 98,2% respecto al modelo PyTorch.
- Preparación de audiolibros: asignar voces distintas a cada personaje detectando el hablante de cada cita antes de la síntesis de voz.
- Herramientas de accesibilidad: aplicaciones que indiquen visualmente quién habla en un texto literario para lectores con dificultades de seguimiento de diálogos.
- Procesamiento de privacidad sensible: analizar manuscritos o textos no publicados en el propio dispositivo, sin enviar el contenido a servidores externos.
- Integración en pipelines de BookNLP: sustituir el modelo PyTorch por la versión Core ML en flujos existentes que ya usan la cabeza de atribución.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Acuerdo con el modelo PyTorch original (4 novelas PDNC, 4.526 citas) | 98,2% |
| Precisión de hablante correcto (Core ML) | 75,3% |
| Precisión de hablante correcto (PyTorch original) | 75,1% |

Las cifras proceden de la evaluación del autor sobre cuatro novelas del corpus PDNC. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Diseñado para ejecución en dispositivo: iPhone y iPad con iOS 18 o superior.
- Aceleración mediante la Neural Engine; el encoder se ejecuta casi por completo en ella.
- El repositorio completo ocupa 0,3 GB, por lo que el modelo cabe holgadamente en la memoria de dispositivos móviles modernos.
- Formato de despliegue: Core ML (`.mlpackage`), integrable en apps iOS mediante Core ML o Vision.
- No se documentan requisitos de VRAM para GPU de escritorio, latencia ni throughput en la información disponible.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato Core ML está orientado a Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBookNLP-CoreML | no disponible (base ModernBERT-large) | 2.560 tokens | Atribución de citas y hablantes | MIT | Hugging Face, formato Core ML |
| ModernBookNLP (gasmichel) | no disponible (base ModernBERT-large) | no disponible | Atribución de citas y hablantes | MIT | Hugging Face, PyTorch |
| ModernBERT-large (Answer.AI/LightOn) | no disponible | no disponible | Encoder general | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de benchmarks comparativos con otras alternativas de atribución de hablantes en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto fija de 2.560 tokens: las citas o menciones fuera de esa ventana no se consideran.
- Precisión de hablante del 75,3%: aproximadamente una de cada cuatro citas puede atribuirse incorrectamente, por lo que no es adecuado para uso sin revisión en contextos críticos.
- El modelo está especializado en ficción y atribución de citas; no es un modelo generativo ni sirve para tareas generales de NLP.
- No se documentan los idiomas soportados; la evaluación se realizó sobre novelas del corpus PDNC, de dominio público en inglés.
- Riesgo de sesgos derivado de los datos de entrenamiento del modelo base, no documentados en la información disponible.
- Dependencia de la plataforma: el `.mlpackage` requiere Core ML e iOS 18 o superior; no es portable a otros entornos sin reconversión.
- La licencia MIT del modelo base y de la conversión no exime de cumplir las licencias de ModernBERT (Apache-2.0) y BookNLP (MIT) para los componentes correspondientes.
- El modelo tiene 15 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quacklater/ModernBookNLP-CoreML
- Modelo base ModernBookNLP: https://huggingface.co/gasmichel/ModernBookNLP
- ModernBERT (Answer.AI/LightOn): https://huggingface.co/answerdotai/ModernBERT-large
- BookNLP (David Bamman): no disponible en la información proporcionada
