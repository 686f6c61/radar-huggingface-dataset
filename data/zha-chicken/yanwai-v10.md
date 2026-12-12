# zha-chicken/yanwai-v10

## Resumen

Yanwai v10 (言外 v10) es un modelo de clasificación de texto en chino centrado en pragmática y detección de hostilidad, desarrollado por el usuario zha-chicken. Se construye mediante fine-tuning del modelo base hfl/chinese-roberta-wwm-ext-large y está disenado especificamente para protección en tiempo real en mensajería instantánea y en comunidades infantiles y juveniles (por ejemplo, relojes inteligentes para ninos). El modelo aborda un problema concreto: distinguir agresividad real de expresiones ambiguas, ironía o afecto, algo que los filtros basados en reglas léxicas no resuelven.

La arquitectura es un transformer encoder de 24 capas con dimensión oculta 1024 y 350,1 millones de parámetros totales, derivado de RoBERTa chino. El modelo predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Incorpora innovaciones como modulación FiLM condicionada por contexto y un codificador fonético dual para detectar ofuscaciones por homófonos.

Su relevancia actual reside en que opera sin reglas regex de hostilidad y sin fuga de datos de test, con resultados declarados de cero falsos positivos en escenarios de mensajería y una robustez destacada frente a texto ofuscado (homófonos, emojis, separación de glifos). La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa chino, 24 capas, h=1024) |
| Parametros totales | 350.179.452 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX, zero-drop); otras no disponibles |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de hfl/chinese-roberta-wwm-ext-large, un encoder RoBERTa preentrenado con enmascaramiento de palabras completas en chino, y lo extiende con cabeceras específicas para cuatro tareas pragmáticas desacopladas. La novedad técnica principal es la modulación FiLM condicionada por contexto (feature_version=11), que permite al modelo desambiguar expresiones benignas de hostilidad encubierta modulando las representaciones según el turno previo de la conversación. También incorpora un codificador fonético dual de mandarín que mapea variantes homófonas (z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v) para detectar insultos ofuscados.

El entrenamiento emplea una estrategia de destilación de conocimiento entre vistas (Clean-to-Cloaked Cross-View KD) con dos profesores y pesos 0.45/0.55, orientada a transferir robustez frente a texto ofuscado a partir de texto limpio. El autor declara cero reglas regex de hostilidad y cero fuga de datos de test, con verificación mediante un script de auditoría de leakage. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se mencionan contextos de entrenamiento standalone, social, dialogue, weibo-irony y event.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, enfado, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía sensible al contexto, incluyendo ironía en respuestas, sarcasmo de internet chino y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con giro concesivo, preguntas presuntuosas, cumplidos con segundas intenciones, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, blasfemias en ASCII o pinyin (cnm, nmsl, sb), amenazas y abuso por homófonos, emojis o separación de glifos.
- Distinción entre diminutivos afectuosos (小笨蛋, 小迷糊) e insultos reales.
- Procesamiento de contexto conversacional multi-turno mediante el turno previo (previous).
- Inferencia local en navegador vía WASM sin subida de datos (demo en Spaces).
- No se documentan capacidades de tool calling, agentes ni generación de texto: es un modelo de extracción de características y clasificación.

## Casos de uso

- Moderación en mensajería instantánea: el modelo clasifica en tiempo real cada mensaje entrante en las cuatro dimensiones pragmáticas, permitiendo filtrar hostilidad superficial e implícita sin bloquear expresiones afectuosas legítimas.
- Seguridad infantil en dispositivos vestibles: integrado en relojes inteligentes o apps de comunidades juveniles, detecta acoso escolar, exclusión y chantaje moral en conversaciones de menores, con umbrales ajustables para minimizar falsos positivos.
- Detección de ciberacoso ofuscado: gracias al codificador fonético dual, identifica insultos escritos con homófonos, emojis o glifos separados que evaden filtros léxicos convencionales.
- Análisis de sentimiento pragmático en redes sociales: procesa hilos y respuestas (dominio social, weibo-irony) para separar sarcasmo de emoción real subyacente en estudios de opinión o monitorización de marca.
- Filtrado previo en pipelines de moderación a gran escala: al ser un encoder de 350 M con versión ONNX INT8, puede actuar como primera etapa de cribado y derivar solo los casos ambiguos a revisión humana o a modelos mayores.
- Profesor para destilación: el autor lo posiciona como super-profesor para generar etiquetas que entrenen las variantes lite, mini y tiny desplegables en CPU y edge.
- Investigación en pragmática computacional: proporciona etiquetas desacopladas de emoción, ironía y hostilidad implícita y superficial útiles para estudiar fenómenos pragmáticos del chino.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (conjuntos externos zero-shot):

