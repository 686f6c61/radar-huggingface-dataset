# yemara/inkling2-mini-loop-matquant

## Resumen

`yemara/inkling2-mini-loop-matquant` es una cuantizacion comunitaria del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario yemara el 10 de diciembre de 2026. Se trata de un checkpoint derivado que aplica cuantizacion MatQuant (cuantizacion adaptada a arquitecturas con parametros tipo matrioshka) sobre el modelo original, que segun los tags combina un transformer con bucles de iteracion (*looped transformer*) y una capa MoE. El objetivo es reducir el coste de memoria y computo del modelo original para facilitar su despliegue en inferencia.

La relevancia de esta ficha reside en que el modelo esta disenado para ejecutarse con el motor de inferencia SGLang (aparece en los tags) y en que el acceso al repositorio esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo. El repo ocupa 23,5 GB, lo que sugiere pesos en precision relativamente alta o multiples variantes de cuantizacion empaquetadas.

No se dispone de model card detallada, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que gran parte de los apartados tecnicos se documentan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con componente MoE (segun tags) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE confirmado, numero no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MatQuant (cuantizacion para pesos con estructura matrioshka, segun tags) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido en Hugging Face) |
| Formato de pesos | no disponible (repo de 23,5 GB) |

## Arquitectura y entrenamiento

El modelo base, `thinkingmachines/Inkling-2-Mini`, emplea una arquitectura de transformer con bucles (*looped transformer*), en la que un bloque de capas se reutiliza iterativamente varias veces, combinada con una capa de mezcla de expertos (MoE). Esta combinacion busca aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros, y a la vez reducir los FLOPs activos por token mediante el enrutamiento MoE. El checkpoint aqui descrito aplica una cuantizacion MatQuant, disenada para pesos con estructura matrioshka (jerarquica o de subredes anidadas), lo que permite reducir la precision de los pesos manteniendo el rendimiento dentro de unos margenes aceptables.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base ha pasado por fases de RLHF o DPO. Tampoco se desglosan los detalles de la cuantizacion MatQuant (bits por grupo, esquema de escalado, calibracion), mas alla de su nombre y proposito.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (sin cuantificar); las capacidades especificas del checkpoint cuantizado no se detallan.
- Soporte de *tool calling* y *function calling*: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Modo *thinking* o etiquetas think: no disponible.
- Capacidades de vision, audio o multimodalidad: no disponible.
- Compatibilidad de despliegue con SGLang: confirmada por el tag `sglang`.

## Casos de uso

- **Inferencia de bajo coste en infraestructura propia**: gracias a la cuantizacion MatQuant, el checkpoint puede desplegarse en servidores con GPUs de menor VRAM que las necesarias para el modelo base en precision completa, manteniendo el motor SGLang como runtime.
- **Experimentacion con arquitecturas looped transformer**: el checkpoint sirve como caso de estudio para investigadores que quieran medir el impacto de la cuantizacion en modelos con bucles y MoE frente a la version original.
- **Pipelines de evaluacion de cuantizacion**: al existir el modelo base publico, este checkpoint permite comparar metricas de calidad del modelo original frente al cuantizado en tareas de generacion y razonamiento.
- **Prototipos de asistente conversacional**: el modelo base es un LLM, de modo que puede integrarse en servicios de chat si las condiciones de licencia del repo base lo permiten.
- **Despliegue con SGLang en entornos con multiples GPUs**: el tag `sglang` sugiere que el checkpoint esta preparado para ese motor, que ofrece batching continuo y gestion optimizada de memoria para modelos MoE.
- **Investigacion interna sobre cuantizacion matrioshka**: este repo es una referencia practica para equipos que trabajen con pesos anidados o modelos que distribuyan capacidades de forma jerarquica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; el repo de 23,5 GB indica que los pesos ocupan ese espacio en disco, por lo que el despliegue en FP16 o BF16 requeriria al menos esa cantidad de VRAM mas margen para KV cache. Segun la cuantizacion efectiva del checkpoint (no detallada), la carga real podria ser menor.
- GPUs recomendadas: no disponible; el modelo base no especifica hardware objetivo.
- Compatibilidad con GPU de consumo: no disponible; con 23,5 GB de repo, un despliegue completo probablemente exceda una RTX 4090 de 24 GB en precision nativa, salvo que la cuantizacion reduzca el tamano cargado.
- Opciones de despliegue: SGLang (confirmado por tag); vLLM, llama.cpp o TGI no han sido verificados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yemara/inkling2-mini-loop-matquant | no disponible | no disponible | no disponible | other (restringida) | Gated en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo base de referencia |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Acceso restringido**: el repo esta gated; es necesario aceptar condiciones en Hugging Face y no se garantiza disponibilidad publica inmediata.
- **Licencia**: marcada como `other`, lo que implica revisar los terminos del modelo base y del repositorio antes de cualquier uso comercial.
- **Cuantizacion**: la cuantizacion MatQuant puede degradar la precision numerica y el rendimiento en tareas complejas; no hay evaluacion publicada que cuantifique esta perdida.
- **Informacion incompleta**: faltan parametros, contexto, idiomas y benchmarks, lo que impide una caracterizacion cuantitativa rigurosa.
- **Riesgo de alucinacion**: no documentado para el modelo base ni para el checkpoint; como LLM de proposito general se debe asumir un riesgo tipico.
- **Sesgos conocidos**: no disponible.
- **Novedad del checkpoint**: publicado en diciembre de 2026, sin descargas ni likes, por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yemara/inkling2-mini-loop-matquant
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
