# Transl/Nested-MoE-Qwen3-VL-30B-A3B-Thinking

## Resumen

Nested-MoE-Qwen3-VL-30B-A3B-Thinking es un modelo multimodal de tipo mixture-of-experts (MoE) con arquitectura "nested": un mismo checkpoint destila una familia de modelos a distintos presupuestos de memoria, exportables sin reentrenamiento con un numero de expertos por capa comprendido entre 8 y 128. Lo desarrolla tu autor denominado Transl a partir de Qwen/Qwen3-VL-30B-A3B-Thinking, sobre el que se aplico destilacion en 16K pares imagen-pregunta durante aproximadamente una epoca (125 pasos). Cada token sigue activando 8 expertos.

La propuesta es relevante porque desacopla el tamano del checkpoint de su calidad de forma continua: mantener 64 de 128 expertos reduce los pesos de 57,87 a 30,86 GiB y conserva de media 62,97 puntos en nueve benchmarks, el 93,0 % de la media del profesor congelado (67,71). Con 128 expertos la media sube a 67,07 y con 32 baja a 51,85, por lo que el operador puede elegir el equilibrio entre VRAM y rendimiento antes de desplegar.

El modelo se publica con licencia Apache 2.0 en formato safetensors bajo transformers, con etiqueta de pipeline image-text-to-text y plantilla de chat que arranca en modo thinking (etiquetas think). El repo ocupa 62,1 GB, pero las exportaciones reducidas permiten desplegarlo en entornos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con routing anidado (nested MoE), derivada de Qwen3-VL-30B-A3B-Thinking |
| Parametros totales | No disponible (etiqueta del alcance sin verificar; no se infiere tamano de pesos a partir de ella) |
| Parametros activos | 8 expertos por token (sobre un maximo exportable de 128 expertos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el exportador admite reducir expertos, no cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportaciones parciales en safetensors de 7,23 a 57,87 GiB segun expertos por capa) |

## Arquitectura y entrenamiento

El bloque base es un MoE multimodal de la familia Qwen3-VL: codificador visual mas transformer de lenguaje con capas de expertos enrutados. Sobre ese checkpoint se aplica el metodo Nested-MoE, que ordena los expertos de cada capa por ranking y destila conjuntamente, en cada paso, dos tamanos muestreados durante 125 pasos y unos 16K pares imagen-pregunta (aproximadamente una epoca). Las exportaciones pequenas conservan los primeros expertos del ranking de cada capa, de modo que todas las variantes comparten jerarquia y se pueden derivar unas de otras sin volver a entrenar.

El resultado es que un unico checkpoint de 57,87 GiB produce ocho configuraciones evaluadas (8, 16, 24, 32, 48, 64, 96 y 128 expertos) y admite cualquier entero entre 8 y 128. La model card no documenta otros detalles de arquitectura (dimension de atencion, numero de capas, tipo de conexion visual, estrategia de RLHF o DPO); esos datos no estan disponibles. Si se documenta que la plantilla de chat inicia en modo thinking, por lo que con respuestas largas conviene subir max_new_tokens a 512 o mas.

## Capacidades

- Generacion de texto multimodal a partir de imagen y pregunta (pipeline image-text-to-text): lectura de graficos, preguntas de respuesta corta, descripcion.
- Razonamiento en modo thinking: la plantilla arranca con etiquetas think, lo que permite respuestas con cadena de razonamiento antes del resultado.
- Preguntas de seleccion y respuesta breve sobre imagenes, como se comprueba en la validacion oficial (pregunta sobre que barra es la mas alta, respuesta esperada "B").
- Entrenamiento y despliegue orientados a vision-lenguaje, con codigo y guias de inferencia proporcionados por el autor.
- Conocimiento general y de dominio del modelo base Qwen3-VL, limitado por la destilacion en 16K pares.
- Exportacion selectiva de expertos como capacidad propia del artefacto: permite reducir el modelo sin reentrenar desde un export mayor.
- Soporte de tool calling, agentes, capacidades multilingues o entrada de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de graficos e informes de negocio: el modelo acepta una imagen y una pregunta cerrada (por ejemplo, cual es la barra mas alta) y responde en formato corto; el export de 64 expertos de 30,86 GiB da 62,97 puntos de media en nueve benchmarks sin necesidad de un GPU de gran formato.
- Despliegue en servidor con presupuesto de VRAM ajustado: exportando 32 o 48 expertos los pesos ocupan 17,36 o 24,11 GiB, por lo que caben en una unica GPU de 24 o 48 GB y mantienen 51,85 y 58,00 puntos de media respectivamente.
- Pipelines de vision-lenguaje sobre documentos escaneados o capturas: la entrada es image-text-to-text y el modo thinking permite razonar sobre elementos visuales antes de dar una respuesta breve.
- Evaluacion comparativa de variantes: el exportador permite generar 8, 16, 24, 32, 48, 64, 96 y 128 expertos y medir la caida de precision en las tareas propias antes de fijar el tamano definitivo.
- Prototipado en CPU: el flujo nmoe run --device cpu con un export reducido permite validar el resultado esperado ("B") en un ejemplo de grafico antes de pasar a GPU, con RAM adicional para la cache KV.
- Reentrenamiento y destilacion sobre datos propios: el repositorio incluye guias de entrenamiento para distilar esta familia sobre un conjunto de datos propio y regenerar los exports anidados.
- Investigacion sobre MoE anidado: comparar escalado por expertos con otros metodos de compresion require el checkpoint y el codigo publicados y el paper arXiv:2612.37744.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks en escala 0-100 para cada tamano de export. No detalla que nueve benchmarks son ni sus resultados individuales.

