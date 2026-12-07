# SolsticeAI/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por SolsticeAI para su uso con el framework MLX de Apple. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y lenguaje, empaquetado en formato MLX con cuantizacion afín de 8 bits y tamano de grupo 64, lo que reduce el peso de los pesos originales en BF16 a aproximadamente 59,88 GB distribuidos en 12 shards.

El modelo base resuelve tareas de image-text-to-text, conversacion y razonamiento multimodal, y esta disenado para ejecutarse en hardware Apple Silicon mediante la libreria mlx-vlm. Es relevante para desarrolladores que trabajan en entornos macOS con chips M-series y necesitan desplegar un modelo multimodal grande sin depender de CUDA ni de infraestructura en la nube.

La cuantizacion la firma SolsticeAI, no el equipo de Qwen, y se distribuye bajo la misma licencia Apache-2.0 del modelo base. El repositorio es un espejo independiente de la carpeta `8bit/` del repositorio multi-cuantizacion de SolsticeAI, con los ficheros identicos verificados por sha256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal con vision tower) |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín, group size 64 (pesos del LM); vision tower en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 12 shards, 59,88 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con un total de 55.964.637.075 parametros segun los tensores safetensors publicados. La model card de esta cuantizacion indica que el checkpoint es multimodal (`qwen4_moe`) e incluye una torre de vision que se mantiene en BF16, mientras que el modelo de lenguaje, incluida la tabla de n-gramas/engramas, se cuantiza en 8 bits afín con group size 64. Los routers y las compuertas de expertos compartidos se mantienen en 8 bits por los valores por defecto de mlx-vlm. La cuantizacion contiene los 3263 tensores del layout BF16 original, excluyendo los tensores MTP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO, ya que la model card proporcionada no detalla el proceso de entrenamiento del modelo original. La cuantizacion no incluye drafter MTP, por lo que no habilita decodificacion especulativa. No se han publicado resultados de calidad de generacion para esta cuantizacion concreta; solo se verifico la completitud de los shards, el numero de tensores, la presencia del bloque de cuantizacion en `config.json` y la coincidencia de sha256 y tamano con la build de origen.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), gracias a la torre de vision en BF16.
- Razonamiento multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de escritorio en macOS con Apple Silicon: el modelo puede cargarse con mlx-vlm en un Mac con memoria unificada suficiente para gestionar conversaciones multimodales locales sin conexion a la nube, aprovechando el formato MLX optimizado para chips M-series.
- Analisis de documentos con imagenes: dado su pipeline image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas y generar descripciones o respuestas textuales, util para herramientas de accesibilidad o extraccion de informacion.
- Prototipado rapido de aplicaciones multimodales: investigadores que desarrollan en macOS pueden iterar con un modelo de 55.000 millones de parametros cuantizado a 8 bits sin necesidad de GPUs CUDA, usando el flag `--model` de mlx-vlm.
- Generacion de descripciones de imagenes en pipelines de catalogacion: el modelo puede recibir una imagen y producir texto descriptivo en ingles o chino, adecuado para enriquecer metadatos de productos o archivos fotograficos.
- Chat conversacional bilingue en/zh: util para aplicaciones de atencion al usuario que requieran alternar entre ingles y chino con contexto visual, aunque la ventana de contexto no esta documentada en esta ficha.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye la carpeta `reproduce/` con receta, scripts, versiones de paquetes y logs, lo que permite a investigadores reproducir la build y comparar la calidad de la cuantizacion 8-bit frente al modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 59,88 GB en disco; en memoria unificada de Apple Silicon se necesita al menos esa cantidad mas overhead del runtime y del contexto, por lo que se recomienda un Mac con 64 GB o mas de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA de forma nativa; para NVIDIA habria que usar la version GGUF del mismo autor.
- Cabe en consumer GPU: no en GPUs consumer NVIDIA por el formato MLX; en Apple Silicon, si en configuraciones con memoria unificada de 64 GB o superior.
- Opciones de despliegue: mlx-vlm (obligatorio; mlx-lm no soporta la arquitectura `qwen4_moe`). Para llama.cpp existe la version GGUF en `SolsticeAI/Qwen4-35B-A3B-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-MLX-8bit | 55.964.637.075 | no disponible | MLX safetensors 8-bit | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 55.964.637.075 | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF (llama.cpp) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Requiere `mlx-vlm` con soporte para `qwen4_moe`; `mlx-lm` no es compatible con esta arquitectura.
- El tokenizador requiere `trust_remote_code` para cargar el codigo de Qwen4 incluido en el repositorio.
- La cuantizacion 8-bit puede degradar la calidad de generacion respecto al modelo BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No incluye drafter MTP, por lo que no se puede usar decodificacion especulativa con este checkpoint.
- La torre de vision se mantiene en BF16, lo que incrementa el uso de memoria frente a una cuantizacion completa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para esta cuantizacion; se heredan los del modelo base, que no se detallan en la model card proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B por si imponen restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria de la calidad de esta build.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-cuantizacion MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Version GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
