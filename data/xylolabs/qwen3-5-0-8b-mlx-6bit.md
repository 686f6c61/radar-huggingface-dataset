# Xylolabs/Qwen3.5-0.8B-MLX-6bit

## Resumen

Qwen3.5-0.8B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs para su uso con la libreria MLX de Apple. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje y vision de aproximadamente 853 millones de parametros que acepta entradas de imagen y texto y genera respuestas conversacionales. Esta version cuantizada reduce el peso de los pesos a unos 0,81 GB manteniendo la torre de vision en BF16, lo que la hace adecuada para inferencia en hardware Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa de muy bajo coste computacional para tareas multimodales en dispositivos locales, con una degradacion de calidad medida y documentada frente a la referencia BF16. El autor publica metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar el compromiso entre tamano y fidelidad.

La licencia Apache 2.0 del modelo base se mantiene en esta conversion, lo que facilita su uso comercial. El pipeline declarado es image-text-to-text y la libreria de inferencia es MLX, orientada especificamente al ecosistema de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), cuantizacion block-OBS + GPTQ intra-bloque |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 0,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text) y genera texto conversacional. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 6 bits mediante una combinacion de Full-Hessian Block-OBS e GPTQ intra-bloque sobre los pesos del transformer, preservando la torre de vision en BF16. El resultado son pesos en formato MLX safetensors de aproximadamente 0,81 GB.

El autor no documenta en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones de decodificacion especulativa o atencion lineal. La unica informacion tecnica verificable es el metodo de cuantizacion y las metricas de fidelidad frente a la referencia BF16, que se detallan en la seccion de benchmarks.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entradas de imagen y texto (image-text-to-text).
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 0,8B parametros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio especial: no disponible en la informacion proporcionada (la vision forma parte del pipeline declarado).

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con MLX en equipos Apple Silicon y gestionar dialogos multi-turno sin conexion, gracias a su tamano reducido de 0,81 GB.
- Descripcion de imagenes en dispositivos: al aceptar entradas image-text-to-text, puede generar descripciones o responder preguntas sobre imagenes capturadas localmente, util en aplicaciones de accesibilidad o catalogacion.
- Prototipado rapido de pipelines multimodales: sirve como modelo de referencia ligero para validar flujos de vision-lenguaje antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion de documentos escaneados: combinando entrada de imagen y texto, puede extraer campos de formularios o tickets en entornos con requisitos de privacidad.
- Educacion y demostraciones: su baja huella permite incluirlo en tutoriales o notebooks que se ejecutan en portatiles sin GPU dedicada.
- Filtrado y preprocesado en pipelines de datos: puede usarse para etiquetar o resumir contenido multimodal de forma masiva en local antes de un procesamiento posterior.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 en GPU completa, publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 0,81 GB | 0,004391 | 96,00% | 0,005776 | 95,62% | 0,005256 | 95,62% | 6/7 |
| Xylolabs MLX 4-bit | 0,63 GB | 0,063234 | 84,86% | 0,082466 | 84,34% | 0,076741 | 84,17% | 6/7 |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001132 | 97,99% | 0,001239 | 98,09% | 0,001217 | 97,89% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 0,81 GB para los pesos en 6 bits, mas overhead de activaciones y contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; tambien en iPhone/iPad con MLX si el runtime lo soporta.
- Opciones de despliegue: libreria MLX (mlx-lm / mlx-vlm segun el runtime que soporte Qwen3.5); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 852.985.920 | no disponible | apache-2.0 | MLX safetensors | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | no disponible | no disponible | apache-2.0 | MLX safetensors | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | no disponible | no disponible | apache-2.0 | MLX safetensors | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | apache-2.0 | safetensors | Hugging Face |

Las alternativas directas son las otras cuantizaciones del mismo autor (4 y 8 bits), que ofrecen distintos compromisos entre tamano y fidelidad segun la tabla de benchmarks. No se dispone de datos de rendimiento de modelos competidores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,0044 en WikiText-2 y acuerdo top-1 del 96%), inferior a la de 8 bits pero superior a la de 4 bits en fidelidad.
- El modelo base tiene solo 0,8B parametros, por lo que su capacidad de razonamiento complejo, matematicas y codigo es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion inherente a modelos pequenos; no se han publicado evaluaciones especificas de sesgo o alucinacion en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Longitud de contexto no disponible; conviene verificar la model card del modelo base antes de usarlo en tareas de contexto largo.
- Requiere un runtime MLX que soporte Qwen3.5; no es portable directamente a ecosistemas CUDA sin conversion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen/Qwen3.5-0.8B para usos comerciales especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantizacion 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
