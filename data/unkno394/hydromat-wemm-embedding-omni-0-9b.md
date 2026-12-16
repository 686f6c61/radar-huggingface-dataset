# unkno394/hydromat-wemm-embedding-omni-0.9b

## Resumen

Hydromat mirror de WeMM-Embedding-Omni-0.9B es un repositorio espejo publicado por el usuario unkno394 que replica el modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-0.9B en su revision fijada (`027287f57de3d701f73361bfd35a141c997ebd81`). Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a recuperacion visual y de texto, con 960.586.048 parametros y un peso en el repositorio de 1,9 GB en formato safetensors BF16.

El modelo base pertenece a la familia Qwen3.5 (segun la etiqueta `qwen3_5`) y se distribuye bajo licencia Apache-2.0, con soporte para `sentence-transformers` y `transformers`. Su proposito en el contexto de este repositorio es servir como componente de recuperacion visual/textual dentro del experimento Hydromat, que combina este modelo con Qwen3-VL para tareas de dibujo tecnico asistido.

La relevancia de este espejo radica en que fija una revision concreta del modelo para reproducibilidad experimental, e incluye una evaluacion preliminar sobre 40 vistas sinteticas Cadsy que muestra la dependencia de anotaciones textuales en el indice para obtener resultados utiles de recuperacion. No obstante, se trata de un experimento de investigacion sin validacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), no disponible en detalle |
| Parametros totales | 960.586.048 (~0,96B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el modelo companion Qwen3-VL usa Q4_K_M) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Libreria | sentence-transformers, transformers |
| Pipeline | feature-extraction |
| Tamano del repo | 1,9 GB |
| Modelo base | tencent/WeMM-Embedding-Omni-0.9B |
| Revision fijada | 027287f57de3d701f73361bfd35a141c997ebd81 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia `qwen3_5` y se distribuye como modelo multimodal de embeddings con pipeline `feature-extraction`. No se han publicado en la model card detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o alineacion adicional. Tampoco se especifica la arquitectura interna mas alla de la etiqueta de familia Qwen3.5.

El repositorio es un espejo que copia pesos e codigo de inferencia del snapshot upstream de Tencent, preservando la model card original (`UPSTREAM_MODEL_CARD.md`) y la licencia Apache-2.0 con avisos de terceros (`LICENSE`). La innovacion destacable en este contexto no es arquitectonica, sino metodologica: el experimento Hydromat evalua el modelo como componente de recuperacion visual/textual combinado con Qwen3-VL (`qwen3-vl:8b` en Ollama, formato Q4_K_M) mediante codigo de aplicacion, sin fusionar ambos checkpoints.

## Capacidades

- Extraccion de embeddings multimodales (imagen y texto) para tareas de recuperacion y similitud semantica.
- Recuperacion visual: en el experimento Hydromat se uso como componente de retrieval sobre imagenes sinteticas Cadsy.
- Recuperacion texto-imagen combinada: la evaluacion muestra mejora al anadir anotaciones textuales al indice.
- Compatibilidad con `sentence-transformers` y `transformers`, lo que facilita su integracion en pipelines de embeddings.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de extraccion de caracteristicas, no generativo de chat).
- Modo thinking, vision, audio: no disponible en detalle; la etiqueta `multimodal` sugiere soporte de imagen y texto.

## Casos de uso

- Recuperacion visual de dibujos tecnicos: indexar vistas Cadsy y recuperar imagenes similares mediante embeddings; el experimento Hydromat reporta R@1 0/40 y R@5 0/40 en modo solo-imagen, por lo que requiere anotaciones textuales para ser efectivo.
- Recuperacion texto-imagen con anotaciones: anadir descripciones textuales a las imagenes indexadas eleva el rendimiento a R@1 10/40 y R@5 29/40 en el conjunto sintetico, lo que lo hace adecuado para busqueda semantica en catalogos documentados.
- Componente de retrieval en pipelines RAG multimodales: generar embeddings de imagenes y textos para alimentar un indice vectorial y recuperar contexto visual en sistemas de preguntas y respuestas.
- Clasificacion y agrupamiento por similitud: usar los embeddings para clustering de imagenes o deteccion de duplicados en repositorios documentales.
- Filtrado previo en sistemas de vision-lenguaje: combinar este modelo de embeddings con un VLM generativo (como Qwen3-VL) para preseleccionar candidatos antes de la generacion, reduciendo coste computacional.
- Experimentacion academica en recuperacion multimodal: servir como baseline reproducible gracias a la revision fijada del snapshot upstream.
- Integracion en APIs de embeddings: al ser compatible con `sentence-transformers` y endpoints, puede desplegarse como servicio de embeddings para aplicaciones internas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al experimento Hydromat sobre 40 vistas sinteticas Cadsy:

| Configuracion | R@1 | R@5 |
|---|---|---|
| Solo imagen | 0/40 | 0/40 |
| Imagen + anotaciones textuales | 10/40 | 29/40 |

El propio autor advierte que esta ejecucion sintetica y pequena no establece calidad de recuperacion en produccion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en BF16 para los pesos (960M parametros), mas overhead de activaciones y procesamiento de imagen; no disponible una cifra oficial.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer con 4-8 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM; no confirmado oficialmente.
- Opciones de despliegue: `sentence-transformers`, `transformers`, y endpoints compatibles. El modelo companion Qwen3-VL se ejecuta con Ollama en Q4_K_M. No se mencionan vLLM, llama.cpp ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia contextual, el propio repositorio menciona el modelo companion Qwen3-VL (`qwen3-vl:8b` en Ollama, Q4_K_M), pero se trata de un modelo generativo distinto, no de un embedding comparable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hydromat mirror WeMM-Embedding-Omni-0.9B | 0,96B | no disponible | Apache-2.0 | Hugging Face (espejo) |
| tencent/WeMM-Embedding-Omni-0.9B (upstream) | 0,96B | no disponible | Apache-2.0 | Hugging Face |
| qwen3-vl:8b (companion, generativo) | 8B (aprox.) | no disponible | no disponible | Ollama (Q4_K_M) |

## Limitaciones y advertencias

- Experimento de investigacion: el propio autor indica que la evaluacion sintetica de 40 vistas no establece calidad de recuperacion en produccion.
- Dependencia de anotaciones textuales: sin texto en el indice, el rendimiento de recuperacion visual fue nulo (R@1 0/40, R@5 0/40).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los embeddings pueden producir similitudes espurias en dominios fuera de distribucion.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros incluidos en `LICENSE`.
- Caveat de produccion: el repositorio es un espejo de un snapshot concreto; cambios en el upstream no se reflejaran automaticamente. La combinacion con Qwen3-VL se realiza por codigo de aplicacion, no es un checkpoint fusionado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unkno394/hydromat-wemm-embedding-omni-0.9b
- Modelo upstream: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Coleccion Hydromat: https://huggingface.co/collections/unkno394/hydromat-drawing-models-6b22236328879ef66c90387f
