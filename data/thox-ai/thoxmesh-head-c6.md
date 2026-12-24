# Thox-ai/ThoxMesh-Head-C6

## Resumen

ThoxMesh-Head-C6 es un clasificador tabular de 9.848 bytes en formato int8 TFLite desarrollado por Thox-ai desde cero, sin modelo base externo. Su funcion es la triage de eventos en nodos de malla (mesh) con microcontrolador: a partir de un vector de 16 caracteristicas de radio y sensores predice la clase del evento y una serie de "slots" de accion (objetivo, comando y argumento) que se ensamblan en una linea de accion estructurada.

El modelo esta pensado para ejecutarse en LiteRT-Micro sobre microcontroladores de nodos de malla Matter, Thread y Zigbee, decidiendo que eventos merecen despertar a un modelo mayor. No es un modelo de lenguaje ni un transformer: es un clasificador tabular compacto disenado para despliegue en dispositivo con huella de memoria minima.

La relevancia actual radica en su enfoque local-first y de bajo consumo, con licencia Apache-2.0. No obstante, la propia model card advierte que solo la cabeza de evento supera los umbrales de calidad; los slots de accion no alcanzan sus gates y no deben usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular (no transformer; red neuronal int8 TFLite) |
| Parametros totales | 9.848 bytes en int8 (tamano del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 16 caracteristicas, no secuencial) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT-Micro (con exportacion a array C, `model_data.cc`) |

## Arquitectura y entrenamiento

ThoxMesh-Head-C6 es un clasificador tabular entrenado desde cero por Thox.ai LLC, sin modelo base externo. Consume un vector de 16 caracteristicas de radio y sensores y produce dos salidas: la clase del evento y tres slots de accion (target, command y argument). La arquitectura concreta de capas no se detalla en la informacion disponible; lo documentado es el formato de despliegue (int8 TFLite / LiteRT-Micro) y el tamano final (9.848 bytes).

El entrenamiento se realizo con datos sinteticos generados a partir de identificadores de cluster y atributos publicados, junto con rangos de radio realistas, y no a partir de capturas de hardware. No se menciona el uso de RLHF ni DPO, dado que no es un modelo generativo de lenguaje. La evaluacion se realizo sobre un conjunto de test sintetico, por lo que el rendimiento de campo queda sin medir segun la propia model card.

## Capacidades

- Clasificacion de eventos de malla a partir de un vector de 16 caracteristicas de radio y sensores.
- Prediccion de slots de accion estructurados (target, command, argument) ensamblados en una linea de accion bien formada.
- Triage de eventos para decidir que eventos merecen despertar a un modelo mayor.
- Separacion de eventos de tipo motion y sensor_alert con F1 superior a 0,98 en datos sinteticos.
- No soporta tool calling ni function calling en el sentido de los LLM.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: no disponible (solo etiqueta de idioma ingles).

## Casos de uso

- Triage de eventos en nodos de malla: el modelo clasifica eventos de radio y sensores directamente en el microcontrolador del nodo para decidir si conviene despertar un modelo mayor, reduciendo el consumo energetico.
- Filtrado de eventos de movimiento y alertas de sensores: con F1 de 0,9903 y 0,9862 respectivamente en el conjunto sintetico, es adecuado para descartar o priorizar eventos antes de su procesamiento posterior.
- Despliegue en plataformas LiteRT-Micro: al ocupar solo 9.848 bytes y usar int8, se integra en firmwares de nodos con memoria muy limitada, exportandose tambien como array C (`model_data.cc`).
- Generacion de lineas de accion bien formadas: aunque los slots no superan sus gates, el modelo puede usarse en fase de prototipado para emitir acciones estructuradas que el host valida contra politicas y el roster en vivo.
- Investigacion en modelos pequenos locales: forma parte de la linea de investigacion de modelos pequenos de THOX, util para estudiar clasificacion tabular en dispositivo y comportamiento en redes de malla.
- Validacion previa a capturas de campo: permite integrar el flujo de triage con datos sinteticos y comparar posteriormente con capturas etiquetadas de una malla poblada.
- No esta destinado a actuacion directa: la model card excluye explicitamente el uso de los pesos para actuacion directa ni para decisiones medicas, legales, financieras o de seguridad sin revision humana.

## Benchmarks y rendimiento

Los datos disponibles son los del conjunto de test sintetico y las gates internas del proyecto:

| Metrica | Umbral (gate) | Resultado | Estado |
|---|---|---|---|
| Event accuracy (int8) | >= 0,98 | 0,9979 | Pass |
| `motion` F1 | >= 0,97 | 0,9903 | Pass |
| `sensor_alert` F1 | >= 0,97 | 0,9862 | Pass |
| Command-slot accuracy | >= 0,97 | 0,9608 | Fail |
| Target-slot accuracy | >= 0,95 | 0,7843 | Fail |
| Argument-bucket accuracy | >= 0,90 | 0,4519 | Fail |

No hay benchmarks comparativos con otros modelos publicados en la informacion disponible. Los resultados corresponden a datos sinteticos y no a capturas de hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el modelo ocupa 9.848 bytes en int8 y esta disenado para microcontroladores, no para GPU.
- GPU recomendadas: no aplica; el destino es el microcontrolador del nodo de malla.
- Cabe en consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: LiteRT-Micro / TFLite Micro, flasheado con la cadena de herramientas de firmware; exportacion a array C (`model_data.cc`). No se sirve mediante llama.cpp ni Ollama, y la model card indica que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.
- Plataformas soportadas segun la model card: LiteRT-Micro / TFLite Micro (microcontrolador del nodo de malla) y descarga desde Hugging Face.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores tabulares int8 para triage en microcontroladores en mallas Matter/Thread/Zigbee).

## Limitaciones y advertencias

- Slots de accion por debajo de gate: target (0,7843) y argument (0,4519) no alcanzan los umbrales; la model card indica explicitamente no enviar la ruta de accion con estos pesos y usar solo para triage.
- Datos de entrenamiento sinteticos: el comportamiento en campo no esta medido y los resultados reflejan el generador, no el rendimiento real.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card senala que el comportamiento refleja la distribucion de los datos generados.
- Riesgo de alucinacion: no aplica como en un LLM, pero las predicciones de slots pueden ser incorrectas pese a estar bien formadas.
- Limitaciones de idioma: solo ingles; aun asi, la tarea es de clasificacion tabular, no linguistica.
- Restricciones de licencia: Apache-2.0, uso comercial permitido segun licencia; el modelo y las adiciones del repositorio estan cubiertos por Apache-2.0.
- Caveat de integracion: el firmware debe aplicar clamp a los argumentos predichos independientemente de la prediccion, y la cabeza nunca ejecuta una accion por si misma; emite una linea que el host valida contra politicas y el roster en vivo. El `meta.json` es la fuente de verdad legible por maquina para el orden de caracteristicas y clases; no codificar los ordenes a mano.
- Uso fuera de alcance: no usar para actuacion directa ni para decisiones medicas, legales, financieras o de seguridad sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Head-C6
