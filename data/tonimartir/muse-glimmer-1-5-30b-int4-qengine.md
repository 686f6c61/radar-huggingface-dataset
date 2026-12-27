# tonimartir/Muse-Glimmer-1.5-30B-INT4-QEngine

## Resumen

Muse-Glimmer-1.5-30B-INT4-QEngine es un espejo no oficial del modelo cuantizado Muse-Glimmer-1.5-30B-INT4 de Meta, publicado por tonimartir en Apache 2.0. El repositorio contiene una copia sin modificar del modelo original y, en el subdirectorio `assistant/`, del modelo borrador DFlash-2 asociado, pensado para decodificación especulativa.

Se trata de un modelo base de aproximadamente 30.000 millones de parámetros según su identificador, cuantizado a 4 bits mediante la técnica `fractional_q4` y destinado a ejecutarse con QEngine 2.7 o superior. El propósito del espejo es fijar una revisión concreta y verificada para que los programas de Reportman AI descarguen siempre los mismos archivos.

El proyecto es relevante porque proporciona un punto de descarga reproducible de un modelo cuantizado de gran tamaño, junto con su modelo asistente, aunque la página no aporta datos propios sobre arquitectura, benchmarks o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible (el identificador indica 30B; el recuento del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, variante `fractional_q4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Modelo asistente | meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (subdirectorio `assistant/`) |
| Revision base | `a40eef960bfbb0afd41ced4ba1fc168f46d968bf` |
| Revision asistente | `1966a87abdb368b106ae19d1382667ecf6d0b928` |
| Tamano del repositorio | 17.8 GB |
| Runtime recomendado | QEngine 2.7 o superior |

## Arquitectura y entrenamiento

La pagina disponible no describe la arquitectura interna del modelo, el tipo de transformer, ni los datos de entrenamiento. El identificador y las etiquetas indican que se trata de un modelo de la familia Muse-Glimmer en su version 1.5 con 30B de parametros, cuantizado a 4 bits con `fractional_q4`.

El repositorio incluye un modelo asistente DFlash-2, que actua como modelo borrador para decodificacion especulativa. La informacion sobre el proceso de cuantizacion, el dataset y posibles fases de RLHF o DPO no esta disponible en esta pagina y remite a la ficha original de Meta.

## Capacidades

- Generacion de texto y razonamiento general, segun la categoria del modelo base; no hay detalle en la ficha.
- Soporte de decodificacion especulativa mediante el modelo asistente DFlash-2 incluido en `assistant/`.
- Ejecucion con QEngine 2.7 o superior, orientada a los programas de Reportman AI.
- Soporte multimodal, tool calling, agentes o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Descarga reproducible en produccion: usar este espejo para fijar las revisiones concretas del modelo y del asistente en pipelines automatizados, evitando cambios inesperados en el repositorio original de Meta.
- Inferencia local en entornos con recursos limitados: la cuantizacion 4 bits reduce el tamano del modelo frente a los pesos sin cuantizar, lo que permite desplegarlo en GPUs con menos VRAM que las necesarias para la version de precision completa.
- Generacion de texto acelerada con decodificacion especulativa: emplear el modelo DFlash-2 de `assistant/` como borrador para reducir la latencia en tareas de generacion larga.
- Integracion en aplicaciones de Reportman AI: el repositorio esta mantenido especificamente para que estos programas usen QEngine con archivos probados y fijos.
- Experimentacion en investigacion: comparar el rendimiento de la cuantizacion `fractional_q4` frente a otros esquemas en un modelo de 30B.
- Evaluacion de modelos base de gran tamano en infraestructura propia: servir el modelo con un runtime compatible con safetensors cuantizados y medir latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La pagina remite a la ficha original de Meta para consultar benchmarks y limites de uso.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el repositorio ocupa 17.8 GB, pero el requisito de memoria de inferencia no esta confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la cuantizacion 4 bits sugiere que puede ejecutarse en GPUs de gama alta, pero no hay datos verificados.
- Opciones de despliegue: QEngine 2.7 o superior, segun el autor del espejo. No se indican otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-QEngine (espejo) | 30B segun identificador, recuento no verificado | No disponible | 4 bits, `fractional_q4` | Apache 2.0 | Hugging Face, espejo no oficial |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (original) | 30B segun identificador, recuento no verificado | No disponible | 4 bits | Apache 2.0 | Hugging Face, repositorio oficial de Meta |
| meta-models/Muse-Glimmer-1.5-30B (base sin cuantizar) | 30B segun identificador, recuento no verificado | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Espejo no oficial: no esta afiliado ni respaldado por Meta; cualquier problema o duda sobre el modelo debe contrastarse con los repositorios originales.
- Sesgos y alucinaciones: no hay informacion especifica en esta pagina; deben consultarse los limites publicados por Meta.
- Idiomas y contexto: no disponibles en la ficha.
- Licencia Apache 2.0 con politica de uso adicional (`USAGE_POLICY.md`); conviene revisar dicha politica antes de un uso comercial.
- La cuantizacion 4 bits puede degradar calidad respecto a los pesos sin cuantizar.
- No se ha verificado el recuento de parametros del repositorio.
- El modelo asistente debe usarse junto con el modelo principal y su compatibilidad depende de QEngine 2.7 o superior.
- La fecha de actualizacion y el estado de mantenimiento del espejo son recientes, por lo que puede cambiar sin aviso.

## Enlaces

- Repositorio espejo: https://huggingface.co/tonimartir/Muse-Glimmer-1.5-30B-INT4-QEngine
- Modelo original cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo asistente original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base sin cuantizar: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- QEngine: https://github.com/bpx03/QEngine
