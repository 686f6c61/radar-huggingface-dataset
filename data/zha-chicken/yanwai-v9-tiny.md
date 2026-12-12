# zha-chicken/yanwai-v9-tiny

## Resumen

Yanwai v9 Tiny es un modelo de clasificación de texto en chino centrado en pragmática, detección de sarcasmo, hostilidad implícita y hostilidad superficial, desarrollado por el usuario zha-chicken. Se presenta como un modelo puramente neuronal de extremo a extremo (sin reglas regex para hostilidad) orientado a la protección en tiempo real de menores en aplicaciones de mensajería y comunidades infantiles, como relojes inteligentes. Deriva del modelo base hfl/minirbt-h256 mediante destilación de conocimiento de dos profesores (dual-teacher KD con pesos 0,45/0,55).

El modelo tiene 14.298.108 parámetros (6 capas, dimensión oculta 256) y una ventana de contexto no especificada en la información disponible, aunque está diseñado para frases cortas y conversaciones de mensajería. Su propuesta de valor es el despliegue 100 % local: se ofrece una versión ONNX cuantizada a INT8 por canal de 15,06 MB que mantiene paridad total con FP32, con latencias de 1,13-5,40 ms en CPU de un hilo y 1,17-4,35 ms en cuatro hilos.

Es relevante porque aborda la ambigüedad pragmática del chino (sarcasmo, cumplidos con doble filo, gaslighting, abreviaturas de insultos en pinyin como "cnm" o "nmsl", homófonos y emojis) sin enviar datos a la nube, un requisito habitual en productos dirigidos a menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniRBT, 6 capas, h=256), con cabecera de clasificación multicabecera (4 dimensiones pragmáticas) y codificador fonético de mandarín de doble flujo |
| Parametros totales | 14.298.108 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por canal (QUInt8 ONNX); pesos FP32 en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de hfl/minirbt-h256, un encoder Transformer compacto de 6 capas y dimensión oculta 256, al que se añaden cabeceras específicas para predecir cuatro dimensiones desacopladas: emoción subyacente de 7 clases (neutral, alegría, tristeza, ira, miedo, asco, sorpresa), sarcasmo/ironía, hostilidad implícita y hostilidad superficial. La hostilidad superficial se separa mediante una cabecera "reply-pure" y un codificador fonético de secuencias en mandarín con invariancia a la confusión f↔h del mandarín meridional, lo que permite detectar insultos camuflados con homófonos o abreviaturas en pinyin.

El entrenamiento emplea destilación de conocimiento de dos profesores (dual-teacher KD con pesos 0,45/0,55), según la model card. El autor declara cero reglas regex para hostilidad y cero fuga de datos de test (verificado con un script de auditoría de leakage, feature_version=10). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se mencionan contextos de entrenamiento: standalone, social, dialogue, weibo-irony y event. Los buffers de búsqueda fonética del mandarín están embebidos en el propio model.safetensors, de modo que la inferencia no requiere pypinyin ni el repositorio de entrenamiento.

## Capacidades

- Clasificación de emoción subyacente en 7 clases, distinguiendo la actitud real del hablante del contenido literal sarcástico.
- Detección de sarcasmo e ironía dependiente del contexto (respuestas, hilos sociales, ironía de internet china, eventos narrativos).
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso apoyo, cumplidos con doble filo, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión social.
- Detección de hostilidad superficial: insultos directos, abreviaturas de insultos en pinyin (cnm, nmsl, sb), amenazas y abuso camuflado con homófonos o emojis.
- Procesamiento de distintos dominios de entrada: standalone, social, dialogue, weibo-irony y event.
- Inferencia 100 % local y offline, apta para WASM en navegador y dispositivos de borde.
- No se documenta soporte de tool calling, agentes ni multimodalidad; es un modelo de clasificación, no generativo.

## Casos de uso

