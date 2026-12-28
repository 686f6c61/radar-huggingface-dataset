# wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw

## Resumen

Ling-3.3-flash-FITQ2-4bpw es una cuantizacion del modelo multimodal inclusionAI/Ling-3.3-flash realizada por el usuario wrldsuksgo2mars, publicada el 27 de diciembre de 2026. El modelo base es una arquitectura Mixture-of-Experts (bailing_moe_v3_vl) con 78.401.313.051 parametros totales y capacidad image-text-to-text, es decir, acepta imagenes y texto y genera texto.

La relevancia de esta version concreta radica en la cuantizacion: aplica el formato FITQ 2.0 a 4,01 bits por peso de media, reduciendo el espacio de almacenamiento a 291,45 GB en disco (271,34 GiB de pesos en GPU, incluidos 0,32 GiB de vision). La cuantizacion asigna bits de forma no uniforme segun la sensibilidad de cada matriz: los expertos enrutados reciben entre 2,5 y 5 bpw, mientras que el `lm_head`, las proyecciones densas y la torre de vision reciben codificaciones de mayor precision.

Es importante destacar que este repositorio solo es cargable mediante la libreria cuteafd; `transformers`, vLLM y otras herramientas estandar no pueden leer el formato FITQ 2.0 directamente. La licencia es MIT, heredada del modelo base. No hay datos de benchmarks ni de idiomas publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (Mixture-of-Experts multimodal) |
| Parametros totales | 78.401.313.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 con codigos mixtos `fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6` y `plain8`; embeddings en int8 con escala FP16 por fila; cuantizacion de activaciones A8 dinamica en bloques de 128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FITQ 2.0 (71 shards), safetensors; requiere cuteafd |

## Arquitectura y entrenamiento

El modelo base combina una arquitectura de mezcla de expertos con un modulo de vision. Segun los metadatos de la cuantizacion, el cuerpo del modelo contiene 68 capas MoE con 512 expertos enrutados cada una, lo que da lugar a 69.632 matrices de expertos (proyecciones fusionadas `gate_up_proj` y `down_proj`). Tambien hay proyecciones densas y un `lm_head` de mayores dimensiones, ademas de una torre de vision (`model.visual.*` y `linear_proj.*`) con 333 tensores. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, aplicacion de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es la cuantizacion FITQ 2.0, una tecnica de asignacion mixta de bits por matriz. Los tensores de expertos reciben mayoritariamente codificaciones de 4,00 y 4,50 bpw (28.427 y 19.380 matrices respectivamente), con un 0,8 % de matrices a 2,50 bpw y hasta un 3,4 % a 5,00 bpw. Las proyecciones densas y el `lm_head` se codifican entre 4 y 8 bpw, y 281 matrices (0,7 % del peso) se quedan en 8,00 bpw sin cuantizar, incluido el propio `lm_head`. Las activaciones se cuantizan dinamicamente a A8 por bloques de 128. El paquete incluye un manifiesto `fitq_manifest.json` con el codigo, la forma, el archivo y el checksum SHA-256 de cada tensor, y un `cuteafd.json` que fija la revision fuente y el `weights_sha256`.

## Capacidades

- Generacion de texto y razonamiento conversacional multiturno.
- Procesamiento multimodal image-text-to-text: entrada de imagenes combinada con texto.
- Cuantizacion mixta de precision con verificacion de integridad por tensor y checksum.
- Compatibilidad nativa de tensor parallelism TP=1 y TP=2.
- Compatibilidad con el motor de inferencia CuteAFD.
- Capacidades de tool calling, agentes, matematicas o codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo acepta pares de imagen y texto, por lo que puede procesar capturas, escaneos o diagramas junto a instrucciones textuales en tareas de extraccion y resumen.
- Investigacion sobre cuantizacion de MoE: este repositorio sirve como referencia de como se comporta una asignacion de bits mixta (2,5 a 8 bpw) en un modelo de 78.000 millones de parametros con 68 capas de expertos.
- Despliegue de alta capacidad en hardware profesional: con 271,34 GiB de pesos en GPU y TP=2, permite servir un modelo de gran tamano repartido en dos nodos o dos GPU de gran VRAM con CuteAFD.
- Comparativa de precision frente a la version de 2,01 bpw: el paquete hermano FITQ2-2bpw permite evaluar el compromiso entre tamaño y calidad en el mismo formato.
- Reproducibilidad de infraestructura: el manifiesto SHA-256 y el `fitq verify` permiten validar integridad en pipelines de despliegue antes de servir el modelo.
- Experimentacion en vision-lenguaje: la torre de vision se mantiene en `fq6` y BF16 exacto en 222 tensores, lo que conserva mayor fidelidad en la parte visual que en los expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 271,34 GiB de pesos en GPU (271,02 GiB de texto y 0,32 GiB de vision) para la inferencia a 4,01 bpw; el repositorio ocupa 291,45 GB en disco (271,44 GiB).
- GPU recomendadas: se requiere memoria agregada de al menos 271 GiB; con TP=2, cada dispositivo necesita aproximadamente 136 GiB, lo que apunta a GPU de clase H100 con 80 GB en configuraciones multi-GPU adicionales o dispositivos de mayor memoria; el fabricante no especifica modelos concretos.
- GPU de consumo: no cabe en RTX 4090 ni en otras GPU consumer.
- Opciones de despliegue: CuteAFD es el unico motor indicado por el autor; `transformers`, vLLM, llama.cpp, Ollama y TGI no pueden cargar el formato FITQ 2.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-4bpw | 78.401.313.051 | 4,01 bpw FITQ 2.0 | 71 shards, 291,5 GB | no disponible | MIT | Requiere cuteafd |
| Ling-3.3-flash-FITQ2-2bpw | 78.401.313.051 (base) | 2,01 bpw FITQ 2.0 | FITQ 2.0 | no disponible | MIT | Requiere cuteafd |
| inclusionAI/Ling-3.3-flash | 78.401.313.051 | Sin cuantizar | safetensors | no disponible | MIT | `transformers` y estandares |

## Limitaciones y advertencias

- El formato FITQ 2.0 no lo cargan `transformers`, vLLM ni otros motores habituales; depende por completo de cuteafd, un runtime concretamente especifico.
- No hay datos publicados de benchmarks, idiomas ni contexto, por lo que el rendimiento real y la degradacion frente al modelo base no estan verificados.
- Las capas de expertos se codifican tan bajo como 2,50 y 3,00 bpw en un 11,2 % de las matrices, un riesgo plausible de perdida de calidad que el autor no cuantifica.
- El modelo es una cuantizacion de terceros, no una publicacion oficial de inclusionAI; las condiciones de uso derivan de la licencia MIT del modelo base.
- Las descargas y los likes son cero en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Sesgos conocidos y riesgos de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Paquete hermano (2,01 bpw): https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw
- Motor de inferencia CuteAFD: https://github.com/tpurtell/cuteafd
- Toolkit FITQ: https://github.com/Morrowmake/fitq
- Revision base: dc830a57e4d00d675978946b7a48f33115a6af6c
