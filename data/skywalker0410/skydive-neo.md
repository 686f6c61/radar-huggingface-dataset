# Skywalker0410/Skydive-Neo

## Resumen

Skydive-Neo es un agente multimodal nativo de "computer use" con capacidad de voz full-duplex, desarrollado por el autor independiente Skywalker0410 como alternativa open source a OpenAI Skydive. El modelo combina percepcion visual de pantalla, audio en streaming y ejecucion de acciones sobre el sistema operativo dentro de una unica secuencia de 128K tokens, lo que permite interrumpir al agente con voz mientras trabaja sin esperar a una transcripcion intermedia.

La arquitectura parte de un backbone vision-lenguaje congelado (Qwen3-Omni-30B-A3B-Instruct y Qwen4-35B-A3B como modelos base) al que se acopla un adaptador de audio causal mediante el mecanismo CrossLink, junto con cabezas de draft para decodificacion especulativa (MTP). La variante publica Skydive-Neo-OSS obtiene un 48,12 % en 361 tareas habladas de OSWorld-Verified y completa 14 de 20 escenarios en vivo de Skydive-Real-20.

Es relevante porque propone un pipeline completo y autocontenido de agente de voz que controla escritorio (clientes de macOS y Windows), con pesos de inferencia publicos bajo licencia CC0 1.0 para las contribuciones propias, aunque los componentes heredados de terceros mantienen sus terminos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje congelado (Qwen3-Omni-30B-A3B-Instruct / Qwen4-35B-A3B) + adaptador de audio causal CrossLink + cabezas MTP de decodificacion especulativa |
| Parametros totales | No disponible de forma explicita; el backbone de referencia es un MoE de 30B-35B con ~3B activos |
| Parametros activos | No disponible (el backbone base es MoE A3B, ~3B activos) |
| Longitud de contexto | 128K tokens compartidos entre voz, capturas de pantalla y acciones |
| Tipos de cuantizacion | No disponible (se menciona Q8 para la variante Internal; OSS no especifica) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | CC0 1.0 Universal para contribuciones originales; componentes de terceros y pesos heredados bajo sus propios terminos |
| Formato de pesos | safetensors, ONNX; repo de 185,3 GB |

## Arquitectura y entrenamiento

Skydive-Neo se construye sobre un backbone vision-lenguaje congelado y le anade un adaptador de audio causal que inyecta el habla directamente en el modelo mediante CrossLink, sin pasar por un pipeline separado de ASR. Voz, capturas de pantalla y acciones del agente comparten una unica ventana de 128K tokens, lo que permite al modelo escuchar pausas o correcciones mientras planifica el siguiente clic. El sistema incorpora cabezas de draft nativas (MTP, multi-token prediction) para decodificacion especulativa, orientadas a reducir la latencia en un escenario de control interactivo.

La variante OSS es autocontenida: incluye los pesos completos de inferencia en el directorio `oss/`, con un modelo de escucha en streaming basado en AuT, el Thinker de Qwen3-Omni y CAM++. La variante Internal (27B VLM con backbone Qwen3.8-27B en Q8) no puede ejecutar inferencia de voz por si sola porque el bundle acustico de 15B fue retirado por el autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Control de escritorio multimodal ("computer use"): interpreta capturas de pantalla y ejecuta acciones sobre aplicaciones de macOS y Windows.
- Voz full-duplex en streaming: escucha y actua de forma simultanea, aceptando interrupciones y correcciones sin esperar transcripcion.
- Razonamiento multi-paso con cambio de aplicacion y seguimiento del estado de tareas previas.
- Pipeline any-to-any: entrada de audio, imagen y texto, salida de texto y acciones.
- Soporte de agentes de larga duracion gracias a la ventana unificada de 128K tokens.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa nativa (MTP) para reducir latencia.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente de escritorio por voz: el usuario dicta tareas sobre aplicaciones abiertas ("ordena esta hoja por ingresos y exportala") y el agente ejecuta los clics y atajos necesarios, aprovechando la ventana de 128K tokens para mantener el estado de la tarea.
- Correccion en tiempo real durante una tarea: gracias al audio full-duplex, el usuario puede interrumpir a mitad de una operacion ("cancela la exportacion, guarda una nota") y el agente reorienta el plan sin reiniciar el flujo.
- Automatizacion de flujos ofimaticos en macOS y Windows: los clientes de escritorio permiten desplegar el agente sobre hojas de calculo, notas y navegador para tareas repetitivas de oficina.
- Agente de accesibilidad: personas con movilidad reducida pueden operar el escritorio mediante voz, con el modelo traduciendo instrucciones habladas en acciones concretas sobre la interfaz.
- Soporte remoto asistido: un tecnico puede dictar pasos y el agente ejecutarlos en la maquina del usuario mientras escucha correcciones, util en entornos de helpdesk.
- Evaluacion de agentes de computer use: el modelo y sus logs de OSWorld-Verified sirven como referencia reproducible para investigacion en agentes multimodales con voz.
- Demostraciones interactivas de control por voz: los videos de demo del repositorio muestran 11 flujos de trabajo en macOS (mapas, programacion, juegos), utiles como base para prototipos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| OSWorld-Verified (tareas habladas) | 48,12 % | Sobre 361 tareas; variante Skydive-Neo-OSS |
| Skydive-Real-20 (escenarios en vivo) | 14 de 20 completados | Variante Skydive-Neo-OSS |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros agentes de computer use.

