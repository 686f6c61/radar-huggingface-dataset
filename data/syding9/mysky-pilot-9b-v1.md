# syding9/MySky-Pilot-9B-v1

## Resumen

MySky-Pilot-9B-v1 es un modelo de vision-lenguaje de 9.409.813.744 parámetros (9B) desarrollado por syding9 dentro del proyecto MySky, orientado al control de escritorio local en modo full-duplex y al uso como agente GUI. Está construido sobre el backbone de inclusionAI/UI-Venus-2-9B (arquitectura Qwen3_5ForConditionalGeneration, pipeline image-text-to-text) y se distribuye como versión v1 de la serie, centrada en la adaptación de formato y protocolo más que en la optimización de rendimiento.

El modelo resuelve el problema de la interacción directa con interfaces gráficas: en lugar de emitir llamadas a herramientas con JSON verbose, produce acciones atómicas de una línea sobre coordenadas normalizadas en el rango [0, 1000], junto con un mecanismo de gating nativo full-duplex mediante etiquetas think de silencio/respuesta. Esto lo hace relevante ahora porque permite ejecutar tareas de escritorio simples de forma local, sin depender de APIs externas, y ofrece un punto de partida limpio para fine-tuning propio con datasets de escritorio o de dominio específico.

Con licencia Apache 2.0, repositorio de 37.7 GB y pesos ya fusionados en cuatro shards safetensors (~18.8 GB), el modelo es compatible con transformers y con despliegue mediante vLLM-Omni con WebSocket en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-lenguaje) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~18.8 GB) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/UI-Venus-2-9B (clase Qwen3_5ForConditionalGeneration), un modelo de visión-lenguaje para tareas de interfaz. Sobre esa base se aplicó una adaptación mediante LoRA con r=16 y lora_alpha=32, incluyendo embed_tokens y lm_head, manteniendo el codificador visual congelado. El objetivo de esa adaptación fue únicamente alinear la estructura de salida al formato Skydive-17 de acciones atómicas de una sola línea y habilitar el gating full-duplex nativo con las etiquetas think de silencio y respuesta.

No se aplicó optimización adicional de rendimiento durante la conversión, por lo que las capacidades subyacentes se mantienen alineadas con el modelo base de Ant Group. Los pesos LoRA ya están fusionados en el repositorio, de modo que no es necesario descargar el modelo original ni realizar la fusión manualmente.

## Capacidades

- Control de escritorio mediante acciones atómicas: `move`, `click`, `text`, `scroll`, `hotkey`, `stop`, con coordenadas normalizadas sobre [0, 1000].
- Salida en formato compacto Skydive-17 de una línea, sin envoltorios JSON verbosos.
- Protocolo full-duplex con gating nativo (etiquetas think de silencio y respuesta).
- Procesamiento de imagen y texto (pipeline image-text-to-text) para interpretar capturas de pantalla.
- Ejecución de tareas simples de escritorio de forma directa.
- Capacidad de actuar como base para fine-tuning en datasets propios.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas de escritorio simples: el modelo interpreta una captura de pantalla y emite secuencias cortas de acciones atómicas (mover, clicar, escribir, hacer scroll) para completar operaciones básicas en un entorno local.
- Agente GUI en sandbox de pruebas: con la variable MYSKY_VIRTUAL=1 el cliente de escritorio permite ejecutar acciones de forma segura en un entorno virtual antes de pasar a producción.
- Punto de partida para fine-tuning vertical: al ser una adaptación únicamente de formato y protocolo, es adecuada para entrenar con datasets propios de escritorio o de dominio específico sin heredar sesgos de una optimización de tareas concreta.
- Integración en pipelines de agentes con gateway local: el modelo se sirve en vLLM-Omni con WebSocket en tiempo real y se conecta al gateway de MySky para recibir instrucciones multi-turno.
- Asistente full-duplex por voz/mensaje: el gating nativo permite decidir cuándo permanecer en silencio y cuándo responder, útil en flujos interactivos con intervención del usuario.
- Evaluación y benchmarking reproducibles: el formato de salida determinista y compacto facilita medir exactitud de acciones en datasets de control de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Los pesos en safetensors ocupan ~18.8 GB, por lo que una carga en precisión completa requiere al menos ese espacio más overhead de activaciones y caché de atención, tamaño que no está detallado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: transformers y vLLM-Omni (WebSocket en tiempo real), según la guía de inicio rápido del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MySky-Pilot-9B-v1 | 9.409.813.744 | no disponible | no disponible | Apache 2.0 | Disponible |
| inclusionAI/UI-Venus-2-9B | no disponible | no disponible | no disponible | no disponible | Base de este modelo |
| syding9/MySky-9B-v2 | no disponible | no disponible | 93,94 % de precisión en 7+ turnos de horizonte largo (según la model card) | no disponible | Disponible |

## Limitaciones y advertencias

- No se ha realizado optimización de rendimiento sobre la base; las capacidades se mantienen al nivel de UI-Venus-2-9B.
- Solo se ha validado de forma estable para tareas simples de escritorio según la model card; las tareas complejas de largo horizonte se derivan a la versión v2.
- No se dispone de datos sobre sesgos, idiomas efectivamente soportados ni longitud de contexto.
- Riesgo de alucinación no cuantificado.
- Licencia Apache 2.0: permisiva, sin restricciones comerciales conocidas más allá de las obligaciones de atribución propias de la licencia.
- El uso de control de escritorio real implica riesgos de ejecución de acciones; se recomienda validar en modo sandbox (MYSKY_VIRTUAL=1) antes de producción.
- Los benchmarks no han sido publicados, por lo que no hay evidencia cuantitativa de rendimiento en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/syding9/MySky-Pilot-9B-v1
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
- Versión optimizada: https://huggingface.co/syding9/MySky-9B-v2
- Colección MySky: https://huggingface.co/collections/syding9/mysky-6b2a9ead38ca2fa26bff670f
- Repositorio GitHub: https://github.com/EricKing22/MySky
- Página del proyecto: https://ericking22.github.io/MySky/
- Technical report: no disponible (anunciado como "Coming Soon")