| Expertos por capa | Pesos (GiB) | Media (0-100) |
|---:|---:|---:|
| 8 | 7,23 | 29,92 |
| 16 | 10,60 | 43,50 |
| 24 | 13,98 | 48,87 |
| 32 | 17,36 | 51,85 |
| 48 | 24,11 | 58,00 |
| 64 | 30,86 | 62,97 |
| 96 | 44,37 | 65,86 |
| 128 | 57,87 | 67,07 |

La fila de 128 expertos corresponde al checkpoint destilado. La media del profesor congelado (Qwen3-VL-30B-A3B-Thinking) es 67,71, de modo que el export de 64 expertos retiene el 93,0 % de la media del profesor con un 46,7 % menos de peso, y el checkpoint completo queda 0,64 puntos por debajo. No hay datos publicados de MMLU, HumanEval, GSM8K ni de ningun benchmark individual en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la model card no da cifras de VRAM, solo de pesos en disco. Como referencia de pesos: 7,23 GiB (8 expertos), 17,36 GiB (32), 30,86 GiB (64), 57,87 GiB (128). Hay que anadir cache KV y overhead del runtime, con documentacion especifica en docs/MEMORY.md.
- Descarga y espacio temporal: la primera exportacion a 64 expertos descarga 57,88 GiB y requiere reservar 30,86 GiB para los pesos mas hasta 1,58 GiB para un shard temporal y espacio para metadatos y caches.
- Consumer GPU: caben los exports de 8 expertos (7,23 GiB) y 16 (10,60 GiB) en tarjetas de 12-16 GB y el de 24 (13,98 GiB) en 24 GB; el de 32 (17,36 GiB) entra en 24 GB solo con margen reducido y anadiendo overhead, por lo que conviene verificar memoria segun la guia del autor. Los de 64 y 128 expertos no caben en GPUs de consumo individuales.
- GPU de datacenter: los exports de 48 y 64 expertos encajan en GPU de 48-80 GB (A100 80 GB, H100, L40S 48 GB) y el de 128 expertos requiere repartir pesos entre varias GPUs o 80 GB con overhead.
- Opciones de despliegue: libreria transformers (qwen3_vl_moe) y cadena propia nmoe (plan, download, verify, export, run); la model card no menciona vLLM, llama.cpp, Ollama ni TGI. Existe un flujo de ejecucion en CPU con nmoe run --device cpu.
- Latencia y throughput: no disponibles. El export solo elimina expertos; el token sigue activando 8, por lo que el coste por token no escala con el numero de expertos guardados.
- Herramienta de verificacion: nmoe verify sobre el directorio exportado antes de servir.

## Comparativa con modelos similares

| Modelo | Tipo | Expertos activos | Contexto | Licencia | Pesos |
|---|---|---|---|---|---|
| Este modelo (export 64 expertos) | MoE multimodal Qwen3-VL destilado | 8 | No disponible | Apache 2.0 | 30,86 GiB |
| Qwen3-VL-30B-A3B-Thinking (profesor) | MoE multimodal | No disponible | No disponible | Apache 2.0 | 57,88 GiB de descarga; media 67,71 |
| Export 128 expertos (mismo metodo) | MoE multimodal destilado | 8 | No disponible | Apache 2.0 | 57,87 GiB; media 67,07 |

No hay en la informacion disponible comparativa de Nested-MoE frente a otras familias MoE o modelos de vision-lenguaje; la unica referencia objetiva es el modelo base Qwen3-VL-30B-A3B-Thinking, que supera a todos los exports en 0,64 a 37,79 puntos de media.

## Limitaciones y advertencias

- Precision: la model card advierte explicitamente de que la precision puede caer en tamanos menores; en el export de 32 expertos la media (51,85) es 14,94 puntos inferior a la del checkpoint destilado y 15,86 inferior a la del profesor.
- Destilacion parcial: el ajuste se hizo con 16K pares imagen-pregunta durante 125 pasos, por lo que el modelo puede degradarse en dominios de vision y preguntas abiertas no representados en ese conjunto.
- Alcance de parametros sin verificar: la etiqueta de parametros del repositorio no esta comprobada y no debe usarse para inferir numero de parametros ni VRAM.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo multimodal destilado en datos limitados, conviene validar respuestas factuales.
- Idiomas: no se enumera la lista de idiomas soportados, por lo que no hay garantia de cobertura multilingue distinta de la del modelo base.
- Modo thinking por defecto: la plantilla de chat inicia en modo thinking (etiquetas think); con presupuesto de tokens bajo puede truncar la respuesta, de ahi la recomendacion de max_new_tokens de 512 o mas.
- Licencia y cumplimiento: Apache 2.0 permite uso comercial con atribucion; el repositorio incluye un archivo NOTICE que detalla las modificaciones y conviene revisarlo junto con las condiciones del modelo base Qwen3-VL-30B-A3B-Thinking.
- Despliegue: no hay resultados ni configuraciones publicadas para vLLM, llama.cpp u Ollama; el soporte se limita a transformers y a la herramienta nmoe.
- Repositorio joven: el modelo se creo el 2026-12-21, con pocas descargas publicadas (37) y ningun like, por lo que las recetas de produccion son todavia poco contrastadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3-VL-30B-A3B-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Thinking/blob/d0ed0380729be07a546fdefafbb4fe411f341e92/README.md
- Paper (arXiv:2612.37744): https://arxiv.org/abs/2612.37744
- Codigo (Nested-MoE): https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guia de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guia de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Metodo: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento sobre datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria de GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validacion: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md#run-a-real-prompt
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
