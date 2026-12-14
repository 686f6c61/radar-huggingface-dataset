# Xylolabs/clef-2-Tenstorrent-Tensix

## Resumen

Clef-2 para Tenstorrent Tensix es una distribucion cuantizada del modelo multimodal Cloudflare/clef-2, empaquetada por Xylolabs con pesos en formato de tiles Tensix (variantes `bfp4-packed` y `bfp8-packed`, especificacion `tensix-bfp-tiles` v1). El objetivo es ejecutar el modelo sobre aceleradores Tenstorrent, que trabajan con formatos de bloque de coma flotante de baja precision (BFP4 y BFP8) en lugar de los formatos tipicos de GPU. La capa de salida `joint_head.safetensors`, el encoder visual (`model.visual.*`), las normalizaciones, los routers y `embed_tokens` se mantienen en BF16 para preservar la precision en los componentes sensibles.

El modelo base, Cloudflare/clef-2, es un modelo `image-text-to-text` (entrada de imagen y texto) que la model card relaciona con la familia Qwen4 a traves de la etiqueta `qwen4`. La distribucion de Xylolabs no anade capacidades nuevas: su valor esta en ofrecer pesos ya empaquetados para el backend Tensix con metricas de degradacion medidas frente al BF16 original, lo que permite evaluar el coste de precision antes de desplegar en hardware Tenstorrent.

Es relevante porque el ecosistema de cuantizacion para aceleradores no NVIDIA sigue siendo escaso. Este repositorio publica dos tamanos de empaquetado (81,086 GB en BFP8 y 64,577 GB en BFP4) con divergencia KL, top-1 y acuerdo en un conjunto de decisiones tipadas, lo que da cifras concretas para decidir entre precision y huella de memoria en Tensix. El repositorio ocupa 145,4 GB en total y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Cloudflare/clef-2; pesos empaquetados en tiles Tensix BFP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (81,086 GB empaquetado) y BFP4 (64,577 GB empaquetado); componentes en BF16: `joint_head.safetensors`, `model.visual.*`, normas, routers y `embed_tokens` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/` y `bfp8-packed/`, `tensix-bfp-tiles` v1) |
| Modelo base | Cloudflare/clef-2 (revision `0fe0dd34811ce7402715d7f37ea48ae3147394df`) |
| Relacion con el base | quantized |
| Libreria | transformers (5.27.0 usado en las mediciones) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 145,4 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base; la model card se limita a referenciar la model card de Cloudflare/clef-2. Lo que si se describe es el proceso de empaquetado: los pesos del transformer se convierten a formatos de bloque BFP4 y BFP8 y se almacenan como tiles Tensix, mientras que la cabeza de decision (`joint_head.safetensors`), el encoder visual (`model.visual.*`), las normas, los routers y la matriz de embeddings se conservan en BF16. Esta separacion sugiere un modelo con componentes tipo router (posible mezcla de expertos) y una cabeza de decision tipada (`JointSchemaHead`), aunque no se detalla su estructura.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La unica informacion de evaluacion es la comparacion de precision frente al BF16 original del modelo base, medida en NVIDIA H200 con PyTorch y transformers 5.27.0 sobre WikiText-2, un conjunto de chat, texto reservado (held-out) y una suite de 20 registros (49 preguntas) de decisiones tipadas del `JointSchemaHead` de Clef-2.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Cloudflare/clef-2.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), con encoder visual mantenido en BF16.
- Decision tipada estructurada mediante `JointSchemaHead`, evaluada con una suite de 49 preguntas de respuesta cerrada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el repositorio entrega los pesos ya empaquetados en tiles Tensix, de modo que un equipo con hardware Tenstorrent puede cargar directamente `bfp8-packed/` o `bfp4-packed/` sin ejecutar el pipeline de conversion BFP.
- Inferencia multimodal en entornos con memoria limitada: la variante BFP4 ocupa 64,577 GB frente a los 81,086 GB de BFP8, lo que permite ajustar el modelo en nodos con menos memoria a costa de una mayor divergencia KL (0,139474 frente a 0,049692 en WikiText-2).
- Clasificacion y decision estructurada: la cabeza `JointSchemaHead` en BF16 responde a esquemas tipados; en la suite de 49 preguntas ambas variantes alcanzan un 100 % de acuerdo con el BF16, lo que la hace adecuada para tareas de decision con salida restringida.
- Evaluacion comparativa de precision: los datos de KL, top-1 y acuerdo permiten a un equipo de infraestructura medir el impacto de BFP4 frente a BFP8 antes de fijar la configuracion de produccion.
- Investigacion sobre cuantizacion en formatos de bloque: el repositorio sirve como referencia reproducible de como se degrada un modelo multimodal grande al pasar a BFP4/BFP8 con componentes selectivos en BF16.
- Procesamiento de documentos con imagen y texto: al mantener el encoder visual en BF16, el modelo puede recibir imagen junto a texto en tareas de extraccion o descripcion, siempre que el backend Tensix soporte el pipeline completo.

## Benchmarks y rendimiento

Mediciones de la model card frente a BF16 del modelo base, en NVIDIA H200 con PyTorch y transformers 5.27.0:

| Carpeta | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Held-out KL | Held-out top-1 | Acuerdo en decisiones | Decision KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 81,086 GB | 0,049692 | 91,52 % | 0,066466 | 0,042026 | 92,68 % | 49/49 (100,0 %) | 0,000289 |
| `bfp4-packed/` | 64,577 GB | 0,139474 | 86,28 % | 0,160347 | 0,133590 | 87,20 % | 49/49 (100,0 %) | 0,001802 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio esta orientado a aceleradores Tenstorrent, no a GPU. Como referencia de huella, los pesos empaquetados ocupan 81,086 GB (BFP8) y 64,577 GB (BFP4).
- GPU recomendadas: las mediciones de precision se hicieron en NVIDIA H200, pero esa GPU se uso para validar, no como destino de despliegue.
- Compatibilidad con GPU de consumo: no disponible; el formato de tiles Tensix no es un formato estandar de GPU.
- Opciones de despliegue: backend Tensix de Tenstorrent; vLLM, llama.cpp, Ollama o TGI no aparecen mencionados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-Tenstorrent-Tensix (BFP8) | no disponible | no disponible | BFP8 + BF16 selectivo, 81,086 GB | Apache 2.0 | Hugging Face |
| Xylolabs/clef-2-Tenstorrent-Tensix (BFP4) | no disponible | no disponible | BFP4 + BF16 selectivo, 64,577 GB | Apache 2.0 | Hugging Face |
| Cloudflare/clef-2 (modelo base) | no disponible | no disponible | BF16 | no disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP introduce degradacion medible: en BFP4 la divergencia KL en WikiText-2 sube a 0,139474 y el top-1 baja al 86,28 %, frente a 0,049692 y 91,52 % en BFP8.
- El acuerdo del 100 % en la suite de decisiones se obtuvo con solo 20 registros y 49 preguntas; es una muestra pequena y no garantiza el mismo comportamiento en dominios distintos.
- El repositorio esta empaquetado para tiles Tensix; no es directamente cargable en GPU o CPU con transformers sin el backend adecuado.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien la licencia y condiciones del modelo base Cloudflare/clef-2, no incluidas en esta informacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La fecha de creacion (2026-12-14) y la referencia a transformers 5.27.0 indican un ecosistema muy reciente; verificar compatibilidad de versiones antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Benchmarks detallados: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/NOTICE
