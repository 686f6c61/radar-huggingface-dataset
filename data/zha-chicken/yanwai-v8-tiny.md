# zha-chicken/yanwai-v8-tiny

## Resumen

Yanwai v8 Tiny (言外 v8 Tiny) es un modelo neuronal compacto de clasificación de texto en chino, desarrollado por el usuario zha-chicken, especializado en pragmática china y detección de hostilidad. Su propósito es proteger a menores en comunidades digitales, con especial énfasis en relojes inteligentes infantiles y dispositivos IoT de borde, donde la inferencia debe ejecutarse íntegramente en local sin subir conversaciones a la nube. El modelo deriva de `hfl/minirbt-h256` y emplea destilación de conocimiento con dos profesores (dual-teacher KD).

La arquitectura es un transformer de 4 capas con dimensión oculta 256 y 14,03 millones de parámetros totales. Predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Soporta cinco contextos de entrada: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.

Su relevancia actual radica en la relación entre tamaño y rendimiento: con 14,0M de parámetros y un ONNX INT8 de 14,69 MB, supera en varios benchmarks externos al modelo v5 de 110M, con latencias de 1,2–5,6 ms en CPU de un solo hilo. Está publicado bajo licencia Apache 2.0 y disponible en Hugging Face con código personalizado (`trust_remote_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniRBT, 4 capas, dimension oculta 256) con cabezas de clasificacion multiple y encoder fonetico mandarin de doble flujo (`feature_version=9`) |
| Parametros totales | 14.034.169 (14,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (ONNX); pesos originales en safetensors |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | hfl/minirbt-h256 |
| Tamano del repositorio | 0,1 GB |
| Tamano ONNX INT8 | 14,69 MB |
| Pipeline | text-classification |
| Libreria | transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas y dimension oculta 256, inicializado desde `hfl/minirbt-h256` y ajustado mediante destilacion de conocimiento con dos profesores (dual-teacher KD). Incorpora un encoder fonetico mandarin de doble flujo (`feature_version=9`) que permite detectar variantes homofonicas de terminos hostiles sin depender de reglas regex externas en postprocesado. Los buffers de busqueda fonetica estan embebidos nativamente en `model.safetensors`, de modo que en inferencia solo se requieren `torch` y `transformers`, sin `pypinyin` ni el repositorio de entrenamiento.

La model card declara explicitamente cero reglas regex de postprocesado de hostilidad y cero fuga de datos de test. Los benchmarks externos reportados son estrictamente zero-shot y sin solapamiento de gradiente, verificado mediante un script de auditoria de fuga (`scripts/audit_v6_leakage.py --synth-v8`). El modelo expone una API `predict()` que acepta los campos `reply`, `context`, `previous`, `domain` y `tokenizer`, y devuelve flags y probabilidades por dimension. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Clasificacion de emocion subyacente en 7 clases: `neutral`, `joy`, `sadness`, `anger`, `fear`, `disgust`, `surprise`, orientada a la actitud real y no a la superficie sarcastica.
- Deteccion de sarcasmo e ironia sensible al contexto, en respuestas, hilos sociales y eventos narrativos.
- Deteccion de hostilidad implicita: manipulacion encubierta, cumplidos con segundas intenciones, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusion social escolar.
- Deteccion de hostilidad superficial: insultos directos, amenazas, blasfemias y humillacion publica, desacoplada estrictamente mediante una cabeza especifica.
- Deteccion de variantes homofonicas y evasion mediante encoder fonetico mandarin integrado.
- Procesamiento en cinco dominios de contexto: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Inferencia 100% local en dispositivo, sin subida de datos a la nube.
- Soporte de exportacion ONNX con cuantizacion INT8 dinamica.
- Capacidades multilingues: solo chino.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Proteccion infantil en relojes inteligentes: el modelo clasifica mensajes entrantes en el propio dispositivo (14,69 MB INT8, 1,2–5,6 ms en CPU de un solo hilo) y alerta de hostilidad implicita o superficial sin transmitir los chats del menor a ningun servidor.
- Moderacion de chats de grupo en comunidades juveniles: con el dominio `social` detecta exclusion social, agresividad pasiva y humillacion publica en hilos multi-usuario, con 8/8 escenarios IM y 0 falsos positivos segun la model card.
- Deteccion de ciberacoso con evasion homofonica: el encoder fonetico permite identificar insultos escritos con caracteres homofonos (por ejemplo, variantes de `nmsl`), con AUC reportada de 0,8190 en `ToxiCloakCN homo_full`.
- Analisis de sarcasmo en redes sociales chinas: el dominio `weibo-irony` permite separar la emocion subyacente de la superficie ironica en publicaciones y respuestas de Weibo.
- Filtrado previo en pipelines de moderacion en la nube: al ser un modelo de 14M y 2,8 ms p50, puede actuar como primera etapa que descarta trafico benigno antes de invocar un LLM mayor, reduciendo coste por mensaje.
- Analisis de conversaciones en atencion al cliente: el dominio `dialogue` evalua la respuesta de un agente frente al mensaje previo del cliente para detectar tono hostil o sarcastico en interacciones de soporte.
- Investigacion en pragmatica computacional: el modelo expone probabilidades por dimension desacoplada, lo que facilita estudiar la separacion entre emocion, sarcasmo y hostilidad en corpus chinos anotados.

## Benchmarks y rendimiento

Resultados reportados en la model card para `yanwai-v8-tiny` y comparacion con el resto de la familia v8:

| Benchmark | yanwai-v8-tiny (14,0M) | yanwai-v8-mini (55,8M) | yanwai-v8-lite (117,6M) | yanwai-v8 (344,9M) |
|---|---|---|---|---|
| SCCD social | 0,8147 | 0,8426 | 0,8671 | 0,8691 |
| SCCD Session top5 | 0,9595 | 0,9686 | 0,9726 | 0,9731 |
| ToxiCloakCN base | 0,8916 | 0,9304 | 0,9330 | 0,9278 |
| ToxiCloakCN homo_kw | 0,8325 | 0,8507 | 0,8710 | 0,8744 |
| ToxiCloakCN homo_full | 0,8190 | 0,8372 | 0,8292 | 0,8305 |
| IM Stream (8 escenarios) | 8/8 (0 FP) | 8/8 (0 FP) | 8/8 (0 FP) | 7/8 |
| Suite H (22 pares) | 22/22 (0,994) | 22/22 (1,000) | 0,959 | 21/22 |

Resultados adicionales declarados: insulto directo corto 14/15 (incluido `nmsl`), texto benigno corto 10/10 con 0 falsos positivos, Suite I 24/26 (92,3%). En la comparacion frente a `deepseek-flash` sobre cortes identicos sin fuga, `yanwai-v8-tiny` reporta AUC de 0,8927 / 0,8060 / 0,8634 en `ToxiCloakCN` clean / homo_full / emoji_kw con FPR del 4–8%, AUC de 0,994 en Suite H (1/22 benigno falso positivo), AUC de 0,7794 en SCCD (FPR 6,7%) y latencia p50 de 2,81 ms por mensaje. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (14M de parametros); en la practica cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo pero es sobredimensionada para el modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos IoT y relojes inteligentes mediante ONNX INT8 (14,69 MB).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, ONNX Runtime con INT8 dinamico, y potencialmente llama.cpp u Ollama no aplican (no es un modelo generativo).
- Latencia reportada: p50 de 1,23–5,59 ms en CPU de 1 hilo y 1,12–3,32 ms en CPU de 4 hilos; 2,8 ms p50 en la comparativa de 4 hilos. Throughput no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SCCD social | ToxiCloakCN homo_full | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| yanwai-v8-tiny | 14,0M | no disponible | 0,8147 | 0,8190 | Apache 2.0 | Edge, ONNX INT8 |
| yanwai-v8-mini | 55,8M | no disponible | 0,8426 | 0,8372 | Apache 2.0 | Edge, ONNX INT8 |
| yanwai-v8-lite | 117,6M | no disponible | 0,8671 | 0,8292 | Apache 2.0 | Servidor ligero, ONNX INT8 |
| yanwai-v8 | 344,9M | no disponible | 0,8691 | 0,8305 | Apache 2.0 | GPU cloud |

Frente a LLM de frontera como `deepseek-flash`, el modelo especializado iguala o supera el AUC en varias rebanadas con un coste por millon de mensajes muy inferior y latencia de milisegundos, a cambio de limitarse a clasificacion y no generar texto.

## Limitaciones y advertencias

- Solo soporta chino; no es utilizable en castellano ni en otros idiomas sin reentrenamiento.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La model card no detalla sesgos conocidos; al entrenarse sobre corpus chinos de redes sociales puede heredar sesgos linguisticos y culturales de esas fuentes.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en sarcasmo sutil o contextos ambiguos.
- La longitud de contexto no esta documentada; el modelo esta disenado para mensajes cortos y conversaciones de chat, no para documentos largos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la responsabilidad sobre decisiones automatizadas que afecten a menores recae en el integrador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v8-tiny
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Variante v8 completa: https://huggingface.co/zha-chicken/yanwai-v8
- Variante v8-macbert-large: https://huggingface.co/zha-chicken/yanwai-v8-macbert-large
- Variante v8-lite: https://huggingface.co/zha-chicken/yanwai-v8-lite
- Variante v8-mini: https://huggingface.co/zha-chicken/yanwai-v8-mini
