# SoraionAI/Sora-Armour-Mini

## Resumen

Sora-Armour-Mini es un ajuste fino de Qwen3-4B-Instruct-2507 desarrollado por SoraionAI y orientado a asistencia en ciberseguridad practica: explicacion de estafas, phishing, gestion de contrasenas y seguridad de cuentas. El modelo se distribuye en formato GGUF (archivo `Qwen3-4B-Instruct-2507.Q4_K_M.gguf`) junto a un Modelfile de Ollama, lo que permite ejecutarlo en local con llama.cpp, Ollama o LM Studio sin depender de APIs externas.

Cuenta con 4.022.468.096 parametros de pesos segun los metadatos del Hub y un tamano de repositorio de 2,5 GB. Su ajuste se realizo sobre Qwen3 con 850 ejemplos de identidad y 2000 ejemplos de ciberseguridad, segun indica la model card, utilizando Unsloth para el ajuste y la conversion a GGUF. Esta especializado en conversaciones en ingles e hindi (incluido Hinglish), con un enfoque deliberadamente divulgativo y accesible para usuarios no tecnicos.

Su relevancia actual radica en que ocupa un nicho concreto: un asistente de seguridad ofimatica que se puede desplegar en local, bajo licencia Apache 2.0 y sin limites de API, con soporte nativo para el ecosistema de inferencia local y para el idioma hindi, un hueco poco cubierto en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (modelo base: Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 B) segun metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (hereda la del modelo base Qwen3-4B-Instruct-2507, no confirmada en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | Ingles (en), hindi (hi); la model card menciona Hinglish como variedad de uso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 mil millones de parametros. SoraionAI realizo un ajuste fino supervisado (fine-tuning) sobre el modelo base con un conjunto propio de 850 ejemplos de identidad y 2000 ejemplos de ciberseguridad, orientados a conversaciones sobre contrasenas, phishing, estafas y seguridad de cuentas. No se informa en la model card de uso de RLHF, DPO ni de datos de entrenamiento adicionales mas alla de esa mezcla.

La innovacion practica del proyecto no esta en la arquitectura, sino en el empaquetado y la especializacion: usa Unsloth para el ajuste y la conversion a GGUF, y proporciona un Modelfile de Ollama para despliegue directo. La model card indica que se mantiene el uso de plantillas jinja (`--jinja`), lo que permite emplear la plantilla de chat de Qwen3 en llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y hindi (incluido Hinglish, segun la model card).
- Explicacion divulgativa de amenazas: phishing, estafas y tecnicas de ingenieria social.
- Asistencia en practicas de seguridad de cuentas: creacion de contrasenas robustas y gestion de la seguridad personal.
- Ajuste de identidad y estilo conversacional derivado de los 850 ejemplos de identidad usados en el ajuste.
- Ejecucion local sin limites de API mediante llama.cpp, Ollama o LM Studio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Educacion basica en ciberseguridad para usuarios finales: un asistente que explica en lenguaje sencillo que es el phishing y como identificarlo, adecuado por su ajuste especifico con 2000 ejemplos de ciberseguridad y su tono divulgativo.
- Atencion al usuario en banca o comercio electronico en India y mercados angloparlantes: gestion de consultas sobre fraude y seguridad de cuentas en ingles o hindi, aprovechando el soporte bilingue.
- Chatbot de concienciacion en empresas: despliegue interno en local via Ollama o llama.cpp para simular situaciones de estafa y formar empleados, sin enviar datos a terceros.
- Generacion de guias y material formativo sobre contrasenas y seguridad de cuentas: el modelo puede redactar explicaciones adaptadas a publico no tecnico.
- Asistente integrado en aplicaciones de escritorio en un solo equipo: el archivo GGUF Q4_K_M (repo de 2,5 GB) permite embeber el modelo en un equipo con GPU de consumo, segun la model card.
- Primer contacto en un flujo de soporte L1: respuestas rapidas sobre seguridad de cuentas antes de escalar a un analista humano, gracias a la ejecucion local sin limites de API.
- Apoyo a desarrolladores que quieren un modelo pequeno y modificable con fine-tuning adicional sobre ciberseguridad, partiendo de una licencia Apache 2.0 permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un archivo GGUF Q4_K_M de un modelo de 4,02 B de parametros, la cuantizacion ocupa del orden de 2,5 GB en disco (tamano del repo), por lo que el uso de memoria es pequeno en relacion con modelos mayores; no se publican cifras exactas.
- GPU recomendadas: no disponible. La model card solo indica ejecucion local con llama.cpp, Ollama y LM Studio sin mencionar GPUs concretas.
- Cabe en GPU de consumo: si, segun la model card el despliegue local con llama.cpp/Ollama/LM Studio esta soportado; no especifica modelos concretos de tarjeta.
- Opciones de despliegue: llama.cpp (`llama-cli -hf SoraionAI/Sora-Armour-Mini --jinja`), Ollama (Modelfile incluido), LM Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sora-Armour-Mini | 4,02 B | no disponible | Ciberseguridad conversacional (en, hi) | Apache 2.0 | GGUF + Modelfile Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4 B | no disponible en la ficha | Modelo general de instrucciones | Apache 2.0 | Pesos completos y GGUF en el Hub de Qwen |
| Modelos generalistas de 4 B de otros proveedores | no disponible | no disponible | Uso general | variable | no disponible |

La unica comparacion documentada es con el modelo base Qwen3-4B-Instruct-2507, del que hereda arquitectura, tamano y licencia. No se dispone de datos de rendimiento comparado con alternativas especializadas en ciberseguridad, ni de benchmarks que permitan situar al modelo frente a otros ajustes.

## Limitaciones y advertencias

- Alucinacion: al ser un ajuste sobre un modelo de 4 B con 2000 ejemplos de ciberseguridad, puede generar explicaciones plausibles pero incorrectas sobre amenazas, comandos o procedimientos tecnicos; no debe usarse como fuente autoritativa de seguridad.
- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos ni de seguridad.
- Cobertura linguistica limitada a ingles y hindi; el castellano no esta declarado como idioma soportado.
- Longitud de contexto no confirmada en la ficha; hereda la del modelo base, que no se explicita.
- El ajuste es pequeno (850 ejemplos de identidad + 2000 de ciberseguridad), lo que limita la profundidad tecnica frente a modelos especializados de mayor tamano.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran llamadas a herramientas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene verificar las condiciones de los datos de entrenamiento propios, no detalladas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y la ficha se actualizo el mismo dia de su creacion; se trata de un lanzamiento sin historial de uso ni evaluacion comunitaria.
- El campo `pipeline` no esta disponible, lo que puede afectar a la integracion automatica en algunas herramientas del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Armour-Mini
- Web del autor: https://www.soraionai.in
