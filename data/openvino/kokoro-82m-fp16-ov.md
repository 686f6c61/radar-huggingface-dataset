# OpenVINO/Kokoro-82M-fp16-ov

## Resumen

Kokoro-82M-fp16-ov es la conversion al formato OpenVINO IR (Intermediate Representation) del modelo de sintesis de voz Kokoro-82M, desarrollado originalmente por hexgrad y empaquetado por el equipo de OpenVINO. Se trata de un modelo text-to-speech de 82 millones de parametros que genera audio a 24 kHz a partir de texto en ingles, con un tamano de repositorio de solo 0,2 GB en su variante fp16.

El modelo resuelve el problema de la sintesis de voz ligera y desplegable en hardware Intel (CPU, iGPU, NPU) sin necesidad de GPU dedicada, gracias a la compilacion a OpenVINO IR. Es relevante para desarrolladores que necesitan TTS de baja latencia en produccion sobre infraestructura Intel, con integracion directa en Optimum Intel y OpenVINO Model Server.

Esta ficha describe la variante OpenVINO del modelo base; las capacidades linguisticas y de calidad de voz heredan las del Kokoro-82M original. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en Kokoro-82M (arquitectura original no detallada en la informacion disponible); empaquetado como OpenVINO IR |
| Parametros totales | 82 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | fp16 (variante publicada); otras cuantizaciones no disponibles en esta ficha |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (compatible con Optimum Intel y OpenVINO Model Server) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del Kokoro-82M original (tipos de capas, mecanismo de atencion, vocoder asociado ni esquema de entrenamiento). Lo que si se conoce es que el modelo base tiene 82 millones de parametros y produce audio a 24 kHz, y que esta variante ha sido convertida a OpenVINO IR para su ejecucion optimizada en hardware Intel mediante el backend de Optimum Intel.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. La model card remite a la model card original de hexgrad/Kokoro-82M para estos detalles, que no forman parte de la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles, con salida de audio a 24 kHz.
- Generacion de audio en formato WAV mediante la API de Optimum Intel (`OVModelForTextToSpeechSeq2Seq`).
- Soporte de multiples voces (la model card muestra el identificador `af_alloy` en el ejemplo con OpenAI client).
- Despliegue como servicio compatible con la API de OpenAI (`/v1/audio/speech`) a traves de OpenVINO Model Server, incluyendo streaming de respuesta.
- Ejecucion en CPU, iGPU y NPU Intel gracias al formato OpenVINO IR.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- **Lectura de articulos y contenido web**: el modelo convierte texto en audio a 24 kHz con baja huella de memoria (0,2 GB), adecuado para integrarse en lectores de pantalla o servicios de accesibilidad sobre servidores Intel sin GPU.
- **Asistentes de voz en local**: al ejecutarse en CPU/NPU Intel via OpenVINO, permite desplegar un asistente conversacional con salida de voz en equipos sin GPU dedicada, reduciendo costes de infraestructura.
- **Generacion de audiolibros y podcasts automatizados**: la API de Optimum Intel permite procesar lotes de texto y escribir ficheros WAV con `soundfile`, integrable en pipelines de produccion de contenido.
- **Atencion al cliente con respuestas habladas**: el despliegue con OpenVINO Model Server expone un endpoint compatible con OpenAI, lo que facilita conectar el TTS a un backend de chat multi-turno existente sin cambiar el cliente.
- **Sistemas de navegacion y avisos por voz**: la baja latencia esperada en hardware Intel y el tamano reducido permiten generar avisos cortos en tiempo real en dispositivos embebidos o edge.
- **Prototipado rapido de interfaces de voz**: los notebooks de OpenVINO ofrecen ejemplos listos para ejecutar, lo que acelera la validacion de ideas de producto TTS antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el repositorio ocupa 0,2 GB en fp16; la inferencia puede ejecutarse en CPU con unos pocos cientos de MB de RAM.
- **GPU recomendadas**: no requiere GPU; esta optimizado para CPU, iGPU y NPU Intel mediante OpenVINO.
- **Consumer GPU**: cabe en cualquier GPU consumer, aunque el objetivo del empaquetado OpenVINO es la ejecucion en hardware Intel sin GPU dedicada.
- **Opciones de despliegue**: Optimum Intel (backend OpenVINO), OpenVINO Model Server (binario en Windows o contenedor Docker), notebooks de OpenVINO.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M-fp16-ov (esta ficha) | 82 M | no aplica (TTS) | en | Apache 2.0 | OpenVINO IR |
| hexgrad/Kokoro-82M (original) | 82 M | no aplica (TTS) | en | Apache 2.0 | pesos originales (no detallado) |
| Otros modelos TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- La model card remite a la model card original de Kokoro-82M para las limitaciones de calidad, sesgos y comportamiento del modelo, que no se detallan aqui.
- Riesgo de alucinacion o pronunciacion incorrecta inherente a los modelos TTS; no se han documentado tasas concretas.
- Requiere Optimum Intel compilado desde la rama `main` y OpenVINO >= 2026.4.0, lo que implica dependencias en evolucion y posible inestabilidad de API.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original para confirmar compatibilidad.
- Al ser una conversion de formato, cualquier limitacion del Kokoro-82M original se hereda sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Kokoro-82M-fp16-ov
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia del modelo base: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/LICENSE
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO Notebooks (Kokoro-82M): https://openvinotoolkit.github.io/openvino_notebooks/?search=Kokoro-82M
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- Despliegue de OVMS en Windows: https://docs.openvino.ai/ovms_baremetal
