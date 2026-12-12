# zha-chicken/yanwai-v9-mini

## Resumen

Yanwai v9 Mini (言外 v9 Mini) es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, orientado a la detección de pragmática hostil, sarcasmo, ciberacoso y emociones subyacentes en conversaciones digitales. Forma parte de una familia de cinco variantes (tiny, mini, lite, base y macbert-large) y se posiciona como la opción de gama media-baja para despliegue en CPU y dispositivos edge, con especial énfasis en la protección de menores en comunidades infantiles y relojes inteligentes.

El modelo se construye mediante destilación de conocimiento desde dos profesores (dual-teacher KD con pesos 0.45/0.55) sobre el modelo base hfl/rbt4, un transformer de 4 capas y dimensión oculta 768 con 58,3 millones de parámetros totales. Predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita (manipulación encubierta, victim blaming, gaslighting) y hostilidad superficial (insultos directos, abreviaturas de insultos en pinyin como cnm o nmsl, homófonos y abuso camuflado con emojis).

Su relevancia radica en que ofrece inferencia en CPU de 4 hilos con latencias p50 de entre 2,75 y 9,84 ms en formato ONNX INT8 mixto por canal sin pérdida de precisión, lo que lo hace viable para moderación en tiempo real en entornos con recursos muy limitados. La model card declara explícitamente cero reglas regex de hostilidad y cero fuga de datos del conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RBT4, 4 capas, dimension oculta 768) con cabezas desacopladas y codificador fonetico mandarin de doble flujo |
| Parametros totales | 58.274.428 (segun safetensors); la model card indica 56,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX INT8 mixto por canal (zero-drop); pesos originales en safetensors en fp32/fp16 (no especificado) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | hfl/rbt4 |
| Pipeline | text-classification |
| Tamano del repo | 0,3 GB |
| Version de caracteristicas | feature_version=10 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con dimension oculta 768, derivado de hfl/rbt4 y destilado mediante una estrategia de doble profesor con pesos 0.45/0.55. Incorpora cabezas de prediccion desacopladas para cada una de las cuatro dimensiones pragmticas (emocion de 7 clases, sarcasmo, hostilidad implicita y hostilidad superficial), de modo que la hostilidad superficial se calcula con una cabeza "reply-pure" independiente del contexto conversacional.

Una innovacion tecnica destacable es el codificador fonetico mandarin de doble flujo con invariancia a la confusion f↔h del mandarin meridional, disenado para detectar insultos por homofonia y abreviaturas en pinyin. Los buffers de lookup fonetico estan embebidos nativamente en model.safetensors, por lo que no se requiere pypinyin ni el repositorio de entrenamiento en tiempo de inferencia. La model card declara cero reglas regex de hostilidad y verificacion de ausencia de solapamiento con los conjuntos de test mediante un script de auditoria de fuga (audit_v6_leakage.py --synth-v9).

## Capacidades

- Clasificacion de emocion subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), orientada a la actitud real del hablante y no a la superficie sarcastica.
- Deteccion de sarcasmo e ironia en contextos de respuesta, hilos sociales, ironia de internet en chino moderno y eventos narrativos.
- Deteccion de hostilidad implicita: manipulacion encubierta, victim blaming con giro concesivo de falsa empatia, cumplidos con doble filo, agresion pasiva, gaslighting/DARVO, chantaje moral y exclusion en entornos escolares.
- Deteccion de hostilidad superficial: insultos directos, abreviaturas de insultos en ASCII o pinyin (cnm, nmsl, sb), amenazas, homofonos y abuso camuflado con emojis.
- Procesamiento en cinco dominios de contexto: standalone, social, dialogue, weibo-irony y event.
- Inferencia en CPU y edge mediante ONNX INT8, apta para despliegue local en navegador via WASM (demo publica).
- No se menciona soporte de tool calling, function calling, agentes ni capacidades multimodales (vision o audio) en la informacion disponible.

## Casos de uso

- Moderacion en tiempo real de chats infantiles y relojes inteligentes: el modelo clasifica respuestas en el dominio dialogue con latencias de pocos milisegundos en CPU de 4 hilos, lo que permite filtrar mensajes hostiles antes de mostrarlos al menor sin depender de la nube.
- Deteccion de ciberacoso encubierto en comunidades escolares: la cabeza de hostilidad implicita identifica exclusion social y agresion pasiva en hilos tipo SCCD social, un tipo de abuso que los filtros lexicos convencionales no capturan.
- Proteccion frente a insultos ofuscados: el codificador fonetico detecta homofonos y abreviaturas en pinyin (cnm, nmsl) en texto standalone, util para moderar foros y comentarios donde los usuarios evaden filtros con variantes ortograficas.
- Analisis de sentimiento pragmatico en redes sociales: la dimension de sarcasmo en dominio weibo-irony permite separar opinion literal de ironia en publicaciones de Weibo, relevante para monitorizacion de marca y estudios de opinion.
- Deteccion de manipulacion en atencion al cliente o soporte: la cabeza de hostilidad implicita puede marcar mensajes con chantaje moral o falsa empatia en transcripciones de conversaciones, ayudando a priorizar revision humana.
- Investigacion en pragmatica computacional: el modelo expone predicciones desacopladas por dimension, lo que facilita analisis de correlacion entre emocion subyacente, sarcasmo y hostilidad en corpus anotados.
- Despliegue en navegador sin subida de datos: la demo WASM publica y el formato ONNX permiten ejecutar la clasificacion integramente en el cliente, util para aplicaciones de bienestar digital con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

