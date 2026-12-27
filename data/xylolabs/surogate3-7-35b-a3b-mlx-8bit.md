# Xylolabs/Surogate3.7-35B-A3B-MLX-8bit

## Resumen

Surogate3.7-35B-A3B-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo multimodal Surogate3.7-35B-A3B (identificador `29246e71`) publicado por Xylolabs. El modelo original emplea una arquitectura MoE de tipo `qwen3_5_moe`, con un total de 35.000 millones de parametros nominales y 3.000 millones de parametros activos por token segun el sufijo del identificador (35B-A3B). El pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imagen y texto para generar texto.

La ficha corresponde especificamente a la variante MLX de 8 bits, orientada a ejecucion en Apple Silicon (familia de chips M) mediante la libreria `mlx-lm`. La cuantizacion aplica cuantizacion afin de 8 bits con grupo g=64 y normas, escalas y sesgos en BF16, con un tamano de repositorio de 36,83 GB. Frente a la variante de 4 bits del mismo autor (21,39 GB), esta reduce la divergencia KL media respecto al modelo de referencia BF16 de 0,0267 a 0,0127 en WikiText-2.

Es relevante para desarrolladores que quieran ejecutar localmente un MoE multimodal de 35B en Mac con 64 GB o mas de memoria unificada, con una perdida de calidad medida y baja respecto al modelo base. El repo registra 279 descargas y 0 likes en el momento de la consulta, y se actualizo por ultima vez el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo `qwen3_5_moe` (familia Qwen3.5 MoE); detalles de capas, dimensiones y numero de expertos no disponibles |
| Parametros totales | 35B (segun la denominacion del identificador, 35B) |
| Parametros activos | 3B (segun la denominacion del identificador, A3B) |
| Longitud de contexto | 32K (contexto de ejecucion indicado para el despliegue en hardware Apple; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | 8 bits afin con grupo g=64 y normas/escalas/sesgos en BF16 (esta variante); existe una variante de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 36,83 GB |
| Modalidad | image-text-to-text (entrada de imagen y texto) |
| Libreria | mlx |
| Modelo base | surogate/Surogate3.7-35B-A3B (revision `29246e71`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del MoE Surogate3.7-35B-A3B, identificado por los tags como `qwen3_5_moe`. La arquitectura emplea mezcla de expertos, con 35B de parametros nominales totales y 3B activos por token, lo que reduce el coste de computo por token frente a un modelo denso de 35B. El pipeline `image-text-to-text` implica soporte multimodal de entrada de imagen, aunque no se dispone de detalles sobre el codificador visual, la proyeccion a espacio de lenguaje ni el esquema de fusion.

En cuanto a la cuantizacion, Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo g=64, manteniendo normas, escalas y sesgos en BF16. El autor publica tambien una variante de 4 bits con un metodo de compresion OBS (Optimal Brain Surgeon), que sirve como referencia de compromiso tamano-calidad. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de decodificacion del modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal de entrada imagen-texto a texto.
- Razonamiento y generacion de codigo: no se documenta de forma especifica en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repo no esta informado; el modelo base es de linaje Qwen3.5, que historicamente cubre varios idiomas, pero esto no se confirma en los datos).
- Modo de razonamiento tipo think: no disponible.
- Capadidad conversacional: si, segun el tag `conversational`.
- Entrada de imagen: si, segun `pipeline_tag: image-text-to-text`.

## Casos de uso

- Ejecucion local en escritorio Apple Silicon: con un Mac Studio o MacBook Pro de 64 GB de memoria unificada, el modelo cabe con hasta 32K de contexto, lo que permite un asistente multimodal privado sin envio de datos a la nube.
- Asistente de analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede responder preguntas sobre capturas, diagramas o paginas escaneadas en contextos de hasta 32K tokens.
- Prototipado de aplicaciones conversacionales: la instalacion con `mlx_lm.generate --model Xylolabs/Surogate3.7-35B-A3B-MLX-8bit` permite integrar el modelo en scripts de Python o CLI para pruebas de producto.
- Inferencia offline en portatiles de desarrollo: la variante de 8 bits prioriza fidelidad al modelo BF16 (KL 0,0127), adecuada para evaluaciones cualitativas de modelos o para generar datasets sinteticos de referencia en local.
- Servicio de chat interno de baja latencia en hardware dedicado: al ser un MoE con 3B parametros activos, el coste por token es inferior al de modelos densos de tamano equivalente, util para pipelines de resumen o clasificacion multimodal en lotes pequenos.
- Comparativa de cuantizaciones en investigacion: la pareja de repositorios 4-bit y 8-bit del mismo autor permite medir el impacto de la cuantizacion en tareas reales con un mismo modelo base.

## Benchmarks y rendimiento

Solo se publican metricas de fidelidad de cuantizacion respecto a la referencia BF16 (divergencia KL media y acuerdo top-1), no benchmarks de tarea estandar como MMLU o HumanEval.

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 36,83 GB | 21,39 GB |
| WikiText-2 KL | 0,012688 | 0,026673 |
| WikiText-2 top-1 | 95,15 % | 93,07 % |
| Held-out KL | 0,014562 | 0,041799 |
| Held-out top-1 | 95,72 % | 92,94 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 64 GB en MacBook Pro o Mac Studio permiten ejecutar la variante de 8 bits con 32K de contexto; Mac Studio de 128 GB y Mac Studio Ultra de 256 GB tambien estan soportados.
- GPU dedicadas NVIDIA, AMD u otras: no disponibles en la informacion proporcionada; el modelo se distribuye en formato MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX) mediante `mlx_lm.generate`; el autor enlaza una guia en su Model Zoo (`modelzoo.xylolabs.com`) y el repositorio `ml-explore/mlx-lm`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI al ser un formato MLX cuantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- En consumer GPU NVIDIA: no aplica con el formato distribuido; requeriria conversion a otro formato, no documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Surogate3.7-35B-A3B-MLX-8bit | 35B totales / 3B activos | 32K (entorno Apple) | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Surogate3.7-35B-A3B-MLX-4bit | 35B / 3B | 32K (entorno Apple) | 4 bits MLX (OBS) | Apache 2.0 | Hugging Face, MLX |
| surogate/Surogate3.7-35B-A3B (base BF16) | 35B / 3B | no disponible | BF16 | no disponible en esta ficha | Hugging Face, MLX |

No se dispone en la informacion proporcionada de modelos externos directamente comparables con datos de rendimiento.

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: introduce divergencia respecto al modelo BF16 (KL 0,0127 en WikiText-2 y 0,0146 en held-out). No es equivalente exacto al modelo base.
- El repositorio no declara idiomas soportados; no se puede asegurar cobertura multilingue sin validacion propia.
- No hay informacion sobre alineacion (RLHF, DPO), por lo que el riesgo de alucinacion, sesgos y respuestas inapropiadas no esta caracterizado.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo base `surogate/Surogate3.7-35B-A3B` deberia verificarse tambien; los tags del repo indican licencia Apache 2.0 tanto en el modelo derivado como en la etiqueta heredada.
- El contexto de 32K es el documentado para el despliegue en hardware Apple con esta cuantizacion; el contexto nativo del modelo base no se especifica.
- Formato MLX: no es directamente portable a entornos CUDA sin conversion no documentada.
- No se documentan requisitos de longitud minima de prompt, plantillas de chat ni formato de entrada de imagen, lo que exige consultar el modelo base o la guia del Model Zoo antes de integrarlo en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: disponible en el propio repositorio de Hugging Face (enlace relativo `./BENCHMARKS.md`)
