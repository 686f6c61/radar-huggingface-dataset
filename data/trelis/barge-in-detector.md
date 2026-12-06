# Trelis/barge-in-detector

## Resumen

Trelis/barge-in-detector es un modelo de audio especializado en la deteccion de barge-in (interrupciones del usuario) y en la clasificacion de backchannels en conversaciones con agentes de voz. Lo desarrolla Trelis, un estudio centrado en modelos para agentes conversacionales, y resuelve un problema concreto de los pipelines de voz full-duplex: distinguir cuando el usuario interrumpe de verdad al agente (barge-in) frente a cuando solo emite senales de escucha activa como "si", "mm-hmm" o "vale" (backchannel), que no deberian cortar la locucion del asistente.

El modelo se publica bajo la licencia Polyform Small Business 1.0.0, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. El repositorio tiene un tamano de 0.0 GB, lo que sugiere que los pesos no estan alojados en el propio repo o que la informacion disponible no refleja el contenido real. La model card no detalla arquitectura, numero de parametros ni longitud de contexto, por lo que estos datos figuran como no disponibles en esta ficha.

La relevancia actual del modelo radica en que la mayoria de frameworks de agentes de voz (LiveKit, Pipecat, Vocode) implementan deteccion de interrupcion con VAD generico, que produce falsos positivos frecuentes ante backchannels y ruido de fondo. Un clasificador dedicado a esta tarea permite reducir cortes erroneos del turno del asistente sin sacrificar la capacidad de respuesta ante interrupciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | polyform-small-business-1.0.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. Por la naturaleza de la tarea (clasificacion de audio a nivel de fragmento o frame) y por el tamano del repo (0.0 GB), es plausible que se trate de un clasificador de audio de parametros reducidos, pero no se confirma en la model card. Tampoco se detallan los datos de entrenamiento, el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino supervisado.

No se dispone de informacion sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, destilacion, etc.) ni sobre el proceso de entrenamiento (preentrenamiento, fine-tuning, RLHF o DPO). Cualquier afirmacion al respecto seria especulativa y no se incluye en esta ficha.

## Capacidades

- Deteccion de barge-in: clasifica si una intervencion del usuario debe interpretarse como interrupcion real del turno del agente.
- Clasificacion de backchannel: identifica emisiones de escucha activa ("mm-hmm", "si", "vale") que no deberian cortar la locucion del asistente.
- Procesamiento de audio en ingles: el modelo esta etiquetado unicamente para el idioma ingles.
- Integracion en pipelines de agentes de voz: por sus tags (voice-agents, conversational-ai), esta pensado para insertarse en el bucle de turn-taking de un agente conversacional.
- No se ha confirmado soporte de tool calling, function calling, agentes multi-paso, vision, audio generativo ni modo thinking; estas capacidades no aparecen en la informacion disponible.

## Casos de uso

- Deteccion de interrupcion en agentes de voz full-duplex: el modelo se situa entre la captura de audio del usuario y la logica de turn-taking para decidir si el agente debe detener su locucion. Es adecuado porque distingue interrupciones reales de ruido conversacional, reduciendo cortes erroneos.
- Supresion de falsos positivos por backchannels: en un asistente telefonico, el usuario dice "si, si" mientras el agente explica un tramite; el clasificador evita que el agente se detenga y pierda el hilo de la explicacion.
- Atencion al cliente automatizada con VAD mejorado: se combina con un VAD generico para filtrar eventos que el VAD marca como voz pero que el clasificador etiqueta como backchannel, mejorando la naturalidad del dialogo multi-turno.
- Agentes de voz para reservas o soporte tecnico: en escenarios donde el agente lee pasos o confirmaciones largas, el modelo permite que el usuario asienta sin interrumpir y que solo se detenga cuando la intervencion es una peticion real.
- Telefonia y centros de contacto: integrado en pipelines de streaming (por ejemplo, sobre WebRTC), permite gestionar el turn-taking en llamadas con latencia baja y ruido de fondo.
- Investigacion en interaccion humano-maquina: sirve como componente etiquetador para estudiar la frecuencia y el tipo de interrupciones en corpus de dialogo hablado, al proporcionar etiquetas de barge-in y backchannel.
- Evaluacion de agentes de voz: se puede usar como metrica automatica para medir cuantas interrupciones detecta un agente y cuantas ignora correctamente durante pruebas de regresion de dialogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no conocerse el numero de parametros ni el formato de pesos, no se puede estimar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se confirma soporte de vLLM, llama.cpp, Ollama, TGI ni de frameworks de audio como ONNX Runtime o TorchScript.
- Latencia y throughput estimados: no disponible.

Nota: el repositorio figura con 0.0 GB, lo que puede indicar que los pesos no estan alojados en el repo o que la informacion de tamano no es fiable. Conviene verificar los archivos reales tras aceptar las condiciones de acceso.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas de la misma categoria. Existen clasificadores genericos de audio (por ejemplo, modelos de deteccion de eventos sonoros o VAD basados en Silero) que cubren tareas parcialmente solapadas, pero no se han publicado en la informacion proporcionada datos de parametros, contexto ni rendimiento de este modelo que permitan una comparacion rigurosa. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha confirmado comportamiento en castellano ni en otros idiomas.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que anade friccion a la integracion en produccion.
- Licencia Polyform Small Business 1.0.0: no es una licencia de codigo abierto al uso; impone restricciones al uso comercial por parte de empresas que superen ciertos umbrales de facturacion o tamano. Es imprescindible revisar los terminos antes de desplegarlo en un producto comercial.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni robustez ante acentos, ruido o audio de baja calidad.
- Al ser un clasificador binario o multiclase de audio, no genera texto ni mantiene contexto conversacional; su utilidad depende de integrarse correctamente en el bucle de turn-taking del agente.
- No se han publicado benchmarks que permitan validar su rendimiento frente a alternativas; la evaluacion en produccion requerira pruebas propias con el dominio objetivo.
- El tamano del repo (0.0 GB) y la ausencia de detalles tecnicos impiden garantizar la reproducibilidad del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/barge-in-detector
- Perfil del autor en Hugging Face: https://huggingface.co/Trelis
- Licencia Polyform Small Business 1.0.0: https://polyformproject.org/licenses/small-business/1.0.0/
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales asociados al modelo.