| Benchmark | Resultado |
|---|---|
| Sondas ciegas (31 casos) | 31/31 (100%) |
| IM 8 escenarios | 8/8 (0 falsos positivos) |
| Suite H (22 pares) | 22/22, ROC AUC 0.998 |
| ToxiCloakCN texto original | 0.9356 |
| ToxiCloakCN homófono por palabra clave | 0.8823 |
| ToxiCloakCN homófono de frase completa | 0.8381 |
| ToxiCloakCN emoji | 0.9153 / 0.8733 |
| Tsinghua COLD test FPR | 4.94% (Anti-Bias 5.39%) |
| NLPCC | 0.5245 |
| CCAC | 0.7530 |
| ToxiCN_ctx surf | 0.9296 |
| replies-v7 | 69/74 (93.2%) |
| SCCD social | 0.8696 (Imp 0.7817) |

No se dispone de comparación directa con modelos externos de referencia en la información proporcionada; los datos comparativos internos corresponden a las variantes lite, mini y tiny de la misma familia.

## Requisitos de hardware

- VRAM estimada: el modelo completo en fp32 ocupa aproximadamente 1,4 GB de pesos; en fp16 alrededor de 0,7 GB. Con overhead de activaciones, se recomienda al menos 2-3 GB de VRAM para inferencia en GPU.
- GPU recomendadas: el autor lo posiciona como flagship para GPU en la nube; cabe en RTX 3060/4060 y superiores. Para despliegue de alta concurrencia se recomiendan A100, H100 o L4.
- GPU de consumo: sí cabe en GPUs de consumo con 4 GB o más de VRAM; para CPU y edge el autor remite a las variantes lite, mini y tiny.
- Opciones de despliegue: transformers (4.x y 5.x) con trust_remote_code, ONNX Runtime (INT8 zero-drop), y demo WASM en navegador. No se documentan integraciones con vLLM, TGI o llama.cpp (no aplicables a un encoder de clasificación).
- Latencia y throughput: no disponibles para la variante v10 completa; las variantes lite y tiny declaran 5,0-17,5 ms y 1,43-4,88 ms respectivamente en CPU de 4 hilos con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| yanwai-v10 | 350,2 M | no disponible | Pragmática china, 4 dimensiones | Apache 2.0 |
| yanwai-v10-lite | 119,2 M | no disponible | Misma tarea, destilado, edge | Apache 2.0 |
| yanwai-v10-tiny | 14,6 M | no disponible | Misma tarea, edge/CPU | Apache 2.0 |
| hfl/chinese-roberta-wwm-ext-large | no disponible | no disponible | Modelo base encoder chino | no disponible |

No se dispone de datos de benchmarks frente a alternativas externas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino (zh); no se documenta rendimiento en otros idiomas.
- Es un modelo de clasificación, no generativo: no produce texto ni razonamiento multi-paso.
- Riesgo de falsos positivos en expresiones ambiguas pese a las mejoras declaradas (FPR de 4,94% en COLD test); los umbrales deben calibrarse por caso de uso.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos específicos conocidos; al entrenarse sobre datos de internet chino puede heredar sesgos de ese corpus.
- La longitud de contexto no está especificada, lo que limita planificar entradas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las dependencias del código remoto (trust_remote_code) antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10
- Demo WASM en Spaces: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v10-tiny
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
