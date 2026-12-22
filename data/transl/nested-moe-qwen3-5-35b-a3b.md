# Transl/Nested-MoE-Qwen3.5-35B-A3B

## Resumen

Nested-MoE-Qwen3.5-35B-A3B es un fine-tuning por destilación del modelo multimodal Qwen/Qwen3.5-35B-A3B, publicado por el usuario Transl bajo licencia Apache 2.0. Su particularidad no es el ajuste en sí (16 000 pares imagen-pregunta durante aproximadamente una época, 125 pasos), sino el método de exportación: permite recortar el número de expertos por capa enrutada a cualquier entero entre 16 y 256 sin reentrenar, manteniendo siempre 8 expertos activos por token.

La relevancia práctica está en el control del coste de despliegue. El checkpoint completo ocupa 65,39 GiB en pesos, pero exportando 128 de los 256 expertos por capa los pesos bajan a 35,37 GiB conservando el 97,1 % de la puntuación media del profesor congelado (70,97 frente a 73,11 en la media de nueve benchmarks). Con 64 expertos por capa los pesos son 20,36 GiB, lo que permite encajar el modelo en GPUs de 24 GiB.

El repositorio en Hugging Face ocupa 70,2 GB y está etiquetado como `image-text-to-text` y `mixture-of-experts`, con soporte para `transformers` y pesos en `safetensors`. El proyecto se distribuye con una herramienta CLI propia (`nmoe`) para planificar, descargar, verificar y ejecutar exportaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con MoE anidado (nested MoE); modelo base qwen3_5_moe |
| Parametros totales | No disponible de forma verificada (el recuento del Hub no esta verificado; el ID sugiere 35B totales) |
| Parametros activos | 8 expertos activos por token (A3B en el ID del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos safetensors; el recorte de expertos actua como reduccion estructural, no como cuantizacion) |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 70,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer con capas MoE enrutadas. El trabajo de Transl consiste en ordenar los expertos de cada capa por relevancia y destilar conjuntamente dos tamaños muestreados por paso durante 125 pasos sobre 16 000 pares imagen-pregunta (aproximadamente una época). Las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa, de modo que el recorte es consistente entre capas y no requiere reentrenamiento posterior.