## Requisitos de hardware

- Repo de 185,3 GB; la variante OSS se sirve por defecto con 2 GPU (`--arch oss`, puerto 18710).
- La variante Internal requiere 8 GPU (`--arch internal`, puerto 18086), pero no es autocontenida para voz.
- VRAM estimada por GPU: no disponible de forma explicita; el backbone de referencia es un MoE de 30B-35B, por lo que se necesita al menos una GPU de datacenter (A100/H100) para el servicio completo.
- No se documenta que quepa en GPU de consumo (RTX 4090 y similares) con los pesos publicados.
- Formatos de despliegue: pesos en safetensors y ONNX; el repositorio incluye un worker de streaming y clientes de escritorio, pero no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo incorpora MTP para reducir latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skydive-Neo-OSS | Backbone MoE 30B-35B (~3B activos) | 128K tokens | Agente de computer use con voz full-duplex | CC0 1.0 (contribuciones propias) | Pesos publicos en HF y ModelScope |
| OpenAI Skydive | No disponible | No disponible | Agente de computer use con voz | Propietaria | Solo API/servicio |
| Qwen3-Omni-30B-A3B-Instruct | 30B MoE (~3B activos) | No disponible | Modelo omni multimodal | Terminos Qwen | Pesos publicos en HF |

No se dispone de datos comparativos de rendimiento entre Skydive-Neo y las alternativas citadas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion para otros idiomas.
- La variante Internal no puede ejecutar inferencia de voz por si sola: el bundle acustico de 15B fue retirado, por lo que solo OSS es autocontenido.
- La licencia CC0 1.0 cubre unicamente las contribuciones originales; los pesos heredados de Qwen y otros componentes de terceros mantienen sus propios terminos, que deben revisarse antes de uso comercial.
- Riesgo de alucinacion y de acciones erroneas sobre el escritorio: al operar directamente sobre aplicaciones del sistema, un fallo del agente puede modificar o borrar datos; se recomienda sandbox y confirmacion en operaciones destructivas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El contexto de 128K tokens compartido entre audio, vision y acciones puede saturarse en sesiones largas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El despliegue por defecto requiere 2 GPU para OSS y 8 para Internal, lo que limita su uso fuera de entornos con hardware de datacenter.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/Skydive-Neo
- Logs de evaluacion: https://huggingface.co/Skywalker0410/Skydive-Neo-evallog
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/Skydive-Neo
- Pagina del proyecto: https://skywalker-yqz.github.io/Skydive-Neo/
- Repositorio GitHub: https://github.com/Skywalker-yqz/Skydive-Neo
- Paper: https://arxiv.org/abs/2612.36607
- PDF del paper: https://arxiv.org/pdf/2612.36607
- Avisos de licencias de terceros: https://github.com/Skywalker-yqz/Skydive-Neo/blob/main/LICENSES.md
- Demo completo: https://huggingface.co/Skywalker0410/Skydive-Neo/resolve/main/assets/demo.mp4
- Casos en macOS: https://huggingface.co/Skywalker0410/Skydive-Neo/resolve/main/assets/cases.mp4
