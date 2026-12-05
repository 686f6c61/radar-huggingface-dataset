# SafeTechDev/Russian-Spam-classifier

## Resumen

El modelo `SafeTechDev/Russian-Spam-classifier` (denominado internamente AIMS-RU-Binary-Spam-Classifier) es un clasificador binario de spam para mensajes en ruso, desarrollado por el usuario SafeTechDev como parte del proyecto AIMS (AI Moderation System). Se trata de un fine-tuning de `DeepPavlov/rubert-base-cased`, un encoder BERT en su variante cased entrenado originalmente sobre corpus rusos, al que se le ha añadido una cabeza de clasificación lineal que produce un unico logit transformado mediante sigmoide en una probabilidad de spam.

El problema que resuelve es concreto: moderar automaticamente mensajes en chats publicos de Telegram en ruso, distinguiendo entre contenido seguro (SAFE) y spam (SPAM). Su relevancia practica radica en un precision declarado de 0,99, lo que minimiza los falsos positivos, un requisito critico cuando la moderacion es automatica y no debe silenciar a usuarios legitimos por error. El recall es mas bajo (0,93), lo que implica que deja pasar aproximadamente un 7 por ciento del spam real.

Arquitectura transformer encoder-only de tipo BERT, con aproximadamente 178 millones de parametros (arquitectura rubert-base), contexto de 512 tokens teoricos aunque el modelo se entrena y evalua con `max_length` de 40 tokens, y licencia MIT que permite uso comercial. El repositorio ocupa 20,6 GB, un tamano desproporcionado para un modelo base de este tamano, lo que sugiere la presencia de multiples checkpoints o artefactos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base, cased) |
| Parametros totales | no disponible (arquitectura rubert-base, del orden de 178 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens teoricos; `max_length` de inferencia configurado a 40 |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin GGUF publicado) |
| Idiomas soportados | ruso (ru) unicamente |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch) con cabeza personalizada; no compatible con `pipeline` estandar |

## Arquitectura y entrenamiento

El modelo parte del encoder `DeepPavlov/rubert-base-cased` y anade una cabeza de clasificacion secuencial compuesta por `Dropout(0.2)` seguido de `Linear(hidden_size, 1)`. El pooling se realiza tomando el embedding del token `[CLS]` de la ultima capa oculta. La salida es un unico logit que se pasa por sigmoide para obtener la probabilidad de la clase SPAM. El entrenamiento utiliza `BCEWithLogitsLoss` con un `pos_weight` que compensa el desbalance entre clases SAFE y SPAM, un detalle relevante porque los datasets de moderacion suelen estar fuertemente sesgados hacia mensajes legitimos.

Los datos de entrenamiento provienen de mensajes recogidos en chats publicos activos de Telegram durante el periodo otono-invierno de 2025-2026, segun la model card. La evaluacion se realizo sobre el dataset externo `alt-gnome/telegram-spam`, declarado como no solapado con el conjunto de entrenamiento, lo que aporta cierta garantia de que las metricas reflejan generalizacion y no sobreajuste al dominio de entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico algun proceso de RLHF o DPO (no aplicable en un clasificador discriminativo de este tipo).

Una innovacion practica destacable es la recomendacion explicita de normalizacion de texto previa a la inferencia, que el autor indica haber aplicado durante el entrenamiento. Esta normalizacion elimina el "espaciado" del texto (`п.р.и.в.е.т.` a `привет`), sustituye homoglifos de otros alfabetos (latinas y griegas que imitan cirilicas) por sus equivalentes cirilicos, elimina enlaces y comandos de bot, colapsa letras repetidas y pasa el texto a minusculas. Este preprocesado es defensivo frente a tecnicas habituales de evasion de filtros antispam.

## Capacidades

- Clasificacion binaria de texto en ruso: devuelve etiqueta SPAM o SAFE mas una probabilidad calibrada (por defecto, umbral 0,7).
- Deteccion de spam en mensajes cortos de chat: disenado para entradas de hasta 40 tokens, lo que encaja con la longitud tipica de mensajes de Telegram.
- Robustez frente a ofuscacion textual si se aplica la normalizacion recomendada (homoglifos, espaciado artificial, repeticion de letras).
- Inferencia ligera: al ser un encoder BERT base con cabeza lineal, el coste computacional por mensaje es bajo y apto para procesamiento en tiempo real.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada al ruso; el autor advierte que en otros idiomas no se garantiza calidad.

## Casos de uso

