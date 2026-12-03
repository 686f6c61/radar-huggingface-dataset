# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una cuantización en formato GGUF del modelo base nvidia/Cosmos3-Nano, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo original es un modelo multimodal de NVIDIA del que Xylolabs ha extraído únicamente la torre de texto, la ha convertido a GGUF y la ha cuantizado en cinco niveles (Q8_0, Q6_K, Q5_K_M, IQ4_XS e IQ4_XS-imat), conservando el tokenizador y la plantilla de chat originales. El resultado es un modelo de generación de texto de 8.190.735.360 parámetros (unos 8,2 mil millones) listo para inferencia local.

La relevancia de esta ficha radica en que permite ejecutar en hardware de consumo una parte del modelo Cosmos3-Nano de NVIDIA sin necesidad de infraestructura de GPU de datacenter. Según la model card, el modelo parte de Qwen3-VL-8B (licencia Apache 2.0 del equipo Qwen), lo que sitúa su arquitectura en la familia transformer densa de Qwen con capacidades de contexto largo: la tabla de recomendaciones de hardware indica ventanas de contexto de 64K a 256K tokens según la memoria disponible.

El modelo está pensado para generación de texto conversacional en inglés y coreano, con soporte de llama.cpp y compatibilidad con endpoints. La licencia es OpenMDW-1.1, con la licencia Apache 2.0 de Qwen aplicada al componente heredado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-VL-8B, torre de texto extraída) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 64K a 256K tokens según hardware (según tabla del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | OpenMDW-1.1 (con Apache 2.0 de Qwen para el componente heredado) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de la torre de texto del modelo nvidia/Cosmos3-Nano, que a su vez parte de Qwen3-VL-8B. Se trata por tanto de un transformer denso de aproximadamente 8,2 mil millones de parámetros, sin mezcla de expertos. Xylolabs ha extraído la parte lingüística del modelo multimodal original, la ha convertido a GGUF y la ha cuantizado con llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior). Cada archivo GGUF contiene el modelo de lenguaje completo, el tokenizador original y la plantilla de chat.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí documenta el proceso de cuantización: se generó una importance matrix (`Cosmos3-Nano-Text.imatrix`, 10,70 MB) y se evaluó la fidelidad de cada cuantización frente a una pasada BF16 en transformers, midiendo la divergencia KL media y el porcentaje de coincidencia top-1 sobre 16.272 posiciones de texto en inglés y coreano. Los resultados muestran que Q8_0 conserva un 97,84 % de coincidencia top-1, mientras que IQ4_XS-imat mantiene un 92,26 % con solo 4,56 GB.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento y respuesta multi-turno con plantilla de chat incluida.
- Ventana de contexto larga (hasta 256K tokens según memoria disponible).
- Compatibilidad con llama.cpp (`llama-cli` y `llama-server`) en CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Cuantizaciones con importance matrix para preservar calidad a baja precisión.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito para esta variante de texto.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés y coreano en una estación de trabajo con una RTX 4090 (24 GB), usando Q8_0 con contexto de 64K según la tabla del autor.
- Procesamiento de documentos largos: con hasta 256K tokens de contexto en una H100 o H200, permite resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en portátiles y equipos de sobremesa: la cuantización IQ4_XS-imat (4,56 GB) permite ejecutar el modelo en CPU o en GPUs de consumo con poca VRAM, manteniendo un 92,26 % de coincidencia top-1 frente a BF16.
- Servicio de inferencia ligero: `llama-server` permite exponer el modelo como API compatible con endpoints, útil para prototipos internos o entornos de desarrollo sin infraestructura de datacenter.
- Generación de texto en coreano: el modelo declara soporte nativo de coreano, lo que lo hace adecuado para aplicaciones de contenido o atención al cliente en ese idioma.
- Investigación y evaluación de cuantizaciones: la publicación de la importance matrix y de las métricas KL/top-1 por cuantización facilita estudios reproducibles sobre el impacto de la cuantización en modelos de 8B.
- Prototipado en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max y M5 Ultra con memoria unificada, lo que permite desarrollo local en macOS con Metal.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a BF16 sobre 16.272 posiciones de inglés y coreano:

| Cuantizacion | Tamano | KL media vs BF16 | Top-1 igual vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84 % |
| Q6_K | 6,73 GB | 0,0044 | 96,10 % |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79 % |
| IQ4_XS | 4,59 GB | 0,0386 | 90,27 % |
| IQ4_XS-imat | 4,56 GB | 0,0222 | 92,26 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 4,6 GB (IQ4_XS-imat) hasta 8,7 GB (Q8_0) solo para los pesos; hay que sumar la memoria para el contexto KV.
- GPU recomendadas según el autor: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto de 64K; RTX 5090 (32 GB) con 64K; RTX 6000 Ada o 2 x 24 GB (48 GB) con 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB unificada) y B300 (288 GB) con hasta 256K de contexto.
- Cabe en GPU de consumo: sí, con Q8_0 en RTX 4090/3090 (24 GB) y con cuantizaciones menores en GPUs de 8-16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con soporte CUDA, Metal y CPU; requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF (este) | 8,19 B | 64K-256K según hardware | OpenMDW-1.1 | GGUF | Torre de texto de Cosmos3-Nano, en/ko |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | OpenMDW-1.1 | safetensors | Modelo multimodal original de NVIDIA |
| Qwen3-VL-8B (origen arquitectónico) | ~8 B | no disponible | Apache 2.0 | safetensors | Modelo del que parte Cosmos3-Nano |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha extraído la torre de texto: las capacidades multimodales del Cosmos3-Nano original (visión) no están presentes en esta variante.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; además aplica la Apache 2.0 de Qwen al componente heredado.
- Requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar los archivos.
- Las cuantizaciones de 4 bits (IQ4_XS e IQ4_XS-imat) degradan la fidelidad frente a BF16 (KL media de 0,0222-0,0386 y top-1 de 90-92 %), lo que puede afectar a tareas sensibles a la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia en el repo: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF/blob/main/LICENSE
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico de Cosmos 3: enlazado desde la model card de nvidia/Cosmos3-Nano (no se proporciona URL directa en la información disponible)
