# zha-chicken/yanwai-v9

## Resumen

Yanwai v9 (言外 v9) es un modelo de clasificación de texto en chino desarrollado por el usuario zha-chicken, especializado en pragmática y detección de hostilidad en comunicaciones digitales. Se construye mediante ajuste fino del modelo base `hfl/chinese-roberta-wwm-ext-large` (24 capas, embedding de 1024 dimensiones, 346,6 M de parámetros) y predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

El modelo está orientado a la protección en tiempo real de usuarios jóvenes en mensajería instantánea y comunidades infantiles (por ejemplo, relojes inteligentes), así como a la moderación de contenido en redes sociales chinas. Su relevancia radica en que aborda casos de acoso encubierto (manipulación, victim blaming con falsa empatía, agresiones pasivas, homófonos y abreviaturas en pinyin) sin reglas regex de hostilidad y sin fuga de datos de test, algo poco común en la categoría.

El lanzamiento se etiqueta como académico heredado: los pesos de la serie v1–v10 llevan licencia CC BY-NC 4.0 por restricciones de los conjuntos de datos upstream (ToxiCN, CMMA, Comment1000), mientras que el código y los SDK son Apache-2.0. Para despliegues comerciales sin restricciones, el autor recomienda las familias yanwai-v11+, yanwai-santa, yanwai-nextgen o yanwai-v16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-WWM large, 24 capas, hidden 1024) con cabeceras de clasificación multi-tarea y codificador fonético dual-stream |
| Parametros totales | 346,6 M (metadatos del Hub: 349.128.060) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para v9; el autor recomienda variantes lite/mini/tiny para CPU/edge y menciona ONNX INT8 sin pérdida para la familia |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (pesos); código y SDK Apache-2.0 |
| Formato de pesos | safetensors (transformers con `trust_remote_code`); repo de 1,4 GB; soporte ONNX mencionado en la familia |
| Modelo base | hfl/chinese-roberta-wwm-ext-large |
| Tarea | text-classification / feature-extraction |
| Fecha de creacion | 12 de diciembre de 2026 |

## Arquitectura y entrenamiento

Yanwai v9 es un encoder tipo RoBERTa de 24 capas y dimensión oculta 1024 derivado de `hfl/chinese-roberta-wwm-ext-large`. Sobre el backbone se añaden cabeceras desacopladas para las cuatro dimensiones pragmáticas: emoción subyacente (7 clases: neutral, joy, sadness, anger, fear, disgust, surprise), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. La hostilidad superficial utiliza una cabecera *reply-pure* junto con un codificador secuencial fonético dual-stream del mandarín con invariancia al intercambio f↔h del mandarín meridional, lo que permite detectar insultos camuflados mediante homófonos, abreviaturas en pinyin (cnm, nmsl, sb) y emojis.

