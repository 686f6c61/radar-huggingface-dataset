# Xylolabs/Qwen3.8-27B-EXL3-4.0bpw

## Resumen

Qwen3.8-27B-EXL3-4.0bpw es una cuantizacion en formato EXL3 (libreria exllamav3) del modelo multimodal Qwen3.8-27B, publicada por Xylolabs. El modelo original, desarrollado por el equipo Qwen, es un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion con compuerta (Gated Attention), e incluye un codificador de vision nativo para comprension de imagenes y videos.

El paquete cuantizado ocupa 15,25 GB en disco y esta pensado para ejecutarse en GPUs de consumo con 24 GB de VRAM mediante TabbyAPI. Incluye la torre de vision y la cabeza MTP (Multi-Token Prediction) del modelo original. Segun la model card, su divergencia KL media frente a BF16 es de 0,0183, la mas baja de todos los archivos de hasta 16,5 GB en la comparativa publicada por el autor.

Su relevancia radica en que permite desplegar un modelo vision-lenguaje de 27B con control flexible de modo de razonamiento y soporte de tareas agente de largo alcance en hardware de consumo, manteniendo una fidelidad numerica competitiva frente a alternativas GGUF de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (modelo base); 7.623.700.864 segun metadatos del Hub para los pesos del repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa max-seq-len 32768); la version alojada en Qwen Cloud anuncia 1M por defecto |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (bpw); el autor publica tambien GGUF Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat y Q3_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un modelo de lenguaje causal con codificador de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). El bloque de lenguaje tiene una dimension oculta de 5120, 64 capas y un vocabulario de 248.320 tokens (con padding). El layout intercala bloques de Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) con bloques de Gated Attention (24 cabezas Q y 4 KV, dimension de cabeza 256, RoPE de dimension 64). La red feed-forward tiene una dimension intermedia de 17.408. La cabeza MTP se entreno con multiples pasos, lo que habilita decodificacion especulativa.

Qwen3.8 se presenta como evolucion de Qwen3.5 y Qwen3.6, con mejoras en programacion, trabajo profesional, investigacion y tareas agente de largo horizonte. Incorpora control flexible del modo de razonamiento: el modo thinking esta activo por defecto, puede desactivarse por peticion (por ejemplo, mediante `enable_thinking: false` en los kwargs de la plantilla de chat), la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento de mensajes historicos se conserva con `preserve_thinking`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF o DPO.

La cuantizacion EXL3 a 4,0 bpw reduce los pesos a 15,25 GB. El autor reporta una divergencia KL media de 0,0183 frente a BF16 (WikiText-2: 0,0133; conjunto held-out: 0,0243; chat: 0,0173) y un top-1 de coincidencia del 95,50%.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo thinking configurable por peticion.
- Comprension nativa de imagenes y videos: diagramas STEM, documentos y videos de hasta una hora de duracion.
- Programacion y tareas profesionales: el modelo base declara mejoras en codigo, trabajo profesional y research.
- Ejecucion de agentes: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling y function calling (la version alojada anuncia herramientas integradas oficiales; no se detalla el formato exacto en el repo cuantizado).
- Decodificacion especulativa mediante la cabeza MTP incluida en el paquete.
- Control de razonamiento: desactivacion del modo thinking, ajuste de profundidad con `reasoning_effort` y retencion de contexto de razonamiento con `preserve_thinking`.
- Compatibilidad con harnesses y herramientas de desarrollo populares segun la model card del modelo base.

## Casos de uso

- Atencion al cliente multivuelta con contexto largo: el despliegue de referencia funciona con ventanas de 32.768 tokens y 17,1 GiB de VRAM, suficiente para gestionar historiales extensos de conversacion en una sola GPU de 24 GB.
- Analisis de documentos y diagramas tecnicos: la torre de vision permite extraer informacion de manuales, planos o graficos STEM y responder preguntas sobre ellos sin pipeline OCR separado.
- Revision de codigo en pipelines de CI/CD: el modelo admite tool calling y puede integrarse como paso de revision automatizada que consulta el repositorio mediante herramientas y comenta los cambios.
- Agentes autonomos de investigacion: la planificacion mejorada y el manejo de feedback del entorno permiten encadenar busquedas, lecturas y sintesis en tareas de varios pasos.
- Analisis de video de larga duracion: el modelo base declara soporte de videos de hasta una hora, util para resumenes de reuniones, auditoria de grabaciones o extraccion de eventos.
- Asistente de desarrollo local en estacion de trabajo: con 15,25 GB de pesos y despliegue via TabbyAPI en una RTX 4090, puede servir como backend local compatible con clientes de chat y agentes de codigo.
- Modo sin razonamiento para tareas de baja latencia: desactivando `enable_thinking` se reduce el coste de generacion en clasificacion, extraccion de entidades o respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica tabla publicada mide fidelidad de la cuantizacion respecto a BF16 en el modelo base:

