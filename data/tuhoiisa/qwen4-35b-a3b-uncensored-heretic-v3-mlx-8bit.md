# tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, una variante "uncensored" del Qwen4-35B-A3B de Qwen, orientada a Apple Silicon. La ficha la publica el usuario tuhoiisa el 23 de diciembre de 2026 y esta pensada para ejecutarse con mlx-vlm, LM Studio u oMLX en equipos con memoria unificada alta.

El modelo combina una arquitectura MoE (de ahi el sufijo 35B-A3B) con capacidades multimodales de vision y video, y cubre tareas de razonamiento, programacion y uso agentico. Al estar cuantizado en 8 bits con cuantizacion afin (group_size=64) para el modelo de lenguaje y mantener el codificador de vision y el proyector en BF16, ofrece un equilibrio entre calidad y huella de memoria respecto a las versiones de 4 y 6 bits del mismo autor.

La relevancia actual radica en que permite desplegar un modelo multimodal de 35 mil millones de parametros totales en Mac con memoria unificada de 96 GB o superior, sin dependencias de CUDA y con los pesos empaquetados en un unico checkpoint (sin archivo mmproj separado). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision/video + lenguaje) con formato MLX |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (sufijo A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64) para el LLM; vision encoder y projector en BF16 |
| Idiomas soportados | en, ja; tag adicional "multilingual" (sin lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 12 shards) |
| Tamano total | ~55.8 GiB |
| Memoria unificada recomendada | 96 GB+ (128 GB+ para contextos largos) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura base es un modelo Mixture of Experts (MoE) de Qwen4 con 35B parametros totales y 3B activos por token, extendido con un codificador de vision y un proyector para tareas de imagen-texto-a-texto. En esta conversion MLX, el modelo de lenguaje se cuantiza a 8 bits con cuantizacion afin de grupo (group_size=64), mientras que el codificador de vision y el proyector se conservan en BF16 integrados en el propio checkpoint, de modo que no hace falta un archivo mmproj externo.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas de la variante "uncensored" o del quant MLX. El modelo base sobre el que se construye es OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, a su vez derivado de Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Generacion y compresion de codigo; el tag del modelo incluye "coding".
- Capacidades multimodales: vision (image-text-to-text) y soporte de video.
- Flujos agenticos y razonamiento multiturno (tag "agentic").
- Conversacion multiturno con soporte de system/user/assistant.
- Soporte multilingue, con idiomas declarados en e ja.
- Variante "uncensored", orientada a reducir rechazos o filtros de contenido.
- No se detallan capacidades explicitas de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistencia de programacion con contexto visual: usar el modelo para revisar capturas de pantalla de errores o interfaces y sugerir correcciones de codigo, aprovechando que el codificador de vision esta a BF16 y conserva calidad de imagen.
- Analisis de video para resumen o descripcion: procesar clips y generar transcripciones descriptivas o resumenes, usando el sobrecoste de memoria de un MoE de 3B activos y el soporte de video del pipeline.
- Agentes locales en Mac: integrar el modelo en flujos agenticos (ej. automatizacion de tareas de escritorio) mediante mlx-vlm o integraciones con LM Studio/oMLX, con inferencia local sin nube.
- Generacion y revision de codigo en entornos Apple Silicon: desplegar en un Mac Studio o Mac Pro con 96-128 GB de memoria unificada como sistema de asistencia local de desarrollo.
- Investigacion en modelos "uncensored": comparar el comportamiento de la variante Heretic frente al modelo Qwen4 base en tareas de seguridad y evaluacion de sesgos.
- Prototipado multimodal sin GPU NVIDIA: ejecutar pruebas de imagen-texto y video-texto en portatiles o estaciones Apple Silicon con MLX, evitando depender de CUDA.
- Inferencia conversacional en japones o ingles: atender consultas en estos dos idiomas declarados en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 96 GB+ y 128 GB+ para contextos largos.
- Huella de pesos: ~55.8 GiB, repartidos en 12 shards safetensors.
- Plataforma: Apple Silicon con MLX; no esta orientado a GPU NVIDIA ni a CPU generica.
- Opciones de despliegue: `mlx-vlm` (linea de comandos `mlx_vlm.generate`), LM Studio (modo MLX) y oMLX.
- Variantes alternativas del mismo autor: 4-bit (~30.0 GiB) y 6-bit (~42.9 GiB), utiles en equipos con menos memoria unificada.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma / formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | apache-2.0 | MLX, safetensors 8-bit |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit | 35B totales / 3B activos | no disponible | apache-2.0 | MLX, ~30.0 GiB |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit | 35B totales / 3B activos | no disponible | apache-2.0 | MLX, ~42.9 GiB |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (no MLX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", puede producir contenido que en el modelo original estaria restringido; conviene aplicar filtros propios en produccion.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad de esta cuantizacion de 8 bits ni la degradacion de seguridad derivada del ajuste "uncensored".
- El recuento de parametros (35B / 3B activos) no esta verificado y no debe usarse para estimar VRAM de forma fiable.
- La conversion esta restringida a Apple Silicon con MLX; no es directamente compatible con vLLM, TGI o llama.cpp.
- El requisito de 96-128 GB de memoria unificada limita su despliegue a equipos de gama alta.
- El soporte multilingue declarado es limitado (ingles y japones explicitos); no se confirma el rendimiento en castellano.
- La licencia es Apache 2.0, pero la model card recomienda revisar las condiciones del autor y del modelo base antes de uso comercial.
- No se detallan datos sobre tool calling, contexto maximo, sesgos, ni fecha de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit
- Modelo base (uncensored): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion 4-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit
- Conversion 6-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit
- Repositorio mlx-vlm (fork referenciado para Qwen4): https://github.com/Neywa-Labs/mlx-vlm
- Pagina de apoyo del autor: https://buymeacoffee.com/tuhoiisa
