# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-E2B`, creada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. No es un modelo nuevo: es una version comprimida y solo-texto de los pesos oficiales de Google DeepMind, redistribuida bajo licencia Apache 2.0 con archivos safetensors compatibles con MLX.

El modelo base, Gemma 4 E2B, pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y MoE, ventana de contexto de 128K en los modelos pequenos, soporte multilingue en mas de 140 idiomas y capacidad multimodal (texto, imagen, video y audio nativo en E2B, E4B y 12B). Esta version cuantizada conserva unicamente la modalidad de texto y reduce el peso del repositorio a 3,2 GB, lo que la hace desplegable en portatiles con memoria unificada de 8-16 GB.

Su relevancia practica es directa: permite ejecutar localmente en Mac un modelo de la generacion Gemma 4 con una perdida de calidad medida (KL medio de 0,02221 y 94,00 % de acuerdo top-1 frente a BF16 en las evaluaciones del autor), con un flujo de instalacion de dos comandos via `mlx-lm`. El modelo fue actualizado el 30 de diciembre de 2026 tras recalibrar los pesos en formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; la familia combina atencion hibrida con ventana deslizante local y atencion global, p-RoPE y KV unificadas en capas globales) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el modelo base E2B esta listado como "2.3B ef" en la documentacion truncada de Google, sin cifra completa confirmada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en esta ficha (Gemma 4 small: 128K segun la documentacion de la familia) |
| Tipos de cuantizacion | 4-bit MLX (existen variantes del mismo autor en 3-bit, 6-bit y 8-bit) |
| Idiomas soportados | no disponible en esta ficha (la familia Gemma 4 declara mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,160 GB en disco |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea la arquitectura hibrida de atencion de la familia Gemma 4: intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el coste de memoria en contextos largos. La documentacion de la familia indica variantes densas y MoE; para E2B el dato concreto de arquitectura y numero de parametros no esta completo en la informacion disponible.

El proceso de esta ficha es de cuantizacion post-entrenamiento, no de entrenamiento: Xylolabs parte de los pesos BF16 de `google/gemma-4-E2B` (commit `433813a66963`) y los comprime a 4 bits para MLX. El autor reporta una recalibracion en formato de chat que bajo la KL media de 0,02431 a 0,02221 sin cambiar el tamano del archivo, y recomienda volver a descargar los pesos si se obtuvieron antes del 30 de diciembre de 2026. Los detalles de datos de entrenamiento, RLHF/DPO y composicion del dataset corresponden al modelo base y no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto en modo solo-texto (la cuantizacion elimina imagen, video y audio del modelo base).
- Razonamiento con modos de pensamiento configurables, heredados de la familia Gemma 4 (etiquetas think).
- Soporte nativo de function calling y de rol `system`, segun la documentacion del modelo base.
- Capacidades de codigo y flujos agenticos, con mejoras declaradas por Google en benchmarks de programacion.
- Multilingue en mas de 140 idiomas segun la documentacion de la familia Gemma 4.
- Ejecucion local en Apple Silicon via `mlx-lm`, con generacion por linea de comandos.
- Compatibilidad con pesos alternativos del mismo autor en 3, 6 y 8 bits para ajustar el equilibrio tamano/calidad.

## Casos de uso

- Prototipado rapido en Mac: `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-4bit --prompt "..."` permite validar prompts y formatos de chat en un portatil sin GPU dedicada, aprovechando el repositorio de 3,2 GB.
- Asistentes de codigo locales: el modelo base incorpora function calling y rol `system`, por lo que puede integrarse en editores o agentes de terminal que necesiten herramientas locales sin enviar codigo a la nube.
- Automatizacion de agentes multi-paso en entornos de desarrollo: con soporte de razonamiento configurable y contexto amplio del modelo base, se puede usar como planificador local en pipelines de CI o scripts de automatizacion.
- Generacion de texto y resumenes en aplicaciones de escritorio para macOS dentro de una app Swift/Python con `mlx-lm`, manteniendo los datos en el dispositivo.
- Evaluacion comparativa de cuantizaciones: el autor publica KL y acuerdo top-1 frente a BF16, lo que permite elegir entre 3, 4, 6 y 8 bits segun la memoria disponible y la fidelidad requerida.
- Investigacion sobre cuantizacion de modelos Gemma 4: sirve como referencia reproducible para medir el impacto de la cuantizacion en tareas de chat, dado que los pesos fueron recalibrados especificamente en formato de chat.
- Chatbot multilingue local de bajo coste: aprovecha el soporte de mas de 140 idiomas del modelo base para atencion en idiomas europeos en despliegues sin conexion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,542 GB | 0,10681 | 86,84 % |
| Xylolabs MLX 4-bit | 3,160 GB | 0,02221 | 94,00 % |
| Xylolabs MLX 6-bit | 3,886 GB | 0,00344 | 97,51 % |
| Xylolabs MLX 8-bit | 4,918 GB | no disponible | no disponible |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- Memoria: los pesos ocupan 3,160 GB; con overhead de MLX y cache KV, se recomienda un minimo de 8 GB de memoria unificada y 16 GB para contextos largos.
- Plataforma: exclusivamente Apple Silicon (MLX no soporta CUDA ni CPU x86 de forma practica).
- GPU recomendadas: cualquiera con memoria unificada suficiente (M1 8 GB en adelante; M2/M3/M4 Pro y Max para mayor comodidad).
- Opciones de despliegue: `mlx-lm` (libreria oficial de referencia); no hay pesos GGUF, por lo que no aplica `llama.cpp`, Ollama ni vLLM con estos archivos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | no disponible (base E2B) | no disponible (familia 128K) | 4-bit MLX | Apache 2.0 | Apple MLX |
| Xylolabs/gemma-4-E2B-MLX-3bit | no disponible | no disponible | 3-bit MLX | Apache 2.0 | Apple MLX |
| Xylolabs/gemma-4-E2B-MLX-6bit | no disponible | no disponible | 6-bit MLX | Apache 2.0 | Apple MLX |
| Xylolabs/gemma-4-E2B-MLX-8bit | no disponible | no disponible | 8-bit MLX | Apache 2.0 | Apple MLX |
| google/gemma-4-E2B | no disponible (2.3B ef. segun doc. truncada) | 128K | BF16 | Apache 2.0 | Multiplataforma |

No se dispone de datos de modelos de terceros con pesos MLX para comparar rendimiento en tareas.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: la KL media de 0,02221 implica una perdida no nula de fidelidad frente a BF16 (94 % de acuerdo top-1); no debe tratarse como equivalente exacto al modelo original.
- Solo texto: se pierden las capacidades de imagen, video y audio del modelo base.
- Restringido a Apple Silicon: no es portable a CUDA, x86 ni servidores Linux con GPU.
- El autor pide redescargar los pesos si son anteriores al 30 de diciembre de 2026, ya que se reemplazaron por una version recalibrada en formato de chat.
- No hay datos verificados de parametros totales, contexto exacto ni idiomas soportados en esta ficha; cualquier uso en produccion deberia basarse en la documentacion del modelo base `google/gemma-4-E2B`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio, que lista los cambios realizados respecto al modelo base.
- Riesgo de alucinacion inherente a un modelo de tamano E2B y a la compresion a 4 bits; no se recomienda en tareas criticas sin evaluacion propia.
- El modelo tiene 388 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion del autor (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-4bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