| Cuantizacion | Tamano | WikiText-2 | Held-out | Chat | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K | 24,17 GB | 0,0013 | 0,0020 | 0,0024 | 0,0019 | 98,44% |
| Xylolabs Q5_K_M | 19,87 GB | 0,0031 | 0,0061 | 0,0068 | 0,0053 | 97,46% |
| Xylolabs Q4_K_M | 16,56 GB | 0,0075 | 0,0187 | 0,0142 | 0,0134 | 96,15% |
| Xylolabs Q4_K_S | 15,34 GB | 0,0115 | 0,0276 | 0,0174 | 0,0188 | 95,27% |
| Xylolabs IQ4_XS-imat | 15,31 GB | 0,0176 | 0,0327 | 0,0329 | 0,0277 | 94,18% |
| Xylolabs EXL3 4.0 bpw | 15,25 GB | 0,0133 | 0,0243 | 0,0173 | 0,0183 | 95,50% |
| Xylolabs Q3_K_M | 13,14 GB | 0,0245 | 0,0613 | 0,0351 | 0,0403 | 93,25% |

La tabla completa de otros autores esta en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM: el autor indica que se necesita una GPU NVIDIA de 24 GB; con contexto de 32.768 tokens el consumo es de 17,1 GiB. Los pesos ocupan 15,25 GB (el repositorio completo suma 15,3 GB).
- GPU recomendadas: RTX 4090, RTX 3090 u otras tarjetas NVIDIA de 24 GB o mas; A100 o H100 para mayor contexto o concurrencia.
- GPU de consumo: si, cabe en tarjetas de 24 GB. No hay datos para tarjetas de 16 GB.
- Despliegue: TabbyAPI con exllamav3 (commit 263a74089a418e02405573278d215287511dbe5d en el ejemplo), con `--vision true` para habilitar la torre de vision. No esta pensado para llama.cpp, vLLM, SGLang ni Ollama, que usan otros formatos.
- Latencia y throughput: no disponibles. La cabeza MTP incluida permite decodificacion especulativa para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---:|---|---:|---|---|
| Xylolabs Qwen3.8-27B EXL3 4.0 bpw | 27B | No disponible (ejemplo: 32.768) | Safetensors EXL3 (exllamav3) | 15,25 GB | Apache-2.0 | KL media 0,0183 frente a BF16 |
| Xylolabs Qwen3.8-27B Q4_K_S (GGUF) | 27B | No disponible | GGUF (llama.cpp) | 15,34 GB | Apache-2.0 | KL media 0,0188, top-1 95,27% |
| Xylolabs Qwen3.8-27B Q4_K_M (GGUF) | 27B | No disponible | GGUF (llama.cpp) | 16,56 GB | Apache-2.0 | KL media 0,0134, top-1 96,15% |
| Xylolabs Qwen3.8-27B IQ4_XS-imat (GGUF) | 27B | No disponible | GGUF (llama.cpp) | 15,31 GB | Apache-2.0 | KL media 0,0277, top-1 94,18% |
| Xylolabs Qwen3.8-27B Q6_K (GGUF) | 27B | No disponible | GGUF (llama.cpp) | 24,17 GB | Apache-2.0 | KL media 0,0019, top-1 98,44% |

No se dispone de datos de modelos de otros fabricantes en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4,0 bpw introduce una divergencia KL media de 0,0183 y un top-1 de 95,50% frente a BF16; tareas sensibles a precision pueden degradarse respecto al modelo original.
- La longitud maxima de contexto del modelo base no esta documentada en la informacion disponible; el ejemplo de despliegue limita a 32.768 tokens, y el consumo de memoria crece con el contexto.
- Sesgos y datos de entrenamiento: no se detalla la composicion del dataset ni el uso de tecnicas de alineacion (RLHF, DPO), por lo que no es posible evaluar sesgos conocidos.
- Idiomas soportados: no disponibles. No se garantiza cobertura multilingue especifica.
- Riesgo de alucinacion: inherente a modelos generativos de este tamano; debe validarse en tareas factuales o criticas.
- El despliegue exige exllamav3 y TabbyAPI; otras pilas de inferencia no cargan este formato EXL3.
- Los archivos GGUF con marca † en la tabla del autor usan texto de calibracion que se solapa con el conjunto de chat, lo que puede inflar su fidelidad en esa columna; el EXL3 no lleva marca.
- Licencia Apache-2.0: permite uso comercial, pero el archivo NOTICE del repositorio establece condiciones adicionales que deben revisarse antes de redistribuir.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/Qwen3.8-27B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GGUF del mismo autor: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Proyecto Xylolabs (imagenes del repositorio): https://github.com/XylolabsInc/tensix-bfp-gptq
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Accuracy por mapa KL: accuracy-kl-dark.png (en el repositorio del modelo)
- Benchmarks comparativos: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
