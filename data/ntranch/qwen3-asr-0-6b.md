# NTRanch/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) de la familia Qwen3, desarrollado por Alibaba Qwen. El repositorio analizado, NTRanch/Qwen3-ASR-0.6B, no es un modelo original sino un espejo (mirror) byte a byte del release upstream Qwen/Qwen3-ASR-0.6B, publicado por el usuario NTRanch para garantizar la disponibilidad a largo plazo de los pesos sin depender del repositorio original. Todos los ficheros, incluido model.safetensors, son idénticos al upstream según la model card.

El modelo cuenta con aproximadamente 938 millones de parámetros (1.876.091.704 bytes en safetensors) y está orientado a la transcripción de audio a texto. Su tamaño compacto lo sitúa en la franja de modelos ASR ligeros, aptos para despliegue en hardware modesto y para tareas de transcripción de baja latencia. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

La relevancia de este repositorio concreto es de infraestructura: al ser un espejo inalterado, permite a equipos que necesitan reproducibilidad estricta descargar los mismos pesos con verificación de hash. No aporta mejoras, fine-tuning ni cambios de configuración respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Qwen3; tipo qwen3_asr según tags del Hub) |
| Parametros totales | 938.008.576 |
| Parametros activos | no aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.876.091.704 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3_asr del Hub y su pertenencia a la familia Qwen3. Se trata de un modelo de reconocimiento del habla de 938 millones de parametros, lo que sugiere un encoder de audio acoplado a un decodificador de texto, patron habitual en los sistemas ASR modernos basados en transformers. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado especifico.

El repositorio espejo incluye los ficheros de configuracion, generacion, chat template, preprocesador y tokenizer identicos al upstream, pero la model card no reproduce la descripcion tecnica del entrenamiento. Cualquier detalle sobre innovaciones como decodificacion especulativa, atencion lineal o estrategias de alineacion debe consultarse en el repositorio original de Qwen.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio a texto, segun la denominacion ASR del modelo.
- Procesamiento de audio mediante preprocesador propio incluido en el repositorio.
- Generacion de texto condicionada a la entrada de audio (chat template incluido).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio bidireccional): no disponible; solo se confirma la entrada de audio.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte grabaciones de audio en texto para generar resumenes y actas; su tamano de 0,6B permite ejecutarlo en servidores modestos sin GPU dedicada de gama alta.
- Subtitulado automatico de video: integrado en un pipeline de procesamiento por lotes, transcribe pistas de audio y genera ficheros de subtitulos; la licencia Apache-2.0 permite su uso en productos comerciales de edicion de video.
- Atencion al cliente con voz: como primer eslabon de un sistema de voz a texto, transcribe las llamadas antes de pasarlas a un LLM de respuesta; el bajo coste de inferencia reduce el coste por minuto de audio.
- Accesibilidad: conversion de contenido hablado (podcasts, clases, audiolibros) a texto para personas con discapacidad auditiva, desplegado on-premise gracias a la disponibilidad de los pesos.
- Archivado y busqueda de audio: transcripcion masiva de archivos historicos para indexacion y busqueda full-text; el espejo garantiza la reproducibilidad de los pesos a largo plazo.
- Investigacion en ASR: punto de partida para fine-tuning en dominios especificos (medico, legal, jerga tecnica) dado su tamano manejable y su licencia permisiva.
- Verificacion de integridad en produccion: uso del hash sha256 documentado para validar que los pesos desplegados coinciden con el release upstream, util en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,8 GB solo para pesos (938M parametros x 4 bytes), mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 1,9 GB para pesos; viable en GPUs consumer con 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue de alta concurrencia, A100 o H100 aportan mayor throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo de la familia Qwen3, es probable que sea compatible con frameworks que soporten qwen3_asr, pero esto no se confirma en la informacion disponible. vLLM, llama.cpp, Ollama y TGI no estan verificados para este modelo concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-0.6B (este espejo) | 938M | no disponible | Apache-2.0 | Hugging Face (espejo y upstream) |
| Whisper large-v3 (OpenAI) | 1.550M | 30 s de audio por ventana | MIT | Hugging Face, OpenAI |
| Whisper small (OpenAI) | 244M | 30 s de audio por ventana | MIT | Hugging Face, OpenAI |
| Alternativas Qwen3-ASR de mayor tamano | no disponible | no disponible | Apache-2.0 (upstream) | Hugging Face |

La comparacion con Whisper se ofrece como referencia de categoria (ASR open source); los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada, por lo que no se puede afirmar superioridad en WER ni en latencia.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no aporta mantenimiento, correcciones ni soporte por parte de NTRanch; cualquier actualizacion debe tomarse del repositorio upstream Qwen/Qwen3-ASR-0.6B.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni comportamiento en acentos o idiomas concretos; se desconoce su robustez fuera de los datos de entrenamiento originales.
- No se dispone de informacion sobre idiomas soportados, por lo que no puede garantizarse la transcripcion correcta en castellano sin validacion previa.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada: comportamiento no documentado; se recomienda evaluacion empirica antes de produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; el espejo conserva la licencia upstream.
- El hash sha256 documentado permite verificar la integridad de los pesos, pero no certifica el comportamiento del modelo.
- No se documentan requisitos de hardware ni frameworks de despliegue compatibles; la integracion con vLLM, llama.cpp u otros debe validarse por cuenta del usuario.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Qwen3-ASR-0.6B
- Repositorio upstream: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Revision upstream espejada: 5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
