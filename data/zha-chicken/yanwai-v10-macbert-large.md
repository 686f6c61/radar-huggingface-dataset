# zha-chicken/yanwai-v10-macbert-large

## Resumen

Yanwai v10 MacBERT-Large es un modelo de clasificación de texto en chino diseñado para el análisis pragmático y la detección de hostilidad en conversaciones digitales. Lo desarrolla el autor independiente zha-chicken y se construye mediante fine-tuning del modelo base `hfl/chinese-macbert-large`, una arquitectura transformer de tipo BERT con 24 capas y dimensión oculta de 1024, que totaliza 350.179.452 parámetros. Su propósito es resolver un problema concreto: distinguir entre agresividad real y expresiones benignas (diminutivos afectuosos, autocrítica, ironía) en contextos de mensajería instantánea, con especial énfasis en la protección de menores en comunidades infantiles y relojes inteligentes.

El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en siete clases, sarcasmo o ironía, hostilidad implícita (manipulación encubierta, culpabilización, gaslighting) y hostilidad superficial (insultos directos, amenazas, abreviaturas malsonantes en pinyin o ASCII). La innovación principal es el uso de modulación FiLM condicionada por contexto (`feature_version=11`), que permite desambiguar casos léxicamente idénticos pero pragmáticamente opuestos, como un insulto frente a un diminutivo cariñoso.

Es relevante ahora porque aborda la detección de abuso ofuscado (homófonos, emojis, separación de glifos) sin recurrir a reglas regex, y porque ofrece variantes ligeras de la misma familia (lite, tiny, mini) orientadas a despliegue en el borde con ONNX e INT8. El repositorio tiene licencia Apache 2.0 y, en el momento de la consulta, registra cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style, MacBERT-Large), 24 capas, dimension oculta 1024 |
| Parametros totales | 350.179.452 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ONNX (variantes de la familia); cuantizacion del modelo large no especificada |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; ONNX para variantes de la familia |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un encoder transformer de 24 capas con dimensión oculta de 1024, adaptado mediante fine-tuning para una tarea multi-cabeza de clasificación pragmática. Sobre esta base se añaden cabezas desacopladas para emoción subyacente (7 clases), sarcasmo, hostilidad implícita y hostilidad superficial. La arquitectura incorpora un mecanismo de modulación FiLM condicionado por contexto (`feature_version=11`) que ajusta las representaciones internas en función del contexto conversacional previo, lo que permite separar casos como una pregunta presuntuosa de una muestra de preocupación sincera.

