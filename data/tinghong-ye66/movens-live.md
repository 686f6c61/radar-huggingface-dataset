# Tinghong-Ye66/Movens-Live

## Resumen

Movens-Live es un modelo de investigación para interacción humanoide en duplex completo (*full-duplex*), capaz de generar de forma concurrente habla y movimiento corporal completo mientras recibe audio y vídeo en tiempo real. Lo desarrolla Tinghong-Ye66 y se distribuye como un delta de pesos entrenado sobre el backbone Qwen2.5-Omni-3B, que se mantiene sin modificar. Resuelve el problema de la interacción robótica reactiva: en lugar de esperar a que termine el turno del usuario, el modelo procesa flujos continuos de entrada y emite salida simultánea (habla, gestos y eventos de comportamiento) con baja latencia.

El paquete publicado es un export de inferencia, no un checkpoint de optimizador: contiene únicamente el delta aprendido más la normalización y la configuración. El backbone aporta las capacidades multimodales (audio y vídeo) y el delta añade la cabeza de generación de movimiento y la sincronización full-duplex. El modelo declara 1.128.931.010 parámetros en safetensors, un tamaño que corresponde a los pesos efectivamente almacenados en el repositorio, no al total del backbone Qwen2.5-Omni-3B.

Es relevante ahora porque la generación conjunta de habla y movimiento corporal en robótica humanoide con latencia de paquete de 0,4 s es un problema abierto, y este modelo se publica con la promesa de liberar por separado el dataset y los activos de benchmark completos. La licencia es Qwen Research License, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Delta de adaptación sobre transformer multimodal Qwen2.5-Omni-3B (audio y vídeo); cabeza de generación de movimiento |
| Parámetros totales | 1.128.931.010 (pesos en safetensors del repo; el backbone Qwen2.5-Omni-3B se carga aparte) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (qwen-research); código bajo Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye como un delta sobre Qwen2.5-Omni-3B, un transformer multimodal que procesa audio y vídeo. Movens-Live añade una cabeza de generación de movimiento y un mecanismo de interacción full-duplex que opera sobre paquetes causales de 0,4 s. La entrada es audio a 16 kHz y vídeo opcional a 5 Hz; la salida es movimiento del robot G1 a 50 Hz, habla generada y eventos de comportamiento. El procesamiento causal por paquetes es la innovación clave: permite emitir salida mientras se sigue recibiendo entrada, sin esperar al final del turno.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que este es el checkpoint evaluado actual, actualizado tras los experimentos originales del paper, y que el dataset y los activos de benchmark se liberarán por separado. El paquete es un export de inferencia, no un checkpoint de optimizador, por lo que no incluye estado de entrenamiento.

## Capacidades

- Generación concurrente de habla y movimiento corporal completo (whole-body motion) en un robot humanoide G1.
- Interacción full-duplex: procesa audio de entrada mientras genera salida, sin esperar al final del turno del usuario.
- Procesamiento multimodal de entrada: audio a 16 kHz y vídeo opcional a 5 Hz en paquetes causales de 0,4 s.
- Generación de movimiento a 50 Hz para el robot G1.
- Emisión de eventos de comportamiento junto con el habla y el movimiento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Recepción e interacción en robots humanoides: el modelo gestiona conversaciones con habla y gestos simultáneos, adecuado para atención al público donde el robot debe asentir, señalar y responder sin pausas de turno.
- Teleoperación asistida: el robot puede generar movimiento corporal reactivo mientras escucha instrucciones de voz, útil en entornos donde el operador habla y el robot debe moverse a la vez.
- Investigación en interacción humano-robot: sirve como base para estudiar la sincronización entre habla y movimiento en duplex completo, con paquetes causales de 0,4 s que permiten medir latencia de reacción.
- Demostraciones de robótica en ferias y museos: el robot puede narrar y gesticular de forma continua, manteniendo la atención del visitante con movimiento corporal coordinado con el habla.
- Generación de datos sintéticos de movimiento y habla: el modelo puede producir pares de audio y movimiento a 50 Hz para aumentar datasets de entrenamiento de políticas robóticas.
- Prototipado de comportamientos sociales: los eventos de comportamiento permiten diseñar rutinas de saludo, despedida o señalización que se activan junto con el habla, acelerando la iteración en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el dataset y los activos de benchmark completos se liberarán por separado, pero no incluye cifras en esta publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 4,5 GB en safetensors, pero requiere cargar además el backbone Qwen2.5-Omni-3B, por lo que el consumo real de memoria es mayor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del backbone Qwen2.5-Omni-3B y de la cuantización aplicada, que no se documenta.
- Opciones de despliegue: la librería propia `movens-live` junto con el backbone Qwen2.5-Omni-3B; el comando de descarga es `hf download Tinghong-Ye66/Movens-Live --local-dir checkpoints/Movens-Live`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La arquitectura opera en paquetes causales de 0,4 s y genera movimiento a 50 Hz, pero no se publican cifras de latencia extremo a extremo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación conjunta de habla y movimiento corporal full-duplex para robots humanoides.

## Limitaciones y advertencias

- Licencia Qwen Research License: restringe el uso comercial de los pesos derivados; el código se licencia aparte bajo Apache-2.0.
- Es un export de inferencia, no un checkpoint de optimizador: no sirve para reanudar entrenamiento.
- Requiere el backbone Qwen2.5-Omni-3B sin modificar y la librería `movens-live`; no es un modelo autónomo.
- El movimiento generado está específico para el robot G1 a 50 Hz; no se documenta generalización a otras plataformas.
- Sin datos publicados de sesgos, tasa de alucinación ni evaluación multilingüe.
- Sin cifras de benchmarks en esta publicación; el dataset y los activos de benchmark se liberarán por separado, lo que impide verificar el rendimiento declarado.
- El repositorio no tiene descargas ni likes, y la fecha de creación es posterior a la actual, lo que sugiere que la información de la ficha puede ser incompleta o provisional.

## Enlaces

- Hugging Face: https://huggingface.co/Tinghong-Ye66/Movens-Live
- Repositorio de código: https://github.com/yediong/Movens-Live
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Licencia: LICENSE incluida en el repositorio de Hugging Face
