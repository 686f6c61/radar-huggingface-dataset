# Xylolabs/Qwen3.5-4B-MLX-8bit

## Resumen

Qwen3.5-4B-MLX-8bit es una cuantizacion de 8 bits del modelo multimodal Qwen3.5-4B de Alibaba Qwen, empaquetada en formato MLX por Xylolabs para su ejecucion eficiente en hardware Apple Silicon. El modelo original resuelve tareas de generacion de texto, razonamiento y comprension de imagen y texto (pipeline image-text-to-text), y esta cuantizacion busca reducir el peso en disco y el uso de memoria sin degradar de forma apreciable la calidad respecto al modelo en bfloat16.

La cuantizacion emplea precision afin de 8 bits con grupos de 64 y escalas y normas en bfloat16, y mantiene un acuerdo top-1 del 97,71 % en WikiText-2 y del 98,19 % en un conjunto held-out frente al BF16 de referencia, con una divergencia KL de 0,001834 y 0,000964 respectivamente. El repositorio ocupa 4,5 GB y declara 4.205.751.296 parametros totales.

Es relevante ahora porque permite desplegar un modelo multimodal de 4B en Macs con memoria unificada mediante `mlx-lm`, con licencia Apache 2.0 y un modo de razonamiento activado por defecto. La model card no detalla la longitud de contexto ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modelo base Qwen3.5-4B; pesos cuantizados para MLX |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group 64) con escalas y normas en bfloat16; existe variante MLX 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal que acepta entradas de imagen y texto y genera texto. Esta ficha corresponde a una cuantizacion post-entrenamiento: no se ha reentrenado el modelo, sino que se han convertido los pesos a precision afin de 8 bits con grupos de 64, manteniendo escalas y normas en bfloat16 para preservar la estabilidad numerica. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion destacable de esta publicacion es la evaluacion de fidelidad de la cuantizacion: se reporta divergencia KL y acuerdo top-1 frente al checkpoint BF16 `Qwen/Qwen3.5-4B@851bf6e8` sobre WikiText-2 y un conjunto held-out, con resultados de 0,001834 / 97,71 % y 0,000964 / 98,19 %. El modelo conserva el modo de razonamiento (thinking) del original, activado por defecto, que puede desactivarse mediante la configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activado por defecto; se puede desactivar con `enable_thinking: false` en la plantilla de chat.
- Comprension de imagen y texto (pipeline image-text-to-text), segun la etiqueta del repositorio.
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen3.5, aunque la model card no aporta benchmarks que lo confirmen.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.

## Casos de uso

- Asistente local en Mac: ejecucion mediante `mlx_lm.chat` en equipos Apple Silicon con memoria unificada suficiente, sin depender de la nube y con los 4,5 GB del repositorio como referencia de almacenamiento.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir informacion de capturas, diagramas o formularios en flujos por lotes ejecutados en local.
- Generacion de codigo en el editor: integracion en herramientas de desarrollo sobre macOS usando `mlx-lm.generate` para autocompletado y explicacion de fragmentos.
- Razonamiento supervisado con trazas: el modo thinking permite obtener cadenas de razonamiento para tareas de analisis, y desactivarlo reduce latencia en respuestas directas.
- Prototipado e investigacion: la alta fidelidad frente a BF16 (98,19 % de acuerdo top-1 en held-out) permite usar la version 8-bit como sustituto practico del modelo completo en experimentos.
- Despliegue en estaciones de trabajo sin GPU dedicada: al estar orientado a MLX, encaja en entornos macOS donde no hay CUDA disponible.
- Clasificacion y etiquetado de contenido multimodal: descripcion de imagenes y generacion de metadatos en pipelines internos con licencia Apache 2.0.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente al BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 4,47 GB | 2,42 GB |
| WikiText-2 KL | 0,001834 | 0,036317 |
| WikiText-2 top-1 | 97,71 % | 89,99 % |
| Held-out KL | 0,000964 | 0,041188 |
| Held-out top-1 | 98,19 % | 90,05 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 4,5 GB para el repositorio; pesos de 4,47 GB segun la tabla de precision.
- Memoria: al ser MLX, el modelo se carga en memoria unificada; se recomienda un Mac con al menos 16 GB de RAM unificada para dejar margen al contexto y al runtime, aunque la model card no especifica un minimo oficial.
- GPU: orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs discretas por el formato MLX.
- Despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4.205.751.296 | no disponible | MLX safetensors 8-bit | Apache 2.0 | 97,71 % top-1 en WikiText-2 frente a BF16 |
| Xylolabs/Qwen3.5-4B-MLX-4bit | mismo base | no disponible | MLX safetensors 4-bit | Apache 2.0 | 2,42 GB; 89,99 % top-1 en WikiText-2 |
| Qwen/Qwen3.5-4B (BF16) | mismo base | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad; mayor peso y memoria |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion pequena pero medible: 97,71 % de acuerdo top-1 en WikiText-2 implica que cerca del 2,3 % de las predicciones difieren del BF16.
- No se han publicado benchmarks de tareas, por lo que el rendimiento real en razonamiento, codigo o matematicas no esta verificado en esta version.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos; se heredan los del modelo base Qwen3.5-4B.
- No se detalla la longitud de contexto ni los idiomas soportados, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversion.
- El modo thinking activado por defecto incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` y la licencia del modelo base para obligaciones de atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
