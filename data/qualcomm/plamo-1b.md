# qualcomm/PLaMo-1B

## Resumen

PLaMo-1B es un Small Language Model (SLM) de 1.000 millones de parametros desarrollado por Preferred Networks (PFN), distribuido en este repositorio por Qualcomm como version preexportada y optimizada para sus dispositivos (moviles, automocion, robots e industria). Es el primer modelo de la serie PLaMo Lite y deriva del trabajo previo en PLaMo-100B, el LLM de 100.000 millones de parametros desarrollado por Preferred Elements (PFE), filial de PFN.

El modelo se ha preentrenado sobre 4 billones (4T) de tokens con texto de alta calidad en japones e ingles, incluyendo datos generados por PLaMo-100B, con el objetivo de ofrecer rendimiento competitivo en benchmarks en japones (Jaster 0-shot y 4-shot) frente a SLMs de tamano similar. La version de este repositorio esta compilada con QNN SDK (minimo 2.27.7) y cuantizada para ejecucion en chipsets Qualcomm.

Su relevancia actual radica en que combina una ventana de contexto de 4096 tokens, cuantizacion agresiva (w4a16 en la mayoria de capas y w8a16 en unas pocas) y un runtime especifico de Qualcomm que reporta 68,21 tokens por segundo en inferencia en el chipset Qualcomm Dragonwing Q-8750. La distribucion, eso si, no es abierta: el modelo requiere contacto comercial con Qualcomm para obtener opciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer de generacion de texto; detalles de capas no publicados en la ficha) |
| Parametros totales | 1B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia de entrada del Prompt Processor: 128) |
| Tipos de cuantizacion | w4a16 para la mayoria de capas y w8a16 para unas pocas (precompilado con QNN SDK 2.27.7) |
| Idiomas soportados | Japones e ingles |
| Licencia | other (licencia propietaria; el modelo se pone a la venta y requiere contactar con Qualcomm para opciones de licencia) |
| Formato de pesos | Pre-exportado y compilado con Qualcomm AI Hub Workbench; runtime QNN_CONTEXT_BINARY para ejecucion en chipset Qualcomm |

## Arquitectura y entrenamiento

La ficha del repositorio no detalla la arquitectura interna de PLaMo-1B mas alla de identificarlo como un SLM de 1.000 millones de parametros para generacion de texto. El modelo se separa en dos componentes de inferencia: un Prompt Processor que procesa hasta 128 tokens de entrada y un Token Generator que produce iterativamente el resto de la respuesta, lo que condiciona el flujo de ejecucion y la forma de desplegarlo.

En cuanto al entrenamiento, PLaMo-1B se preentreno sobre 4 billones de tokens combinando textos de alta calidad en japones e ingles, algunos generados por PLaMo-100B. Segun la model card, la estrategia de datos produce resultados en benchmarks en japones (Jaster 0-shot y 4-shot) a la altura de LLMs mas grandes, lo que sugiere un enfoque de destilacion o calidad intensiva del corpus linguistico. No se detallan en la informacion disponible el numero de capas, dimensiones ocultas, mecanismos de atencion, ni si hubo fases de RLHF, DPO o fine-tuning instruccional.

## Capacidades

- Generacion de texto en japones e ingles.
- Conversacion multi-turno: el flujo recomendado es iniciar con el Prompt Processor y continuar con el Token Generator para las iteraciones sucesivas.
- Razonamiento y tareas de comprension linguistica: la model card senala resultados competitivos en Jaster 0-shot y 4-shot, benchmark de rendimiento en japones.
- Inferencia en dispositivo (on-device) acelerada por hardware Qualcomm via QNN, con cuantizacion w4a16 y w8a16.
- Ventana de contexto de 4096 tokens, adecuada para dialogos y tareas de longitud media.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de conversacion en moviles y wearables: se ejecuta on-device con QNN y cuantizacion w4a16, evitando enviar conversaciones a la nube y gestionando dialogos multi-turno con hasta 4096 tokens de contexto.
- Interfaz de voz en automocion: el modelo cabe en el presupuesto de memoria de un sistema de infoentretenimiento y responde a velocidad interactiva en chipset Dragonwing Q-8750 (68,21 tokens/s), permitiendo comandos y respuestas en japones e ingles sin conectividad obligatoria.
- Soporte en robots e industria: con un SLM de 1.000 millones de parametros y cuantizacion por debajo de 8 bits, es viable integrarlo en plataformas embebidas para instrucciones operativas en japones o ingles.
- Ayuda tecnica y atencion al cliente en japones: los resultados reportados en Jaster 0-shot y 4-shot indican buena comprension del japones, idioma donde otros SLMs de tamano similar rinden peor.
- Generacion de resumenes y textos en dispositivos sin conexion: el contexto de 4096 tokens permite procesar articulos, correos o mensajes largos en local.
- Prototipado con Qualcomm AI Hub Workbench: el repositorio permite reexportar el modelo con configuraciones personalizadas usando la libreria ai-hub-models y perfilarlo en dispositivos Qualcomm alojados en la nube.

