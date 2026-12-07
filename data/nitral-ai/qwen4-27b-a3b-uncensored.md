# Nitral-AI/Qwen4-27B-A3B-Uncensored

## Resumen

Qwen4-27B-A3B-Uncensored es una variante podada del modelo Qwen4-35B-A3B-Uncensored, publicada por Nitral-AI. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) derivado de la familia Qwen4, en el que se han eliminado 64 de los 256 expertos enrutados de cada una de las 40 capas del backbone de lenguaje, conservando 192 expertos por capa y activando 8 expertos enrutados mas un experto compartido por token. El checkpoint resultante alberga 27.425.871.728 parametros totales y ocupa 97,13 GB en BF16.

La poda se realizo mediante la implementacion REAP de Unsloth con modificaciones locales, aplicando una calibracion por capas para puntuar y descartar expertos. El modelo conserva los pesos de vision, la tabla de embeddings n-gram (Engram) y una cabeza de prediccion multi-token (MTP) podada a 192 expertos. Su proposito es ofrecer una version mas ligera del modelo original, con un ahorro de almacenamiento de 16,52 GB (aproximadamente un 14,5%) respecto al checkpoint de 113,65 GB.

El modelo se distribuye bajo licencia "other" y declara soporte unicamente para ingles. La model card lo presenta como una variante "uncensored", es decir, sin los filtros de alineamiento del modelo base original. Es relevante para quienes necesitan desplegar un MoE de gran tamano con requisitos de almacenamiento reducidos y capacidades multimodales, aunque con las cautelas propias de un modelo sin censura y de procedencia no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 40 capas de lenguaje, 192 expertos enrutados por capa, 8 expertos enrutados + 1 compartido por token |
| Parametros totales | 27.425.871.728 |
| Parametros activos | Aproximadamente 3B (estimacion basada en tensores del backbone de lenguaje por token; excluye embeddings de entrada, Engram, vision y MTP) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas de lenguaje. Cada capa contiene 192 expertos enrutados tras la poda (originalmente 256) y un experto compartido, con 8 expertos enrutados seleccionados por token. Incluye ademas una cabeza de prediccion multi-token (MTP) podada a 192 expertos, pesos de vision y una tabla de embeddings n-gram denominada Engram con 20.480 millones de pesos escalares, que por si sola ocupa unos 40,96 GB del checkpoint en BF16.

El proceso de creacion consistio en una poda de expertos mediante la implementacion REAP de Unsloth con cambios locales. Se aplico una calibracion por capas para puntuar los expertos enrutados y se eliminaron 64 por capa de lenguaje, ademas de podar la cabeza MTP. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, ni sobre si hubo fases de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones de decodificacion especulativa mas alla de la mencion a la cabeza MTP.

## Capacidades

- Generacion de texto en ingles.
- Capacidades multimodales: el checkpoint incluye pesos de vision.
- Prediccion multi-token mediante la cabeza MTP, orientada a decodificacion especulativa o generacion acelerada.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo "uncensored": sin los filtros de alineamiento del modelo base, segun la denominacion del autor.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Despliegue de un MoE multimodal con almacenamiento reducido: el podado a 192 expertos por capa reduce el checkpoint a 97,13 GB en BF16 frente a los 113,65 GB del original, lo que facilita su alojamiento en infraestructuras con espacio limitado.
- Procesamiento de documentos con componentes visuales: al conservar los pesos de vision, puede emplearse en tareas que combinen texto e imagenes, como extraccion de informacion de documentos escaneados.
- Generacion de texto sin restricciones de alineamiento: para investigacion sobre comportamiento de modelos sin censura, evaluacion de sesgos o estudios de seguridad.
- Aceleracion de inferencia mediante MTP: la cabeza de prediccion multi-token permite explorar tecnicas de decodificacion especulativa para reducir la latencia por token.
- Investigacion sobre poda de expertos: sirve como referencia para estudiar el impacto de eliminar el 25% de los expertos enrutados (de 256 a 192) sobre la calidad del modelo.
- Fine-tuning sobre un backbone MoE ligero: sus aproximadamente 3B parametros activos por token permiten ajustar el modelo con requisitos de computo inferiores a los de un modelo denso de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 97,13 GB, por lo que requiere al menos esa cantidad de memoria, distribuida entre varias GPU o mediante offloading.
- GPU recomendadas: multiples A100 (80 GB) o H100 (80 GB) para BF16; configuraciones de 2x80 GB como minimo para alojar el checkpoint completo.
- GPU de consumo: no cabe en una sola GPU de consumo en BF16. Se requeriria cuantizacion (no documentada en la informacion disponible) para aproximarse a 24 GB de VRAM.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un MoE con safetensors, serian candidatos habituales vLLM, TGI o llama.cpp, pero su compatibilidad no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Expertos enrutados por capa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Uncensored | 27,43B | 192 (8 activos + 1 compartido) | no disponible | other | Hugging Face |
| Qwen4-35B-A3B-Uncensored | 35,04B (backbone) | 256 (8 activos + 1 compartido) | no disponible | other | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Modelo "uncensored": carece de los filtros de alineamiento del modelo base, lo que implica riesgo de generar contenido inapropiado, ofensivo o peligroso sin restricciones.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; al ser un modelo podado, la eliminacion de expertos puede degradar la calidad respecto al original.
- Limitacion de idioma: solo declara soporte para ingles, sin garantias en castellano u otros idiomas.
- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; es necesario consultar los terminos del autor antes de usarlo en produccion.
- Procedencia no oficial: es un derivado de terceros (Nitral-AI) sobre un modelo a su vez no oficial (OpenUncensored), sin validacion por parte de los creadores originales de Qwen.
- Sin benchmarks: no hay datos publicados que permitan estimar el impacto de la poda en tareas concretas.
- Contexto desconocido: no se especifica la longitud de ventana, lo que limita la planificacion de casos de uso con contextos largos.
- Fecha de creacion futura (2026-12-07) en los metadatos, lo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Nitral-AI/Qwen4-27B-A3B-Uncensored
- Model card del modelo original: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
