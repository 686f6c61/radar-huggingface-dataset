# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-GGUF es una conversión a formato GGUF del modelo Qwen3.5-9B, desarrollado originalmente por el equipo Qwen (Alibaba). Esta versión, publicada por Xylolabs, empaqueta los pesos del modelo base en un único fichero Q4_K_M de 5,78 GB para su uso con llama.cpp y otras herramientas compatibles con GGUF. El modelo cuenta con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y está pensado para generación de texto conversacional en inglés y coreano.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue local muy accesible: un modelo de ~9B en cuantización Q4_K_M que cabe en GPUs de consumo con 24 GB y que, según la model card, soporta una ventana de contexto de hasta 256K tokens. Además, el fichero incluye el módulo de predicción multi-token (multi-token prediction), una innovación de decodificación que puede acelerar la generación.

La model card incluye una tabla de precisión comparativa frente a otras cuantizaciones (Unsloth, llama.cpp, etc.) medida en divergencia KL sobre WikiText-2 y en coincidencia top-1, lo que permite evaluar el compromiso entre tamaño y calidad. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero incluido); la model card referencia otras cuantizaciones de terceros (Q8_0, Q6_K, Q5_K_M, Q4_1, Q3_K_M, IQ4_XS, IQ2_M, etc.) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B más allá de que se trata de un transformer de ~9,2B parámetros. La model card de esta conversión no describe la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones como atención lineal o decodificación especulativa más allá de la mención al módulo de predicción multi-token.

El dato técnico destacable de esta ficha es el proceso de cuantización: los pesos de referencia estaban en BF16 y se convirtieron a GGUF. La model card indica que el fichero Q4_K_M incluye el módulo de predicción multi-token, lo que sugiere que la conversión preserva esa capacidad de decodificación. Se recomienda usar la build de llama.cpp enlazada en la model card (commit cd959bae) o una posterior.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Soporte de conversaciones multi-turno mediante plantilla Jinja (`--jinja` en llama-cli).
- Capacidad multilingüe limitada a inglés y coreano según los metadatos.
- Predicción multi-token incluida en el fichero GGUF (según la model card).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local en inglés o coreano: desplegable con llama.cpp en una RTX 4090 (24 GB) dejando margen para contexto amplio, adecuado para prototipos de chatbots sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Generación de texto en estaciones de trabajo con GPU de consumo: el fichero Q4_K_M de 5,8 GB cabe en GPUs de 8-12 GB si se reduce el contexto, lo que facilita pruebas en portátiles con GPU dedicada.
- Evaluación comparativa de cuantizaciones: la tabla de precisión KL/top-1 de la model card sirve para elegir el fichero adecuado según el presupuesto de memoria en pipelines de investigación.
- Despliegue en Apple Silicon: la model card lista Mac Studio M5 Max/Ultra (memoria unificada de 128-512 GB) como hardware compatible, útil para desarrollo en macOS.
- Servicio de generación de texto autoalojado: al ser Apache 2.0 y GGUF, se puede integrar en servidores con llama.cpp u Ollama para tareas de redacción o parafraseo en inglés/coreano.
- Base para fine-tuning o experimentación: al ser una conversión fiel del modelo base, sirve como punto de partida para estudiar el efecto de la cuantización en tareas concretas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización frente a los pesos BF16 de referencia, medidas sobre WikiText-2 (KL) y un conjunto held-out (KL y coincidencia top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-Q8_K_XL | 12,974 GB | 0,001457 | 98,422% | 0,000732 | 98,716% |
| llama.cpp Q8_0 | 9,786 GB | 0,001778 | 98,461% | 0,000961 | 98,539% |
| Unsloth Q6_K | 7,458 GB | 0,003474 | 97,402% | 0,002531 | 97,490% |
| Unsloth Q5_K_M | 6,578 GB | 0,007391 | 96,534% | 0,005321 | 96,461% |
| Unsloth UD-Q4_K_XL | 5,966 GB | 0,015051 | 94,775% | 0,013079 | 94,971% |
| Unsloth Q4_K_M | 5,681 GB | 0,017267 | 94,142% | 0,015687 | 94,480% |
| **Q4_K_M (este repo)** | **5,780 GB** | **0,039493** | **91,426%** | **0,035054** | **91,775%** |
| Unsloth Q3_K_M | 4,674 GB | 0,065423 | 88,632% | 0,066587 | 88,353% |
| Unsloth UD-IQ2_M | 3,649 GB | 0,172803 | 81,755% | 0,191879 | 80,745% |

El Q4_K_M de este repositorio presenta una divergencia KL de 0,0395 en WikiText-2 y una coincidencia top-1 del 91,4%, inferior a la de otras cuantizaciones Q4_K_M de terceros (Unsloth, 0,0173 KL y 94,1% top-1) con un tamaño ligeramente menor. Es un dato relevante a la hora de elegir fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 5,78 GB; con contexto de 256K se necesita memoria adicional para la caché KV, por lo que en la práctica se recomienda al menos 24 GB para aprovechar la ventana completa.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con contexto completo según la model card; en GPUs de 8-12 GB sería necesario reducir el contexto o usar cuantizaciones menores.
- Memoria unificada: Mac Studio M5 Max (128 GB), M5 Ultra (256-512 GB) y DGX Spark (128 GB) aparecen como compatibles.
- Opciones de despliegue: llama.cpp (build recomendada en la model card) y, por extensión, herramientas que consumen GGUF como Ollama o servidores compatibles con llama.cpp. No se documentan vLLM ni TGI para este fichero.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion Q4_K_M | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF (este) | ~9,2B | 256K | 5,78 GB, KL 0,0395 | Apache 2.0 | Conversion GGUF de Qwen3.5-9B |
| Unsloth Q4_K_M de Qwen3.5-9B | ~9,2B | 256K | 5,68 GB, KL 0,0173 | Apache 2.0 | Misma base, mejor fidelidad de cuantizacion segun la tabla del autor |
| llama.cpp Q4_K_M de Qwen3.5-9B | ~9,2B | 256K | no listado en la tabla | Apache 2.0 | Referenciado en la comparativa de la model card |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de tareas frente a otras familias de ~9B; la comparativa se limita a fidelidad de cuantización y disponibilidad.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Fidelidad de cuantización: el Q4_K_M de este repositorio muestra peor KL y top-1 que otras cuantizaciones Q4_K_M de terceros del mismo modelo base; conviene evaluar alternativas si la precisión es crítica.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos; como todo modelo generativo, puede producir contenido incorrecto.
- Contexto largo: aunque la model card indica 256K, no se aportan mediciones de rendimiento en contextos extremos (perplejidad, atención efectiva).
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificar las condiciones del modelo base Qwen3.5-9B.
- Producción: la model card no documenta tool calling, agentes ni modo thinking; no asumir estas capacidades sin validación previa.
- Fecha de creación del repo (2026-11-14) y actualizaciones recientes sugieren un ecosistema en evolución; verificar la build de llama.cpp recomendada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia en el repo: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/LICENSE
- Repositorio de la herramienta de conversión (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