La innovación destacable es precisamente esa exportabilidad: cualquier entero entre 16 y 256 expertos por capa es válido, y el proyecto recomienda ocho tamaños muestreados durante el entrenamiento. El modelo mantiene 8 expertos activos por token independientemente del tamaño de exportación, por lo que el coste por token en inferencia depende del número de expertos retenidos en memoria, no del número activado. El checkpoint destilado completo (256 expertos) obtiene 73,97 de media, por encima del profesor congelado (73,11).

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`).
- Comprensión de imágenes y respuesta a preguntas visuales (VQA), incluyendo lectura de gráficos: el ejemplo de validación de la documentación pide identificar la barra más alta de un gráfico.
- Razonamiento multimodal multi-turno en formato conversacional.
- Capacidad de recorte controlado del presupuesto de expertos para ajustar el modelo a la memoria disponible.
- No se documenta en la información disponible soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso.

## Casos de uso

- Despliegue en GPU de 24 GiB: exportando 64 expertos por capa los pesos ocupan 20,36 GiB, lo que permite servir el modelo en una única GPU consumer de gama alta o en una A10/L4 de 24 GB con margen para la caché KV.
- Servicio de VQA en producción con presupuesto de memoria fijo: la CLI `nmoe plan --max-gib 24` selecciona automáticamente el mayor tamaño de exportación que cabe en el presupuesto indicado, lo que simplifica el aprovisionamiento.
- Análisis de gráficos y documentos visuales: el ejemplo oficial de la documentación resuelve una pregunta sobre la barra más alta de un gráfico, un caso típico de extracción de información de figuras.
- Destilación y ajuste sobre datos propios: el repositorio incluye documentación para entrenar con datos propios (`docs/TRAINING.md`), útil para equipos que quieran replicar el método sobre su dominio.
- Evaluación de compromiso precisión-memoria: las ocho exportaciones evaluadas permiten elegir el punto de la curva (de 9,11 GiB y 41,72 de media a 65,39 GiB y 73,97) según el SLA y el hardware disponibles.
- Investigación sobre MoE anidado: el método de ranking de expertos y destilación conjunta de dos tamaños por paso es reproducible con el código publicado en GitHub.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks (escala 0-100) para ocho tamaños de exportación:

| Expertos por capa | Pesos (GiB) | Puntuación media |
|---:|---:|---:|
| 16 | 9,11 | 41,72 |
| 32 | 12,86 | 52,66 |
| 48 | 16,61 | 56,30 |
| 64 | 20,36 | 60,60 |
| 96 | 27,87 | 68,09 |
| 128 | 35,37 | 70,97 |
| 192 | 50,38 | 73,43 |
| 256 | 65,39 | 73,97 |
| Profesor congelado | no disponible | 73,11 |

La fila de 256 expertos corresponde al checkpoint destilado. No se detallan en la información disponible los nombres ni las puntuaciones individuales de los nueve benchmarks; el repositorio enlaza `results/budgets.csv` con el desglose.

## Requisitos de hardware

- VRAM para pesos: de 9,11 GiB (16 expertos) a 65,39 GiB (256 expertos); 20,36 GiB con 64 expertos y 35,37 GiB con 128.
- Descarga inicial: el primer export descarga 65,41 GiB, un shard cada vez; se recomienda reservar 20,36 GiB en disco para pesos (caso de 64 expertos) más hasta 1,78 GiB para un shard temporal, además de espacio para metadatos y cachés.
- GPU consumer: con 64 expertos por capa (20,36 GiB) cabe en GPUs de 24 GiB como RTX 4090 o RTX 3090, dejando margen para caché KV y runtime. Con 32 expertos (12,86 GiB) cabe en GPUs de 16 GiB.
- GPU de datacenter: A100 40/80 GB, H100 y L40S admiten exportaciones de 128 a 256 expertos.
- Despliegue: la herramienta `nmoe` del repositorio cubre planificación, descarga, verificación y ejecución; la model card muestra `nmoe run --device cpu`, por lo que existe soporte de ejecución en CPU con una build de PyTorch compatible y RAM adicional para la caché KV.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.5-35B-A3B (Transl) | 35B en el ID, 8 activos; exportable de 16 a 256 expertos | No disponible | Media de 70,97 en 9 benchmarks con 128 expertos; 73,97 con 256 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-35B-A3B (profesor) | 35B, 8 activos | No disponible | 73,11 de media según la model card del fine-tuning | No disponible en la información | Hugging Face |
| Otros MoE de ~35B con 3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos en la información disponible es frente al profesor congelado: el checkpoint destilado completo lo supera ligeramente (73,97 frente a 73,11) y la exportación de 128 expertos retiene el 97,1 % de esa media con un 54 % de los pesos (35,37 frente a 65,39 GiB). No hay datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La precisión cae de forma apreciable al reducir expertos: de 73,97 con 256 a 60,60 con 64 y 41,72 con 16. La model card recomienda probar la exportación concreta sobre las tareas propias antes de desplegar.
- El fine-tuning se hizo sobre 16 000 pares imagen-pregunta durante una época y 125 pasos, un ajuste corto; no hay datos de evaluación específicos del dominio visual más allá de la media de nueve benchmarks.
- No se documentan sesgos conocidos, riesgos de alucinación ni idiomas soportados en la información disponible.
- El contexto máximo no está publicado; no debe asumirse una ventana concreta sin consultar la documentación del modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el archivo NOTICE recoge modificaciones sobre el modelo base y conviene revisarlo.
- El recuento de parámetros del Hub no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él, sino de la tabla de exportaciones de la model card.
- La primera descarga requiere 65,41 GiB aunque solo se vaya a retener una exportación pequeña.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.5-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria de GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md#run-a-real-prompt
- Resultados por presupuesto de expertos: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