Resultados declarados en la model card (evaluaciones zero-shot sobre conjuntos no vistos en entrenamiento):

| Benchmark | Metrica | yanwai-v9-mini | yanwai-v9-tiny | yanwai-v9-lite | yanwai-v9 |
|---|---|---|---|---|---|
| SCCD social (38.999) | score | 0,8495 | 0,8172 | 0,8718 | 0,8727 |
| ToxiCloakCN base | score | 0,9276 | 0,8945 | 0,9363 | 0,9291 |
| ToxiCloakCN homo_kw | score | 0,8614 | 0,8297 | 0,8829 | 0,8789 |
| ToxiCloakCN homo_full | score | 0,8378 | 0,8201 | 0,8378 | 0,8398 |
| ToxiCloakCN emoji_kw | score | 0,8992 | 0,8675 | 0,9191 | 0,9083 |
| COLD test any | score | 0,7561 | 0,7356 | 0,7802 | 0,7835 |
| COLD test surf | score | 0,7800 | 0,7660 | 0,8139 | 0,8080 |
| Suite H (22 pares) | aciertos | 22/22 (ROC AUC 1,000, 0 FP) | 22/22 (1,000, 0 FP) | 22/22 (0,977) | 22/22 (1,000, 0 FP) |
| Profanidad corta | aciertos | 14/15 | 15/15 | 15/15 | 14/15 |
| IM 8 escenarios | aciertos | 8/8 (0 FP) | 8/8 (0 FP) | 8/8 (0 FP) | 7/8 |
| ONNX INT8 (4T CPU) | tamano / latencia p50 | 109,45 MB / 2,75-9,84 ms | 15,06 MB / 1,17-2,83 ms | 123,6 MB / 6,1-20,4 ms | no aplica (GPU) |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador especializado y no un modelo generativo.

## Requisitos de hardware

- Inferencia en CPU: viable en CPU de 4 hilos con latencias p50 de 2,75 a 9,84 ms en ONNX INT8 mixto por canal.
- VRAM estimada: el modelo pesa 0,3 GB en safetensors; en ONNX INT8 ocupa 109,45 MB, por lo que cabe en cualquier GPU consumer con margen amplio.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (RTX 3060 o superior) es sobrada. La model card orienta el modelo a CPU y edge.
- Cabe en GPU consumer: si, con holgura; tambien en dispositivos de bajos recursos y navegador via WASM.
- Opciones de despliegue: transformers (compatible con versiones 4.x y 5.x, requiere trust_remote_code=True), ONNX Runtime, WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput y latencia: latencia p50 declarada de 2,75 / 8,59 / 9,84 ms en CPU de 4 hilos con ONNX INT8. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | SCCD social | COLD test any | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| yanwai-v9-mini | 58,3 M | RBT4 4L, KD dual | no disponible | 0,8495 | 0,7561 | Apache 2.0 | Hugging Face, ONNX |
| yanwai-v9-tiny | 14,3 M | MiniRBT 6L, KD | no disponible | 0,8172 | 0,7356 | Apache 2.0 | Hugging Face, ONNX |
| yanwai-v9-lite | 118,4 M | MacBERT 12L, KD | no disponible | 0,8718 | 0,7802 | Apache 2.0 | Hugging Face, ONNX |
| yanwai-v9 | 346,6 M | RoBERTa 24L, KD | no disponible | 0,8727 | 0,7835 | Apache 2.0 | Hugging Face, GPU |

Dentro de la familia, mini ofrece un equilibrio entre precision y latencia: supera a tiny en SCCD social (+3,23 puntos) y COLD test (+2,05 puntos), y queda por debajo de lite y base en precision pero con latencias notablemente menores y un tamano ONNX inferior. No se dispone de comparacion con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no se declara cobertura multilingue.
- Es un clasificador de texto, no un modelo generativo: no puede usarse para generacion, razonamiento abierto, codigo ni matematicas.
- La deteccion se limita a las cuatro dimensiones definidas (emocion, sarcasmo, hostilidad implicita y superficial); otros fenomenos pragmaticos no estan cubiertos.
- Riesgo de falsos positivos en expresiones ironicas o culturalmente marcadas fuera de los dominios de entrenamiento; la model card reporta 0 FP en Suite H e IM 8, pero son conjuntos internos acotados.
- El rendimiento en dominios distintos a standalone, social, dialogue, weibo-irony y event no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base hfl/rbt4 puede tener condiciones propias que conviene verificar.
- La model card no documenta sesgos especificos ni evaluaciones de robustez frente a adversarios que no sean los conjuntos ToxiCloakCN y Suite H.
- No se especifica la longitud maxima de contexto; entradas muy largas pueden truncarse sin aviso segun la configuracion del tokenizador.
- El uso de trust_remote_code=True implica ejecutar codigo personalizado del autor; conviene auditar el repositorio antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-mini
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v9-tiny
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Variante base: https://huggingface.co/zha-chicken/yanwai-v9
- Modelo base hfl/rbt4: https://huggingface.co/hfl/rbt4
