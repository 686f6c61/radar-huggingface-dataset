# Thox-ai/ThoxMesh-Head-C6

## Resumen

ThoxMesh-Head-C6 es un clasificador tabular de muy pequeno tamano (9.848 bytes en formato int8 TFLite) desarrollado por Thox.ai LLC como parte de su linea de investigacion de modelos pequenos THOX. No es un modelo de lenguaje: se trata de una cabeza de triaje que se ejecuta en el microcontrolador de un nodo de malla (mesh) y, a partir de un vector de 16 caracteristicas de radio y sensores, predice la clase de evento y una serie de ranuras de accion (target, command, argument). Su proposito es decidir que eventos de la malla merecen despertar a un modelo mayor.

El modelo se entrena desde cero, sin modelo base externo, y se distribuye como TFLite/LiteRT-Micro con exportacion a array C (`model_data.cc`) para su flasheo directo en firmware. La model card es inusualmente explicita sobre el estado de validacion: la cabeza de eventos supera sus umbrales (precision de evento 0,9979 sobre un conjunto de test sintetico), pero las tres ranuras de accion fallan sus umbrales (command 0,9608, target 0,7843, argument 0,4519), por lo que el autor indica que no debe desplegarse la ruta de accion con estos pesos.

Es relevante ahora como ejemplo de modelo de inferencia en el borde (edge) orientado a domotica y redes de malla (Matter, Thread, Zigbee), y como caso de model card que documenta honestamente los fallos de validacion en lugar de ocultarlos. Su utilidad practica queda restringida al triaje de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular en TFLite; arquitectura de red no detallada en la model card) |
| Parametros totales | 9.848 bytes en int8 (recuento de parametros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de vector de 16 caracteristicas) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Ingles (etiquetas de clase y slots) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT-Micro, con exportacion a array C (`model_data.cc`) y `meta.json` |

## Arquitectura y entrenamiento

La model card no detalla la topologia interna de la red. Se describe como un clasificador tabular entrenado desde cero por THOX, que toma un vector de 16 caracteristicas de radio y sensores y produce dos salidas: una clase de evento y un conjunto de ranuras de accion enumeradas (target, command, argument). El modelo se empaqueta como TFLite int8 para LiteRT-Micro, con un fichero `meta.json` que define el orden de caracteristicas y clases como fuente de verdad legible por maquina.

El entrenamiento se realizo sobre datos sinteticos, generados a partir de identificadores publicados de clusters y atributos y de rangos de radio realistas, no sobre capturas de hardware. La model card no especifica numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). El autor advierte que la separacion perfecta observada en las pruebas de wake-up refleja el generador sintetico, no el comportamiento en campo.

## Capacidades

- Clasificacion de eventos de malla a partir de un vector de 16 caracteristicas de radio y sensores.
- Prediccion de ranuras de accion estructuradas (target, command, argument) ensambladas en una linea de accion bien formada.
- Triaje de eventos: decide que eventos merecen despertar a un modelo mayor.
- Salida siempre bien formada gracias a la generacion a partir de ranuras enumeradas (bien formada no implica correcta).
- Inferencia en el propio nodo (on-device) sobre microcontrolador, sin dependencia de red.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles en etiquetas.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Triaje de eventos en nodos de malla: el modelo clasifica eventos de radio y sensores en el propio microcontrolador y decide si conviene despertar a un modelo mayor, reduciendo el consumo energetico del nodo.
- Filtrado de eventos en domotica Matter/Thread/Zigbee: al ejecutarse en LiteRT-Micro, permite descartar eventos irrelevantes antes de enviarlos a un concentrador o a la nube.
- Deteccion de movimiento y alertas de sensor: con F1 de 0,9903 en `motion` y 0,9862 en `sensor_alert`, es adecuado para clasificar estos dos tipos de evento en el borde.
- Disparo de wake-ups condicionados: la cabeza de eventos puede usarse para activar rutas de procesamiento mas costosas solo cuando el evento lo justifica.
- Prototipado de firmware local-first: el formato TFLite int8 y la exportacion a array C facilitan integrar el modelo en toolchains de firmware para dispositivos con recursos muy limitados.
- Clasificacion tabular de bajo coste en dispositivos con 4-12 GB (familia ThoxAir, ThoxMini, ThoxClip, segun la tabla de compatibilidad de la model card).
- Validacion de pipeline de triaje en laboratorio: util para probar la infraestructura de inferencia en el borde antes de disponer de capturas reales etiquetadas.

## Benchmarks y rendimiento

Resultados de la tabla de compuertas (gates) de la model card, sobre conjunto de test sintetico:

| Metrica | Umbral | Resultado | Estado |
|---|---|---|---|
| Precision de evento (int8) | >= 0,98 | 0,9979 | Pasa |
| F1 `motion` | >= 0,97 | 0,9903 | Pasa |
| F1 `sensor_alert` | >= 0,97 | 0,9862 | Pasa |
| Precision ranura command | >= 0,97 | 0,9608 | Falla |
| Precision ranura target | >= 0,95 | 0,7843 | Falla |
| Precision bucket argument | >= 0,90 | 0,4519 | Falla |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo ocupa 9.848 bytes en int8 y se ejecuta en microcontrolador.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en consumer GPU: si, aunque su destino es LiteRT-Micro en microcontrolador.
- Opciones de despliegue: LiteRT-Micro / TFLite Micro (flasheo con la toolchain de firmware); descarga desde Hugging Face para integracion. No se sirve mediante llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Compatibilidad de dispositivo declarada: ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB (tabla de la model card).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores tabulares int8 para microcontrolador orientados a triaje de eventos de malla).

## Limitaciones y advertencias

- Las ranuras de accion (target y argument) estan por debajo de sus umbrales; el autor indica explicitamente no desplegar la ruta de accion con estos pesos y usar el modelo solo para triaje.
- El entrenamiento es sobre datos sinteticos; el comportamiento en campo no esta medido. La separacion perfecta en wake-up refleja el generador sintetico.
- El error restante en target y argument se describe como un problema de definicion de tarea (el vector de entrada no contiene la informacion que esas etiquetas necesitan), no como una carencia de ajuste.
- El modelo nunca ejecuta acciones por si mismo: emite una linea que el host debe validar contra la politica y el roster en vivo; el firmware debe acotar (clamp) los argumentos predichos independientemente de la prediccion.
- Sesgos conocidos: no disponibles, aunque el comportamiento refleja la distribucion de datos generada y mezclas de eventos inusuales pueden clasificarse peor.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos; el riesgo es de clasificacion incorrecta con salida bien formada.
- Uso fuera de alcance: actuacion directa, decisiones medicas, legales, financieras o de seguridad critica sin revision humana.
- Licencia Apache-2.0: permite uso comercial, pero el autor restringe el uso de la ruta de accion por debajo de umbral en la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Head-C6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