- Moderacion automatica de grupos publicos de Telegram en ruso: el modelo clasifica cada mensaje entrante y, con umbral ajustado, puede marcar o retener automaticamente mensajes con alta probabilidad de spam. El precision de 0,99 reduce el riesgo de sancionar a usuarios legitimos, algo critico en comunidades activas.
- Filtrado previo en pipelines de moderacion humana: usar el modelo como primera capa de triaje que descarta el ruido evidente y escala solo los casos dudosos a revisores humanos, reduciendo la carga manual en funcion del volumen de mensajes.
- Proteccion de canales de soporte y atencion al cliente en ruso: integrar el clasificador en el flujo de entrada para bloquear mensajes promocionales o fraudulentos antes de que lleguen a los agentes, aprovechando su baja latencia.
- Deteccion de campanas de spam coordinadas: al ser un modelo ligero, puede desplegarse sobre el flujo completo de mensajes de multiples chats y agregar las probabilidades por usuario o por ventana temporal para identificar patrones.
- Investigacion sobre moderacion en plataformas de mensajeria: el modelo y su dataset de referencia (`alt-gnome/telegram-spam`) sirven como linea base reproducible para comparar tecnicas de deteccion de spam en ruso, un idioma con menos recursos que el ingles en este dominio.
- Filtrado en bots de comunidad y sistemas de reputacion: incorporar la probabilidad de spam como senal en un sistema de puntuacion de usuarios, por ejemplo para limitar la visibilidad de mensajes de cuentas nuevas con alta probabilidad de spam.
- Preprocesado en sistemas de analitica de conversaciones: descartar mensajes clasificados como SPAM antes de alimentar pipelines de analisis de sentimiento o topic modeling, evitando que el ruido promocional contamine las metricas.

## Benchmarks y rendimiento

Evaluacion declarada por el autor sobre el dataset externo `alt-gnome/telegram-spam`:

| Metrica | Valor |
|---|---|
| F1 | 0,96 |
| Precision | 0,99 |
| Recall | 0,93 |

No se han publicado resultados comparativos con otros modelos de deteccion de spam en ruso en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el encoder base con cabeza lineal (del orden de 700 MB de pesos), mas el overhead de activaciones segun el tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para estas aceleradoras y su uso principal sera CPU o GPU de gama baja.
- Cabe en cualquier GPU consumer moderna e incluso en CPU para cargas moderadas; la latencia por mensaje en CPU es del orden de milisegundos a decenas de milisegundos segun el hardware.
- Opciones de despliegue: el modelo no es compatible con `transformers.pipeline` estandar por la cabeza personalizada, por lo que requiere el codigo de carga manual que proporciona el autor. Puede servirse mediante un wrapper propio con FastAPI o TorchServe; no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI sin conversion previa a un formato compatible.
- Throughput estimado: no disponible en la informacion proporcionada, aunque por el tamano del modelo y la longitud de entrada (40 tokens) se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeTechDev/Russian-Spam-classifier | ~178 M (rubert-base) | 512 (uso a 40) | Clasificador binario fine-tuned | MIT | Hugging Face |
| DeepPavlov/rubert-base-cased | ~178 M | 512 | Encoder base sin fine-tuning para spam | Apache 2.0 (segun modelo original) | Hugging Face |
| Modelos de moderacion multilingues genericos | no disponible | variable | Clasificacion zero-shot o fine-tuning | variable | Hugging Face |

No se dispone de datos de benchmarks de alternativas especificas de deteccion de spam en ruso en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Entrenado y validado exclusivamente sobre texto en ruso; el rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- El modelo clasifica mensajes individuales sin contexto de la conversacion, por lo que no detecta spam que solo se revela al analizar varios mensajes seguidos.
- El umbral de 0,7 es un valor por defecto; el autor recomienda ajustarlo segun el dominio de produccion, ya que la relacion precision/recall varia. Un umbral mas bajo aumenta el recall pero eleva los falsos positivos.
- El recall de 0,93 implica que aproximadamente un 7 por ciento del spam real no se detecta con el umbral por defecto.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador, no un generador), pero si existe riesgo de clasificacion erronea en textos ambiguos o en variedades de spam no representadas en el entrenamiento.
- La normalizacion de texto previa es practicamente obligatoria para replicar el rendimiento declarado; omitirla puede degradar las metricas frente a tecnicas de ofuscacion.
- El repositorio ocupa 20,6 GB, un tamano anormalmente grande para un modelo de este tipo, lo que puede indicar checkpoints redundantes o artefactos no documentados; conviene revisar el contenido antes de descargarlo completo.
- La licencia MIT permite uso comercial, pero el modelo base `DeepPavlov/rubert-base-cased` tiene su propia licencia que debe verificarse por separado para cumplir con todas las condiciones.
- No es compatible con el pipeline estandar de `transformers`; requiere codigo de carga personalizado, lo que anade friccion de integracion y mantenimiento.
- El modelo no ha sido auditado de forma independiente; las metricas son las declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafeTechDev/Russian-Spam-classifier
- Modelo base: https://huggingface.co/DeepPavlov/rubert-base-cased
- Dataset de evaluacion: https://huggingface.co/datasets/alt-gnome/telegram-spam
- Perfil del autor: https://huggingface.co/SafeTechDev
