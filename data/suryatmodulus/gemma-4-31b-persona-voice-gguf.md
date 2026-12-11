# suryatmodulus/Gemma-4-31B-Persona-Voice-GGUF

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino del modelo Gemma 4 de 31B (30.697.345.596 parámetros) desarrollado por ego-ai y distribuido en formato GGUF por el usuario suryatmodulus. El modelo está específicamente optimizado para conversación hablada natural en llamadas telefónicas y agentes de voz, formando parte de una arquitectura completa de speech-to-speech denominada open-cascade, que combina LiveKit para la sala, NVIDIA Parakeet para transcripción, este modelo para generar respuestas y Breeze TTS 2 para síntesis de voz.

El modelo resuelve el problema de generar respuestas conversacionales que suenen humanas en contextos de llamada: turnos cortos, tono natural, respuestas reactivas y capacidad de mantener un personaje definido por un prompt de sistema mínimo. Según la model card, supera a GPT-Live en pruebas ciegas con humanos (17 a 9) y es seleccionado por un juez automático el 72% de las veces frente a GPT-Live y el 68% frente a Gemma 4 31B base.

Esta ficha corresponde a la cuantización GGUF del modelo base, pensada para ejecución local con llama.cpp. El repositorio ocupa 115,1 GB e incluye múltiples tamaños de cuantización, con la variante Q4_K_M de 18,7 GB como build de referencia que cabe en una GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4), ajuste fino para conversacion hablada |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de referencia en llama.cpp; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | GGUF con multiples tamanos; Q4_K_M de referencia (18,7 GB); repositorio de 115,1 GB en total |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base tambien se distribuye en BF16, vLLM y MLX segun la model card |
| Modelo base | ego-ai/Gemma-4-31B-Persona-Voice |
| Metodo de cuantizacion | imatrix (segun tags del repositorio) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 31B de ego-ai. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. Lo que si se explicita es que el modelo fue ajustado con el modo de razonamiento desactivado (thinking off) y que debe ejecutarse con esa misma configuracion; la plantilla de chat propia del modelo se activa con `--jinja --reasoning off` en llama.cpp. El objetivo del ajuste es producir respuestas cortas, naturales y conversacionales propias de una llamada telefonica, en lugar de respuestas de asistente generico.

La innovacion principal no esta en la arquitectura del modelo en si, sino en el sistema completo open-cascade: un pipeline speech-to-speech modular donde cada componente (ASR, LLM, TTS) es sustituible mediante variables de entorno. El modelo actua como el motor de respuesta conversacional de ese pipeline, y su ajuste fino esta orientado a que las respuestas encajen en turnos hablados con latencias de aproximadamente 2 segundos de extremo a extremo. La cuantizacion GGUF de este repositorio emplea imatrix para preservar calidad en tamanos reducidos.

## Capacidades

- Generacion de texto conversacional orientada a llamadas telefonicas y dialogos hablados.
- Mantenimiento de personajes definidos mediante un prompt de sistema de una sola linea (se documentan ejemplos de amigo cercano y tendero pirata).
- Respuestas cortas y reactivas, con tono natural y seco, adaptadas al ritmo de una conversacion hablada.
- Integracion con el pipeline open-cascade para speech-to-speech completo (LiveKit + Parakeet + Breeze TTS 2).
- Compatibilidad con la API de OpenAI a traves de llama-server (endpoint `/v1/chat/completions`).
- Soporte de plantilla de chat propia (Jinja) con modo de razonamiento desactivable.
- Capacidad de roleplay y caracterizacion consistente a lo largo de una llamada.
- No se documentan capacidades de tool calling, function calling, vision, audio nativo ni matematicas avanzadas en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la metadata del repositorio.

## Casos de uso

