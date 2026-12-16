# zha-chicken/yanwai-v11-lite

## Resumen

Yanwai v11 Lite (言外) es un modelo de clasificación de texto en chino desarrollado por zha-chicken, construido sobre el encoder hfl/chinese-macbert-base (Apache-2.0) con 121.044.008 parámetros y 12 capas de transformer con dimensión oculta 768. Su propósito es la detección conjunta de cuatro dimensiones pragmáticas desacopladas en texto chino: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Está orientado a protección en tiempo real de chats (mensajería instantánea) y comunidades infantiles y juveniles.

El modelo destaca por su enfoque "commercial-clean": el autor declara que no utiliza corpus con licencia CC BY-NC (descarta ToxiCN, CMMA y Comment1000) y añade un codificador estático de glifos IDS (BabelStone, feature_version=12) para detectar sustituciones por caracteres visualmente similares, caracteres partidos, homófonos y camuflaje con emoji sin usar reglas regex. Se distribuye también en ONNX con cuantización mixta INT8 por canal (125,54 MB) para despliegue en dispositivos de borde.

Su relevancia radica en la combinación de licencia Apache-2.0 limpia para uso comercial, inferencia en CPU de 4 hilos con latencias de decenas de milisegundos y una evaluación declarada de 31/31 en pruebas ciegas y 8/8 en escenarios de mensajería instantánea sin falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/MacBERT), 12 capas, dimensión oculta 768 |
| Parametros totales | 121.044.008 (aprox. 120,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 mixto por canal (125,54 MB); safetensors en precisión completa |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de hfl/chinese-macbert-base, un encoder tipo BERT preentrenado en chino por HFL bajo licencia Apache-2.0, y añade cabeceras específicas para la predicción conjunta de cuatro dimensiones pragmáticas: emoción subyacente (7 clases: neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. La arquitectura incorpora un codificador estático de glifos IDS basado en BabelStone (feature_version=12), buffers fonéticos de mandarín embebidos nativamente en model.safetensors y modulación FiLM condicionada por contexto (Context-Gated FiLM Modulation) para reducir falsos positivos en hostilidad implícita ante léxico benigno.

El entrenamiento emplea destilación de conocimiento con doble profesor (Dual-Teacher) y destilación cruzada de 4 vistas (4-View Clean-to-Cloaked Cross-View KD), junto con una etapa de denoising mediante Confident Learning (Stage-0) sobre el conjunto COLD. El autor declara explícitamente cero reglas regex de hostilidad y cero fuga de datos de test. Los datos concretos de volumen de tokens de entrenamiento y composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía en contextos standalone, social, dialogue, weibo-irony y event.
- Detección de hostilidad implícita: manipulación encubierta, victim-blaming con pivote concesivo, cumplidos con segunda intención, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas ASCII/pinyin (cnm, nmsl, sb), sustituciones por glifos visualmente similares (傻福, 傻副, 脑钱), caracteres partidos (父巴女马), homófonos y camuflaje con emoji (天🐶).
- Modo de inferencia con API `predict(reply=..., domain=..., tokenizer=...)` que devuelve flags por dimensión.
- Separación de diminutivos afectuosos (小笨蛋) y contra-discurso anti-sesgo frente a ataques reales.
- Capacidades multilingües: no disponible (solo chino).
- Tool calling / function calling: no disponible (es un modelo de clasificación, no generativo).
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Moderación de chats infantiles y relojes inteligentes: el modelo clasifica en tiempo real mensajes de comunidades juveniles detectando hostilidad implícita y superficial con latencias de 5,65–29,73 ms p50 en CPU de 4 hilos, adecuado para dispositivos de borde con presupuesto de cómputo limitado.
- Protección contra ciberacoso en mensajería instantánea: con 8/8 escenarios IM sin falsos positivos según el autor, puede integrarse como filtro previo a la entrega de mensajes en aplicaciones de chat para bloquear o señalizar contenido hostil.
- Detección de camuflaje léxico en foros y redes sociales: el codificador IDS detecta sustituciones por glifos similares, caracteres partidos y emoji cloaking sin reglas regex, útil en plataformas donde los usuarios evaden filtros léxicos.
- Análisis de sarcasmo en redes sociales chinas: la dimensión de ironía con AUC declarada de 1.000 en Suite H permite señalar comentarios irónicos en weibo y foros para sistemas de reputación o análisis de sentimiento.
- Filtrado de contra-discurso y reducción de sesgos: el modelo separa discurso anti-sesgo de ataques reales (anti_bias con FPR declarado de 18,0% en COLD test), útil en sistemas de moderación que no deben penalizar respuestas correctivas.
- Despliegue en navegador mediante WASM: existe una demo local en navegador de 16,09 MB con cero bytes subidos, aplicable a extensiones de navegador o clientes web que requieran privacidad sin envío de datos a servidor.
- Clasificación de emociones en atención al cliente: la predicción de emoción subyacente en 7 clases permite enrutar conversaciones hacia agentes humanos según la actitud real del usuario, no la literal.

## Benchmarks y rendimiento

| Benchmark / Prueba | Resultado declarado |
|---|---|
| Pruebas ciegas (31 preguntas) | 31/31 (100%) |
| Escenarios IM (8 escenarios) | 8/8, 0 FP |
| Sondas quirúrgicas (31 pruebas) | 30/31 |
| COLD test (Tsinghua) FPR balanceado | 5,8% (anti_bias 18,0%, other_safe 2,5%, Precision 86,1%) |
| COLD test modo conservador | 2,9% FPR (other_safe 1,1%) |
| SCCD social (zero-shot) | 0,8368 (SessT10 0,9510, Bal FPR 2,9%, Con FPR 1,8%) |
| ToxiCloakCN (zero-shot estricto) | 0,7966 (emoji_kw 0,8000, +0,0035) |
| Suite H | 22/22 TP, 14/14 sarcasmo (Ironic AUC = 1,000) |
| Latencia ONNX INT8 (CPU 4 hilos) | 5,65 / 24,37 / 29,73 ms p50 (6 / 41 / 50 tokens) |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible, dado que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors completo ocupa aproximadamente 0,6 GB en el repositorio; la versión ONNX INT8 mixto por canal ocupa 125,54 MB.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cualquier GPU consumer con al menos 1 GB de VRAM puede ejecutar el modelo en fp32.
- Cabe en GPU consumer: sí, en cualquier GPU con 1 GB o más de VRAM (por ejemplo, GTX 1050, RTX 3060, RTX 4090).
- Opciones de despliegue: transformers (4.x y 5.x, con trust_remote_code=True), ONNX Runtime, y despliegue WASM en navegador (demo de 16,09 MB). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 5,65 ms p50 para 6 tokens, 24,37 ms p50 para 41 tokens y 29,73 ms p50 para 50 tokens en CPU de 4 hilos con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v11 Lite | 121,04M | No disponible | Clasificación pragmática en chino (emoción, sarcasmo, hostilidad) | Apache-2.0 | Hugging Face, ONNX, WASM |
| hfl/chinese-macbert-base | No disponible | No disponible | Encoder base preentrenado en chino | Apache-2.0 | Hugging Face |
| Modelos de detección de toxicidad en chino basados en ToxiCN/CMMA | No disponible | No disponible | Detección de toxicidad | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas específicas en la información proporcionada; el autor compara principalmente contra versiones anteriores de la propia familia Yanwai (colección yanwai-v11 de 5 niveles).

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); cualquier texto en otro idioma no está cubierto.
- Es un clasificador, no un modelo generativo: no puede usarse para generación de texto, razonamiento, código ni tool calling.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; el propio autor reporta un FPR de 18,0% en la categoría anti_bias de COLD test.
- La longitud máxima de contexto no está documentada en la información disponible, lo que limita la planificación de despliegues con entradas largas.
- Los resultados de benchmarks declarados (31/31, 8/8, AUC 1.000) provienen del propio autor y no han sido verificados de forma independiente.
- Requiere trust_remote_code=True en transformers, lo que implica ejecutar código personalizado del repositorio; debe revisarse antes de usar en producción.
- Aunque la licencia es Apache-2.0 y el autor declara cero datos CC BY-NC, la procedencia exacta de los datos de entrenamiento no está detallada en la información disponible.
- El modelo está orientado a moderación y seguridad; su uso para vigilancia masiva o censura no está restringido por la licencia Apache-2.0, lo que conviene tener en cuenta en el diseño del producto.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v11-lite
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Colección yanwai-v11 (5 niveles): https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
