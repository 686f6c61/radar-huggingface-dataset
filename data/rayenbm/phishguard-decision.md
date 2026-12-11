# rayenbm/phishguard-decision

## Resumen

PhishGuard decision model v20261210-2022 es un clasificador binario de texto especializado en la deteccion de mensajes fraudulentos (phishing y smishing) en SMS y chats. Lo desarrolla el equipo PhishGuard (usuario rayenbm en Hugging Face) mediante un ajuste fino con LoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder de 0,5 mil millones de parametros. El modelo devuelve una etiqueta binaria: 1 para mensaje fraudulento y 0 para mensaje legitimo.

El modelo resuelve un problema concreto de seguridad: filtrar mensajes de texto sospechosos en entornos de mensajeria, con especial atencion a la proteccion de datos personales mediante el enmascarado de numeros de telefono, tarjetas, cuentas y numeros de identidad. Se entreno sobre 4656 mensajes etiquetados procedentes de conjuntos publicos (NCSU SMS phishing, UCI SMS Spam Collection, Al Hinai bilingual set) y de mensajes validados internamente por el equipo.

Es relevante por su tamano reducido (494 millones de parametros, aproximadamente 1 GB de repo) y su licencia Apache 2.0, que permite despliegue comercial sin restricciones. No obstante, el propio autor advierte que el rendimiento recomendado es para ingles; en arabe el recall cae al 68 % y el conjunto de validacion en frances es muy pequeno (43 mensajes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), ajuste fino con LoRA |
| Parametros totales | 494.034.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr, ar, en (recomendado: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder denso de 494 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA para convertir la tarea generativa original en una clasificacion binaria de texto (pipeline text-classification). El entrenamiento utilizo 4656 mensajes etiquetados y enmascarados: los numeros personales se sustituyen por etiquetas como [PHONE], [CARD], [ACCOUNT] y [CIN], lo que reduce el riesgo de que el modelo memorice datos sensibles y permite generalizar patrones de fraude independientemente del dato concreto.

Los datos de entrenamiento combinan conjuntos publicos (NCSU SMS phishing, UCI SMS Spam Collection, Al Hinai bilingual set) con mensajes validados por el equipo PhishGuard. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que, en produccion, la salida del modelo se pondera con reglas de seguridad fijas: el clasificador puede endurecer un veredicto pero nunca suavizarlo, y nunca anula una URL en lista negra.

## Capacidades

- Clasificacion binaria de mensajes SMS y chat: fraudulento (1) o legitimo (0).
- Deteccion de phishing y smishing en texto corto.
- Enmascarado de datos personales en la entrada ([PHONE], [CARD], [ACCOUNT], [CIN]).
- Multilinguee en frances, arabe e ingles, con rendimiento optimo en ingles.
- Integracion como componente de decision dentro de un sistema de reglas de seguridad mayor.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajeria: el modelo clasifica cada mensaje entrante antes de entregarlo al usuario, con una tasa de falsa alarma del 1,1 % en ingles que limita el bloqueo erroneo de mensajes legitimos.
- Proteccion de banca movil: integrado en la app del banco para advertir al cliente cuando un SMS recibido contiene patrones de phishing, combinando la salida del modelo con listas negras de enlaces.
- Moderacion de chats de atencion al cliente: deteccion de mensajes fraudulentos enviados a traves de canales de soporte, con el enmascarado previo de datos personales para cumplir requisitos de privacidad.
- Analisis por lotes de corpus de SMS: clasificacion masiva de conjuntos de mensajes para estudios de fraude o auditorias de seguridad, aprovechando el reducido coste de inferencia de un modelo de 0,5 B.
- Capa secundaria de un antivirus o antispam movil: el modelo actua como segunda opinion sobre mensajes que las reglas heuristicas no resuelven, pudiendo endurecer el veredicto pero nunca rebajarlo.
- Sistema de alertas en tiempo real para operadores de telecomunicaciones: clasificacion de bajo coste en el borde (edge) gracias al tamano de 1 GB del repositorio, adecuado para despliegue en servidores modestos.

## Benchmarks y rendimiento

Resultados sobre 1293 mensajes no vistos en entrenamiento, segun la model card:

| Umbral | Precision | Recall | Tasa de falsa alarma |
|---|---|---|---|
| 50 % | 0,975 | 0,973 | 0,011 |
| 85 % | 0,987 | 0,973 | no disponible |

Desglose por idioma:

| Idioma | Mensajes | Precision | Recall | Falsas alarmas |
|---|---|---|---|---|
| ar | 52 | 0,895 | 0,68 | 0,074 |
| en | 1198 | 0,977 | 0,991 | 0,009 |
| fr | 43 | 1,0 | 1,0 | no disponible |

No se han publicado comparaciones con otros modelos de clasificacion de phishing en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision completa (fp16) para un modelo de 494 M de parametros; aproximadamente 1 GB en cuantizacion de 8 bits y menos de 0,5 GB en 4 bits (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en CPU para cargas por lotes.
- Cabe en GPU consumer y en hardware de gama baja; el repo de 1 GB es adecuado para despliegue en el borde.
- Opciones de despliegue: transformers (pipeline text-classification), vLLM, llama.cpp u Ollama si se convierte a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhishGuard decision | 494 M | no disponible | Clasificacion phishing SMS | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | Generacion de texto | Apache 2.0 | Hugging Face |
| Clasificadores de spam tipo Naive Bayes / SVM | no disponible | no disponible | Clasificacion de spam | variable | multiples |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento degradado en arabe: recall del 68 % y tasa de falsa alarma del 7,4 % sobre solo 52 mensajes de validacion.
- El conjunto de validacion en frances es muy reducido (43 mensajes), por lo que las metricas perfectas no son estadisticamente concluyentes.
- El autor recomienda explicitamente el uso en ingles.
- Riesgo de alucinacion o clasificacion erronea en mensajes con estructuras no vistas durante el entrenamiento.
- El modelo no sustituye a un sistema completo de seguridad: en PhishGuard su salida se pondera con reglas fijas y nunca anula una lista negra de enlaces.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques adversariales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- La fecha de creacion del repositorio (2026-12-10) y el nombre de version sugieren un caracter experimental; no hay descargas ni likes registrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rayenbm/phishguard-decision
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Conjunto UCI SMS Spam Collection: no disponible en la informacion proporcionada
- Conjunto NCSU SMS phishing: no disponible en la informacion proporcionada
- Conjunto Al Hinai bilingual: no disponible en la informacion proporcionada
