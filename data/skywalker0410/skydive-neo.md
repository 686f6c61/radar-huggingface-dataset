# Skywalker0410/Skydive-Neo

## Resumen

Skydive-Neo es un agente open source de uso de ordenador con voz nativa en full-duplex, desarrollado por Skywalker0410 y publicado en Hugging Face con licencia CC0 1.0. Su objetivo es ser una alternativa independiente a OpenAI Skydive: un agente que escucha mientras trabaja, interpreta correcciones habladas a mitad de tarea y puede cambiar de aplicacion sin perder el estado de lo ya realizado.

El sistema combina un backbone vision-lenguaje congelado, un adaptador de audio causal que inyecta el habla directamente mediante CrossLink y una ventana de 128K tokens que comparte habla, capturas de pantalla y acciones. El repo contiene dos variantes: Skydive-Neo-OSS, con backbone Qwen4-35B-A3B y pesos completos de inferencia en `oss/`, y Skydive-Neo-Internal, con backbone Qwen3.8-27B en Q8 y un VLM de 27B mas cabezas de bridge y draft en `internal/`, que no puede ejecutar inferencia de voz por si sola porque el bundle acustico de 15B fue retirado.

Los resultados publicados por el autor son 48,12% en 361 tareas habladas de OSWorld-Verified y 14 de 20 escenarios en vivo completados en Skydive-Real-20. El repo ocupa 185,3 GB y tiene un uso muy limitado en el momento de la consulta (10 descargas y 5 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any con backbone vision-lenguaje congelado, adaptador de audio causal (CrossLink), decodificacion especulativa MTP y cabezas de draft |
| Parametros totales | 35B activos en el backbone OSS (Qwen4-35B-A3B); la variante Internal usa un VLM de 27B en Q8 mas cabezas de bridge y draft; el componente acustico de 15B fue retirado |
| Parametros activos | No disponible (el backbone base es Qwen4-35B-A3B, pero no se detallan los parametros activos del backbone ni del conjunto) |
| Longitud de contexto | 128K tokens compartidos entre habla, capturas de pantalla y acciones |
| Tipos de cuantizacion | No disponible; la variante Internal referencia un backbone en Q8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | CC0 1.0 Universal para las contribuciones propias; los componentes de terceros, pesos heredados y medios mantienen sus propios terminos |
| Formato de pesos | safetensors, ONNX y pesos de inferencia completos en `oss/` (repo de 185,3 GB) |

## Arquitectura y entrenamiento

Skydive-Neo se construye sobre un backbone vision-lenguaje congelado, en la variante OSS Qwen4-35B-A3B y en la variante Internal un VLM de 27B. El audio no se transcribe antes de entrar al modelo: un adaptador de audio causal, el componente denominado CrossLink, inyecta el habla directamente en el modelo vision-lenguaje. Habla, capturas de pantalla y acciones comparten una unica secuencia de 128K tokens, lo que permite al agente oir una pausa o una correccion mientras planifica el siguiente clic.

La decodificacion usa cabezas MTP (multi-token prediction) nativas en la variante OSS, y nativas o destiladas en la variante Internal, lo que actua como mecanismo de decodificacion especulativa. Para la parte de audicion, la variante OSS integra un AuT en streaming, el modelo Qwen3-Omni Thinker y CAM++; la variante Internal requiere un bundle acustico de 15B autorizado por separado que fue retirado y cuyos archivos se eliminaron. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Control de ordenador nativo (computer-use): interpreta capturas de pantalla y ejecuta acciones sobre aplicaciones de escritorio, con clientes de macOS y Windows.
- Voz full-duplex: escucha mientras trabaja y procesa correcciones o pausas habladas sin esperar a una transcripcion.
- Entrada y salida any-to-any: habla, texto, imagenes y acciones en una misma secuencia de 128K tokens.
- Cambio de aplicacion a mitad de tarea manteniendo el estado de lo ya hecho.
- Agente de multiples pasos: planificacion de acciones encadenadas sobre el escritorio.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision: si, como parte del backbone vision-lenguaje y del control por capturas de pantalla.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio para tareas de hoja de calculo: el agente puede ordenar una hoja por ingresos y exportarla mientras el usuario habla; si el usuario cancela la exportacion a mitad del proceso, el agente lo detecta y guarda una nota en cambio, gracias a que habla y acciones comparten la secuencia de 128K tokens.
- Atencion al cliente asistida por voz: el control full-duplex y el AuT en streaming permiten mantener conversaciones habladas donde el usuario interrumpe, con el modelo procesando las interrupciones sin depender de un transcriptor intermedio; soporta ingles y chino.
- Automatizacion de flujos de trabajo en macOS y Windows: los clientes de escritorio permiten orquestar aplicaciones reales (mapas, notas, navegador, juegos) mediante acciones generadas por el modelo, util para prototipos de RPA.
- Agente de accesibilidad: para usuarios que necesitan operar el ordenador por voz, el agente escucha ordenes en lenguaje natural y ejecuta los pasos de interfaz grafica, manteniendo el contexto de la tarea completa en una sola ventana de 128K tokens.
- Investigacion en agentes multimodal: el codigo, los pesos `oss/` y los logs de evaluacion de OSWorld-Verified permiten reproducir y extender los resultados en un entorno abierto con licencia CC0.
- Evaluacion de modelos de uso de ordenador: los seis configuraciones y ocho ejecuciones publicados en los logs permiten comparar variantes y ajustes frente a referencias como OSWorld-Verified.
- Demostraciones de control por voz en tiempo real: los videos publicados incluyen 11 flujos de macOS (mapas, programacion, juegos), utiles para validar latencia y comportamiento en escenarios concretos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Skydive-Neo-OSS | Notas |
|---|---|---|
| OSWorld-Verified (versión hablada) | 48,12% | 361 tareas habladas |
| Skydive-Real-20 (en vivo) | 14 de 20 escenarios completados | Escenarios en vivo |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el servicio por defecto de la variante OSS usa 2 GPUs y el de la variante Internal usa 8 GPUs.
- GPUs recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada; se requiere un entorno con al menos 2 GPUs para la variante OSS.
- Cabida en GPU de consumo: no disponible; con un backbone de 35B y un repo de 185,3 GB, no se indica soporte para GPU de consumo.
- Opciones de despliegue: servidores propios con `--arch oss` (puerto 18710) y `--arch internal` (puerto 18086); cliente de escritorio para macOS y Windows con streaming worker. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en cifras; la model card menciona latencia del servidor en la imagen de portada sin valores publicados.

## Comparativa con modelos similares

| Modelo | Parametros / backbone | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skydive-Neo-OSS | 35B en backbone Qwen4-35B-A3B, multimodal con audio nativo | 128K tokens compartidos | 48,12% en OSWorld-Verified hablado; 14/20 en Skydive-Real-20 | CC0 1.0 (contribuciones propias) | Pesos publicos en `oss/` |
| Skydive-Neo-Internal | VLM de 27B en Q8, backbone Qwen3.8-27B | 128K tokens (no confirmado de forma independiente) | No disponible | Subconjunto publico sujeto a terminos de terceros | No ejecutable por si solo: bundle acustico de 15B retirado |
| Qwen3-Omni-30B-A3B-Instruct | 30B (MoE), model card la cita como base | No disponible | No disponible | No disponible | Publico en Hugging Face |
| Qwen4-35B-A3B | 35B (MoE), citado como base | No disponible | No disponible | No disponible | Publico en Hugging Face |

Los dos modelos Qwen son los backbones citados en la model card; no se dispone de datos de contexto, rendimiento ni licencia en la informacion proporcionada para compararlos de forma cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene muy poca adopcion (10 descargas, 5 likes) y fue creado el 23 de diciembre de 2026, con actualizaciones el 30 de diciembre; no hay historial amplio de validacion independiente.
- La variante Internal no puede ejecutar inferencia de voz por si sola: el bundle acustico de 15B fue retirado y sus archivos eliminados. Solo la variante OSS es autocontenida.
- La licencia CC0 1.0 cubre solo las contribuciones propias; los pesos heredados de Qwen y los componentes de terceros mantienen sus propios terminos, que deben revisarse en el archivo LICENSES.md del repositorio antes de un uso comercial.
- Idiomas soportados limitados a ingles y chino; no se indica cobertura de castellano.
- No se publican datos de sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El control de aplicaciones reales por capturas de pantalla conlleva riesgo de acciones erroneas o no previstas; no se documentan mecanismos de confirmacion ni limitaciones de permisos.
- El modelo esta etiquetado con `inference: false` en la model card, por lo que no es directamente invocable desde la inferencia gestionada de Hugging Face.
- El repo ocupa 185,3 GB, lo que supone requisitos de almacenamiento y descarga elevados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Skywalker0410/Skydive-Neo
- Logs de evaluacion: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/Skydive-Neo
- Pagina del proyecto: https://skywalker-yqz.github.io/Skydive-Neo/
- Repositorio GitHub: https://github.com/Skywalker-yqz/Skydive-Neo
- Avisos de licencias de terceros: https://github.com/Skywalker-yqz/Skydive-Neo/blob/main/LICENSES.md
- Paper: https://arxiv.org/abs/2612.36607
- PDF: https://arxiv.org/pdf/2612.36607
- Demo completa: https://huggingface.co/Skywalker0410/Skydive-Neo/resolve/main/assets/demo.mp4
- 11 flujos de macOS: https://huggingface.co/Skywalker0410/Skydive-Neo/resolve/main/assets/cases.mp4
- Licencia CC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/
