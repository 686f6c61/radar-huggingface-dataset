# Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3-4B-Instruct-2507, distribuida por Xylolabs a partir del checkpoint oficial de Qwen. El modelo original es un transformer denso de aproximadamente 4.000 millones de parametros de la familia Qwen3, en su variante instruct actualizada en julio de 2025. Esta version reduce el peso del repositorio a 2,32 GB, lo que permite ejecutarlo en Apple silicon mediante `mlx-lm` con una ventana de contexto de 32K tokens.

El problema que resuelve es el despliegue local en macOS con memoria unificada limitada: el checkpoint en BF16 ocupa del orden de 8 GB y esta variante cuantizada baja a 2,3 GB con una perdida medida de calidad (KL media de 0,05-0,06 frente a la referencia BF16 y un 88-89 % de acuerdo top-1). Es relevante ahora porque MLX se ha consolidado como el runtime de referencia en Apple silicon y porque la familia Qwen3-4B es uno de los modelos abiertos de 4B con mejor relacion calidad/tamano para tareas de chat, codigo y razonamiento en local. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), pesos cuantizados a 4 bits en formato MLX |
| Parametros totales | No disponible en la informacion proporcionada (el ID indica Qwen3-4B; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (esta variante); la misma autoria publica variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`), tamano del repo 2,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de la familia Qwen3 de Alibaba, en la revision instruct de julio de 2025. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; tampoco se documentan innovaciones tecnicas especificas del checkpoint. La cuantizacion a 4 bits la realiza Xylolabs con su pipeline de cuantizacion (repositorio `tensix-bfp-gptq`), y la model card solo proporciona metricas de fidelidad respecto a la referencia BF16, no detalles del algoritmo de cuantizacion.

Las metricas publicadas por el autor indican que la cuantizacion de 4 bits mantiene un acuerdo top-1 del 87,95 % en WikiText-2, 88,94 % en un conjunto de chat y 88,92 % en un conjunto held-out, con divergencia KL media entre 0,052 y 0,062. Las variantes de 6 y 8 bits suben el top-1 al 97-99 %, mientras que la de 3 bits baja al 85-86 %. Estos datos permiten situar la perdida de calidad de esta version en torno al 11-12 % de desacuerdo top-1 respecto al BF16.

## Capacidades

- Generacion de texto conversacional y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de problemas de complejidad media, heredados del checkpoint Qwen3-4B-Instruct-2507.
- Generacion y comprension de codigo en el marco de un modelo de 4B.
- Capacidades multilingues: la model card no declara la lista de idiomas; el checkpoint base Qwen3 cubre varios idiomas, pero no hay dato verificado en la informacion proporcionada.
- Ejecucion local en Apple silicon mediante `mlx-lm` (version 0.32.2 recomendada por el autor).
- No se documenta soporte explicito de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de chat local en macOS: un desarrollador puede lanzar `mlx_lm.generate` o un servidor `mlx_lm.server` con 2,3 GB de pesos y mantener conversaciones multi-turno con hasta 32K tokens de contexto sin salir del equipo.
- Prototipado de aplicaciones sobre MLX: sirve como backend de pruebas para integraciones Swift/Python en Apple silicon antes de migrar a un modelo de mayor tamano o a una API en la nube.
- Generacion de codigo y explicaciones tecnicas en el editor: con 4B de parametros y pesos de 4 bits, encaja en portatiles Apple con 16-32 GB de memoria unificada para autocompletado y refactorizacion asistida.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir o extraer informacion de articulos, contratos o informes sin enviar datos a terceros.
- Evaluacion de cuantizaciones: el propio autor publica metricas KL y top-1 frente a BF16, por lo que es util como referencia practica para comparar el coste de calidad de 4 bits frente a 6 y 8 bits.
- Educacion e investigacion: experimentos de prompting, evaluacion de sesgos o reproduccion de resultados sobre un modelo abierto Apache 2.0 sin dependencia de infraestructura GPU.
- Automatizacion de tareas de texto internas (clasificacion, extraccion, reescritura) en flujos que no pueden usar servicios externos por requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Lo que si publica son metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 2,32 GB | 0,061853 | 87,95 % | 0,051801 | 88,94 % | 0,055271 | 88,92 % |
| MLX 8-bit | 4,27 GB | 0,000614 | 98,63 % | 0,000708 | 98,69 % | 0,000567 | 98,96 % |
| MLX 6-bit | 3,37 GB | 0,002537 | 97,09 % | 0,002420 | 97,57 % | 0,002365 | 97,41 % |
| MLX 3-bit | 2,04 GB | 0,115213 | 85,83 % | 0,116386 | 85,57 % | 0,104573 | 86,02 % |

## Requisitos de hardware

- Plataforma: exclusivamente Apple silicon (MLX no funciona en GPUs NVIDIA ni en CPU x86).
- Memoria unificada: la model card recomienda esta variante para equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada; no lista equipos con menos memoria.
- Peso en disco: 2,32 GB de pesos en 4 bits, aproximadamente la cuarta parte del checkpoint BF16.
- Despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`), y los runtimes habituales de MLX (servidor MLX, integraciones Python). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 32K de contexto, el coste de atencion crece de forma cuadratica respecto a la longitud, por lo que la memoria efectiva en contextos largos puede superar ampliamente los 2,3 GB de pesos.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable con estos pesos; seria necesario usar el checkpoint original de Qwen o una cuantizacion GGUF/AWQ de otro autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 4-bit (esta) | No disponible en la ficha (base Qwen3-4B) | 32K | Top-1 88-89 % vs BF16 | Apache 2.0 | Solo Apple silicon, MLX |
| Xylolabs MLX 8-bit | No disponible en la ficha | 32K | Top-1 98,6-99,0 % vs BF16, 4,27 GB | Apache 2.0 | Solo Apple silicon, MLX |
| Xylolabs MLX 6-bit | No disponible en la ficha | 32K | Top-1 97,1-97,6 % vs BF16, 3,37 GB | Apache 2.0 | Solo Apple silicon, MLX |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | Del orden de 4B (segun el ID del checkpoint) | 32K | Referencia | Apache 2.0 | Multiplataforma |
| Xylolabs MLX 3-bit | No disponible en la ficha | 32K | Top-1 85,6-86,0 % vs BF16, 2,04 GB | Apache 2.0 | Solo Apple silicon, MLX |