## Benchmarks y rendimiento

| Resultado | Valor |
|---|---|
| Jaster 0-shot | No disponible como cifra; la model card afirma rendimiento a la altura de LLMs mas grandes |
| Jaster 4-shot | No disponible como cifra; la model card afirma rendimiento a la altura de LLMs mas grandes |
| Throughput en Qualcomm Dragonwing Q-8750 (runtime QNN_CONTEXT_BINARY, w4a16, contexto 4096) | 68,21 tokens/s (Response Rate) |

No se han publicado resultados numericos de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1.000 millones de parametros. En w4a16 el peso ocupa del orden de 0,5-0,6 GB, mas activaciones y KV cache para 4096 tokens de contexto; la cuantizacion w8a16 en algunas capas anade un poco mas de memoria. En fp16 completo serian del orden de 2 GB de pesos.
- GPU recomendadas: el formato preexportado va orientado a aceleradores Qualcomm (QNN), y la ficha reporta datos en el chipset Qualcomm Dragonwing Q-8750. No se indica compatibilidad con A100, H100 ni RTX 4090.
- Consumidor/embebido: el modelo esta pensado para dispositivos Qualcomm (moviles, automocion, robots), no para GPUs de consumo general; el propio flujo de ejecucion (Prompt Processor de 128 tokens + Token Generator) esta disenado para ese entorno.
- Opciones de despliegue: Qualcomm AI Hub Models (libreria ai-hub-models v0.70.0 para exportar con configuraciones personalizadas), Qualcomm AI Hub Workbench para compilar, perfilar y evaluar en dispositivos alojados, y QNN SDK 2.27.7 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 68,21 tokens por segundo de respuesta en Dragonwing Q-8750 con 4096 tokens de contexto y cuantizacion w4a16.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de tamano comparable (por ejemplo, SLMs de 1-2B) para construir una comparativa con cifras verificadas. De forma cualitativa, la model card situa a PLaMo-1B frente a "otros SLMs de tamano similar" en benchmarks en japones (Jaster), afirmando rendimiento a la altura de LLMs mas grandes en 0-shot y 4-shot, pero sin publicar tablas comparativas concretas.

| Criterio | PLaMo-1B (Qualcomm) | Alternativas SLM de ~1B |
|---|---|---|
| Parametros | 1B | No disponible en la informacion |
| Contexto | 4096 tokens | No disponible en la informacion |
| Idiomas | Japones e ingles | No disponible en la informacion |
| Licencia | Propietaria ("other"), requiere contacto con Qualcomm | No disponible en la informacion |
| Disponibilidad | Preexportado en HF, compra mediante licencia | No disponible en la informacion |

## Limitaciones y advertencias

- Licencia propietaria: la licencia es "other" y el modelo esta "available for purchase"; hay que contactar con Qualcomm (ai-hub-support@qti.qualcomm.com) para conocer las condiciones de uso comercial.
- Uso restringido: la model card prohibe expresamente aplicaciones como acceso a servicios esenciales, administracion de justicia, reconocimiento de emociones, sistemas biometricos, educacion, empleo, explotacion de vulnerabilidades, puntuacion social, fuerzas de seguridad, infraestructura critica, control migratorio, policia predictiva, identificacion biometrica remota en espacios publicos, recomendadores de redes sociales, scraping de imagenes faciales y manipulacion subliminal.
- Idiomas limitados: solo japones e ingles; no se ha declarado soporte de espanol ni de otros idiomas, por lo que el rendimiento fuera de estos dos idiomas no esta garantizado.
- Riesgo de alucinacion: no se documenta ningun mecanismo especifico de mitigacion en la informacion disponible; en un modelo de 1B el riesgo de respuestas factualmente incorrectas es relevante y requiere supervision en produccion.
- Capacidad limitada por el tamano: 1.000 millones de parametros y contexto de 4096 tokens restringen tareas de razonamiento largo o de contexto extenso.
- Restricciones tecnicas: el despliegue preexportado depende de QNN SDK 2.27.7+ y del runtime QNN_CONTEXT_BINARY; el Prompt Processor limita la entrada a 128 tokens por paso, lo que condiciona las arquitecturas de aplicacion.
- Sesgos: no se proporciona informacion sobre evaluaciones de sesgo o seguridad en la informacion disponible.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta; la version aqui publicada esta orientada a evaluacion en dispositivos Qualcomm mas que a un uso generalista en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PLaMo-1B
- Repositorio de la libreria Qualcomm AI Hub Models (modelo plamo_1b, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/plamo_1b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Comunidad Slack de AI Hub: https://aihub.qualcomm.com/community/slack
- Contacto de licencias: ai-hub-support@qti.qualcomm.com
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
