# tkhshtsh0917/torenia-4B-relevance-GGUF

## Resumen
torenia 4B relevance GGUF es la version cuantizada en formato GGUF del modelo tkhshtsh0917/torenia-4B-relevance, desarrollado por tkhshtsh0917. Es un modelo de decision orientado a ranking de pasajes para busqueda y recuperacion de informacion en japones: puntua un par pregunta-pasaje y devuelve una senal de orden, no genera texto abierto ni resuelve la consulta. Su funcion es reordenar resultados de recuperacion para priorizar los pasajes mas prometedores antes de una revision humana.

El modelo base anuncia 4.841.450.496 parametros totales y una ventana maxima de 2.048 tokens por peticion, incluidos prompt y esquema, por lo que encaja en plataformas llama.cpp con suficiente memoria. Se distribuye como reedicion del repositorio original, que pasara a privado el 26 de enero de 2027, y se apoya en un endpoint especifico de llama-server (/v1/systemone) que expone una interfaz de decision con preguntas, tipos y criterios booleanos.

La relevancia actual es doble: el autor publica mediciones de ranking sobre MIRACL dev en japones (738 preguntas, 7.663 pasajes juzgados) y una comparativa frente al modelo base y un embedding de 310M. Los resultados son informativos y limitados al reranking de un pool fijo, no a recuperacion sobre indice completo ni a latencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens, incluyendo prompt y esquema |
| Tipos de cuantizacion | Q8_0 (referencia), Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S; BF16 como export separado |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp; export BF16 en el repositorio base |
| Modelo base | tkhshtsh0917/torenia-4B-relevance |
| Pipeline | text-ranking |
| Tamano del repo | 53,9 GB |
| Compatibilidad | Build de llama.cpp con endpoint /v1/systemone (probado con build 13368) |
| Descargas | 4.023 |

## Arquitectura y entrenamiento
La documentacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento en terminos de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas. La model card describe el comportamiento funcional: el modelo evalua un pasaje cada vez y comprueba si responde explicitamente a alguna parte de la pregunta, devolviendo una puntuacion por par pregunta-pasaje que se usa para ordenar.

En la comparativa de cuantizacion se indica que el modelo se evalua con una interfaz de decision propia, accesible en llama.cpp mediante /v1/systemone. La salida relevante para ordenar es el campo answers.q.noul dentro de la respuesta HTTP. La version v0.2.0 esta orientada a ranking de pasajes en japones y se pide mantener separada la version v0.1.0 si existe un servicio de parada previo, cada una con su prompt, umbral y contexto.

## Capacidades
- Ranking de pasajes en japones para pares pregunta-pasaje.
- Evaluacion directa de si un pasaje responde al menos a una parte de la pregunta.
- Puntuacion booleana con criterios personalizables en la peticion (tipo noul y criterios false/true).
- Ordenacion de resultados con conservacion de IDs y respeto del orden de recuperacion en caso de empate.
- Se ejecuta en llama.cpp con el endpoint /v1/systemone.
- No se documentan capacidades de generacion abierta, codigo, matematicas, vision, audio, tool calling ni modos de razonamiento extendido.

## Casos de uso
- Reranking de resultados de busqueda en japones: enviar cada pasaje como evidencia con la pregunta y ordenar por la puntuacion de answers.q.noul para que un revisor vea primero los candidatos mas prometedores.
- Revision de evidencia en sistemas de QA documental: puntuar pasajes recuperados de un indice y presentar a una persona la mitad superior de la lista, aceptando que se pierden positivos en la parte baja.
- Triage de documentos en soporte interno: ordenar fragmentos de manuales o politicas antes de que un operador verifique manualmente las respuestas.
- Construccion de conjuntos de entrenamiento: usar la senal de orden como priorizacion para seleccionar casos que requieren etiquetado humano, manteniendo revision humana antes de aceptar o rechazar etiquetas.
- Integracion en pipelines de evaluacion offline: comparar configuraciones de recuperacion sobre un pool de pasajes juzgados con una metrica de MAP y recall en la mitad superior.
- Filtrado conservador de candidatos: usar el orden del modelo para decidir que pasajes revisar primero, sin usar los umbrales como etiqueta automatica de correccion.
- Despliegue local en herramienta de escritorio: ejecutar llama-server con el modelo Q8_0 o Q4_K_M y una ventana de 2.048 tokens para assistir en busquedas japonesas.

## Benchmarks y rendimiento
Evaluacion en Japanese MIRACL dev: 7.663 pasajes juzgados (1.594 positivos) para 738 preguntas. Se excluyeron preguntas sin mezcla, posibles solapamientos con trabajo previo y un caso sobredimensionado. El autor advierte de posible exposicion previa durante el preentrenamiento.

| Modelo | Mean AP | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B relevance Q8_0 | 0,8324 | 89,02 % |
| Qwen3.5-4B antes del entrenamiento torenia, misma interfaz | 0,7674 | 84,76 % |
| Ruri v3 310M por similitud de embeddings | 0,7819 | 83,06 % |

Comparativa con el modelo base: +0,0650 MAP (intervalo pareado del 95 % de +0,0476 a +0,0823; 4.000 remuestreos de 647 grupos de preguntas conectados). La comparacion con Ruri es exploratoria. Las mediciones cubren reranking dentro de un pool fijo de pasajes juzgados; no miden recuperacion sobre indice completo, latencia ni ahorro de tiempo humano.

