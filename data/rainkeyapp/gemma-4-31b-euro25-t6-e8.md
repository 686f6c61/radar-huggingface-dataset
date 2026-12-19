# RainKeyApp/gemma-4-31b-euro25-t6-e8

## Resumen

RainKey Core Ultra (`31b-euro25-t6-e8`) es un derivado de `google/gemma-4-31B` publicado por RainKeyApp en Hugging Face. Se trata de una version "text-only" obtenida tras eliminar las capacidades multimodales del modelo original, con una poda de vocabulario canonica denominada "Euro-25" (179.712 tokens, SHA-256 `d4b0f93613d4...`) y una cuantizacion mixta de 6 bits en formato MLX.

El modelo esta pensado para ejecucion en Apple Silicon mediante la libreria MLX, y se distribuye bajo licencia Apache 2.0, heredada del modelo base de Google. El repositorio ocupa 26,7 GB y contiene pesos en safetensors. La model card documenta una certificacion "Gate 1B Live BF16" con metricas de fidelidad frente al modelo original (KL top-64 medio de 0,00204 nats, acuerdo top-1 del 96,58 %), orientada a verificar que la poda de vocabulario y la cuantizacion no degradan significativamente la distribucion de salida.

Es relevante ahora porque muestra un patron creciente de derivados especializados sobre modelos abiertos de gran tamano: recortar el vocabulario a un subconjunto regional (euro) y cuantizar a 6 bits para reducir huella en memoria manteniendo la fidelidad del modelo base. No obstante, la informacion publica disponible es muy limitada: no hay datos de benchmarks estandar, no se declaran idiomas soportados y el pipeline no esta definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `google/gemma-4-31B`; tipo `gemma4_text`) |
| Parametros totales | 31B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (cuantizacion mixta MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un derivado directo de `google/gemma-4-31B`, un transformer de aproximadamente 31.000 millones de parametros. RainKeyApp ha aplicado dos transformaciones principales: primero, la eliminacion de las capacidades multimodales para dejar unicamente el componente de texto (`gemma4_text`); segundo, una poda de vocabulario a un conjunto canonico llamado "Euro-25", con 179.712 tokens, cuyo hash SHA-256 se cita en la model card.

Sobre esa base se aplica una cuantizacion mixta de 6 bits compatible con MLX, orientada a la ejecucion en hardware de Apple. No se documenta en la informacion disponible ningun proceso de entrenamiento adicional, ajuste fino, RLHF ni DPO sobre el derivado: se trata de una transformacion post-entrenamiento del modelo base. La innovacion tecnica destacable es el protocolo de certificacion "Gate 1B Live BF16", que evalua la fidelidad del derivado frente al modelo original en 2.191 posiciones, midiendo divergencia KL en top-64 (media 0,00204 nats, mediana 0,00134 nats, umbral <= 0,04), acuerdo top-1 (96,58 %, umbral >= 93,0 %) y deriva top-3 (+0,0913 pp, umbral <= +0,30 pp). Tambien se reportan pruebas de contracciones en ingles (14/14 en comillas rectas y 14/14 en curvas) y paridad ASR Layer D 16-best del 95,0 %.

## Capacidades

- Generacion de texto en modo solo texto: el derivado elimina explicitamente las capacidades multimodales del modelo base.
- Razonamiento y generacion de codigo: heredadas del modelo base `gemma-4-31B`, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas soportados.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Ejecucion en Apple Silicon mediante MLX: soporte nativo por la libreria declarada (`library_name: mlx`).
- Fidelidad verificada frente al modelo base: certificacion Gate 1B con metricas KL y acuerdo top-1 publicadas.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion de 6 bits permiten ejecutar un modelo de 31B en equipos con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta), sin necesidad de GPU dedicada.
- Servicio de generacion de texto en produccion con requisitos de licencia permisiva: la licencia Apache 2.0 facilita el uso comercial y la redistribucion, a diferencia de licencias mas restrictivas de otros modelos abiertos.
- Investigacion sobre poda de vocabulario: el modelo sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario a 179.712 tokens sobre la fidelidad de salida, con metricas KL y acuerdo top-1 ya publicadas.
- Evaluacion de tecnicas de cuantizacion mixta: el protocolo Gate 1B documentado permite comparar derivados cuantizados frente al modelo BF16 original en tareas de texto.
- Prototipado de asistentes de texto en entornos de desarrollo: al ser un derivado text-only, simplifica la integracion en pipelines que solo requieren generacion de texto y no necesitan vision.
- Despliegue en entornos con restricciones de memoria: la cuantizacion de 6 bits reduce la huella respecto a pesos BF16, aunque el tamano del repositorio (26,7 GB) sigue siendo considerable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad del derivado frente al modelo base (certificacion Gate 1B):

| Metrica | Valor | Umbral |
|---|---|---|
| Posiciones evaluadas | 2.191 | no disponible |
| KL top-64 media / mediana | 0,00204 / 0,00134 nats | <= 0,04 |
| Acuerdo top-1 | 96,58 % | >= 93,0 % |
| Deriva top-3 | +0,0913 pp | <= +0,30 pp |
| Contracciones EN (rectas / curvas) | 14/14 / 14/14 | no disponible |
| Paridad ASR Layer D 16-best | 95,0 % | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 26,7 GB en disco; con cuantizacion de 6 bits, la memoria necesaria para cargar los pesos ronda ese orden de magnitud, mas el espacio para el contexto y el estado de inferencia, pero la cifra exacta no esta publicada.
- GPU recomendadas: no disponibles. El modelo esta empaquetado para MLX, lo que implica ejecucion en Apple Silicon (M-series) con memoria unificada; no se documenta soporte para GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible. El tamano de 31B en 6 bits supera la memoria de la mayoria de GPUs de consumo, por lo que el escenario natural es Apple Silicon con memoria unificada amplia.
- Opciones de despliegue: MLX (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RainKeyApp/gemma-4-31b-euro25-t6-e8 | 31B (no verificado) | no disponible | Apache 2.0 | safetensors (MLX, 6 bits) | Derivado text-only con poda de vocabulario Euro-25 |
| google/gemma-4-31B | 31B | no disponible | Apache 2.0 | no disponible | Modelo base original, con capacidades multimodales |
| Otros derivados cuantizados de gemma-4-31B | no disponible | no disponible | Apache 2.0 | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros fabricantes en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo text-only: las capacidades multimodales del modelo base han sido eliminadas explicitamente; no debe esperarse procesamiento de imagenes, audio o video.
- Vocabulario reducido: la poda a 179.712 tokens ("Euro-25") puede afectar a la cobertura de idiomas y dominios no incluidos en ese subconjunto; no se documentan los idiomas cubiertos.
- Sin benchmarks estandar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento en tareas concretas no esta verificado de forma independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de 31B sin datos especificos.
- Sesgos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion, pero se heredan las obligaciones de atribucion y aviso de licencia del modelo base de Google.
- Dependencia de MLX: el formato esta orientado a Apple Silicon; su uso en otros entornos requiere conversion y no esta documentado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Recuento de parametros no verificado: el propio autor advierte que el alcance del recuento no esta verificado, por lo que el tamano de 31B debe tomarse como indicativo.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/gemma-4-31b-euro25-t6-e8
- Modelo base: https://huggingface.co/google/gemma-4-31B (referenciado en la model card; no verificado en la busqueda)
