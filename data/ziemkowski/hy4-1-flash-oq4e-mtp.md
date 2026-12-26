# ziemkowski/Hy4.1-flash-oQ4e-mtp

## Resumen

Hy4.1-flash-oQ4e-mtp es una cuantización mixta en formato MLX del modelo Hy4.1-flash, publicada por el usuario ziemkowski. Se trata de un checkpoint de 220.258B parámetros lógicos almacenado en 123.454 GiB (132.557 GB) tras aplicar la herramienta oQ (oMLX v0.8.9), con un promedio efectivo de 4.815 bits por peso. El nombre y los tags indican que el modelo incorpora un cabezal MTP (multi-token prediction) y un componente de visión separado.

El checkpoint está orientado a ejecución en Apple Silicon mediante MLX, e incluye un drafter DFly2.1 asociado al MTP que requiere la PR#7000 de oMLX para funcionar. La distribución de bits es heterogénea: la mayor parte de los pesos (67.457%) se almacena en affine 4-bit con grupo 64, mientras que un 3.522% se mantiene en 8-bit y un 0.250% en BF16, lo que reduce el error de cuantización en capas sensibles.

La relevancia de esta ficha es limitada en el momento de su publicación: el repositorio tiene 0 descargas y 0 likes, carece de licencia, idiomas y pipeline declarados, y la información de entrenamiento y benchmarks no está publicada. Se documenta, por tanto, como un artefacto de cuantización de un modelo base del que no se dispone de especificaciones verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia hy_v4_flash; incluye componente de visión y cabezal MTP) |
| Parametros totales | 220.258B segun recuento lógico del autor; alcance del recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 4-bit (grupo 32 y grupo 64), Affine 8-bit (grupo 64), BF16, FP32, I32; promedio efectivo 4.815 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (library_name: mlx) |

Desglose de almacenamiento por componente (datos del autor):

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 218.939B | 130.701 GB / 121.725 GiB |
| Visión | 0.467B | 0.933 GB / 0.869 GiB |
| Cabezal MTP | 0.852B | 0.923 GB / 0.860 GiB |
| Total | 220.258B | 132.557 GB / 123.454 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente no está documentada en la información disponible. Los tags del repositorio (`mlx`, `oq`, `quantized`, `mtp`, `4-bit`) y el desglose de componentes permiten describir la topología del artefacto publicado: un modelo de lenguaje de 218.939B parámetros lógicos, un encoder o torre de visión de 0.467B y un cabezal de predicción multi-token (MTP) de 0.852B. La presencia de MTP sugiere decodificación especulativa mediante un drafter DFly2.1, que según la model card requiere la PR#7000 de oMLX para ejecutarse.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras formas de alineamiento. La única innovación técnica documentada es el esquema de cuantización mixta de oQ: se asignan 4 bits con grupo 64 al 67.457% de los pesos, 4 bits con grupo 32 al 28.767% (mayor resolución en capas seleccionadas), 8 bits con grupo 64 al 3.522% y precisión completa BF16 al 0.250%.

## Capacidades

- Generación de texto y razonamiento: capacidad esperable en un modelo de lenguaje de esta familia, pero sin documentación que la verifique.
- Visión: la inclusión de una torre de visión de 0.467B parámetros lógicos indica entrada multimodal, aunque no se detallan tareas concretas (descripción de imágenes, OCR, VQA).
- Predicción multi-token y decodificación especulativa: el cabezal MTP de 0.852B y el drafter DFly2.1 están diseñados para acelerar la generación, sujeto a la versión de oMLX indicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de ~4.8 bits permiten cargar un checkpoint de más de 220B parámetros lógicos en equipos con memoria unificada alta, evitando depender de GPU CUDA.
- Aceleración de generación mediante MTP: el cabezal MTP y el drafter DFly2.1 pueden usarse para decodificación especulativa, reduciendo la latencia por token en entornos de oMLX con la PR#7000 aplicada.
- Prototipado multimodal: la torre de visión integrada permite experimentar con entradas de imagen en el mismo proceso que el modelo de lenguaje.
- Investigación sobre cuantización mixta: el reparto de bits documentado (4-bit g64, 4-bit g32, 8-bit, BF16) sirve como referencia reproducible para estudiar el impacto de la asignación de precisión por capa.
- Evaluación comparativa de artefactos de cuantización: útil para medir degradación frente a checkpoints en mayor precisión, siempre que se disponga del modelo base.
- Base para ajuste fino o adaptación de baja huella: al estar en MLX y safetensors, el checkpoint puede inspeccionarse y modificarse con herramientas del ecosistema Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el almacenamiento del checkpoint es de 132.557 GB (123.454 GiB) sólo en pesos. La inferencia necesita además memoria para caché KV, activaciones y buffers, sin datos publicados sobre el contexto máximo.
- GPU recomendadas: no disponible. El formato es MLX, por lo que el destino natural son chips de Apple Silicon con memoria unificada; no consta soporte verificado en NVIDIA.
- Cabe en GPU de consumo: no con el checkpoint completo. 123.454 GiB exceden cualquier GPU de consumo actual, incluida la RTX 4090 (24 GB). Sólo es viable en configuraciones Apple Silicon con memoria unificada de gran capacidad o en clústeres con MLX distribuido, y el número exacto de máquinas no está documentado.
- Opciones de despliegue: oMLX (requiere PR#7000 para el drafter DFly2.1), librería `mlx` de Apple. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks, licencia ni contexto del modelo base, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

| Criterio | Hy4.1-flash-oQ4e-mtp | Alternativas |
|---|---|---|
| Parámetros totales | 220.258B lógicos (4.815 bits/peso) | no disponible |
| Longitud de contexto | no disponible | no disponible |
| Rendimiento en benchmarks | no disponible | no disponible |
| Licencia | no disponible | no disponible |
| Formato | MLX safetensors | no disponible |

## Limitaciones y advertencias

- Licencia sin declarar: no se especifica licencia, por lo que el uso comercial no puede considerarse autorizado sin consultar al autor del modelo base.
- Recuento de parámetros sin verificar: el propio repositorio advierte que el alcance del recuento lógico (220.258B) no está verificado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta reducen la probabilidad de que el artefacto haya sido validado por terceros.
- Dependencia de una versión concreta de runtime: el drafter DFly2.1 exige la PR#7000 de oMLX; sin ella, la parte MTP no funcionará.
- Huella de 123.454 GiB: inviable en GPU de consumo y en la mayoría de servidores individuales; requiere hardware Apple Silicon de gran capacidad.
- Riesgo de alucinación y sesgos: no evaluables sin benchmarks ni model card del modelo original; se asume el riesgo estándar de los modelos de lenguaje de gran escala.
- Idiomas y contexto no documentados: no se puede garantizar cobertura multilingüe ni sesiones de contexto largo.
- Degradación por cuantización: el 67.457% de los pesos está a 4 bits con grupo 64, lo que puede afectar a tareas sensibles a precisión numérica (matemáticas, código) frente al modelo original en BF16.
- Componente de visión pequeño (0.467B parámetros lógicos): la calidad en tareas visuales será limitada en comparación con encoders dedicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziemkowski/Hy4.1-flash-oQ4e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Pull request requerida para el drafter DFly2.1: https://github.com/jundot/omlx/pull/7000
