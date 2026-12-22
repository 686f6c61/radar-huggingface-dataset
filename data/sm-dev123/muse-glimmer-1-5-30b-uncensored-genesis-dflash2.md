# SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2 es un modelo asistente de decodificacion especulativa (draft model) derivado del asistente oficial de Meta `meta-models/Muse-Glimmer-1.5-30B-assistant`, adaptado por SM-dev123 para funcionar con un modelo objetivo cuantizado concreto (`Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8`) y servido mediante el motor Genesis vLLM orientado a configuraciones de doble RTX 3090.

No es un modelo de proposito general: es una pieza de infraestructura de inferencia. Su funcion es proponer tokens candidatos que el modelo objetivo de 30B verifica, acelerando la generacion sin cambiar la distribucion de salida. La adaptacion clave consiste en rotar la proyeccion de entrada `fc` al espacio residual del objetivo (rotacion `glimmer-h512-v1`) y cuantizar los pesos a W4A16 con grupo 128, sin reentrenamiento.

Su relevancia es acotada pero tecnica: demuestra como se puede reutilizar un asistente publicado por un tercero sobre una variante cuantizada del modelo objetivo, con el ahorro de memoria y latencia que implica ejecutar el draft en 4 bits. El repositorio ocupa 1,8 GB y la licencia es Apache 2.0, heredada del asistente de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente de decodificacion especulativa (draft model) con proyeccion de entrada rotada al espacio residual del objetivo; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 round-to-nearest, grupo 128; proyeccion del selector de candidatos y primera convolucion de atencion sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0, con la politica de uso de Muse Glimmer de Meta |
| Formato de pesos | safetensors (libreria declarada: vllm; tag `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo es un asistente DFlash2 de Meta, es decir, un modelo pequeno que predice varios tokens futuros de forma especulativa para que el modelo objetivo los verifique en paralelo. El motor Genesis lo ejecuta como un arbol de borradores de 8 nodos (denominado Genesis PN142 en la model card).

Los cambios respecto al asistente original son tres. Primero, la proyeccion de entrada `fc` se rota a la base residual del objetivo usando la rotacion `glimmer-h512-v1`, con los mismos signos y ganancia final que el objetivo; esta rotacion queda registrada en `config.json` bajo la clave `genesis_rotacion`. Segundo, los pesos se cuantizan con W4A16 round-to-nearest en grupos de 128, dejando sin cuantizar la proyeccion del selector de candidatos y la primera convolucion de atencion. Tercero, no hay reentrenamiento: la adaptacion es puramente geometrica y de cuantizacion. El asistente original parte del commit `f8417c1` del repositorio de Meta.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo objetivo `Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8`.
- Aceleracion de inferencia mediante verificacion paralela de un arbol de borradores de 8 nodos.
- Ejecucion en precision mixta W4A16 con grupo 128 para reducir huella de memoria del draft.
- Integracion con vLLM a traves del motor Genesis.
- No dispone de capacidades de chat, razonamiento, codigo, vision, tool calling ni agentes por si mismo: su unica funcion es asistir al modelo objetivo.
- Capacidades multilingues: no disponibles (dependen integramente del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia en produccion sobre el objetivo cuantizado: el asistente se carga junto al modelo de 30B en vLLM y reduce la latencia por token al proponer borradores que el objetivo verifica en una sola pasada. Es adecuado porque el draft en W4A16 ocupa poco y el arbol de 8 nodos aumenta la tasa de aceptacion.
- Despliegue en estaciones de trabajo con doble RTX 3090: el repositorio Genesis incluye scripts de construccion y serving especificos para esa configuracion, de modo que el asistente se ejecuta en la misma maquina que el objetivo sin GPU adicional.
- Servicio de chat de baja latencia con el modelo objetivo: al reducir el tiempo por token, mejora la experiencia en conversaciones multi-turno servidas por vLLM, siempre que el objetivo sea exactamente el modelo rotado referenciado.
- Evaluacion comparativa de decodificacion especulativa: sirve como caso de estudio reproducible para medir el impacto de rotar la proyeccion de entrada y cuantizar el draft a W4A16 frente al asistente original de Meta.
- Investigacion sobre reutilizacion de asistentes publicados: permite estudiar como adaptar un draft model de un tercero a una variante cuantizada del objetivo sin reentrenar, modificando solo la base de proyeccion y la precision de pesos.
- Integracion en pipelines internos de generacion por lotes: en cargas de trabajo con muchas peticiones concurrentes, el ahorro por token del draft se acumula y reduce el coste total de GPU del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del asistente: el repositorio en disco ocupa 1,8 GB en W4A16; la VRAM real de inferencia no esta publicada, pero es coherente con un modelo de ese orden de magnitud mas las estructuras de ejecucion del arbol de borradores.
- GPU recomendadas: el proyecto Genesis esta disenado y documentado para configuraciones de doble RTX 3090; no hay datos publicados para A100, H100 ni otras GPU.
- GPU de consumo: si, el caso de referencia es doble RTX 3090 (24 GB por tarjeta), compartida con el modelo objetivo de 30B cuantizado.
- Opciones de despliegue: vLLM mediante el motor Genesis (`Genesis-vLLM-Muse-Glimmer-1.5-30B-Dual3090`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica cifra estructural conocida es el arbol de borradores de 8 nodos (Genesis PN142).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2 | Asistente draft DFlash2 adaptado | No disponible | No disponible | W4A16 grupo 128 | Apache 2.0 | Hugging Face, 25 descargas |
| meta-models/Muse-Glimmer-1.5-30B-assistant | Asistente draft DFlash2 original | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8 | Modelo objetivo (no es draft) | 30B (segun nombre) | No disponible | W4A8 | Apache 2.0 (segun el asistente) | Hugging Face |

La diferencia principal frente al asistente de Meta es que esta version solo funciona con el objetivo rotado y el motor Genesis, a cambio de una huella menor en disco y en memoria gracias a W4A16.

## Limitaciones y advertencias

- Dependencia estricta: solo funciona con el objetivo `Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8` y el motor Genesis. La capa de entrada lee los estados ocultos rotados del objetivo, por lo que no es intercambiable con otros modelos.
- No es un modelo autonomo: no genera respuestas por si mismo ni debe usarse como modelo de chat, codigo o razonamiento.
- El nombre incluye "Uncensored", pero la model card no documenta que cambios de comportamiento introduce esa variante; la responsabilidad de uso recae en el objetivo.
- La licencia Apache 2.0 va acompanada de la politica de uso de Muse Glimmer de Meta, que debe revisarse antes de un despliegue comercial.
- No hay datos publicados de benchmarks, contexto, idiomas ni parametros verificados; cualquier cifra de rendimiento debe medirse en el entorno propio.
- El proyecto no esta afiliado a Meta, al proyecto vLLM ni a los autores de Genesis, segun la propia model card.
- La cuantizacion W4A16 puede degradar la tasa de aceptacion del draft frente al asistente original en precision completa, algo que conviene medir antes de adoptarlo en produccion.
- Riesgo de alucinacion y sesgos: no evaluables a partir de la informacion disponible, ya que dependen del modelo objetivo y no del asistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-DFlash2
- Asistente original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo rotado: https://huggingface.co/SM-dev123/Muse-Glimmer-1.5-30B-Uncensored-Genesis-W4A8
- Motor y scripts de serving: https://github.com/SM-dev123/Genesis-vLLM-Muse-Glimmer-1.5-30B-Dual3090
- Politica de uso de Muse Glimmer: USAGE_POLICY.md (referenciada en la model card, sin URL directa en la informacion disponible)
