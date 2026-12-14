# rayenbm/phishguard-decision

## Resumen

PhishGuard decision model v20261211-1155 es un clasificador binario de texto especializado en detectar mensajes fraudulentos (phishing por SMS o chat). Lo desarrolla el equipo PhishGuard bajo el identificador rayenbm y se distribuye con licencia Apache 2.0. El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder de 494 millones de parametros, y se ajusta mediante LoRA para emitir una etiqueta binaria: 1 para estafa y 0 para mensaje legitimo.

El problema que resuelve es concreto: filtrar smishing y fraudes conversacionales en entornos multilingues (frances, arabe e ingles) antes de que el usuario interactue con un enlace o facilite datos personales. El entrenamiento se hizo sobre 5926 mensajes etiquetados y enmascarados con etiquetas como [PHONE], [CARD], [ACCOUNT] y [CIN], lo que reduce la exposicion de datos personales y permite que el modelo aprenda patrones estructurales del fraude en lugar de memorizar numeros.

Su relevancia practica radica en el tamano reducido (0,5B) y en el diseño de integracion: dentro del sistema PhishGuard, la salida del modelo se pondera con reglas de seguridad fijas, de modo que puede endurecer un veredicto pero nunca suavizarlo ni anular una lista negra de enlaces. Esto lo convierte en un componente de senal, no en un arbitro autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), ajuste LoRA sobre Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.034.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Frances, arabe, ingles (recomendados: ingles y frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning con LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder denso de 0,5B parametros. La tarea se reformula como clasificacion de texto: el modelo emite una decision binaria sobre si un mensaje es estafa (1) o legitimo (0). El repositorio ocupa 3,0 GB, coherente con pesos en precision completa o media mas los artefactos del adaptador.

El conjunto de entrenamiento consta de 5926 mensajes etiquetados y enmascarados, procedentes de conjuntos publicos (NCSU SMS phishing, UCI SMS Spam Collection, conjunto bilingue de Al Hinai) y de mensajes validados por el propio equipo PhishGuard. El preprocesado sustituye numeros de telefono, tarjetas, cuentas e identificadores por etiquetas como [PHONE], [CARD], [ACCOUNT] y [CIN]. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La innovacion destacable no esta en la arquitectura sino en el diseño de seguridad del sistema: la salida del clasificador se combina con reglas fijas que solo permiten incrementar la severidad del veredicto. Esta restriccion de monotonia evita que un falso negativo del modelo desactive una deteccion previa por lista negra.

## Capacidades

- Clasificacion binaria de mensajes SMS y de chat como estafa o legitimo.
- Deteccion de smishing multilingue en frances, arabe e ingles, con recomendacion explicita de uso en ingles y frances.
- Robustez frente a ofuscacion de datos personales gracias al enmascarado de numeros de telefono, tarjetas, cuentas e identificadores.
- Integracion como senal dentro de un pipeline con reglas de seguridad que solo pueden endurecer el veredicto.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Filtrado de SMS entrantes en operadores y agregadores: el modelo clasifica cada mensaje antes de la entrega y permite bloquear o marcar advertencias en funcion del umbral de precision elegido.
- Moderacion de chats de mensajeria: integrado en el backend de una aplicacion de chat, evalua mensajes de desconocidos y activa avisos cuando la probabilidad de estafa supera el umbral operativo.
- Pasarela de seguridad para banca movil: al recibir un SMS con un enlace, el clasificador aporta una senal que se combina con la lista negra de dominios del banco; las reglas fijas garantizan que el modelo nunca rebaje una alerta ya existente.
- Proteccion de usuarios mayores o vulnerables: despliegue en el cliente o en el servidor para marcar mensajes sospechosos con una explicacion y un boton de reporte, usando el umbral del 85 % para minimizar falsas alarmas.
- Enriquecimiento de datasets de fraude: el modelo sirve como etiquetador preliminar para triar grandes volumenes de mensajes y priorizar la revision humana de los casos dudosos.
- Investigacion en deteccion de phishing: al ser pequeno y de licencia permisiva, permite reproducir experimentos de clasificacion de smishing multilingue y comparar estrategias de enmascarado de datos personales.
- Filtro previo en pasarelas de correo o SMS empresarial: descarta mensajes fraudulentos antes de que lleguen a la bandeja del empleado, reduciendo la superficie de ataque de ingenieria social.

## Benchmarks y rendimiento

Resultados sobre 1611 mensajes no vistos en entrenamiento, segun la model card:

| Umbral | Precision | Recall | Tasa de falsas alarmas |
|---|---|---|---|
| 50 % | 0,975 | 0,980 | 0,008 |
| 85 % | 0,985 | 0,966 | No disponible |

Desglose por idioma:

| Idioma | Mensajes | Precision | Recall | Falsas alarmas |
|---|---|---|---|---|
| Arabe (ar) | 180 | 0,786 | 0,880 | 0,039 |
| Ingles (en) | 1205 | 0,991 | 0,988 | 0,003 |
| Frances (fr) | 226 | 0,977 | 0,977 | 0,005 |

No se han publicado comparaciones con otros modelos de clasificacion de phishing en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 0,5B en FP16 requiere aproximadamente 1 GB de pesos; en cuantizacion de 8 bits o 4 bits baja de 0,5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes en servidor, A100 o H100 ofrecen margen de sobra.
- Cabe en GPU consumer y en CPU: el tamano reducido permite inferencia en portatiles y en entornos con recursos limitados.
- Opciones de despliegue: transformers con el pipeline de text-classification, vLLM o TGI para servicio de alto rendimiento, y llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de milisegundos por mensaje en GPU media, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhishGuard decision (este modelo) | 0,5B | No disponible | Clasificacion binaria de phishing SMS/chat | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en la informacion | Generacion de texto instructiva | Apache 2.0 | Hugging Face |
| Clasificadores clasicos de spam (p. ej. Naive Bayes/SVM sobre TF-IDF) | No aplica | No aplica | Clasificacion de spam | Variable | Bibliotecas estandar |

La comparacion con modelos de la misma categoria es limitada: no se dispone de resultados de clasificadores de phishing comparables publicados en la informacion proporcionada. Frente a su modelo base, PhishGuard sustituye la generacion libre por una decision binaria calibrada; frente a clasificadores clasicos, aporta comprension semantica multilingue y robustez ante variaciones de redaccion.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en arabe (precision 0,786) que en ingles y frances; el autor recomienda solo estos dos ultimos idiomas.
- Riesgo de falsos negativos: la tasa de fallo en arabe (0,039 de falsas alarmas y recall 0,88) implica que una parte de los mensajes fraudulentos puede pasar el filtro.
- Riesgo de alucinacion no aplica en sentido estricto al ser clasificacion, pero el modelo puede producir veredictos erroneos en mensajes fuera de la distribucion de entrenamiento (nuevos formatos de estafa, canales distintos de SMS o chat).
- El modelo no debe usarse como unico mecanismo de decision: el diseño del sistema exige combinarlo con reglas fijas y listas negras, ya que su salida solo puede endurecer, nunca suavizar, un veredicto previo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta garantias ni soporte; conviene revisar las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- No se documentan sesgos especificos, pero el desequilibrio de idiomas del dataset (1205 mensajes en ingles frente a 180 en arabe) puede trasladarse a un sesgo de rendimiento por idioma.
- El enmascarado de datos personales es una salvaguarda de privacidad, pero no se detalla su cobertura completa; mensajes con formatos no contemplados podrian conservar informacion sensible.
- No hay informacion sobre longitud maxima de contexto soportada, lo que limita la planificacion de despliegues con mensajes muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayenbm/phishguard-decision
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset NCSU SMS phishing: no disponible en la informacion proporcionada
- Dataset UCI SMS Spam Collection: no disponible en la informacion proporcionada
- Conjunto bilingue de Al Hinai: no disponible en la informacion proporcionada
- Paper, blog o repositorio del proyecto PhishGuard: no disponible en la informacion proporcionada
