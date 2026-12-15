# zha-chicken/yanwai-v10-macbert-large

## Resumen

Yanwai v10 MacBERT-Large es un modelo de clasificacion de texto en chino desarrollado por el usuario zha-chicken, afinado a partir del modelo preentrenado `hfl/chinese-macbert-large` de HFL. Su proposito es detectar pragmatica hostil y abuso en mensajes de chat en tiempo real, con aplicaciones concretas en moderacion de comunidades infantiles y juveniles (por ejemplo, relojes inteligentes para ninos). A diferencia de aproximaciones basadas en reglas o expresiones regulares, el modelo realiza una prediccion neuronal de extremo a extremo.

El modelo predice de forma conjunta cuatro dimensiones pragmaticas desacopladas: emocion subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo o ironia, hostilidad implicita (manipulacion encubierta, victim blaming, agresion pasiva, gaslighting) y hostilidad superficial (insultos directos, profanidad, amenazas, abreviaturas y homofonos). Incorpora mecanismos especificos como modulacion FiLM condicionada por contexto (`feature_version=11`) y un codificador fonetico de mandarin para detectar abuso camuflado mediante homofonos o sustitucion de glifos.

Con 350 millones de parametros y una ventana de contexto derivada de MacBERT-Large (512 tokens), el modelo se posiciona como la variante de mayor precision de la familia Yanwai v10, orientada a moderacion en la nube y analisis pragmatico de alta precision, no a despliegue en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MacBERT-Large, 24 capas, hidden size 1024) con cabeceras personalizadas y modulacion FiLM condicionada por contexto |
| Parametros totales | 350.179.452 (347,7 M segun model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada de MacBERT-Large (512 tokens) |
| Tipos de cuantizacion | INT8 ONNX (zero-drop) mencionado en la documentacion de la familia; no se detallan otras cuantizaciones para esta variante |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 1,4 GB); exportacion ONNX mencionada en la familia |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-large`, un transformer encoder de 24 capas con hidden size 1024 y aproximadamente 347,7 millones de parametros, preentrenado por HFL (Universidad de Tsinghua) con la tecnica MacBERT (correccion de errores enmascarados). Sobre esa base se anaden cabeceras de clasificacion para las cuatro dimensiones pragmaticas y un mecanismo de modulacion FiLM condicionada por contexto (`feature_version=11`) que ajusta las representaciones segun el contexto conversacional (mensaje previo y dominio: standalone, social, dialogue, weibo-irony o event).

El entrenamiento incluye destilacion entre vistas (Clean-to-Cloaked Cross-View KD) para que el modelo detecte abuso camuflado, y un codificador fonetico de mandarin embebido en los pesos (buffers de busqueda fonetica integrados en `model.safetensors`, sin dependencia de `pypinyin` en inferencia). La model card afirma explicitamente que no se usan reglas regex de hostilidad ni hay fuga del conjunto de test, y que los benchmarks externos son estrictamente zero-shot. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de emocion subyacente en 7 clases (neutral, joy, sadness, anger, fear, disgust, surprise), distinguiendo la actitud real del hablante frente a la superficie sarcastica.
- Deteccion de sarcasmo e ironia en contextos de respuesta, jerga de internet china, hilos sociales y eventos narrativos.
- Deteccion de hostilidad implicita: manipulacion encubierta, victim blaming con giro concesivo, preguntas presuntuosas de fallo, cumplidos con segundas intenciones, agresion pasiva, gaslighting/DARVO, chantaje moral y exclusion social.
- Deteccion de hostilidad superficial: profanidad, abreviaturas de profanidad en ASCII o pinyin (`cnm`, `nmsl`, `sb`), insultos personales directos, amenazas y abuso camuflado mediante homofonos, emojis o sustitucion de glifos.
- Separacion entre insultos y diminutivos afectuosos (por ejemplo, distinguir `小笨蛋` afectuoso de `笨蛋` insultante).
- Codificador fonetico de mandarin con confusores tipicos (`z↔zh`, `c↔ch`, `s↔sh`, `n↔l`, `f↔h`, `r→l`, `u↔v`) para detectar abuso por homofonos.
- Inferencia local en navegador via demo WASM (0 bytes subidos) y exportacion ONNX para edge.
- No se mencionan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo puramente de extraccion de caracteristicas y clasificacion.

## Casos de uso

- Moderacion de chats infantiles y juveniles: el modelo puede analizar en tiempo real mensajes de comunidades o relojes inteligentes para detectar hostilidad implicita y superficial, con especial enfasis en separar insultos reales de diminutivos afectuosos, lo que reduce falsos positivos en contextos donde los ninos usan lenguaje coloquial.
- Deteccion de ciberacoso en redes sociales: clasificacion de hilos y respuestas en chino para identificar sarcasmo, agresion pasiva y victim blaming, aprovechando el contexto conversacional (mensaje previo) para desambiguar frases que aisladas serian inocuas.
- Analisis de pragmatica en investigacion linguistica: extraccion de las cuatro dimensiones (emocion, sarcasmo, hostilidad implicita, hostilidad superficial) sobre corpus anotados, util para estudios de pragmatica china y comparacion con anotaciones humanas (por ejemplo, el conjunto COLD de Tsinghua).
- Filtrado de comentarios en plataformas de contenido: integracion en pipelines de moderacion en la nube para bloquear o marcar mensajes con profanidad camuflada (homofonos, emojis, glifos partidos) sin depender de listas de palabras que los usuarios esquivan facilmente.
- Proteccion en dispositivos edge: exportacion a ONNX INT8 para ejecutar en dispositivos con CPU de 4 hilos, con latencias documentadas en la familia (la variante lite reporta 5,0-17,5 ms y la tiny 1,43-4,88 ms; la variante large no reporta cifras propias).
- Sistemas de alerta temprana en foros escolares: analisis de mensajes de dialogo multi-turno para detectar patrones de exclusion social o chantaje moral antes de que escalen, usando el modo `dialogue` del modelo.
- Investigacion en seguridad de menores: evaluacion de la eficacia de contramedidas frente a abuso camuflado, gracias a la destilacion entre vistas y al codificador fonetico embebido.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de la familia Yanwai v10. Para la variante MacBERT-Large (esta ficha) no se muestran cifras propias en la tabla disponible; se ofrecen las de las variantes lite y tiny como referencia de la familia. Los benchmarks externos son zero-shot y sin solapamiento con entrenamiento.

| Modelo | Parametros | INT8 ONNX (4T CPU) | SCCD social (38.999) | ToxiCloakCN Unseen (base / homo_kw / homo_full / emoji_kw) | COLD test (5.323 surf / FPR / Anti-Bias) | Suite H (22 pares) | Short Profanity / IM 8 |
|---|---|---|---|---|---|---|---|
| yanwai-v10-lite | 119,2 M (12L) | 124,4 MB (5,0-17,5 ms) | 0,8698 | 0,9351 / 0,8779 / 0,8326 / 0,9149 | 0,8082 / 4,63 % / 5,39 % | 22/22 TP (0,986; 14/14 sarcasmo) | 15/15 / 8/8 (0 FP) |
| yanwai-v10-tiny | 14,6 M (6L) | 15,33 MB (1,43-4,88 ms) | 0,8215 | 0,8970 / 0,8349 / 0,8267 / 0,8637 | 0,7550 / 8,15 % / 9,28 % | 21/22 TP, 0/22 FP (0,996) | 15/15 / 8/8 (0 FP) |
| yanwai-v10-macbert-large (esta ficha) | 347,7 M (24L) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card afirma que la variante MacBERT-Large alcanza el record historico de la familia en COLD test con `surf AUC = 0,8223` sobre 5.323 muestras zero-shot, y cita resultados en Suite H (`22/22 TP`, `ROC AUC = 0,996`, `14/14` sarcasmo), IM 8 escenarios (`8/8`, 0 FP) y `replies-v7` (`69/74`, 93,2 %). No se proporcionan resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,4 GB de pesos mas overhead de activaciones (del orden de 2-3 GB en funcion del batch y la longitud de secuencia).
- Con cuantizacion INT8 ONNX, el peso se reduce a aproximadamente 350 MB, aunque la model card solo reporta cifras de tamano INT8 para las variantes lite (124,4 MB) y tiny (15,33 MB); para la variante large no se detalla.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en FP32 o FP16; para despliegue en la nube, A100 o H100 son adecuadas si se requiere alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB de VRAM o mas, y tambien en CPU (la familia reporta latencias de milisegundos en CPU de 4 hilos para las variantes lite y tiny; para large no se aportan cifras).
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), exportacion ONNX para edge, demo WASM en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion de este tipo).
- Latencia y throughput: no disponibles para esta variante concreta.

## Comparativa con modelos similares

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada. La model card solo compara entre variantes de la propia familia Yanwai v10:

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanwai-v10-macbert-large | 347,7 M | MacBERT-Large 24L | No disponible (heredado de MacBERT, 512 tokens) | Apache-2.0 | Hugging Face (zha-chicken/yanwai-v10-macbert-large) |
| yanwai-v10-lite | 119,2 M | 12L Super-TAKD | No disponible | No disponible en la informacion | Hugging Face (zha-chicken/yanwai-v10-lite) |
| yanwai-v10-tiny | 14,6 M | 6L 3T-TAKD | No disponible | No disponible en la informacion | Hugging Face (zha-chicken/yanwai-v10-tiny) |
| yanwai-v10-mini | 57,1 M | 4L 3T-TAKD | No disponible | No disponible en la informacion | Hugging Face (zha-chicken/yanwai-v10-mini) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo entrenado sobre datos en chino, su comportamiento fuera de ese idioma o de registros no representados en el entrenamiento es incierto.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion de hostilidad implicita, especialmente en contextos ambiguos.
- Limitaciones de contexto o idioma: solo soporta chino (zh); la longitud de contexto no se explicita, aunque se hereda de MacBERT-Large (512 tokens), lo que limita el analisis de conversaciones muy largas sin troceado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el modelo base `hfl/chinese-macbert-large` tambien es Apache-2.0.
- Caveats para produccion: el modelo requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo personalizado del autor; conviene auditar dicho codigo antes de desplegar en produccion. La model card no detalla el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar la cobertura y posibles sesgos. Las cifras de rendimiento de la variante large no aparecen en la tabla comparativa de la familia, solo en afirmaciones textuales de la model card.
- El numero de descargas (50) y likes (0) es muy bajo, lo que sugiere un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-macbert-large
- Modelo base: https://huggingface.co/hfl/chinese-macbert-large
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v10-tiny
- Variante mini: https://huggingface.co/zha-chicken/yanwai-v10-mini