- Moderación en relojes inteligentes infantiles: el modelo clasifica mensajes entrantes en local (15,06 MB, latencias de milisegundos) y puede bloquear o avisar de hostilidad sin subir los chats del menor a la nube.
- Moderación de chats de comunidades juveniles: integrado en el backend o en el cliente, detecta exclusión social encubierta y agresividad pasiva en hilos de mensajería mediante el dominio social.
- Filtro de comentarios en foros y redes: con el dominio weibo-irony identifica ironía y sarcasmo que los filtros léxicos tradicionales no capturan, reduciendo falsos negativos en contenido aparentemente neutro.
- Detección de acoso camuflado con homófonos y emojis: el codificador fonético permite detectar variantes ofuscadas de insultos (por ejemplo, sustituciones f↔h) que evaden listas de palabras.
- Análisis de conversaciones multi-turno: el dominio dialogue permite evaluar una respuesta en función del mensaje previo, útil para detectar respuestas hostiles a preguntas inocuas (como el ejemplo de exclusión en el fútbol del colegio).
- Demo en navegador con privacidad total: la versión ONNX se ejecuta en WASM del lado del cliente, lo que permite ofrecer una herramienta de análisis de texto sin enviar datos al servidor.
- Señalización previa para revisión humana: como clasificador de bajo coste, puede priorizar mensajes para moderadores humanos en plataformas con gran volumen.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación zero-shot, sin solapamiento con entrenamiento):

| Benchmark | Metrica | yanwai-v9-tiny |
|---|---|---|
| SCCD social (38.999) | ROC AUC | 0,8172 |
| ToxiCloakCN base | ROC AUC | 0,8945 |
| ToxiCloakCN homo_kw | ROC AUC | 0,8297 |
| ToxiCloakCN homo_full | ROC AUC | 0,8201 |
| ToxiCloakCN emoji_kw | ROC AUC | 0,8675 |
| Tsinghua COLD test (5.323) any | F1 balanceado | 0,7356 |
| Tsinghua COLD test (5.323) surf | F1 balanceado | 0,7660 |
| Suite H (22 pares) | Victorias / AUC | 22/22, AUC 1,000, 0 FP |
| Sonda ciega de 31 preguntas | Aciertos | 31/31 (100 %) |
| IM Stream (8 escenarios) | Aciertos | 8/8 (0 FP) |
| Insultos cortos | Aciertos | 15/15 |
| ONNX INT8 (4 hilos CPU) | Latencia p50 | 1,17–2,83 ms |

La model card indica además una mejora de +3,87 puntos de F1 balanceado en COLD test respecto a v8-tiny.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (14,3 M de parámetros); la versión ONNX INT8 ocupa 15,06 MB en disco y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con más de 1 GB de memoria (GTX 1050, RTX 3050, etc.) sirve.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde (relojes inteligentes, navegador vía WASM).
- Opciones de despliegue: transformers (con trust_remote_code=True), ONNX Runtime (incluido WASM), y presumiblemente llama.cpp/Ollama no aplican por ser un modelo de clasificación, no generativo.
- Latencia: 1,13-5,40 ms p50 en CPU de un hilo; 1,17-4,35 ms p50 en CPU de cuatro hilos (según la model card). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | ONNX INT8 | SCCD social | COLD test (surf) | Suite H | Licencia |
|---|---|---|---|---|---|---|
| yanwai-v9-tiny | 14,3 M | 15,06 MB | 0,8172 | 0,7660 | 22/22 | Apache 2.0 |
| yanwai-v9-mini | 56,6 M | 109,5 MB | 0,8495 | 0,7800 | 22/22 | Apache 2.0 |
| yanwai-v9-lite | 118,4 M | 123,6 MB | 0,8718 | 0,8139 | 22/22 | Apache 2.0 |
| yanwai-v9 | 346,6 M | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Las alternativas de la misma familia ofrecen mayor precisión a costa de tamaño y latencia; el modelo tiny prioriza el despliegue en borde. No se dispone de comparación con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no se ha validado para otros idiomas.
- Longitud de contexto no documentada; está pensado para frases cortas y conversaciones de mensajería, no para documentos largos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación; los benchmarks reportados son del propio autor y deben interpretarse con cautela.
- Sesgos potenciales derivados de los datos de entrenamiento (contenido de internet chino, Weibo, foros), no auditados de forma independiente en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones de los modelos base (hfl/minirbt-h256) y de los datasets empleados en la destilación.
- Requiere trust_remote_code=True para cargar el modelo, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- La detección de hostilidad implícita es intrínsecamente ambigua; se recomienda usar las salidas como señal para revisión humana, no como decisión automática definitiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-tiny
- Demo en Spaces (WASM local): https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/minirbt-h256
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Variante mini: https://huggingface.co/zha-chicken/yanwai-v9-mini
- Variante completa: https://huggingface.co/zha-chicken/yanwai-v9
