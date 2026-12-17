# velta-labs/smolvla-base

## Resumen

`velta-labs/smolvla-base` es una exportación en formato de fichero único `.velta` del modelo `lerobot/smolvla_base`, un modelo de política robótica (visión-lenguaje-acción) desarrollado originalmente por Hugging Face dentro del proyecto LeRobot. El modelo consume observaciones multimodales (tres cámaras RGB de 256x256, un vector de estado del robot de 6 dimensiones y tokens de instrucción en lenguaje natural procesados por SmolVLM2) y produce una secuencia de acciones de 50 pasos por 6 dimensiones.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: un empaquetado reproducible con aritmética mixta `bf16-int8` que ocupa 378,48 MiB y permite ejecutar la política con verificación bit-exacta en CPU y CUDA. Está pensado para desarrolladores que quieran integrar control robótico en pipelines propios sin depender del stack completo de PyTorch/LeRobot en tiempo de inferencia.

El modelo base es un VLA compacto (del orden de cientos de millones de parámetros, coherente con el tamaño del artefacto) orientado a manipulación robótica de bajo coste computacional, con licencia Apache 2.0 y librería `lerobot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA): backbone de visión-lenguaje SmolVLM2 + cabeza de política de difusión/flow-matching que genera acciones (no disponible el detalle exacto de capas) |
| Parametros totales | No disponible de forma explícita; el artefacto `bf16-int8` pesa 378,48 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la entrada de texto se trunca a 48 tokens (SmolVLM2 token IDs) |
| Tipos de cuantizacion | `bf16-int8` (aritmética mixta bf16 + int8) en el export `.velta` |
| Idiomas soportados | No disponible (las instrucciones se tokenizan con SmolVLM2) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.velta` (fichero único, 378,48 MiB, arena de 14,0 MiB, SHA-256 `c3d434ae7ff3043d49e5fded08fe0fefa4c1703972bd9cff6b45ea66fb0d305c`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA (Visión-Lenguaje-Acción): un backbone de visión-lenguaje (SmolVLM2) codifica las tres vistas de cámara y la instrucción textual, y una cabeza de política genera una trayectoria de acciones de forma `(1, 50, 6)` a partir de ruido gaussiano estándar de forma `(1, 50, 32)` y un vector de estado `(1, 6)`. La presencia de una entrada `noise` de dimensión 32 junto con un horizonte de 50 pasos es consistente con una política generativa por difusión o flow-matching, habitual en SmolVLA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; estos datos no aparecen en la información proporcionada y corresponden al modelo base `lerobot/smolvla_base`, no a este export. La innovación destacable de este artefacto concreto es el empaquetado en fichero único con aritmética `bf16-int8`, con verificación bit-exacta en CPU y CUDA y un error máximo absoluto de acción de 0,073 (media 0,028) frente a la implementación PyTorch float32 de LeRobot en una prueba sintética.

## Capacidades

- Generación de acciones robóticas: produce trayectorias de 50 pasos x 6 dimensiones a partir de observaciones visuales y estado del robot.
- Percepción visual multi-cámara: procesa tres vistas RGB de 256x256 simultáneamente.
- Condicionamiento por lenguaje natural: acepta instrucciones tokenizadas con el tokenizador de SmolVLM2 (hasta 48 tokens).
- Política generativa: muestrea acciones a partir de ruido gaussiano, lo que permite modelar distribuciones multimodales de comportamiento.
- Integración con el ecosistema LeRobot: compatible con el contrato de observaciones y acciones de LeRobot.
- Ejecución determinista y reproducible: verificación bit-exacta en CPU y CUDA.
- No soporta tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido; no es un modelo de propósito general.

## Casos de uso

- Manipulación robótica de bajo coste: el modelo puede ejecutar tareas de pick-and-place en brazos robóticos de sobremesa (tipo SO-100/SO-101) usando tres cámaras y una instrucción textual, gracias a su tamaño compacto (378 MiB) que permite inferencia en GPUs de consumo.
- Despliegue en robots con cómputo limitado: al exportarse como fichero único `.velta` con aritmética `bf16-int8`, puede integrarse en controladores embebidos o Jetson sin cargar el stack completo de PyTorch.
- Investigación en aprendizaje por imitación: sirve como punto de partida para fine-tuning con datasets propios de demostraciones, ya que el formato y el contrato de entradas/salidas están documentados y son reproducibles.
- Validación de pipelines de robótica: la verificación bit-exacta frente a LeRobot permite usar el export como referencia para comprobar la corrección de implementaciones propias de inferencia.
- Prototipado de asistentes de laboratorio: combinado con un planificador externo que traduzca objetivos de alto nivel en instrucciones de 48 tokens, puede ejecutar subtareas de manipulación.
- Benchmarking de cuantización: el error máximo de 0,073 en acciones frente a float32 lo convierte en un caso de estudio para medir el impacto de `bf16-int8` en políticas VLA.
- Educación y demos: su tamaño reducido facilita ejecutar demostraciones de VLA en portátiles con GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la verificación numérica sintética: error absoluto máximo de acción de 0,073 y error medio de 0,028 frente a PyTorch LeRobot float32. El autor indica explícitamente que no se ha evaluado el éxito en tareas robóticas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1-2 GB en el export `bf16-int8` (378,48 MiB de pesos más buffers de activación y las tres imágenes de 256x256); no disponible una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor verifica ejecución bit-exacta en CUDA. Para entrenamiento o fine-tuning se recomendarían GPUs con más memoria (A100, H100, RTX 4090), aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más (GTX 1650, RTX 3060, RTX 4090), dado el tamaño del artefacto.
- Opciones de despliegue: runtime `velta` (`velta.lerobot.VeltaPolicy`), descarga vía `huggingface_hub.hf_hub_download`; también es posible usar el modelo base `lerobot/smolvla_base` con la librería LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `velta-labs/smolvla-base` | VLA (export `.velta`) | 378,48 MiB (`bf16-int8`) | 48 tokens de instrucción, 50 pasos de acción | Apache 2.0 | Hugging Face, runtime Velta |
| `lerobot/smolvla_base` | VLA (PyTorch) | No disponible explícitamente | Igual (es el modelo base) | Apache 2.0 | Hugging Face, LeRobot |
| `lerobot/pi0` | VLA | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face, LeRobot |
| `openvla/openvla-7b` | VLA | 7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos de la familia VLA del ecosistema LeRobot; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no se ha evaluado el éxito en tareas robóticas reales; la verificación es únicamente numérica y sintética.
- La entrada de instrucción está limitada a 48 tokens de SmolVLM2, lo que restringe la complejidad de las órdenes en lenguaje natural.
- El horizonte de acción está fijado en 50 pasos x 6 dimensiones; no es configurable sin reexportar el modelo.
- El modelo está especializado en control robótico y no es adecuado para generación de texto, código, matemáticas ni tareas conversacionales generales.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni cobertura idiomática.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/smolvla_base` debe verificarse por separado (también Apache 2.0 según los tags).
- El formato `.velta` es propietario del runtime Velta; su adopción implica dependencia de ese ecosistema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/velta-labs/smolvla-base
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio Velta: https://github.com/velta-labs/velta
- Proyecto LeRobot: https://github.com/huggingface/lerobot