No hay datos de benchmarks estandar ni comparativas con modelos de otros tamanos en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: el acuerdo top-1 de esta variante es del 88-89 %, lo que implica una perdida de fidelidad apreciable frente a la referencia BF16 y frente a las variantes de 6 y 8 bits. Para tareas sensibles a la precision conviene subir de cuantizacion.
- Exclusividad de plataforma: los pesos en formato MLX solo se ejecutan en Apple silicon; no hay exportacion a GGUF ni compatibilidad con ecosistemas NVIDIA/AMD.
- Idiomas no verificados: la ficha de Hugging Face no declara los idiomas soportados por esta cuantizacion; no se puede asumir un rendimiento multilingue concreto sin evaluarlo.
- Riesgo de alucinacion: inherente a un modelo de 4B; no hay datos de tasas de alucinacion publicados en la informacion disponible.
- Uso comercial: permitido bajo Apache 2.0, pero la cuantizacion la publica un tercero (Xylolabs); conviene revisar los archivos `LICENSE` y `NOTICE` del repo.
- Contextos largos: con 32K tokens de ventana, la memoria de trabajo para la cache KV puede ser varias veces el tamano de los pesos; la tabla de hardware del autor solo recomienda esta variante en equipos con 128 GB o mas de memoria unificada.
- Versionado: el autor sustituyo los pesos de 4 bits por un build de 2,32 GB el 2026-12-01; quien pinne el repo debe fijar el commit para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas detalladas: `./BENCHMARKS.md` y `./accuracy-by-size.csv` en el repositorio del modelo