- Agentes de voz para atencion telefonica: el modelo genera respuestas conversacionales naturales en turnos cortos, adecuado para recepcionistas virtuales o lineas de soporte donde la naturalidad del habla importa mas que la precision tecnica.
- Personajes interactivos en experiencias de entretenimiento: con un prompt de sistema de una linea se define un personaje (tendero, amigo, narrador) y el modelo mantiene el rol de forma consistente durante la llamada, como demuestran los ejemplos de la model card.
- Sustitucion local de asistentes de voz comerciales: el pipeline open-cascade completo corre en una Mac con 48 GB o en una GPU de 24 GB, lo que permite desplegar un asistente de voz sin dependencia de APIs externas.
- Pruebas de concepto de speech-to-speech en investigacion: al ser modular y sustituible cada componente, sirve como banco de pruebas para evaluar ASR, LLM y TTS de forma independiente en un pipeline de llamada real.
- Simulacion de llamadas para entrenamiento de equipos: el modelo puede interpretar clientes o interlocutores con personalidad definida para practicar guiones de venta o soporte.
- Integracion en aplicaciones de mensajeria o chat de voz con LiveKit: al hablar la API de OpenAI, se conecta a cualquier cliente compatible y se usa como backend de respuesta en salas de LiveKit.
- Demos interactivas en navegador: la model card ofrece una pagina de prueba publica donde el modelo responde en llamadas reales con voces de personaje.

## Benchmarks y rendimiento

Los datos publicados en la model card son comparaciones subjetivas y de latencia, no benchmarks academicos estandar:

| Metrica | Resultado |
|---|---|
| Preferencia humana en llamadas ciegas (vs GPT-Live) | 17 a 9 a favor del modelo |
| Puntuacion de naturalidad humana (vs GPT-Live) | 4,00 frente a 3,68 |
| Juez automatico: preferido sobre GPT-Live | 72% (77 respuestas, 10 llamadas) |
| Juez automatico: respuestas que pasan como turno real | 82% frente a 32% de GPT-Live |
| Juez automatico: preferido sobre Gemma 4 31B base | 68% (193 respuestas, 21 llamadas) |
| Latencia mediana de respuesta (GPT-Live) | 1,79 s |
| Latencia mediana de respuesta (A100 80 GB) | 1,83 s |
| Latencia mediana de respuesta (Mac Studio, totalmente local) | 2,02 s |
| Latencia mediana de respuesta (A40 48 GB) | 2,17 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa 18,7 GB y cabe en una GPU de 24 GB; el repositorio completo con todas las cuantizaciones ocupa 115,1 GB.
- GPU recomendadas: NVIDIA A100 80 GB (latencia mediana 1,83 s) y NVIDIA A40 48 GB (2,17 s) segun la model card; cualquier GPU consumer con 24 GB o mas puede ejecutar la variante Q4_K_M.
- En Mac: el pipeline completo corre de forma local con 48 GB o mas de memoria unificada (Mac Studio documentado con 2,02 s de latencia mediana).
- Opciones de despliegue: llama.cpp (llama-server con `--jinja --reasoning off -ngl 999 -fa on -c 16384`), vLLM y MLX para el modelo base en BF16; el pipeline completo se orquesta con open-cascade.
- Throughput: no disponible; solo se documenta latencia de respuesta por turno.
- Configuracion de inferencia de referencia: temperatura 0,9 sin otros parametros, contexto de 16.384 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice | 30,7B | 16.384 (config. referencia) | Conversacion hablada / voz | Apache 2.0 | GGUF, BF16, vLLM, MLX |
| GPT-Live | no disponible | no disponible | Voz comercial | Propietaria | API |
| Gemma 4 31B base | 30,7B | no disponible | Proposito general | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros ajustes finos de voz comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta capacitacion multilingue.
- Esta ajustado especificamente para conversacion hablada y respuestas cortas; su rendimiento en tareas de razonamiento largo, codigo o matematicas no esta documentado y probablemente sea inferior al del Gemma 4 base.
- Debe ejecutarse con el modo de razonamiento desactivado; activarlo puede degradar la naturalidad de las respuestas.
- Las metricas de calidad publicadas provienen de evaluaciones subjetivas con jueces automaticos y muestras pequenas (77 y 193 respuestas), no de benchmarks estandarizados.
- Riesgo de alucinacion inherente a los modelos generativos; en contextos de atencion al cliente conviene anclar las respuestas a fuentes verificadas.
- Las llamadas realizadas en la pagina de prueba publica son grabadas y conservadas por Ego (audio, palabras y tiempos), lo que plantea consideraciones de privacidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Gemma 4 de ego-ai antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16; para produccion con requisitos estrictos de calidad conviene evaluar variantes mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suryatmodulus/Gemma-4-31B-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Repositorio del modelo base GGUF: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Proyecto open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Conexion de cliente propio: https://oc.egoai.com/#connect
- Discord del proyecto: https://discord.gg/MTSG8Cw72
- Video de llamada de ejemplo: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice/resolve/main/video/one-call.mp4