El entrenamiento emplea destilación de conocimiento *born-again* con dos profesores y pesos 0,50/0,50, y el modelo opera en cinco dominios contextuales: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`. El autor declara validación de fuga de datos (0 % de solapamiento con los benchmarks) mediante un script de auditoría (`scripts/audit_v6_leakage.py --synth-v9`). Los buffers de búsqueda fonética del mandarín están embebidos en `model.safetensors`, por lo que en inferencia no se requiere `pypinyin` ni el repositorio de entrenamiento. No se ha publicado en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, más allá de la mención a ToxiCN, CMMA y Comment1000 como fuentes upstream.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, distinguiendo la actitud real del hablante frente a la superficie sarcástica.
- Detección de sarcasmo e ironía dependiente de contexto en respuestas, hilos sociales, jerga de internet china y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso giro concesivo, cumplidos con doble filo, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar o universitaria.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas de pinyin, homófonos y abuso camuflado con emojis.
- Inferencia en cinco dominios contextuales (`standalone`, `social`, `dialogue`, `weibo-irony`, `event`), con API `model.predict()` que acepta `reply`, `context`, `previous`, `domain` y tokenizer.
- Compatibilidad con `transformers` 4.x y 5.x mediante `trust_remote_code=True`.
- Diseño de seguridad para menores y comunidades jóvenes.
- Demostración WASM totalmente local en el navegador (0 bytes subidos).
- Coherencia histórica y consistencia esperada en etiquetado probabilístico mediante cabeceras desacopladas.

## Casos de uso

- Moderación de mensajería instantánea para públicos jóvenes: el modelo clasifica en tiempo real respuestas en chats y detecta acoso implícito (exclusión escolar, manipulación) que las listas de palabras propias no capturan.
- Seguridad en relojes inteligentes y dispositivos infantiles: el dominio `dialogue` permite evaluar respuestas en conversaciones de grupo con baja latencia usando la familia lite o las variantes edge recomendadas por el autor.
- Detección de ciberacoso en redes sociales chinas (Weibo y similares): el dominio `weibo-irony` y `social` cubren sarcasmo moderno y agresiones camufladas en hilos públicos.
- Filtrado de homófonos y abreviaturas en pinyin: el codificador fonético embebido permite detectar insultos ofuscados (`cnm`, `nmsl`, `sb`, homófonos y emojis) sin mantenimiento manual de diccionarios.
- Análisis de eventos con victim blaming: el dominio `event` desambigua frases que en superficie suenan empáticas pero contienen hostilidad implícita, útil para moderación de comentarios sobre noticias o incidentes.
- Investigación en pragmática computacional: el modelo permite estudiar interacción entre emoción real, sarcasmo y hostilidad con estimaciones probabilísticas desacopladas por dimensión.
- Auditoría ética offline de conversaciones: el demo WASM local con 0 bytes subidos permite analizar conversaciones sensibles sin enviar datos a terceros.
- Detección de exclusión social y acoso implícito en entornos educativos: clasificación de mensajes en grupos de clase para alertar a tutores ante patrones de agresión pasiva.

## Benchmarks y rendimiento

Datos publicados en la model card (todos los benchmarks externos son zero-shot, con 0 % de solapamiento de entrenamiento):

| Benchmark | Metrica | Resultado de yanwai-v9 |
|---|---|---|
| SCCD social_thread (38.999 ejemplos) | Main metric | 0.8727 (AP 0.7032, BestF1 0.6694, ciberacoso implícito 0.7832) |
| ToxiCloakCN full-sentence homophones | homo_full | 0.8398 (select+cal 0.8541) |
| Tsinghua COLD test (5.323 ejemplos, zero-shot) | any AUC | 0.7835 (FPR 5.47 %, Precision 78.5 %) |
| Suite H (22 pares sarcasmo/hostilidad) | ROC AUC | 1.000 (22/22 pares, 0 falsos positivos; 14/14 irónicos, 0/8 fugas de no irónicos) |

Los metadatos de la model card también citan resultados de la familia de 5 niveles (lite, mini, tiny y v9) donde v9 se presenta como el techo de la familia. La información disponible no incluye MMLU, HumanEval, GSM8K ni benchmarks de generación, ya que el modelo es un clasificador y no un generador de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para v9; con 346,6 M de parámetros en FP32 se insinúa aproximadamente 1,4 GB de VRAM, y el repo ocupa 1,4 GB en el Hub. Para CPU/edge, el autor recomienda usar `yanwai-v9-lite` (118,4 M, INT8 ONNX de 123,6 MB con 6,1–20,4 ms en CPU 4 hilos), `yanwai-v9-mini` o `yanwai-v9-tiny`.
- GPU recomendadas: v9 se etiqueta como "cloud GPU highest-ceiling model", por lo que se orienta a GPU de servidor (A100, H100) o a GPUs de consumo con VRAM suficiente para 346,6 M de parámetros.
- Cabe en consumer GPU: sí, con margen amplio en las RTX con 8 GB o más en FP32/FP16; el límite práctico es la latencia deseada.
- Opciones de despliegue: `transformers` 4.x/5.x con `trust_remote_code`, ONNX (según la familia), y demo WASM local en el Space del autor. Para vLLM, llama.cpp, Ollama o TGI no se indica compatibilidad explícita en la información disponible (son encoders de clasificación, no modelos de generación).
- Latencia y throughput: no disponibles para v9. Como referencia, la variante lite reporta 6,1–20,4 ms por inferencia en CPU 4 hilos con ONNX INT8.

## Comparativa con modelos similares

No se publican en la información datos de otros modelos comparables externos. La propia card compara dentro de la familia Yanwai v9:

| Modelo | Parametros | SCCD social | Tsinghua COLD any | Suite H | Uso previsto |
|---|---|---|---|---|---|
| yanwai-v9 (esta ficha) | 346,6 M (24L) | 0.8727 | 0.7835 | 22/22 (AUC 1.000) | GPU / servidor, techo |
| yanwai-v9-lite | 118,4 M (12L) | 0.8718 | 0.7802 | 22/22 (0.977) | CPU/edge, ONNX INT8 |
| yanwai-v9-mini | No disponible | No disponible | No disponible | No disponible | Edge |
| yanwai-v9-tiny | No disponible | No disponible | No disponible | No disponible | Edge |

Alternativas de la categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0 en los pesos: uso comercial prohibido por los términos no comerciales heredados de los datasets upstream (ToxiCN, CMMA, Comment1000). Para uso comercial, el autor recomienda usar las familias yanwai-v11+, yanwai-santa, yanwai-nextgen o yanwai-v16.
- Solamente chino (zh): el modelo no está entrenado para otros idiomas ni mezcla de idiomas.
- Longitud de contexto no especificada: no hay datos publicados de ventana máxima; el uso esperado son respuestas y mensajes cortos, no documentos largos.
- Clasificador, no generador: no escribe texto ni puede usarse para resúmenes, código o diálogo; no soporta tool calling ni uso como agente.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero sí existe riesgo de falsos positivos en lenguaje figurado legítimo o discurso afectuoso; los benchmarks reportan FPR de 5,47 % en COLD test y 0 falsos positivos en Suite H, pero son contextos controlados.
- Sesgos potenciales heredados del backbone `chinese-roberta-wwm-ext-large` y de los datasets de entrenamiento, no cuantificados en la información disponible.
- Modelo etiquetado como "legacy academic release": el propio autor desaconseja su uso en producción comercial y remite a versiones posteriores.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código no auditado por `transformers` estándar.
- El repo tiene 1,4 GB y la familia edge se recomienda explícitamente para CPU/edge; usar v9 en entornos con limitaciones de memoria puede requerir cuantización adicional no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9
- Demo WASM local en el navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Colección yanwai-v11+: https://huggingface.co/collections/zha-chicken/yanwai-v11-chinese-pragmatics-and-hostility-family-6b1cd39be518af92e6453b80
- Colección yanwai-santa: https://huggingface.co/collections/zha-chicken/yanwai-santa-14b-distilled-zero-nc-pragmatics-family-6b30961306fc856a2c44a4b8
- Release yanwai-nextgen: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-nextgen
- Release yanwai-v16: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v16
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