Revision de la mitad superior por pregunta, redondeando hacia arriba: 3.942 pasajes con desempate aleatorio en el corte, que dejan fuera 175 positivos. De las puntuaciones >= 0,9, 878 de 2.134 se juzgan negativas; de las puntuaciones <= 0,1, 201 de 4.950 son positivas.

Comprobacion de cuantizacion sobre las mismas 738 preguntas:

| Formato | GiB | MAP | Recall mitad superior | Mismo top que Q8_0 |
|---|---:|---:|---:|---:|
| BF16 | 9,030 | 0,8323 | 89,02 % | 722/738 |
| Q8_0 | 4,804 | 0,8324 | 89,02 % | 738/738 |
| Q6_K | 3,712 | No disponible | No disponible | No disponible |
| Q5_K_M | 3,286 | No disponible | No disponible | No disponible |
| Q5_K_S | 3,192 | No disponible | No disponible | No disponible |
| Q4_K_M | 2,886 | 0,8338 | 89,21 % | 637/738 |
| Q4_K_S | 2,724 | No disponible | No disponible | Solo comprobaciones de carga y esquema |

## Requisitos de hardware
- VRAM estimada: Q8_0 ocupa 4,804 GiB de pesos; BF16 ocupa 9,030 GiB; Q6_K 3,712 GiB; Q5_K_M 3,286 GiB; Q5_K_S 3,192 GiB; Q4_K_M 2,886 GiB; Q4_K_S 2,724 GiB. A anadir el overhead de llama-server y la cache de contexto (hasta 2.048 tokens).
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo se ejecuta mediante llama.cpp; el autor no publica una lista de GPU validadas.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~5-6 GB de memoria libre para Q8_0 y ~3-4 GB para Q4_K_M, segun overhead de contexto y servidor. No se enumeran modelos concretos.
- Opciones de despliegue: llama.cpp con llama-server y endpoint /v1/systemone (build probado 13368), con `--parallel 1 --flash-attn on --no-context-shift`; el checkout de torenia con uv para el script de ranking; HTTP directo a POST /v1/systemone. Los pipelines estandar de Transformers (text-generation y sequence-classification) no implementan la interfaz de decision.
- Latencia y throughput: no publicados. Las mediciones del autor excluyen latencia y rendimiento.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (MAP en MIRACL dev ja) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| torenia 4B relevance GGUF (Q8_0) | 4.841.450.496 | 2.048 tokens | 0,8324 | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B antes del entrenamiento torenia | no disponible | no disponible | 0,7674 | no disponible | referencia de comparacion del autor |
| Ruri v3 310M embedding similarity | 310M | no disponible | 0,7819 | no disponible | referencia de comparacion del autor |

La comparativa se limita al pool fijo de pasajes juzgado y a la interfaz de decision; no mide recuperacion sobre indice completo.

## Limitaciones y advertencias
- Uso previsto: apoyo a revision humana; el autor indica explicitamente no usarlo para asignar etiquetas de verdad automaticamente ni para detener la busqueda. Revisar tambien los candidatos con baja puntuacion.
- Las puntuaciones son senales de orden, no probabilidades calibradas: con puntuaciones >= 0,9 hay 878 negativos de 2.134; con <= 0,1 hay 201 positivos de 4.950.
- Revision limitada a la mitad superior: se pierden 175 positivos en el analisis de seguimiento, con desempate aleatorio en el corte.
- Ventana maxima de 2.048 tokens contando prompt y esquema; los inputs que superen el limite deben rechazarse, sin recortar evidencia de forma silenciosa.
- El modelo solo documenta japones; su comportamiento en otros idiomas no esta disponible.
- Posible exposicion previa durante el preentrenamiento del modelo base, segun advierte el autor.
- Migracion: el repositorio original pasara a privado el 26 de enero de 2027 a las 09:00 UTC. Hay que cambiar scripts y URLs fijadas a tkhshtsh0917/torenia-4B-GGUF con `--revision v0.3.0`; los pesos son identicos.
- v0.2.0 esta orientada a ranking de pasajes en japones; si existe un servicio de parada con v0.1.0, mantener ambos servicios separados con su propio prompt, umbral y contexto.
- Para reproducir ejecuciones, fijar commit con `--revision` y verificar cada archivo contra SHA256SUMS del mismo commit.
- Si la descarga de Hugging Face CLI se bloquea, reintentar con `HF_HUB_DISABLE_XET=1`.
- Licencia Apache-2.0: no se documentan restricciones adicionales para uso comercial en la informacion disponible.
- El endpoint /v1/systemone es imprescindible: las APIs convencionales de Transformers no cubren esta interfaz.

## Enlaces
- [Hugging Face: tkhshtsh0917/torenia-4B-relevance-GGUF](https://huggingface.co/tkhshtsh0917/torenia-4B-relevance-GGUF)
- [Modelo base BF16: tkhshtsh0917/torenia-4B-relevance](https://huggingface.co/tkhshtsh0917/torenia-4B-relevance)
- [Repositorio de destino: tkhshtsh0917/torenia-4B-GGUF (v0.3.0)](https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.3.0)
- [Repositorio de codigo: tkhshtsh0917/torenia](https://github.com/tkhshtsh0917/torenia)
- [Guia de relevancia](https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/relevance.md)
- [Dataset Japanese MIRACL dev](https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja)
- [Corpus MIRACL (revision utilizada)](https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d)
