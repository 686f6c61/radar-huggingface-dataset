# Synaptics/LiquidAI-LFM2.5-350M-w8a8-torq

## Resumen

Synaptics/LiquidAI-LFM2.5-350M-w8a8-torq es una redistribución cuantizada del modelo de lenguaje LFM2.5-350M desarrollado por Liquid AI, Inc., compilada por Synaptics en formato Torq VMFB para su NPU de borde SL2619. El modelo original es un transformer híbrido de convolución y atención con 350 millones de parámetros, orientado a generación de texto y conversación en dispositivos con recursos limitados.

Esta build aplica cuantización de pesos y activaciones a 8 bits (w8a8) y se empaqueta como binario precompilado para ejecución en la NPU SL2619, lo que permite desplegar inferencia de lenguaje en hardware de borde sin necesidad de GPU ni de compilación en el dispositivo. El repositorio ocupa 2,2 GB e incluye la licencia LFM Open License v1.0 y los avisos de atribución de Liquid AI.

Su relevancia radica en que ejemplifica el patrón de distribución de modelos de lenguaje hacia NPUs dedicadas de bajo consumo, un nicho en crecimiento para asistentes locales, automatización industrial y dispositivos IoT con capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido conv/attention (LFM2.5) |
| Parametros totales | 350M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits), formato Torq VMFB |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | Torq VMFB (binario precompilado para NPU SL2619) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-350M emplea una arquitectura híbrida que combina capas convolucionales con capas de atención, un diseño de Liquid AI orientado a reducir el coste computacional y de memoria frente a transformers puramente atencionales, manteniendo capacidad de modelado de secuencias. Esta build concreta no modifica la arquitectura: aplica cuantización w8a8 y compila el grafo para la NPU Synaptics SL2619 mediante el formato Torq VMFB.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones adicionales específicas de esta build más allá de la cuantización y la compilación para NPU.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución en NPU de borde Synaptics SL2619 con cuantización w8a8.
- Modelo de 350M parámetros, adecuado para tareas de lenguaje acotadas en dispositivos con presupuesto de memoria reducido.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo se ejecuta sobre la NPU SL2619 sin GPU, lo que permite integrar un asistente de texto local en equipos industriales, terminales de punto de venta o paneles embebidos con conectividad intermitente.
- Automatización de atención al cliente en kioscos: al ser un modelo de 350M cuantizado a w8a8, cabe en el presupuesto de memoria de un SoC de borde y puede gestionar diálogos guiados de soporte sin depender de la nube.
- Clasificación y resumen de texto en IoT: el modelo puede resumir alertas, registros o mensajes de sensores antes de transmitirlos, reduciendo el ancho de banda necesario en despliegues de telemetría.
- Generación de respuestas en asistentes de voz embebidos: integrado en la cadena de un sistema de reconocimiento de voz local, el modelo produce respuestas textuales que un sintetizador TTS convierte en audio, todo dentro del dispositivo.
- Prototipado de aplicaciones de lenguaje en hardware Synaptics: el formato Torq VMFB precompilado permite a desarrolladores evaluar el modelo en la NPU SL2619 sin pasar por el proceso de compilación del grafo.
- Filtrado y moderación local de contenido: el modelo puede etiquetar o reescribir entradas de usuario en aplicaciones embebidas antes de enviarlas a servicios externos, cumpliendo requisitos de privacidad.
- Generación de texto en entornos con restricciones de conectividad: aplicaciones de campo, vehículos o equipos médicos donde la inferencia debe ocurrir íntegramente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el modelo está compilado para la NPU Synaptics SL2619 en formato Torq VMFB. El repositorio ocupa 2,2 GB, aunque el tamaño real en ejecución depende del binario VMFB y de la memoria reservada por la NPU.
- GPU recomendadas: no aplica para esta build; el modelo base LFM2.5-350M podría ejecutarse en GPU convencionales, pero esta redistribución está orientada a la NPU SL2619.
- Cabe en consumer GPU: sí, el modelo base de 350M es pequeño, pero esta build concreta no está pensada para GPU.
- Opciones de despliegue: runtime Torq de Synaptics sobre la NPU SL2619. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de lenguaje de ~350M compilados para NPU de borde) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de 350M parámetros: capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño; riesgo elevado de alucinación en preguntas abiertas.
- La cuantización w8a8 introduce pérdida de precisión adicional respecto al modelo base en punto flotante.
- La build está compilada específicamente para la NPU Synaptics SL2619; no es portable a otras NPUs ni a GPU sin recompilación o sin usar el modelo base.
- Longitud de contexto e idiomas soportados no documentados en la información disponible; deben verificarse en la model card del modelo base antes de usarlo en producción.
- Licencia LFM Open License v1.0: es una licencia "other" con términos propios; es necesario revisar el archivo LICENSE y el NOTICE del repositorio para confirmar las condiciones de uso comercial y las obligaciones de atribución.
- Al ser una redistribución de terceros (Synaptics sobre el modelo de Liquid AI), la responsabilidad de soporte y actualizaciones recae en el publicador del repositorio.
- El repositorio tiene 14 descargas y 0 likes en el momento de la consulta, lo que indica baja adopción y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-350M-w8a8-torq
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-350M-w8a8-torq/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Synaptics/LiquidAI-LFM2.5-350M-w8a8-torq/blob/main/NOTICE
- Synaptics (web corporativa): https://www.synaptics.com/
- Synaptics en Wikipedia: https://en.wikipedia.org/wiki/Synaptics
