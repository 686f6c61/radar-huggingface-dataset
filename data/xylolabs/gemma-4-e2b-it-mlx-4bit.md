# Xylolabs/gemma-4-E2B-it-MLX-4bit

## Resumen

Xylolabs/gemma-4-E2B-it-MLX-4bit es una cuantización en 4 bits del modelo google/gemma-4-E2B-it, publicada por Xylolabs para ejecutarse sobre MLX, el framework de Apple para inferencia en Apple silicon. El modelo resuelve el problema de ejecutar en memoria unificada de Apple un modelo multimodal de la familia Gemma 4 con un peso de repositorio de 3,2 GB, frente a los 4,918 GB de la variante de 8 bits del mismo autor.

El pipeline declarado es image-text-to-text, lo que implica entrada de imagen y texto con salida de texto, y la model card documenta una ventana de contexto de 32K en el escenario de despliegue recomendado. La ficha se centra en la cuantización y no describe la arquitectura interna del modelo base, por lo que la información arquitectónica detallada de google/gemma-4-E2B-it no está disponible en los datos proporcionados.

Es relevante ahora porque el autor publica una tabla comparativa de fidelidad frente a la referencia en BF16 (divergencia KL sobre WikiText-2, un conjunto de chat y uno de held-out), algo poco habitual en cuantizaciones de la comunidad, y porque la build de 4 bits se actualizó el 2026-12-01 sustituyendo los pesos por un paquete de 3,16 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it; no se detalla en la model card) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 000 tokens (32K según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (inferior a 4,5 bpw); el autor publica además variantes de 8 bits y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (según los metadatos del repo); la model card indica que se mantiene la licencia de google/gemma-4-E2B-it y que los cambios figuran en `NOTICE` |
| Formato de pesos | safetensors (biblioteca `mlx`, MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base google/gemma-4-E2B-it ni su proceso de entrenamiento: no hay datos sobre tipo de red (transformer denso, MoE, híbrido o SSM), número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo original.

Lo que sí documenta el autor es el proceso de cuantización: pesos en 4 bits con un presupuesto inferior a 4,5 bits por peso (bpw) orientado a equipos con memoria limitada, con una build de 3,160 GB de tamaño en disco. El repositorio incluye artefactos de evaluación de la cuantización (`accuracy-by-size.csv`, `BENCHMARKS.md`) que miden la divergencia KL y la tasa de acuerdo top-1 frente a una referencia en BF16 en tres conjuntos: WikiText-2, chat y held-out, además de una comprobación de respuestas ("answer check") con 7 preguntas, de las que el modelo acierta 6.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla de instrucciones heredada de la variante `-it` del modelo base.
- Procesamiento de entradas de imagen y texto con salida de texto (pipeline image-text-to-text).
- Ejecución local en Apple silicon mediante MLX, con comandos de generación y de chat en `mlx-lm`.
- Ventana de contexto de 32K tokens en la configuración de despliegue documentada.
- Capacidades de tool calling, razonamiento multi-paso, agentes, matemáticas, código o modo de razonamiento explícito: no disponibles en la información proporcionada (la model card no las menciona).

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con `mlx_lm.chat` sobre MLX sin salida a la nube, con 32K de contexto, lo que permite mantener conversaciones largas en un portátil o un Mac Studio con memoria unificada.
- Descripción y análisis de imágenes en local: al ser un modelo image-text-to-text, puede generar descripciones, resúmenes o respuestas sobre imágenes sin subir el contenido a un servicio externo, relevante en flujos con datos sensibles.
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio publica KL y top-1 frente a BF16 en WikiText-2, chat y held-out, lo que permite usar esta build como punto de comparación reproducible entre niveles de cuantización (3, 4 y 8 bits).
- Prototipado rápido en entornos con memoria unificada limitada: con 3,2 GB de pesos y menos de 4,5 bpw, la build cabe en configuraciones modestas de Apple silicon donde la variante de 8 bits (4,918 GB) o el modelo en BF16 serían más costosos.
- Integración en aplicaciones de escritorio para macOS mediante `mlx-lm`: la librería permite llamar a `mlx_lm.generate` desde scripts, útil para tareas por lotes como resumir informes con imagen adjunta o clasificar contenido multimodal.
- Experimentación con modelos multimodales pequeños en docencia y laboratorio: el tamaño reducido y la licencia Apache 2.0 facilitan el uso en prácticas y pruebas de concepto sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a una referencia en BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 3,160 | 0,064860 | 89,93 % | 0,056787 | 92,69 % | 0,062832 | 91,54 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49 % | 0,010666 | 97,23 % | 0,007009 | 97,31 % | no indicado |
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08 % | 0,423991 | 79,16 % | 0,451081 | 77,40 % | 6/7 |

Lectura de los datos: la build de 4 bits reduce el tamaño un 35,8 % respecto a la de 8 bits (3,160 GB frente a 4,918 GB) a cambio de un acuerdo top-1 entre 5 y 6,6 puntos porcentuales menor según el conjunto. Frente a la de 3 bits, el tamaño crece un 56,6 % pero el acuerdo top-1 sube entre 14 y 17 puntos porcentuales, lo que la sitúa como el compromiso intermedio de la familia.

## Requisitos de hardware

- Memoria: la model card recomienda esta build para equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada; no se documentan requisitos para otros niveles de memoria.
- Tamaño en disco: 3,160 GB de pesos (3,2 GB en el repo), más el espacio de caché y del runtime de MLX.
- GPU recomendadas: Apple silicon con memoria unificada (los niveles de 128 GB, 256 GB y 512 GB aparecen en la tabla de la model card). No se mencionan GPU NVIDIA o AMD, dado que MLX está orientado a Apple silicon.
- Cabida en GPU de consumo: no disponible; la documentación no reporta pruebas en GPU de consumo NVIDIA ni en GPUs de Apple de gama base.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`) sobre MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (top-1 frente a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-4bit | no disponible | 32K | 89,93 % WikiText-2 / 92,69 % chat / 91,54 % held-out | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/gemma-4-E2B-it-MLX-8bit | no disponible | no indicado | 96,49 % / 97,23 % / 97,31 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/gemma-4-E2B-it-MLX-3bit | no disponible | no indicado | 73,08 % / 79,16 % / 77,40 % | Apache 2.0 | Hugging Face, MLX |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | referencia en BF16 | según la model card, la misma que el base | Hugging Face |

No se dispone de comparativas con modelos de terceros de la misma categoría en la información proporcionada; el autor referencia "rivals" en `BENCHMARKS.md`, pero los resultados no están incluidos en los datos disponibles.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible: la divergencia KL sobre WikiText-2 es de 0,064860 frente a 0,008656 en la build de 8 bits, y el acuerdo top-1 baja de 96,49 % a 89,93 % en ese conjunto.
- La comprobación de respuestas es de 6/7 tanto en la build de 4 bits como en la de 3 bits; con 7 preguntas la señal estadística es muy débil y no permite concluir sobre calidad en tareas reales.
- No hay datos de benchmarks de tareas (razonamiento, código, matemáticas, multimodal) en la información disponible, por lo que no se puede verificar el rendimiento más allá de las métricas de fidelidad de cuantización.
- Los idiomas soportados no están documentados en el repositorio; no se puede asumir cobertura multilingüe concreta.
- El modelo está empaquetado exclusivamente para MLX, lo que limita su uso a hardware Apple; no se documentan alternativas de despliegue en otras plataformas.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada; debe asumirse el comportamiento del modelo base google/gemma-4-E2B-it, cuyas limitaciones no se detallan aquí.
- Licencia: el repositorio declara Apache 2.0, pero la model card indica que se mantiene la licencia de google/gemma-4-E2B-it y remite a `NOTICE` para los cambios; conviene verificar ambos documentos antes de un uso comercial en producción.
- Advertencia del propio repositorio: el recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo ni la VRAM a partir de él; el dato fiable es el tamaño de los pesos (3,160 GB).
- La build de 4 bits fue sustituida el 2026-12-01; si se descargó antes de esa fecha, los pesos pueden diferir de los evaluados en la tabla de precisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
