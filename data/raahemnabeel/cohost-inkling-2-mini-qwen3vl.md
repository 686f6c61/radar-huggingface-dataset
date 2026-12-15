# raahemnabeel/cohost-inkling-2-mini-qwen3vl

## Resumen

`cohost-inkling-2-mini-qwen3vl` es un paquete de despliegue publicado por raahemnabeel que sirve de forma conjunta tres modelos sobre hardware Tenstorrent Blackhole p300x2 (QuietBox 2): el modelo de razonamiento y chat `thinkingmachines/Inkling-2-Mini`, el embedder multimodal `Qwen/Qwen3-VL-Embedding-8B` y el reranker multimodal `Qwen/Qwen3-VL-Reranker-8B`. No es un modelo entrenado desde cero, sino un stack de serving empaquetado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) que expone cada miembro en su propio endpoint mediante un único proceso `kind: cohost`.

El interés del paquete es que reúne en una sola máquina las tres piezas típicas de un pipeline de deep research y RAG: generación de texto con contexto muy largo (hasta 1.048.576 tokens según la model card), embeddings de recuperación de 4096 dimensiones y puntuación de relevancia. Los checkpoints se cargan sin modificar, convertidos a menor precisión en el momento de la carga, y los dos modelos de 8B comparten una torre de texto Qwen3-VL cuyos pesos se reparten por chip (chips 0-1 para el embedder, chips 2-3 para el reranker).

El repositorio ocupa 2,1 GB y no contiene los pesos completos: `tt serve` descarga los tres checkpoints desde Hugging Face en el primer arranque. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es "Inkling-2-Mini", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para Inkling-2-Mini en la informacion proporcionada; los dos modelos Qwen3-VL son transformers multimodales con torre de texto compartida |
| Parametros totales | no disponible para Inkling-2-Mini; 8B para cada uno de los dos modelos Qwen3-VL |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (Inkling-2-Mini) |
| Tipos de cuantizacion | no disponible (la model card indica conversion a menor precision en la carga) |
| Idiomas soportados | no disponible |
| Licencia | Inkling-2-Mini |
| Formato de pesos | no disponible (checkpoints originales descargados en el primer arranque; caché de dispositivo generada por Tenstorrent) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: actúa como capa de orquestación y empaquetado. La model card remite explícitamente a las fichas originales de `thinkingmachines/Inkling-2-Mini`, `Qwen/Qwen3-VL-Embedding-8B` y `Qwen/Qwen3-VL-Reranker-8B` para los detalles de entrenamiento y evaluación, por lo que no se proporcionan aquí datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

La innovación técnica relevante está en el despliegue: un único proceso sirve los tres modelos sobre los cuatro chips Blackhole de dos placas p300, con los pesos del embedder y del reranker repartidos por chip y una torre de texto Qwen3-VL compartida. Los modelos se turnan en los chips, de modo que Inkling decodifica solo entre pasadas de los modelos de 8B. Inkling ejecuta el código de su propio paquete (`raahemnabeel/inkling-2-mini`, mismas capas de imagen) con ajustes de grupo de 16 secuencias y anillo de configuración de kernel por defecto. El primer arranque compila kernels para el dispositivo, lo que tarda varios minutos.

## Capacidades

- Generación de texto en formato chat y completions con API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Razonamiento y llamadas a herramientas (tool calls) en Inkling-2-Mini, según la model card.
- Entrada de imágenes en Inkling-2-Mini y en los dos modelos Qwen3-VL.
- Contexto de hasta 1.048.576 tokens para Inkling-2-Mini.
- Embeddings de recuperación de 4096 dimensiones mediante `Qwen/Qwen3-VL-Embedding-8B` en `/v1/embeddings`.
- Puntuación de relevancia mediante `Qwen/Qwen3-VL-Reranker-8B` en `/v1/rerank` y `/v1/score`.
- Endpoint de estado del co-host en `GET /` (puerto +6) con disponibilidad y memoria de cada miembro.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de deep research con RAG en una sola máquina: el stack permite recuperar documentos con el embedder, reordenarlos con el reranker y generar la respuesta final con Inkling-2-Mini sin salir del mismo servidor, lo que simplifica el despliegue en entornos con hardware Tenstorrent.
- Búsqueda semántica sobre corpus largos: el embedder de 4096 dimensiones genera vectores de recuperación y el reranker puntúa los candidatos; ambos comparten torre de texto, lo que reduce el espacio de pesos en los cuatro chips.
- Análisis de documentos extensos: Inkling-2-Mini admite prompts de hasta 1.048.576 tokens; la model card reporta un TTFT de 601 s para un prompt de 1.040.000 tokens con el embedder y el reranker ocupados, útil para resúmenes o preguntas sobre libros y expedientes completos.
- Asistentes conversacionales con imágenes: Inkling-2-Mini y los modelos Qwen3-VL aceptan entrada de imagen, por lo que el stack sirve tanto chat multimodal como recuperación sobre páginas escaneadas.
- Pipelines de evaluación de recuperación: el endpoint `/v1/score` del reranker permite calcular puntuaciones de relevancia query-documento para comparar configuraciones de chunking o de embeddings sin infraestructura adicional.
- Despliegue en borde con QuietBox 2: el paquete está pensado para una única QuietBox 2 (dos placas p300, cuatro chips) con todos los chips libres, lo que encaja en laboratorios o equipos que ya disponen de hardware Tenstorrent y quieren un stack RAG completo.
- Servicio multi-endpoint para aplicaciones internas: cada miembro tiene su propio puerto (20000 para Inkling, 20004 para el reranker, 20005 para el embedder, 20006 para el estado), lo que permite enrutar cargas de forma independiente desde un gateway.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del stack (no benchmarks de calidad como MMLU o HumanEval), tomadas en una QuietBox 2 (4x Blackhole p300c) el 2026-12-01, perfil `vision`, con los tres miembros cargados y en caliente:

| Escenario (Inkling-2-Mini) | Grupo, otros en reposo | Grupo, embedder y reranker ocupados | Paquete Inkling solo (p300x2) |
|---|---:|---:|---:|
| 1 usuario, texto real, temperatura 1 (mate/código/chat, 256 tokens) | 150,8 tok/s (172 / 158 / 122) | 9,6 tok/s | 171,9 tok/s |
| 1 usuario, texto real, greedy | 163,3 tok/s | no disponible | 171,3 tok/s |
| 1 usuario, 128 in / 128 out (tokens aleatorios, greedy) | 136,0 tok/s, TTFT 144 ms | 8,2 tok/s | 116,7 tok/s, TTFT 142 ms |
| 8 usuarios, 128 / 128 | 392 tok/s totales, TTFT 369 ms | 43 tok/s totales | 393 tok/s totales |
| 32 usuarios, 128 / 128 | 517 tok/s totales (16 a la vez), TTFT 3,6 s | 70 tok/s totales | 646 tok/s totales (32 a la vez) |
| 1 usuario, 1.024 / 256 | 230 tok/s, TTFT 276 ms | no disponible | 149 tok/s, TTFT 241 ms |
| 1 usuario, prompt de 1.040.000 tokens | TTFT 601 s | embedder y reranker ocupados todo el tiempo | no disponible |

"Ocupados" significa que el embedder y el reranker ejecutan peticiones de texto e imagen de forma continua; como los modelos se turnan en los chips, Inkling solo decodifica entre pasadas de los 8B. La model card señala que Inkling solo, en este runtime y con los mismos ajustes, decodifica a 147 tok/s con temperatura 1. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (malla `P300x2`), es decir, una QuietBox 2 con dos placas p300 y los cuatro chips Blackhole libres.
- VRAM: no aplica; el despliegue es sobre aceleradores Tenstorrent, no sobre GPU convencionales.
- Almacenamiento: pesos de Inkling-2-Mini más los dos checkpoints de 8B, más unos 105 GB de caché de pesos en formato de dispositivo para Inkling y unos 34 GB para la caché de los 8B repartida por chip, escritos en el primer arranque.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`), Docker y `tt-model` con soporte `kind: cohost` (tenstorrent/tt-model-manager `main`, a partir del PR #214).
- Despliegue: `tt serve raahemnabeel/cohost-inkling-2-mini-qwen3vl` o, sin tt-cli, `tt-model pull ... --with-weights` y `tt-model serve ...`.
- Latencia y throughput: ver la tabla de benchmarks; el primer arranque compila kernels durante varios minutos y el grupo está listo cuando se registra `cohost: all members ready`.
- No cabe en GPU de consumo (RTX 4090 u otras): el paquete está empaquetado específicamente para Blackhole p300.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| cohost-inkling-2-mini-qwen3vl (este paquete) | Inkling-2-Mini (no disponible) + 2 x 8B | 1.048.576 tokens (Inkling) | Inkling-2-Mini | Tenstorrent p300x2 | 0 descargas, 0 likes |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | 1.048.576 tokens | Inkling-2-Mini | no disponible | modelo base referenciado |
| Qwen/Qwen3-VL-Embedding-8B | 8B | no disponible | no disponible | no disponible | checkpoint original |
| Qwen/Qwen3-VL-Reranker-8B | 8B | no disponible | no disponible | no disponible | checkpoint original |

No se dispone de datos de rendimiento de calidad de estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El paquete está atado a hardware Tenstorrent p300x2 y a una versión concreta de `tt-model-manager` (`main`, PR #214); no es portable a GPU sin trabajo adicional.
- La licencia declarada es "Inkling-2-Mini", heredada del modelo base; no se detallan en la información disponible las restricciones para uso comercial, por lo que conviene revisar la ficha de `thinkingmachines/Inkling-2-Mini` antes de un despliegue en producción.
- Los modelos se turnan en los chips: cuando el embedder y el reranker están ocupados, el throughput de Inkling cae de forma drástica (de 150,8 a 9,6 tok/s en el escenario de un usuario con temperatura 1), lo que hay que tener en cuenta al dimensionar cargas concurrentes.
- El primer arranque requiere compilar kernels (varios minutos) y escribir cachés de dispositivo de aproximadamente 105 GB y 34 GB.
- Los prompts de contexto muy largo tienen latencias altas: 601 s de TTFT para un prompt de 1.040.000 tokens en el escenario medido.
- No se han publicado datos sobre sesgos, tasas de alucinación ni idiomas soportados en la información disponible.
- El repositorio no contiene los pesos; depende de la descarga de tres checkpoints externos fijados por commit, lo que introduce una dependencia de red y de disponibilidad de esos repositorios.
- El modelo tiene 0 descargas y 0 likes, y el paquete se publicó el 2026-12-14, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/cohost-inkling-2-mini-qwen3vl
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Embedder: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Reranker: https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B
- Paquete de Inkling: https://huggingface.co/raahemnabeel/inkling-2-mini
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