El entrenamiento emplea destilación entre vistas (Clean-to-Cloaked Cross-View KD) para robustecer la detección de abuso ofuscado, y un codificador fonético de mandarín de doble flujo con equivalencias fonéticas (`z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v`) integrado en los buffers del propio `model.safetensors`, de modo que no requiere dependencias externas como `pypinyin` en inferencia. La model card declara cero reglas regex de hostilidad y cero fuga de datos de test (`feature_version=11`). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Predicción conjunta de cuatro dimensiones pragmáticas: emoción subyacente (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo, hostilidad implícita y hostilidad superficial.
- Análisis dependiente de contexto en cinco dominios: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Detección de hostilidad implícita: manipulación encubierta, culpabilización con pivote concesivo, preguntas presuntuosas de fracaso, cumplidos con segundas, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, abreviaturas malsonantes en ASCII y pinyin (`cnm`, `nmsl`, `sb`), amenazas y abuso ofuscado mediante homófonos, emojis y separación de glifos.
- Distinción entre insulto real y diminutivo afectuoso (`小笨蛋` frente a `笨蛋`).
- Extracción de características (`feature-extraction`) y clasificación de texto (`text-classification`).
- Inferencia local en navegador mediante demo WASM (0 bytes subidos), según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación en comunidades infantiles y relojes inteligentes: el modelo distingue insultos reales de diminutivos cariñosos y detecta abuso ofuscado sin reglas regex, lo que lo hace adecuado para entornos con menores donde los falsos positivos son costosos.
- Protección en mensajería instantánea en tiempo real: las variantes ligeras de la familia (tiny, lite) ofrecen latencias de 1,43 a 17,5 ms en CPU con ONNX INT8, lo que permite filtrar mensajes en el dispositivo.
- Detección de ciberacoso en redes sociales chinas: el modelo cubre contextos de `weibo-irony` y `social`, útil para plataformas que necesitan identificar sarcasmo hostil y agresividad pasiva.
- Análisis de conversaciones multi-turno: con los dominios `dialogue` y `event`, puede evaluar hilos completos y no solo mensajes aislados, por ejemplo para detectar gaslighting sostenido.
- Investigación en pragmática computacional: sirve como herramienta de anotación asistida o como baseline para estudiar ironía y hostilidad encubierta en corpus chinos.
- Filtrado de comentarios en foros y apps de terceros: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribución copyleft.
- Despliegue en el borde sin conexión: la demo WASM y los formatos ONNX permiten ejecutar la clasificación íntegramente en el navegador o en dispositivos de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados en la model card (evaluación zero-shot sobre benchmarks externos):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Tsinghua COLD test (5.323, zero-shot) | surf AUC | 0,8223 |
| Suite H (22 pares) | TP / ROC AUC | 22/22 (100%) / 0,996 |
| Suite H sarcasmo | Aciertos | 14/14 |
| IM 8 escenarios | Falsos positivos | 8/8 (0 FP) |
| replies-v7 | Aciertos | 69/74 (93,2%) |
| FiLM: pregunta presuntuosa | Probabilidad | 0,92 (True) |
| FiLM: cuidado sincero / autocrítica | Probabilidad | 0,02 (False) |
| FiLM: insulto vs diminutivo | Probabilidad | 0,93 (True) vs 0,02 (False) joy |

Comparativa de la familia (según la model card):

| Modelo | Parametros | ONNX INT8 (4T CPU) | SCCD social | COLD surf / FPR |
|---|---|---|---|---|
| yanwai-v10-lite | 119,2M (12L) | 124,4 MB (5,0–17,5 ms) | 0,8698 | 0,8082 / 4,63% |
| yanwai-v10-tiny | 14,6M (6L) | 15,33 MB (1,43–4,88 ms) | 0,8215 | 0,7550 / 8,15% |
| yanwai-v10-mini | 57,1M (4L) | 105,2 MB (2,8–11,3 ms) | 0,8517 | no disponible en el extracto |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no está orientado a generación.

## Requisitos de hardware

- VRAM estimada para el modelo large en fp32: aproximadamente 1,4 GB de pesos más overhead de activaciones; en fp16, alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 (RTX 3060, RTX 4090, A100, H100); el modelo es pequeño para su categoría.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue: transformers con `trust_remote_code=True`; variantes ONNX INT8 para CPU; la familia incluye opciones para edge. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: las variantes de la familia reportan 1,43–4,88 ms (tiny) y 5,0–17,5 ms (lite) en CPU de 4 hilos con ONNX INT8; para el large no se especifica latencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-v10-macbert-large | 350,2M | no disponible | Pragmática y hostilidad en chino | Apache 2.0 | Hugging Face |
| yanwai-v10-lite | 119,2M | no disponible | Misma tarea, orientado a edge | Apache 2.0 | Hugging Face |
| yanwai-v10-tiny | 14,6M | no disponible | Misma tarea, ultraligero | Apache 2.0 | Hugging Face |
| hfl/chinese-macbert-large | ~350M | 512 tokens (típico de MacBERT) | Modelo base de lenguaje chino | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros detectores de sarcasmo o ciberacoso en chino en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino; no se ha validado para otros idiomas.
- La longitud de contexto no está documentada; al derivar de MacBERT, es probable que esté limitada a 512 tokens, lo que restringe el análisis de conversaciones muy largas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en dominios no cubiertos por el entrenamiento.
- Los benchmarks declarados son autoinformados por el autor; no se ha verificado de forma independiente en la información disponible.
- El repositorio registra cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El uso de `trust_remote_code=True` implica ejecutar código del autor; conviene auditar el repositorio antes de desplegarlo en producción.
- No se documentan sesgos específicos, pero al entrenarse sobre corpus chinos de redes sociales puede heredar sesgos culturales y léxicos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-macbert-large
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM: https://huggingface.co/spaces/zha-chicken/yanwai
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v10-tiny
- Variante mini: https://huggingface.co/zha-chicken/yanwai-v10-mini
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
